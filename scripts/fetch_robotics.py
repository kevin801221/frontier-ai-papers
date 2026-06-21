#!/usr/bin/env python3
"""機器人論文抓取：ti: 搜尋業界重磅作 + id_list 抓搜尋確認的 2026 新作。"""
import urllib.request, urllib.parse, time, json, re, sys
try:
    import defusedxml.ElementTree as ET
except ImportError:
    import xml.etree.ElementTree as ET

NS={'a':'http://www.w3.org/2005/Atom','arxiv':'http://arxiv.org/schemas/atom'}
UA={'User-Agent':'robotics-research-collector/1.0 (academic)'}

def parse(e):
    def t(tag):
        x=e.find('a:'+tag,NS); return x.text.strip() if x is not None and x.text else ''
    aid=t('id').split('/abs/')[-1].split('v')[0]
    pc=e.find('arxiv:primary_category',NS)
    return {'arxiv_id':aid,'title':re.sub(r'\s+',' ',t('title')),'published':t('published')[:10],
        'updated':t('updated')[:10],'authors':[a.find('a:name',NS).text for a in e.findall('a:author',NS)],
        'summary':re.sub(r'\s+',' ',t('summary')),'pdf':f'https://arxiv.org/pdf/{aid}',
        'abs':f'https://arxiv.org/abs/{aid}','primary_category':pc.get('term') if pc is not None else ''}

def query(q,n=6):
    p={'search_query':q,'start':0,'max_results':n,'sortBy':'relevance','sortOrder':'descending'}
    url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(p)
    for _ in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40).read()
            return [parse(e) for e in ET.fromstring(d).findall('a:entry',NS)]
        except Exception as ex:
            sys.stderr.write(f'retry: {ex}\n'); time.sleep(6)
    return []

def by_ids(ids):
    url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'id_list':','.join(ids),'max_results':len(ids)+2})
    for _ in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40).read()
            return {p['arxiv_id']:p for p in (parse(e) for e in ET.fromstring(d).findall('a:entry',NS))}
        except Exception as ex:
            sys.stderr.write(f'retry ids: {ex}\n'); time.sleep(6)
    return {}

# 業界重磅作：用 ti: 搜尋拿真實 id（domain, ti查詢, anchor 篩選詞）
TI=[
 ("VLA",'ti:"Gemini Robotics"',"gemini robotics"),
 ("Humanoid",'ti:"ASAP" AND ti:"Humanoid"',"asap"),
 ("Humanoid",'ti:"HOVER" AND ti:"Humanoid"',"hover"),
 ("Humanoid",'ti:"HumanPlus"',"humanplus"),
 ("Manipulation",'ti:"Diffusion Policy" AND ti:"Visuomotor"',"diffusion policy"),
 ("Manipulation",'ti:"Universal Manipulation Interface"',"universal manipulation interface"),
 ("Locomotion-Navigation",'ti:"Extreme Parkour"',"parkour"),
 ("Locomotion-Navigation",'ti:"ViNT" AND ti:"Navigation"',"vint"),
 ("World-Models",'ti:"Cosmos World Foundation Model"',"cosmos"),
 ("Sim2Real-Data",'ti:"Open X-Embodiment"',"x-embodiment"),
 ("Sim2Real-Data",'ti:"DROID" AND ti:"Robot Manipulation"',"droid"),
 ("Sim2Real-Data",'ti:"AgiBot World"',"agibot world"),
]
# 搜尋已確認 id 的 2026 新作（domain -> [ids]）
IDS={
 "VLA":["2602.15922"],                       # World Action Models are Zero-shot Policies
 "Humanoid":["2602.05791"],                  # XHugWBC
 "Manipulation":["2602.05513","2512.24210"], # DECO, GR-Dexter
 "Locomotion-Navigation":["2602.12724"],     # TRANS
 "World-Models":["2506.09985","2606.16533","2605.00080"],  # V-JEPA 2, Kairos, WM survey
 "Sim2Real-Data":["2601.02078"],             # Genie Sim 3.0
 "Dexterous-Tactile":["2606.08737","2606.06033"],  # Dream-Tac, RealDexUMI
}

def pick(ents,anchor):
    a=anchor.lower()
    for e in ents:
        if a in e['title'].lower(): return e
    words=a.split()
    for e in ents:
        if all(w in e['title'].lower() for w in words): return e
    return ents[0] if ents else None

result={}
# ti: 搜尋
for domain,q,anchor in TI:
    ents=query(q); m=pick(ents,anchor)
    result.setdefault(domain,[])
    if m: result[domain].append(m); print(f"[{domain:22s}] {anchor:26s} -> {m['title'][:48]} ({m['published']})")
    else: print(f"[{domain:22s}] {anchor:26s} -> NONE")
    time.sleep(3.5)
# id_list 抓
allids=[i for v in IDS.values() for i in v]
pool=by_ids(allids)
for domain,ids in IDS.items():
    result.setdefault(domain,[])
    for i in ids:
        if i in pool: result[domain].append(pool[i]); print(f"[{domain:22s}] id {i} -> {pool[i]['title'][:48]} ({pool[i]['published']})")
        else: print(f"[{domain:22s}] id {i} -> MISSING")

json.dump(result, open('/tmp/robotics_search.json','w'), ensure_ascii=False, indent=2)
print(f"\n共 {sum(len(v) for v in result.values())} 篇,存 /tmp/robotics_search.json")
PYEOF_GUARD = None
if __name__=='__main__': pass
