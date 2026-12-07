"""Build talent-data.js and assets/talent-roster/*.jpg for the CentreStage Agency 'Our Talent' page.
Usage: python build_roster.py <tools_dir> <site_dir>
Inputs in tools_dir: roster_snapshot.json (active talent), struct.json (structured resumes),
 headshots/<key>.jpg (640x800 cropped), overrides.json (optional).
Rules: youth (and minors listed in overrides.minor_pro) shown as first name + surname initial;
 height only; no gender, contacts, DOB, schools, locations, measurements, vocal range; no counts."""
import json,re,os,sys,shutil
T,S=sys.argv[1],sys.argv[2]
ro=json.load(open(os.path.join(T,'roster_snapshot.json')))
s=json.load(open(os.path.join(T,'struct.json')))
ov=json.load(open(os.path.join(T,'overrides.json'))) if os.path.exists(os.path.join(T,'overrides.json')) else {}
SPECIAL=ov.get('display_names',{}); MINOR=set(ov.get('minor_pro',[])); RENAME=ov.get('rename',{}); UNPUB=set(ov.get('unpublished',[]))
SCRUB=ov.get('scrub',[]); REELS=ov.get('reels',{})
CATMAP={'Musical Theatre':'Musical Theatre','Theatre':'Theatre','Opera':'Musical Theatre','Commercial':'Commercial','Print':'Commercial','Modelling':'Commercial','Corporate':'Commercial',
 'Television':'Screen','Short Film':'Screen','Film':'Screen','Screen':'Screen','Web Series':'Screen','Music Video':'Screen','Animation':'Voice','Dance':'Dance','Voice-over':'Voice','Audio':'Voice'}
TAGS=[('Singing',r'sing|soprano|alto|mezzo|tenor|baritone|vocal|belt'),('Tap',r'\btap'),('Jazz',r'\bjazz'),('Ballet',r'ballet'),('Contemporary',r'contemporary|lyrical'),
 ('Hip hop',r'hip ?hop'),('Commercial dance',r'commercial dance|heels'),('Acrobatics',r'acro|calisthenics|gymnast|tumbl'),('Improvisation',r'improv'),
 ('Accents',r'accent'),('Voice-over',r'voice[- ]?over|voice artist|voice actor'),('Piano',r'piano|keyboard'),('Guitar',r'guitar|ukulele'),
 ('Stage combat',r'stage combat|stage fight|combat'),('Comedy',r'comedy|sketch'),('Puppetry',r'puppet'),('Choreography',r'choreograph'),
 ('Horse riding',r'horse'),('Languages',r'mandarin|japanese|hindi|korean|french|spanish|italian|german|bilingual|fluent'),
 ('Modelling',r'model'),('Sport',r'athletic|soccer|football|afl|netball|swim|karate|boxing|martial|basketball|tennis|skat'),('Musical instrument',r'violin|cello|drum|flute|clarinet|saxophone|trumpet|bass')]
dst=os.path.join(S,'assets','talent-roster'); os.makedirs(dst,exist_ok=True)
out=[];ids=set();used=set()
for o in ro:
    k=o['key'];v=s.get(k,{'c':[],'t':[],'s':[]});toks=o['name'].split()
    if o['type']=='youth' or k in MINOR:
        name=SPECIAL.get(k) or (f"{o['first'].strip()} {toks[-1][0]}." if len(toks)>1 else o['first'].strip())
        tid=re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-')
    else:
        name=re.sub(r'\s*-\s*','-',re.sub(r'\s+',' ',o['name'].strip())); tid=k
    if k in RENAME: name,tid=RENAME[k]
    assert tid not in ids,('duplicate id',tid); ids.add(tid)
    cr=[]
    for sec,prod,role,comp,yr in v['c']:
        for a,b in SCRUB: comp=comp.replace(a,b)
        cr.append({'section':sec,'production':prod,'role':role,'company':comp,'year':yr})
    yk=lambda c: max(map(int,re.findall(r'\d{4}',c['year'])),default=0)
    order=[]
    for c in cr:
        if c['section'] not in order: order.append(c['section'])
    cr.sort(key=lambda c:(order.index(c['section']),-yk(c)))
    cats={CATMAP[c['section']] for c in cr if c['section'] in CATMAP}
    blob=' '.join(v['s']+v['t']).lower()
    if re.search(r'tap|jazz|ballet|contemporary|hip hop|dance',blob): cats.add('Dance')
    if re.search(r'voice[- ]?over|voice artist|voice actor',blob): cats.add('Voice')
    tags=[t for t,p in TAGS if re.search(p,blob)]
    img=''
    src=os.path.join(T,'headshots',k+'.jpg')
    if os.path.exists(src):
        img=f'assets/talent-roster/{tid}.jpg'; shutil.copy(src,os.path.join(S,img)); used.add(tid+'.jpg')
    srch=' '.join([name]+[c['production']+' '+c['role'] for c in cr]+v['s']+tags+sorted(cats)).lower()
    t={'id':tid,'name':name,'type':o['type'],'height':(o.get('height') or '').strip(),'img':img,'reel':v.get('r') or REELS.get(k,''),
      'credits':cr,'training':v['t'],'skills':v['s'],'skillTags':tags,'cats':sorted(cats),'search':srch}
    if k in UNPUB: t['published']=False
    out.append(t)
# remove headshots of talent no longer on the roster
removed=[f for f in os.listdir(dst) if f.endswith('.jpg') and f not in used]
for f in removed: os.remove(os.path.join(dst,f))
open(os.path.join(S,'talent-data.js'),'w').write('// CentreStage Agency public talent roster.\n// Public fields only: no contact details, dates of birth, schools, locations or measurements.\nwindow.CS_TALENT = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
print('built',len(out),'removed headshots',removed)
