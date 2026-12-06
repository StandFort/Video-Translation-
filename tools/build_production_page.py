import re, json, sys
src = open(sys.argv[1]).read()
out = sys.argv[2]
setup_md, rest = src.split('## COLD OPEN', 1)
setup_md = setup_md.split('## Step 0 — set up once', 1)[1]
rest = '## COLD OPEN' + rest

# --- setup sections
setup = []
for sec in re.split(r'\n### ', setup_md)[1:]:
    title, body = sec.split('\n', 1)
    code = re.search(r'```\n(.*?)\n```', body, re.S)
    intro = body.split('```')[0].strip() if code else ''
    outro = body.split('```')[2].strip() if code and body.count('```') >= 2 else ''
    bullets = []
    if not code:
        for ln in body.strip().split('\n'):
            m = re.match(r'(\s*)- (.*)', ln)
            if m: bullets.append([len(m.group(1)) // 2, m.group(2)])
    setup.append({'title': title.strip(), 'intro': intro, 'outro': outro, 'code': code.group(1) if code else '', 'bullets': bullets})

# --- chapters and beats
chapters = []
for part in re.split(r'\n## ', '\n' + rest)[1:]:
    name, body = part.split('\n', 1)
    nm = name.strip()
    mm = re.match(r'CHAPTER (\d+) — (.*)', nm)
    short = f"Ch {mm.group(1)}: {mm.group(2).title()}" if mm else nm.title()
    ch = {'name': nm, 'short': short.replace("'S", "'s"), 'beats': []}
    for blk in re.split(r'\n(?=\*\*(?:S\d+|SPONSOR|TITLE|END)\*\*)', body):
        m = re.match(r'\*\*(S\d+|SPONSOR|TITLE|END)\*\*(.*)', blk.strip())
        if not m: continue
        b = {'id': m.group(1), 'note': m.group(2).strip(' —-'), 'narr': '', 'edit': '', 'clips': []}
        mm = re.search(r'- \*\*Narration:\*\* (.*)', blk); b['narr'] = mm.group(1).strip() if mm else ''
        mm = re.search(r'- \*\*Edit text:\*\* (.*)', blk); b['edit'] = mm.group(1).strip() if mm else ''
        parts = re.split(r'\n- \*\*Clip ', blk)
        if len(parts) == 1: parts = [None, blk]
        for p in parts[1:]:
            cm = re.match(r'(S\d+[a-z]?)\*\* \(~(\d+) s\): \*"(.*?)"\*', p) if p is not blk else None
            g = re.search(r'- \*\*Image:\*\* (.*)', p); mg = re.search(r'- \*\*Video:\*\* (.*)', p)
            if not g: continue
            gt = g.group(1).strip()
            reuse = re.match(r'Reuse image from (S\d+[a-z]?)', gt)
            b['clips'].append({'id': cm.group(1) if cm else b['id'], 'sec': cm.group(2) if cm else '', 'text': cm.group(3) if cm else '',
                               'gpt': '' if reuse else gt.strip('`'), 'reuse': reuse.group(1) if reuse else '', 'mag': mg.group(1).strip().strip('`') if mg else ''})
        ch['beats'].append(b)
    chapters.append(ch)

n = sum(len(b['clips']) for c in chapters for b in c['beats'])
data = json.dumps({'setup': setup, 'chapters': chapters}, ensure_ascii=False).replace('</', '<\\/')
html = open(sys.argv[3]).read().replace('/*DATA*/null', data).replace('__N__', str(n))
open(out, 'w').write(html)
print('chapters', len(chapters), 'beats with prompts', n)
