#!/usr/bin/env python3
"""arXiv 抓取工具：對候選論文搜尋，抓真實 metadata。含 rate-limit 與重試。"""
import urllib.request, urllib.parse, time, json, re, sys
try:
    import defusedxml.ElementTree as ET  # 防 XXE / billion-laughs
except ImportError:
    import xml.etree.ElementTree as ET   # fallback：arXiv 官方 API 為可信來源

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
        'arxiv_id': base_id,
        'version_id': raw_id,
        'title': re.sub(r'\s+', ' ', t('title')),
        'published': t('published')[:10],
        'updated': t('updated')[:10],
        'authors': [a.find('a:name', NS).text for a in e.findall('a:author', NS)],
        'summary': re.sub(r'\s+', ' ', t('summary')),
        'pdf': f'https://arxiv.org/pdf/{base_id}',
        'abs': f'https://arxiv.org/abs/{base_id}',
        'primary_category': pc.get('term') if pc is not None else '',
    }

def query_arxiv(search_query, max_results=4, sort='relevance'):
    params = {
        'search_query': search_query, 'start': 0, 'max_results': max_results,
        'sortBy': 'relevance' if sort == 'relevance' else 'submittedDate',
        'sortOrder': 'descending',
    }
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            data = urllib.request.urlopen(req, timeout=40).read()
            root = ET.fromstring(data)
            entries = root.findall('a:entry', NS)
            return [parse_entry(e) for e in entries]
        except Exception as ex:
            sys.stderr.write(f'  retry {attempt+1} for "{search_query[:30]}": {ex}\n')
            time.sleep(6)
    return []

# 各領域候選代表論文（以論文名/關鍵詞搜尋，2025+ 為主）
CANDIDATES = {
    "LLM": [
        "DeepSeek-R1 incentivizing reasoning capability LLMs via reinforcement learning",
        "Qwen3 technical report",
        "Kimi k1.5 scaling reinforcement learning with LLMs",
        "Gemma 3 technical report",
        "OLMo 2 furious open language model",
        "Qwen2.5 technical report",
    ],
    "RL-PostTraining": [
        "DAPO open-source LLM reinforcement learning system at scale",
        "Understanding R1-Zero-like training a critical perspective",
        "DeepSeekMath pushing the limits of mathematical reasoning",
        "Tulu 3 pushing frontiers in open language model post-training",
        "VAPO efficient and reliable reinforcement learning for advanced reasoning",
        "reinforcement learning with verifiable rewards reasoning",
    ],
    "Agent": [
        "OpenHands an open platform for AI software developers as generalist agents",
        "SWE-bench can language models resolve real-world github issues",
        "survey on large language model based autonomous agents",
        "AgentBench evaluating LLMs as agents",
        "Agent workflow memory",
        "AutoGen multi-agent conversation framework",
    ],
    "VLM": [
        "Qwen2.5-VL technical report",
        "InternVL3 exploring advanced training and test-time recipes",
        "Kimi-VL technical report",
        "Molmo and PixMo open weights and open data for state-of-the-art vision-language models",
        "MiniCPM-V a GPT-4V level MLLM on your phone",
        "SmolVLM small efficient multimodal models",
    ],
    "VLA": [
        "OpenVLA an open-source vision-language-action model",
        "pi0 a vision-language-action flow model for general robot control",
        "GR00T N1 an open foundation model for generalist humanoid robots",
        "RDT-1B a diffusion foundation model for bimanual manipulation",
        "SpatialVLA exploring spatial representations for visual-language-action model",
        "CogACT foundational vision-language-action model for synergizing cognition and action",
    ],
    "CV": [
        "SAM 2 segment anything in images and videos",
        "Depth Anything V2",
        "DINOv2 learning robust visual features without supervision",
        "Depth Pro sharp monocular metric depth in less than a second",
        "Sapiens foundation for human vision models",
        "RF-DETR real-time detection transformer",
    ],
    "Multimodal-Diffusion": [
        "Janus-Pro unified multimodal understanding and generation",
        "Emu3 next-token prediction is all you need",
        "Show-o one single transformer to unify multimodal understanding and generation",
        "BAGEL unified model for multimodal understanding and generation",
        "OmniGen unified image generation",
        "Lumina-Image 2.0 unified efficient image generative model",
    ],
}

def main():
    results = {}
    log = []
    for domain, queries in CANDIDATES.items():
        results[domain] = []
        for q in queries:
            ents = query_arxiv(q, max_results=3)
            best = ents[0] if ents else None
            results[domain].append({
                'query': q,
                'match': best,
                'alts': [{'title': x['title'][:70], 'id': x['arxiv_id'], 'date': x['published']} for x in ents[1:3]],
            })
            tag = f"{best['title'][:52]} ({best['published']})" if best else "NONE"
            log.append(f"[{domain:20s}] {q[:38]:38s} -> {tag}")
            print(log[-1], flush=True)
            time.sleep(3.5)
    json.dump(results, open('/tmp/arxiv_search.json', 'w'), ensure_ascii=False, indent=2)
    print(f"\n完成，{sum(len(v) for v in results.values())} 個查詢，結果存 /tmp/arxiv_search.json")

if __name__ == '__main__':
    main()
