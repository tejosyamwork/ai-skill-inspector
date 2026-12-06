"""Inventory skill ZIP contents without extracting or executing them."""
import argparse
import re
import sys
import zipfile
from pathlib import PurePosixPath

SCRIPT_EXTENSIONS = {'.py', '.js', '.ts', '.sh', '.ps1', '.exe', '.bat', '.cmd'}
URL = re.compile(r'https?://[^\s<>\)\]"\']+')


def inspect(path):
    with zipfile.ZipFile(path) as archive:
        files = [item for item in archive.infolist() if not item.is_dir()]
        if len(files) > 5000 or sum(item.file_size for item in files) > 50_000_000:
            raise ValueError('Archive exceeds inspection limits')
        names = [item.filename for item in files]
        unsafe = [name for name in names if name.startswith(('/', '\\')) or re.match(r'^[A-Za-z]:', name) or '..' in PurePosixPath(name.replace('\\', '/')).parts]
        skills = [name for name in names if PurePosixPath(name).name == 'SKILL.md']
        scripts = [name for name in names if PurePosixPath(name).suffix.lower() in SCRIPT_EXTENSIONS]
        urls = set()
        for item in files:
            if item.file_size <= 1_000_000 and PurePosixPath(item.filename).suffix.lower() in {'.md', '.txt', '.py', '.js', '.json', '.sh', '.ps1'}:
                text = archive.read(item).decode('utf-8', errors='replace')
                urls.update(URL.findall(text))
        return names, skills, scripts, sorted(urls), unsafe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', help='Skill ZIP archive')
    args = parser.parse_args()
    try:
        names, skills, scripts, urls, unsafe = inspect(args.archive)
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 2
    for label, entries in [('Files', names), ('SKILL.md files', skills), ('Potential executable files', scripts), ('Referenced URLs', urls), ('Unsafe paths', unsafe)]:
        print(f'\n{label} ({len(entries)}):')
        for entry in entries:
            print('  ' + entry)
    print('\nInventory only: this is not a security audit or proof of safety.')
    return 1 if unsafe else 0


if __name__ == '__main__':
    raise SystemExit(main())
