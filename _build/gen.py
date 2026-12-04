import sys, html
out = sys.argv[1]
ME = '<strong class="me">Ruishan Guo</strong>'
def authors(s): return s.replace('ME', ME)
def kws(lst): return ''.join(f'<li>{html.escape(k)}</li>' for k in lst)
def kwhl(lst): return ''.join(f'<li class="kw-hl">{html.escape(k)}</li>' for k in lst)
EXT = ' target="_blank" rel="noopener noreferrer"'
def links(lst): return ''.join('<a href="%s"%s>%s</a>' % (u, '' if (u.startswith('#') or u.startswith('projects/')) else EXT, t) for t,u in lst)

PUBS = [
 ("Video Generation", "controllable and agentic generation", [
  dict(id="core", first=True, venue="CVPR 2027 submission", fig="core.png", figalt="CoRe framework: token realization gap, Structured Realization Guidance and Internalized Self-Recovery",
       title="Mind the Realization Gap: Why Video Diffusion Transformers Under-realize Their Text Conditions", url="https://openreview.net/forum?id=5AO3CeXj01",
       hl=[], au="ME, Binxin Yang, Liyuan Cui, Zhengyao Lv, Shibei Meng, Xihua Wang, Zunhai Su, Chen Li, Jing Lyu, Xinlei Chen, Jiaya Jia",
       kw=["Controllable Video Generation","Prompt Adherence","Foundation-Model Post-Training","Data-Free Self-Distillation"], kw_hl=[],
       sm="Video diffusion transformers leave requested actions, state changes and uncommon details unrealized even when their text conditions allow it. CoRe recovers them from the generator's own signals — training-free structured guidance plus LoRA self-distillation without paired videos — lifting T2V-CompBench by 2.7–6.3 points across LTX-2.3, HunyuanVideo and MiniMax-H3.",
       ln=[("Paper","https://openreview.net/forum?id=5AO3CeXj01"),("Project page","projects/core/index.html"),("Demo","projects/core/index.html#demo")]),
  dict(id="skillevo", first=False, venue="CVPR 2027 submission", fig="skillevo.png", figalt="SkillEvo-Gen framework",
       title="Code Right, Follow Tight: Faithful from Plan to Pixel in Agentic Video Generation", url="https://openreview.net/forum?id=TkdBbnggCQ",
       hl=[], au="Shibei Meng, Binxin Yang, Zhengyao Lv, Liyuan Cui, Yuan Liu, ME, Xihua Wang, Chen Li, Jing Lyu, Qiang Xu",
       kw=["Agentic Video Generation","Code-to-Video","Self-Evolving Skills","Physical Plausibility"], kw_hl=[],
       sm="An agent plans a scene as executable code, repairs it before generation, distills the fixes into reusable skills and steers the generator with the code-rendered proxy video. Plan2Pixel-Bench: semantic alignment 41.80 → 49.81, naturalness 56.73 → 65.18; PhyGenBench 0.67 → 0.82.",
       ln=[("Paper","https://openreview.net/forum?id=TkdBbnggCQ")]),
 ]),
 ("LLM Acceleration &amp; Context Compression", "long-context compression, KV-cache efficiency", [
  dict(id="whenless", first=True, venue="NeurIPS 2026 (Score: 5/5/4)", fig="whenless.png", figalt="The LLM scaling paradox in context compression",
       title="When Less is More: The LLM Scaling Paradox in Context Compression", url="https://rshnnn.github.io/When-Less-Is-More/",
       hl=["Cited by Purdue &amp; MIT"], au="ME*, Yibing Liu*, Guoxin Ma, Yan Wang, Yueyang Zhang, Long Xia, Kecheng Chen, Zhiyuan Sun, Daiting Shi",
       kw=["Long-Context LLM","Context Compression","Scaling Laws","Benchmark"], kw_hl=[],
       sm="Across 27 compressor setups (0.6B–90B), larger compressors give more fluent but less faithful memory: QA accuracy on knowledge overwriting and semantic drift drops by up to 34.2%, and 3–4B compressors are often the most faithful. Releases CoFiBench (22,894 QA pairs).",
       ln=[("Paper","https://rshnnn.github.io/When-Less-Is-More/"),("Code","https://github.com/Rshnnn/When-Less-Is-More"),("Dataset","https://huggingface.co/datasets/Rshnn/CoFiBench")]),
  dict(id="ccor", first=False, venue="ICLR 2027 submission", fig="ccor.png", figalt="CCoR framework",
       title="CCoR: Reasoning-Aware Context Compression via Submodular Information Gain", url="https://openreview.net/forum?id=1yd42Deiyw",
       hl=[], au="Chengzhengxu Li, Guoxin Ma, ME, Xingyilang Yin, Xian Guo, Ming Xia",
       kw=["Reasoning-Aware Compression","RAG / Long Context","RL Post-Training (GRPO)","Latent Memory"],
       sm="Query-centric compressors drop evidence that multi-step reasoning needs. CCoR selects chunks by submodular information gain, keeps key chunks as distinct representations and condenses the rest into latent summaries; at 8× compression on LLaMA-3.1-8B, +9.23% average F1 on NaturalQA, 2WikiMQA and HotpotQA.",
       ln=[("Paper","https://openreview.net/forum?id=1yd42Deiyw")]),
  dict(id="quantstream3d", first=False, venue="CVPR 2027 submission", fig="quantstream3d.png", figalt="QuantStream3D overview",
       title="QuantStream3D: Geometry-Aligned Low-Bit KV Cache Quantization for Streaming Visual Geometry Transformers", url="https://openreview.net/forum?id=cdq4x26miM",
       hl=[], au="Zunhai Su, Keyu Fan, ME, Zhongzhu Zhou, Jingzehua Xu, Bohan Sun, Hansen Feng, Ruihan Hu, Yik-Chung Wu, Ngai Wong",
       kw=["Inference Acceleration","KV-Cache Quantization","Streaming Inference","3D Spatial Intelligence"],
       sm="Geometry-guided mixed-precision KV-cache quantization protects cross-view evidence, with quantization-aware distillation adapting the model to it. StreamVGGT: 5.05× smaller cache, 23.1% lower latency and 1.67× peak throughput, with 2-bit caches near-lossless on five benchmarks.",
       ln=[("Paper","https://openreview.net/forum?id=cdq4x26miM")]),
 ]),
 ("Multimodal &amp; Embodied AI", "multimodal learning, efficient perception", [
  dict(id="x2fusion", first=True, venue="CVPR 2026 Highlight", fig="x2fusion.png", figalt="x²-Fusion framework",
       title="<i>x</i><sup>2</sup>-Fusion: Cross-Modality and Cross-Dimension Flow Estimation in Event Edge Space", url="https://openaccess.thecvf.com/content/CVPR2026/papers/Guo_x2-Fusion_Cross-Modality_and_Cross-Dimension_Flow_Estimation_in_Event_Edge_Space_CVPR_2026_paper.pdf",
       hl=[], au="ME, Ciyu Ruan, Haoyang Wang, Zihang Gong, Jingao Xu, Xinlei Chen",
       kw=["Multimodal Alignment","Unified Representation","2D/3D Motion Estimation","Embodied Perception"],
       sm="Unifies image, LiDAR and event features in an event-derived Edge Space, with reliability-aware fusion and contrastive learning coupling 2D optical flow and 3D scene flow. State of the art on EKubric and DSEC; under-exposed EKubric 2D error 3.66 → 1.14.",
       ln=[("Paper","https://openaccess.thecvf.com/content/CVPR2026/papers/Guo_x2-Fusion_Cross-Modality_and_Cross-Dimension_Flow_Estimation_in_Event_Edge_Space_CVPR_2026_paper.pdf")]),
  dict(id="premamba", first=True, venue="ICCV 2025", fig="premamba.png", figalt="PRE-Mamba framework",
       title="PRE-Mamba: A 4D State Space Model for Ultra-High-Frequent Event Camera Deraining", url="https://arxiv.org/abs/2505.05307",
       hl=[], au="Ciyu Ruan*, ME*, Zihang Gong, Jingao Xu, Wenhan Yang, Xinlei Chen",
       kw=["Efficient Architecture (SSM)","4D Spatiotemporal Modeling","Linear Complexity","Event Camera"],
       sm="Models raw events as a 4D event cloud with spatio-temporal decoupling and fusion, and a multi-scale state space model of linear complexity. With 0.26M parameters: 0.95 SR and 0.91 NR on EventRain-27K at 0.4 s per million events, and generalization to snow.",
       ln=[("Paper","https://arxiv.org/abs/2505.05307"),("Code","https://github.com/softword-tt/PRE-Mamba"),("Demo","https://www.youtube.com/watch?v=gwno_lHGzQU&list=LL&index=2")]),
  dict(id="retina", first=True, venue="Sci. Robotics, to be submitted", fig="retina.webp", figalt="Retina Camera: cone and rod cells on silicon",
       title="Retina Camera: Cone and Rod Cells on Silicon for Efficient Robotic Vision", url="https://haoyangwang00.github.io/R-V-website/",
       hl=["Impact Factor 25.5"], au="Haoyang Wang*, ME*, Pengtao Ma, Jingao Xu, Xinlei Chen",
       kw=["Embodied AI","Robotic Vision","Efficient Sensing","Bio-Inspired Sensor"],
       sm="Retina-inspired sensing: dense event pixels keep motion awareness, sparse non-uniform intensity pixels capture high-value appearance, and motion-guided semantic propagation recovers the rest — strong perception at far lower sensing power. Manuscript in preparation for Science Robotics.",
       ln=[("Project page","https://haoyangwang00.github.io/R-V-website/")]),
  dict(id="csur", first=False, venue="ACM Computing Surveys 2026", fig="csur.webp", figalt="Overview of event-based mobile embodied perception",
       title="Event Camera Meets Mobile Embodied Perception: Abstraction, Algorithm, Acceleration, Application", url="https://dl.acm.org/doi/pdf/10.1145/3786332",
       hl=[], au="Haoyang Wang, ME, Pengtao Ma, Ciyu Ruan, Xinyu Luo, Wenhua Ding, Tianyang Zhong, Jingao Xu, Yunhao Liu, Xinlei Chen",
       kw=["Embodied Perception","Survey","On-Device Acceleration","Event Camera"], kw_hl=["Impact Factor 30.4"],
       sm="Surveys event-based perception for agile mobile agents (2014–2025): abstraction, algorithms, on-device acceleration and applications.",
       ln=[("Paper","https://dl.acm.org/doi/pdf/10.1145/3786332")]),
  dict(id="edmamba", first=False, venue="arXiv 2025", fig="edmamba.png", figalt="EDmamba architecture",
       title="EDmamba: Rethinking Efficient Event Denoising with Spatiotemporal Decoupled SSMs", url="https://arxiv.org/abs/2505.05391",
       hl=[], au="Ciyu Ruan, Zihang Gong, ME, Jingao Xu, Xinlei Chen",
       kw=["Efficient Architecture (SSM)","Lightweight Model","Real-Time Inference","Event Denoising"],
       sm="Two lightweight state-space branches handle spatial artifacts and temporal background noise: 88.9K parameters, 100K events in 68 ms (36× faster than recent Transformer baselines), best results on four benchmarks.",
       ln=[("Paper","https://arxiv.org/abs/2505.05391")]),
 ]),
]

def pub_row(p):
    hl = ''.join(f'<span class="tag tag-hl">{h}</span>' for h in p['hl'])
    cls = 'tag-first' if p['first'] else 'tag-co'
    first = ' data-first="1"' if p['first'] else ''
    return f'''
        <article class="pub-row" id="paper-{p['id']}"{first}>
          <button class="pub-figure" type="button" data-lightbox="assets/papers/{p['fig']}" aria-label="Enlarge figure: {html.escape(p['figalt'])}">
            <img src="assets/papers/{p['fig']}" alt="{html.escape(p['figalt'])}" loading="lazy">
          </button>
          <div class="pub-body">
            <p class="pub-tags"><span class="tag {cls}">{html.escape(p['venue'])}</span>{hl}</p>
            <h4><a href="{p['url']}" target="_blank" rel="noopener noreferrer">{p['title']}</a></h4>
            <p class="pub-authors">{authors(p['au'])}</p>
            <ul class="kw">{kwhl(p.get('kw_hl', []))}{kws(p['kw'])}</ul>
            <p class="pub-summary">{html.escape(p['sm'])}</p>
            <p class="pub-links">{links(p['ln'])}</p>
          </div>
        </article>'''

pubs_html = ''
for area, sub, items in PUBS:
    pubs_html += f'''
      <section class="pub-group">
        <header class="pub-area"><h3>{area}</h3><span>{sub}</span></header>{''.join(pub_row(p) for p in items)}
      </section>'''

tpl = open(sys.argv[2], encoding='utf-8').read()
open(out, 'w', encoding='utf-8').write(tpl.replace('<!--PUBS-->', pubs_html))
print('written', out, len(pubs_html))
