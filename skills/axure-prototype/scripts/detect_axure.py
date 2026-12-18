"""Discover installed Axure RP versions without starting the editor."""
import os
import sys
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


def registry_paths():
    import winreg as reg
    for hive in (reg.HKEY_LOCAL_MACHINE, reg.HKEY_CURRENT_USER):
        for view in (reg.KEY_WOW64_32KEY, reg.KEY_WOW64_64KEY):
            access = reg.KEY_READ | view
            root = r'Software\Microsoft\Windows\CurrentVersion\Uninstall'
            try:
                with reg.OpenKey(hive, root, 0, access) as key:
                    for i in range(reg.QueryInfoKey(key)[0]):
                        try:
                            with reg.OpenKey(key, reg.EnumKey(key, i), 0, access) as item:
                                if not re.search(r'Axure\s*RP', reg.QueryValueEx(item, 'DisplayName')[0], re.I):
                                    continue
                                for name in ('InstallLocation', 'DisplayIcon'):
                                    try:
                                        value = reg.QueryValueEx(item, name)[0]
                                    except OSError:
                                        continue
                                    path = Path(os.path.expandvars(re.sub(r',\s*-?\d+$', '', value).strip('" ')))
                                    if path.is_absolute():
                                        yield path.parent if name == 'DisplayIcon' else path
                        except OSError:
                            continue
            except OSError:
                continue


def windows_dirs():
    yield from registry_paths()
    for name in ('ProgramFiles', 'ProgramFiles(x86)', 'ProgramW6432', 'LOCALAPPDATA'):
        if os.environ.get(name):
            root = Path(os.environ[name])
            for parent in (root, root / 'Programs', root / 'Axure'):
                yield from parent.glob('Axure*')


def windows_version(path):
    # Read the executable's version resource without executing it.
    shell = Path(os.environ['SystemRoot']) / 'System32/WindowsPowerShell/v1.0/powershell.exe'
    command = ("$v=[Diagnostics.FileVersionInfo]::GetVersionInfo($env:AXURE_RP_PATH);"
               "if ($v.ProductName -match 'Axure' -and $v.FileMajorPart -gt 0) {"
               "'{0}.{1}.{2}.{3}' -f $v.FileMajorPart,$v.FileMinorPart,$v.FileBuildPart,$v.FilePrivatePart}")
    return subprocess.run([str(shell), '-NoProfile', '-NonInteractive', '-Command', command],
                          env=dict(os.environ, AXURE_RP_PATH=str(path)), capture_output=True,
                          text=True, timeout=10, check=True).stdout.strip()


def detect_windows(dirs, read_version=windows_version):
    result = {}
    for folder in set(dirs):
        for exe in folder.glob('Axure*.exe'):
            if not exe.is_file() or not re.fullmatch(r'Axure(?:\s*RP)?(?:\s*\d+)?\.exe', exe.name, re.I):
                continue
            try:
                version = read_version(exe)
                if re.fullmatch(r'\d+(?:\.\d+){3}', version):
                    result.setdefault(int(version.split('.')[0]), {})[str(exe.resolve())] = version
            except (OSError, subprocess.SubprocessError):
                continue
    return result


def installed():
    return detect_windows(windows_dirs()) if sys.platform == 'win32' else detect(candidates()) if sys.platform == 'darwin' else {}


if __name__ == '__main__':
    print(json.dumps(installed(), ensure_ascii=True, sort_keys=True, indent=2))
