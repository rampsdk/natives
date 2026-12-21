# RAMP - Natives Build
# checks every native file and writes them all as one JSON: python tools/build.py [--out natives.json]

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMING = ('verified', 'corroborated', 'inferred', 'third-party', 'unnamed')
TYPE = r'(?:const )?[A-Za-z_][A-Za-z0-9_]*\**'
NAME = r'_?[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)*|_0x[0-9A-F]{16}'
KEYS = {'ns', 'naming', 'aliases'}
SIGNATURE = re.compile(rf'({TYPE}) ({NAME})\((.*)\);')
HASH = re.compile(r'// (0x[0-9A-F]{16})')
LANGUAGES = ('lua', 'js', 'cs')


def file_name(name):
    if re.fullmatch(r'_0x[0-9A-F]{16}', name):
        return name
    return ('_' if name.startswith('_') else '') + ''.join(p.capitalize() for p in name.strip('_').split('_'))


def parse(path):
    """returns the native in the file, or raises ValueError with what is wrong"""
    text = path.read_text(encoding='utf-8')
    if text.startswith('\ufeff'):
        raise ValueError('the file must be UTF-8 without a byte order mark')
    if '\r' in text:
        raise ValueError('line endings must be LF')
    front = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not front:
        raise ValueError('no front matter')
    meta = {}
    for line in front.group(1).splitlines():
        key, _, value = line.partition(':')
        if key.strip() not in KEYS or key.strip() in meta:
            raise ValueError(f'front matter key "{key.strip()}" is unknown or repeated: {", ".join(sorted(KEYS))}')
        meta[key.strip()] = value.strip()
    body = text[front.end():]

    ns = meta.get('ns')
    if ns != path.parent.name:
        raise ValueError(f'ns {ns} is not its folder {path.parent.name}')
    naming = meta.get('naming')
    if naming not in NAMING:
        raise ValueError(f'naming must be one of {", ".join(NAMING)}')
    try:
        aliases = json.loads(meta['aliases']) if 'aliases' in meta else []
    except json.JSONDecodeError:
        aliases = None
    if not isinstance(aliases, list) or not all(isinstance(a, str) and re.fullmatch(NAME, a) for a in aliases):
        raise ValueError('aliases must be a list of native names: ["OLD_NAME"]')

    block = re.match(r'\n## (\S+)\n\n```c\n(.*?)\n(.*?)\n```\n', body)
    if not block:
        raise ValueError('expected "## NAME" then a c block with the hash and the signature')
    name, hash_line, signature = block.groups()
    hashed = HASH.fullmatch(hash_line)
    if not hashed:
        raise ValueError('the c block must open with "// 0x" and the 16-digit hash in capitals')
    declared = SIGNATURE.fullmatch(signature)
    if not declared or declared.group(2) != name:
        raise ValueError(f'the signature must read "type {name}(type name, ...);"')
    if path.stem != file_name(name):
        raise ValueError(f'the file must be named {file_name(name)}.md')
    if (naming == 'unnamed') != name.startswith('_0x'):
        raise ValueError('an unnamed native is named _0x and its hash, and only it')
    if name.startswith('_0x') and name != '_' + hashed.group(1):
        raise ValueError(f'an unnamed native is named after its own hash: _{hashed.group(1)}')

    params = []
    arguments = declared.group(3).strip()
    for arg in (a.strip() for a in arguments.split(',')) if arguments else ():
        typed = re.fullmatch(rf'({TYPE}) ([A-Za-z_][A-Za-z0-9_]*)', arg)
        if not typed:
            raise ValueError(f'parameter "{arg}" is not "type name"')
        params.append({'type': typed.group(1), 'name': typed.group(2), 'description': ''})

    sections = re.split(r'^## ', body[block.end():], flags=re.M)
    description = sections[0].strip()
    result = {'name': name, 'hash': hashed.group(1), 'ns': ns, 'naming': naming, 'aliases': aliases,
              'params': params, 'results': declared.group(1), 'description': description,
              'resultsDescription': '', 'examples': []}
    titles = [section.partition('\n')[0] for section in sections[1:]]
    if len(set(titles)) != len(titles):
        raise ValueError('a section appears twice')
    for section in sections[1:]:
        title, _, content = section.partition('\n')
        content = content.strip()
        if title == 'Parameters':
            documented = re.findall(r'^\* \*\*(\w+)\*\*:(.*)$', content, re.M)
            if [n for n, _ in documented] != [p['name'] for p in params]:
                raise ValueError('the parameters listed must be those of the signature, in order')
            for param, (_, text) in zip(params, documented):
                param['description'] = text.strip()
        elif title == 'Return value':
            if declared.group(1) == 'void':
                raise ValueError('a void native has no return value section')
            result['resultsDescription'] = content
        elif title == 'Examples':
            blocks = re.findall(r'```(\w*)\n(.*?)\n```', content, re.S)
            if not blocks or re.sub(r'```\w*\n.*?\n```', '', content, flags=re.S).strip():
                raise ValueError('examples are code blocks only')
            for lang, code in blocks:
                if lang not in LANGUAGES:
                    raise ValueError(f'an example is tagged {", ".join(LANGUAGES)}')
                result['examples'].append({'lang': lang, 'code': code})
            if blocks[0][0] != 'lua':
                raise ValueError('the first example is in lua')
        else:
            raise ValueError(f'unknown section "## {title}": use ### inside a description')
    if params and 'Parameters' not in titles:
        raise ValueError('a native with parameters lists them under "## Parameters"')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', help='where to write the JSON; without it the files are only checked')
    args = parser.parse_args()

    natives, errors = {}, []
    names, hashes, aliased = {}, {}, {}
    paths = []
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith('.') and p.name != 'tools'):
        if not re.fullmatch(r'[A-Z][A-Z0-9_]*', folder.name):
            errors.append(f'{folder.name}: a namespace folder is in capitals')
        for path in sorted(folder.iterdir()):
            if path.is_dir() or path.suffix != '.md':
                errors.append(f'{path.relative_to(ROOT).as_posix()}: a namespace folder holds only .md files')
            else:
                paths.append(path)
    for path in paths:
        where = path.relative_to(ROOT).as_posix()
        try:
            native = parse(path)
        except ValueError as error:
            errors.append(f'{where}: {error}')
            continue
        for key, seen in ((native['hash'], hashes), (native['name'].lstrip('_'), names)):
            if key in seen:
                errors.append(f'{where}: {key} is also in {seen[key]}')
            seen[key] = where
        for alias in native['aliases']:
            if alias.lstrip('_') in aliased:
                errors.append(f'{where}: alias {alias} is also in {aliased[alias.lstrip("_")]}')
            aliased[alias.lstrip('_')] = where
        natives.setdefault(native['ns'], {})[native['hash']] = native
    errors += [f'{where}: alias {alias} is the name of {names[alias]}' for alias, where in aliased.items() if alias in names]

    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        sys.exit(f'{len(errors)} file(s) wrong')

    count = sum(len(space) for space in natives.values())
    if args.out:
        Path(args.out).write_text(json.dumps(natives, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')
    print(f'{count} natives in {len(natives)} namespaces')


if __name__ == '__main__':
    main()
