#!/usr/bin/env python3
"""Swap Holiday Lair's sample entity IDs for yours in one pass.

1. Copy entities.yaml to my-entities.yaml and fill in the right-hand side.
   Leave a line as-is to keep the sample ID. Camera prefixes go under `camera_prefixes:` and
   on-screen text (room names, scene names) under `labels:`.
2. python3 tools/rename.py my-entities.yaml dashboard.yaml > my-dashboard.yaml
3. Paste my-dashboard.yaml into the dashboard's raw configuration editor.

Devices you don't have go under `remove:`. Their tiles, rows and list entries are taken out, and the
counts adjust. Removing needs PyYAML (pip install pyyaml); renaming uses only the standard library.
IDs are matched whole, so light.kitchen does not touch light.kitchen_main.
"""
import re, sys

def load(path):
    ents, labels, prefixes, remove, section = {}, {}, {}, [], None
    for raw in open(path, encoding='utf-8'):
        line = raw.split(' #', 1)[0].rstrip()
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        if not line.startswith(' ') and line.endswith(':'):
            section = line[:-1].strip(); continue
        if section == 'remove':
            item = line.strip().lstrip('-').strip().strip('"\'')
            if item: remove.append(item)
            continue
        k, _, v = line.strip().partition(':')
        k, v = k.strip().strip('"\''), v.strip().strip('"\'')
        if not v or v == k:
            continue
        {'labels': labels, 'camera_prefixes': prefixes}.get(section, ents)[k] = v
    return ents, labels, prefixes, remove


def strip_js(text, eid):
    """Drop an entity from the JavaScript lists inside button-card templates."""
    q = r'(?:\\?["\'])'
    e = re.escape(eid)
    pats = [
        r'\{[^{}]*' + q + r'c' + q + r':\s*' + q + e + q + r'[^{}]*\}',              # {"o":..,"c":"camera.x",..}
        r'\{[^{}]*' + q + r'(?:n|ma)' + q + r':\s*' + q + e + q + r'[^{}]*\}',       # speaker rows
        r'\[' + q + r'[^"\'\[\]]*' + q + r',\s*' + q + e + q + r'\]',                 # ["Label", "id"]
        r'\[' + q + r'[^"\'\[\]]*' + q + r',\s*' + q + r'[^"\'\[\]]*' + q + r',\s*\[' + q + e + q + r'\]\]',  # ["Label","icon",["id"]]
        q + e + q,                                                                        # "id" or 'id'
    ]
    if eid.startswith('camera.'):                                                     # ["Side 3", "side_south", [..]]
        pats.insert(0, r'\[' + q + r'[^"\'\[\]]*' + q + r',\s*' + q + re.escape(eid[7:]) + q + r',\s*\[[^\[\]]*\]\]')
    for p in pats:
        text = re.sub(r',\s*' + p, '', text)
        text = re.sub(p + r'\s*,\s*', '', text)
        text = re.sub(p, '', text) if p == pats[-1] else text
    return text


def remove_entities(text, ids):
    import yaml
    data = yaml.safe_load(text)
    ids = set(ids)
    for cam in [i[7:] for i in ids if i.startswith('camera.')]:           # a camera takes its detection sensors along
        ids |= set(re.findall(r'(?:binary_sensor|switch)\.' + re.escape(cam) + r'_(?:person|vehicle|animal|pet|motion|visitor|record)\b', text))
    keys = {i: [i] + ([i[7:]] if i.startswith('camera.') else []) for i in ids}
    def mentions_only_removed(card):
        return card.get('entity') in ids
    def walk(x):
        if isinstance(x, dict):
            out = {}
            for k, v in x.items():
                if isinstance(v, dict) and v.get('type') and mentions_only_removed(v):
                    continue                      # e.g. a speaker's slider inside state-switch
                if k in ('include',) and isinstance(v, list):
                    v = [r for r in v if not (isinstance(r, dict) and r.get('entity_id') in ids)]
                out[k] = walk(v)
            return out
        if isinstance(x, list):
            res = []
            for v in x:
                if isinstance(v, dict) and v.get('type') and mentions_only_removed(v):
                    continue
                if isinstance(v, str) and v in ids:
                    continue
                res.append(walk(v))
            return res
        if isinstance(x, str):
            for eid in ids:
                if any(k in x for k in keys[eid]):
                    x = strip_js(x, eid)
            return x
        return x
    data = walk(data)
    class D(yaml.SafeDumper):
        def ignore_aliases(self, d): return True
    D.add_representer(str, lambda d, s: d.represent_scalar('tag:yaml.org,2002:str', s, style='|' if '\n' in s else None))
    head = ''.join(l for l in text.splitlines(True)[:3] if l.startswith('#'))
    return head + yaml.dump(data, Dumper=D, sort_keys=False, allow_unicode=True, width=4096)

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    ents, labels, prefixes, remove = load(sys.argv[1])
    text = open(sys.argv[2], encoding='utf-8').read()
    if remove:
        text = remove_entities(text, remove)
    # A camera's prefix names its detection sensors and record switch: binary_sensor.<prefix>_person, switch.<prefix>_record
    for old, new in prefixes.items():
        text = re.sub(r'(?<=\.)' + re.escape(old) + r'(?=_(?:person|vehicle|animal|pet|motion|visitor|record)\b)', new, text)
        text = text.replace(f'"p": "{old}"', f'"p": "{new}"')
    for old in sorted(ents, key=len, reverse=True):
        text = re.sub(r'(?<![\w.])' + re.escape(old) + r'(?![\w])', ents[old], text)
    for old in sorted(labels, key=len, reverse=True):
        text = text.replace(old, labels[old])
    sys.stdout.write(text)
    print(f'removed {len(remove)}, renamed {len(ents)} entities, {len(prefixes)} camera prefixes and {len(labels)} labels', file=sys.stderr)

if __name__ == '__main__':
    main()
