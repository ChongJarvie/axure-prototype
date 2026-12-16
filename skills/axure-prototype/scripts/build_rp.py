#!/usr/bin/env python3
"""按已确认的页面描述新建单页 Axure RP 11 文件。仅处理随附模板。"""
import argparse
import base64
import gzip
import hashlib
import json
import math
import re
import struct
import sys
import uuid
import zipfile
from collections import Counter
from pathlib import Path


def integer(n):
    return struct.pack('<I', n)


def pair(tag, n):
    return struct.pack('<II', tag, n)


def real(n):
    return integer(6) + struct.pack('<d', n)


def color(value):
    if not isinstance(value, str) or not re.fullmatch(r'#?[A-Fa-f0-9]{6}', value):
        raise ValueError('颜色必须是六位十六进制色值')
    return pair(5, 0xff000000 | int(value.lstrip('#'), 16))


def paint(value):
    return pair(1, 2) + pair(8, 22) + pair(8, 23) + pair(8, 24) + color(value)


def prop(index, raw):
    return pair(1, 2) + pair(8, 20) + pair(5, 0xc0000000 + index) + pair(8, 21) + raw


def length(raw):
    return integer(len(raw)) + raw


def number(n, positive=False):
    if type(n) not in (float, int) or not math.isfinite(n) or n < 0 or (positive and n == 0):
        raise ValueError('请检查坐标、尺寸或字号')
    return float(n)


class Page:
    def __init__(self, folder):
        self.folder = folder
        template = Path(__file__).resolve().parents[1] / 'assets' / 'rp11.zip'
        with zipfile.ZipFile(template) as archive:
            self.tpl = {k: archive.read(k) for k in archive.namelist()}
        self.names = json.loads(self.tpl['names.json'])
        self.ids = bytearray(self.tpl['guids'])
        self.objects = []
        self.refs = []

    def new_id(self):
        self.ids.extend(uuid.uuid4().bytes_le)
        return len(self.ids) // 16

    def text(self, value):
        if not isinstance(value, str) or '\x00' in value:
            raise ValueError('元件内容必须为字符串')
        if value not in self.names:
            self.names.append(value)
        return pair(8, self.names.index(value) + 1)

    def encode(self, value):
        if isinstance(value, dict):
            return pair(1, len(value)) + b''.join(self.text(k) + self.encode(v) for k, v in value.items())
        if isinstance(value, bool):
            return integer(25) + bytes([value])
        if isinstance(value, float):
            return real(value)
        if isinstance(value, bytes):
            return value
        return self.text(value)

    def image(self, uid, style, sid, xywh, source):
        x, y, w, h = xywh
        png = (self.folder / source).read_bytes()
        if not png.startswith(b'\x89PNG\r\n\x1a\n') or b'IEND' not in png[-12:]:
            raise ValueError('图片须为有效的本地 PNG 文件')
        obj = {
            'name-block': {'*type': 'text-block', 'text': '', 'property-dictionary': {
                'type': 'label', 'diagram-object-id': pair(17, uid), 'parent-diagram-id': pair(17, 4)}},
            'tooltip': '', 'IsContained': False, 'IsLocked': False, 'SelectedStyleGroup': '',
            'MyStyle': pair(3, style), 'AdaptiveStyles': pair(2, 0), 'SubmitButton': pair(3, 3),
            'Disabled': False, 'Selected': False, 'Error': False, 'VisibleFromSettings': True,
            'AutoFitHeight': False, 'AutoFitWidth': False,
            'PreserveCornersRectangle': dict(X=0., Y=0., Width=0., Height=0.), 'fit-to-image': False}
        header = pair(9, uid) + self.text('Axure:DiagramObject:ImageBox')[4:] + self.encode(obj)
        # 哈希仅用于 Axure 图片资源标识。
        digest = base64.b64encode(hashlib.md5(png).digest()).decode()
        properties = [
            prop(105, self.encode(dict(Width=w, Height=h))), prop(101, self.encode(dict(X=x, Y=y))),
            prop(27, self.encode({'Stream': integer(4) + length(png), 'Extension': '.png', 'Hash': digest}))]
        body = {'LibraryId': pair(17, 3), 'LibraryName': '',
                'MatchInfo': {'LibraryId': pair(17, 8), 'LibraryName': 'Default', 'Id': pair(17, 3), 'Name': '图片'},
                'LegacyName': '', 'style-name': 'MyStyle', 'Id': pair(17, sid),
                'PropList': pair(2, len(properties)) + b''.join(properties),
                'Capabilities': integer(29) + bytes.fromhex('bf7e1effff6de575'), 'All': False}
        return header + pair(9, style) + self.text('Axure:Style')[4:] + self.encode(body)

    def add(self, spec):
        kind = spec.get('type')
        allowed = {'box': {'text', 'bold'}, 'field': {'hint'}, 'image': {'src'}}
        if kind not in allowed:
            raise ValueError('支持的元件类型为 box、field、image')
        keys = {'type', 'x', 'y', 'w', 'h'} | allowed[kind]
        if kind != 'image':
            keys.update(['fg', 'bg', 'line', 'size'])
        if set(spec) - keys:
            raise ValueError('请检查元件属性 ' + ', '.join(sorted(set(spec) - keys)))
        xywh = [number(spec[key], key in 'wh') for key in 'xywh']
        uid, style, sid = [self.new_id() for _ in range(3)]
        self.refs.append(pair(3, uid))
        if kind == 'image':
            self.objects.append(self.image(uid, style, sid, xywh, spec['src']))
            return
        size = number(spec.get('size', 14), True)
        fg, bg = spec.get('fg', '262626'), spec.get('bg', 'ffffff')
        line = spec.get('line', 'd9d9d9' if kind == 'field' else None)
        obj, attrs = self.tpl[kind], self.tpl[kind + '-style']
        tail = b''
        if kind == 'field':
            oid, old_style, old_sid = 16, 26, 27
            obj = obj.replace(pair(8, 167) + self.text(''), pair(8, 167) + self.text(spec.get('hint', '')))
            tail = self.tpl['field-states']
            for old in (28, 29, 30, 31):
                current = self.new_id()
                if old < 30:
                    attrs = attrs.replace(pair(3, old), pair(3, current))
                tag = 9 if old < 30 else 17
                tail = tail.replace(pair(tag, old), pair(tag, current))
        else:
            oid, old_style, old_sid = 17, 32, 33
            if type(spec.get('bold', False)) is not bool:
                raise ValueError('粗体属性须为布尔值')
            obj = obj.replace(pair(8, 203), self.text(spec.get('text', '')))
            obj = obj.replace(real(9.75), real(size * .75)).replace(color('333333'), color(fg))
            obj = obj.replace(pair(5, 400), pair(5, 600 if spec.get('bold') else 400))
        obj = obj.replace(pair(9, oid), pair(9, uid), 1).replace(pair(17, oid), pair(17, uid))
        obj = obj.replace(pair(3, old_style), pair(3, style))
        attrs = attrs.replace(pair(9, old_style), pair(9, style), 1).replace(pair(17, old_sid), pair(17, sid))
        for key, val in enumerate(xywh, 33):
            pos = attrs.index(pair(8, key) + integer(6)) + 8
            attrs = attrs[:pos] + real(val) + attrs[pos + 12:]
        # 密集表单取消默认内边距，以元件坐标留白。
        props = [prop(n, real(0)) for n in (11, 12, 13, 14)]
        props += [prop(2, real(size * .75)), prop(6, paint(fg)), prop(7, paint(bg)),
                  prop(8, paint(line or bg)), prop(15, real(1 if line else 0))]
        attrs = attrs.replace(pair(8, 175) + pair(2, 4), pair(8, 175) + pair(2, 4 + len(props)))
        marker = pair(8, 177) + integer(29)
        attrs = attrs.replace(marker, b''.join(props) + marker)
        self.objects.append(obj + attrs + tail)

    def render(self):
        template = self.tpl
        page = b''.join([template['start'], integer(len(self.names)),
                         b''.join(length(s.encode()) for s in self.names),
                         pair(30, len(self.ids) // 16), self.ids, template['before'],
                         integer(len(self.refs)), b''.join(self.refs), template['after'],
                         b''.join(self.objects), template['end']])
        return template['prefix'] + integer(0) + length(gzip.compress(page, mtime=0))


def build(source, output):
    spec = json.loads(source.read_text(encoding='utf-8'))
    if not isinstance(spec, dict) or spec.get('fidelity') not in ('线稿图', '高保真原型'):
        raise ValueError('先询问用户并确认保真度，填写 fidelity 为「线稿图」或「高保真原型」')
    if set(spec) != {'fidelity', 'widgets'} or not isinstance(spec['widgets'], list) or not spec['widgets']:
        raise ValueError('顶层仅填写 fidelity 和非空元件数组 widgets')
    if output.suffix.lower() != '.rp':
        raise ValueError('请使用 .rp 扩展名')
    page = Page(source.parent)
    for i, item in enumerate(spec['widgets'], 1):
        if not isinstance(item, dict):
            raise ValueError(f'第 {i} 个元件应为对象')
        try:
            page.add(item)
        except (ValueError, KeyError, TypeError, OSError) as err:
            raise ValueError(f'第 {i} 个元件有误，请检查属性或路径 {err}') from err
    raw = page.render()
    with output.open('xb') as handle:
        handle.write(raw)
    print(f"已生成{spec['fidelity']}，共 {len(page.objects)} 个元件。请在 Axure RP 11 中打开复核。")
    print(dict(Counter(w['type'] for w in spec['widgets'])))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='页面描述文件')
    parser.add_argument('output', type=Path, help='新建原型路径')
    args = parser.parse_args()
    try:
        build(args.source, args.output)
    except FileExistsError:
        sys.exit('目标文件已存在，请换用新文件名。')
    except (ValueError, OSError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
