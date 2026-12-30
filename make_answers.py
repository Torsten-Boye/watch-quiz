#!/usr/bin/env python3
"""Rebuild the 6 answers of every watch in watches.json, then write watches.js.

Run after editing a watch:  python3 make_answers.py
"""
import collections
import itertools
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).parent
FIELDS = ['name', 'nickname', 'caseType', 'caseMaterial', 'bezel', 'strapType', 'strapMaterial', 'dial']
ELASTOMER = 'High-performance elastomer over flexible metal blades'
LEATHER = 'Matt brown alligator leather'
RIVALS = {
    'GMT-Master II': ['Batman', 'Batgirl', 'Pepsi', 'Coke', 'Sprite', 'Root Beer', 'Bruce Wayne'],
    'Submariner Date': ['Hulk', 'Kermit', 'Smurf', 'Starbucks', 'Bluesy', 'Cookie Monster'],
    'Cosmograph Daytona': ['Panda', 'Platona', 'John Mayer', 'Paul Newman', 'Pikachu'],
}
OTHER = ['Panda', 'Polar', 'Tiffany', 'Wimbledon', 'James Cameron', 'Smurf', 'Red Sea-Dweller', 'Z-Blue', 'Celebration']
# names some collectors use for the same watch, so never offered as wrong
ALSO_TRUE = {'Starbucks': {'Kermit'}, 'Cookie Monster': {'Smurf'}, 'Smurf': {'Cookie Monster'}}

W = json.loads((HERE / 'watches.json').read_text())
line = collections.defaultdict(list)
for w in W:
    line[w['name']].append(w)


# Case sizes (mm) that Rolex has never made for the model, used for wrong answers. A photo
# rarely shows the size, so a wrong size must not be one the watch could really have.
# The lists stay clear of every discontinued and vintage size.
NEVER_MADE = {
    '1908': [36, 42],
    'Air-King': [38, 42, 44],
    'Cosmograph Daytona': [34, 42, 44],
    'Datejust': [33, 38, 39, 44],
    'Day-Date': [33, 38, 44],
    'Deepsea': [40, 48],
    'Deepsea Challenge': [46, 54],
    'Explorer': [34, 42, 44],
    'Explorer II': [36, 38, 44],
    'GMT-Master II': [36, 42, 44],
    'Lady-Datejust': [33, 34, 36],
    'Land-Dweller': [38, 42, 44],
    'Milgauss': [36, 42, 44],
    'Oyster Perpetual': [33, 38, 44],
    'Sea-Dweller': [36, 38, 46],
    'Sky-Dweller': [36, 38, 44],
    'Submariner': [34, 44],
    'Submariner Date': [34, 44],
    'Yacht-Master': [33, 39, 44, 46],
    'Yacht-Master II': [40, 42, 48],
}


def mm(w):
    return int(re.search(r'(\d+) mm', w['caseType'])[1])


def group(field, value):
    """Values that look or mean the same must never be all that separates right from wrong."""
    text = value.lower()
    if field == 'dial':
        if 'mother-of-pearl' in text:
            return 'mother-of-pearl'
        for colour in ('black', 'white', 'pink', 'diamond-paved', 'champagne', 'meteorite', 'chocolate'):
            if colour in text:
                return colour
        text = re.sub(r' (set )?with .*$', '', text)
        if text in ('blue', 'bright blue', 'medium blue', 'royal blue', 'd-blue', 'blue stone', 'z-blue'):
            return 'blue'
        if text in ('slate', 'dark grey', 'slate ombré'):
            return 'grey'
        return text
    if field == 'bezel':
        if 'diamonds' in text:
            return 'diamonds'
        if text in ('domed', 'smooth'):
            return 'plain'
        if text.startswith('fluted'):
            return 'fluted'
    return value


def metal_strap(material):
    base = re.sub(r',? and diamonds$', '', material)
    return {'Oystersteel and white gold': 'Oystersteel', 'Oystersteel and platinum': 'Oystersteel',
            'Oystersteel, white gold': 'Oystersteel', 'Oystersteel, Everose gold': 'Oystersteel and Everose gold',
            'Oystersteel, yellow gold': 'Oystersteel and yellow gold'}.get(base, base)


def alternative(rng, w, field, wide=False):
    """One wrong value that is believable for this model, or None."""
    if field == 'name':  # only models that really come in this size
        options = sorted({x['name'] for x in W if x['caseType'] == w['caseType'] and x['name'] != w['name']})
    elif field == 'caseType':  # only sizes this model was never made in
        options = [w['caseType'].replace(f'{mm(w)} mm', f'{size} mm') for size in NEVER_MADE[w['name']]]
    else:
        near = [x for x in W if abs(mm(x) - mm(w)) <= 5]
        tiers = [line[w['name']]]
        if wide:
            tiers += [[x for x in near if x['strapType'] == w['strapType']], near, W]
        options = []
        for tier in tiers:
            options = sorted({x[field] for x in tier if group(field, x[field]) != group(field, w[field])})
            if options:
                break
    return rng.choice(options) if options else None


# Six of the eight corners of a cube over three data points: the truth and five wrong
# answers. Leaving out a complementary pair of wrong corners makes every value appear
# three times, so the right answer cannot be found by counting what most answers share.
CUBE = list(itertools.product((0, 1), repeat=3))

for w in W:
    rng = random.Random(w['id'])
    nickname = w['nickname'] if w['nickname'] != 'President' else None
    alts = {}
    for field in ['name', 'caseType', 'caseMaterial', 'bezel', 'strapType', 'dial']:
        if value := alternative(rng, w, field):
            alts[field] = value
    if nickname:
        taken = {nickname} | ALSO_TRUE.get(nickname, set())
        alts['nickname'] = rng.choice([n for n in RIVALS.get(w['name'], OTHER) if n not in taken])

    def usable():
        return [c for c in itertools.combinations(sorted(alts), 3)
                if not {'name', 'caseType'} <= set(c)
                and not (w['nickname'] and 'name' in c)
                and not (nickname and 'nickname' not in c)]

    for field in ['dial', 'caseMaterial', 'bezel', 'strapType']:
        if usable():
            break
        if field not in alts and (value := alternative(rng, w, field, wide=True)):
            alts[field] = value
    fields = rng.choice(usable())
    skip = rng.choice([(1, 0, 0), (0, 1, 0), (0, 0, 1)])
    omitted = [skip, tuple(1 - bit for bit in skip)]

    answers = []
    for corner in CUBE:
        if corner in omitted:
            continue
        a = {f: w[f] for f in FIELDS}
        for field, bit in zip(fields, corner):
            if bit:
                a[field] = alts[field]
        # the strap material always follows the strap type and case material
        if a['strapType'] != w['strapType'] or a['caseMaterial'] != w['caseMaterial']:
            a['strapMaterial'] = ({'Oysterflex': ELASTOMER, 'Leather strap': LEATHER}.get(a['strapType'])
                                  or metal_strap(a['caseMaterial']))
        answers.append(dict(a, correct=not any(corner)))
    rng.shuffle(answers)
    assert len({tuple(a[f] for f in FIELDS) for a in answers}) == 6, (w['id'], fields)
    w['answers'] = answers

data = json.dumps(W, ensure_ascii=False, indent=1)
(HERE / 'watches.json').write_text(data + '\n')
(HERE / 'watches.js').write_text(
    '// Generated from watches.json so the app also works when opened as a file.\nwindow.WATCHES = ' + data + ';\n')
print(f'{len(W)} watches written')
