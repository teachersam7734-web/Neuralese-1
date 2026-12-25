"""Create a new ZIP outside a reviewed skill or plugin folder."""
import argparse
import zipfile
from pathlib import Path
from paths import files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--flat', action='store_true', help='Put plugin manifest at archive root')
    a = parser.parse_args()
    base = a.folder
    if a.output.resolve().is_relative_to(base.resolve()):
        parser.error('write outside the source')
    try:
        paths = {p.relative_to(base).as_posix(): p for p in files(base)
                 if 'archive' not in p.relative_to(base).parts and p.name != '.DS_Store'}
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    markers = {'plugin.json', '.claude-plugin/plugin.json'}
    if not markers.intersection(paths) and (a.flat or 'SKILL.md' not in paths):
        parser.error('missing skill or plugin manifest')
    prefix = '' if a.flat else base.resolve().name + '/'
    if a.output.exists():
        parser.error('refusing to overwrite an existing file')
    with zipfile.ZipFile(a.output, 'x', zipfile.ZIP_DEFLATED) as z:
        for name in sorted(paths):
            z.write(paths[name], prefix + name)
    with zipfile.ZipFile(a.output) as z:
        if z.testzip() or set(z.namelist()) != {prefix + name for name in paths}:
            parser.error('ZIP verification failed')
    print(f'{a.output} ({len(paths)} files)')


if __name__ == '__main__':
    main()
