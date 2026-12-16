"""只读识别 macOS 上已安装的 Axure RP 主版本，不启动应用。"""
import json
import plistlib
import re
import subprocess
from pathlib import Path


def candidates():
    for root in (Path('/Applications'), Path.home() / 'Applications'):
        yield from root.glob('*.app')
        yield from root.glob('*/*.app')
    try:
        result = subprocess.run(
            ['mdfind', 'kMDItemCFBundleIdentifier == "com.axure.AxureRP*"cd'],
            capture_output=True, text=True, timeout=8, check=True)
    except (OSError, subprocess.SubprocessError):
        return
    for line in result.stdout.splitlines():
        if line.endswith('.app') and not line.startswith('/Volumes/') and '/.Trash/' not in line:
            yield Path(line)


def detect(paths):
    installed = {}
    for app in paths:
        try:
            with (app / 'Contents/Info.plist').open('rb') as file:
                info = plistlib.load(file)
            identifier = info.get('CFBundleIdentifier', '')
            if not re.fullmatch(r'com\.axure\.AxureRP\d*', identifier, re.I):
                continue
            version = info.get('CFBundleShortVersionString') or info['CFBundleVersion']
            major = int(version.split('.')[0])
            if not (app / 'Contents/MacOS' / info['CFBundleExecutable']).is_file():
                continue
            installed.setdefault(major, {})[str(app.resolve())] = version
        except (OSError, ValueError, KeyError, TypeError, AttributeError, plistlib.InvalidFileException):
            continue
    return installed


if __name__ == '__main__':
    versions = detect(candidates())
    print(json.dumps(versions, ensure_ascii=False, sort_keys=True, indent=2))
