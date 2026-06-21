#!/usr/bin/env python3
"""第二輪：用 ti: 標題欄位精準搜尋修正錯誤命中，並補強 2025 代表作。"""
import urllib.request, urllib.parse, time, json, re, sys
try:
    import defusedxml.ElementTree as ET
except ImportError:
    import xml.etree.ElementTree as ET

NS = {'a': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}
UA = {'User-Agent': 'linkedin-research-collector/1.0 (academic use)'}

def parse_entry(e):
    def t(tag):
        x = e.find('a:' + tag, NS)
        return x.text.strip() if x is not None and x.text else ''
    raw_id = t('id').split('/abs/')[-1]
    base_id = raw_id.split('v')[0]
    pc = e.find('arxiv:primary_category', NS)
    return {
        'arxiv_id': base_id, 'title': re.sub(r'\s+', ' ', t('title')),
        'published': t('published')[:10], 'updated': t('updated')[:10],
        'authors': [a.find('a:name', NS).text for a in e.findall('a:author', NS)],
        'summary': re.sub(r'\s+', ' ', t('summary')),
        'pdf': f'https://arxiv.org/pdf/{base_id}', 'abs': f'https://arxiv.org/abs/{base_id}',
        'primary_category': pc.get('term') if pc is not None else '',
    }

def query_arxiv(search_query, max_results=6):
    params = {'search_query': search_query, 'start': 0, 'max_results': max_results,
              'sortBy': 'relevance', 'sortOrder': 'descending'}
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            data = urllib.request.urlopen(req, timeout=40).read()
            return [parse_entry(e) for e in ET.fromstring(data).findall('a:entry', NS)]
        except Exception as ex:
            sys.stderr.write(f'  retry {attempt+1}: {ex}\n'); time.sleep(6)
    return []

# (領域, ti: 查詢, anchor 詞用於從結果挑正確論文)
FIXES = [
    ("LLM", 'ti:"Qwen3" AND ti:"Technical Report"', "qwen3 technical"),
    ("LLM", 'ti:"Kimi k1.5"', "k1.5"),
    ("RL-PostTraining", 'ti:"R1-Zero-Like Training"', "r1-zero"),
    ("Agent", 'ti:"ReAct" AND ti:"Synergizing"', "react"),
    ("Agent", 'ti:"Search-R1"', "search-r1"),
    ("Agent", 'ti:"AutoGen" AND ti:"Multi-Agent"', "autogen"),
    ("VLM", 'ti:"InternVL3"', "internvl3"),
    ("VLA", 'ti:"Vision-Language-Action Flow Model"', "flow model"),
    ("VLA", 'ti:"pi_{0.5}" OR ti:"Open-World Generalization"', "generaliz"),
    ("VLA", 'ti:"RDT-1B"', "rdt-1b"),
    ("CV", 'ti:"Segment Anything in Images and Videos"', "segment anything"),
    ("CV", 'ti:"Visual Geometry Grounded Transformer"', "geometry grounded"),
    ("CV", 'ti:"DINOv3"', "dinov3"),
    ("CV", 'ti:"Depth Pro"', "depth pro"),
    ("Multimodal-Diffusion", 'ti:"Janus-Pro"', "janus-pro"),
    ("Multimodal-Diffusion", 'ti:"Emerging Properties" AND ti:"Unified Multimodal"', "unified multimodal"),
]

def pick(entries, anchor):
    for e in entries:
        if anchor.lower() in e['title'].lower():
            return e
    # anchor 拆詞全包含
    words = anchor.lower().split()
    for e in entries:
        if all(w in e['title'].lower() for w in words):
            return e
    return entries[0] if entries else None

def main():
    out = {}
    for domain, q, anchor in FIXES:
        ents = query_arxiv(q)
        best = pick(ents, anchor)
        out.setdefault(domain, []).append({'query': q, 'anchor': anchor, 'match': best,
            'alts': [{'title': x['title'][:60], 'id': x['arxiv_id'], 'date': x['published']} for x in ents[:3]]})
        tag = f"{best['title'][:50]} ({best['published']})" if best else "NONE"
        print(f"[{domain:20s}] {anchor:18s} -> {tag}", flush=True)
        time.sleep(3.5)
    json.dump(out, open('/tmp/arxiv_search2.json', 'w'), ensure_ascii=False, indent=2)
    print("\n第二輪完成，存 /tmp/arxiv_search2.json")

if __name__ == '__main__':
    main()
