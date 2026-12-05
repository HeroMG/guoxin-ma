import sys, html

out = sys.argv[1]
ME = '<strong class="me">Guoxin Ma</strong>'


def authors(s):
    return s.replace('ME', ME)


def kws(lst):
    return ''.join(f'<li>{html.escape(k)}</li>' for k in lst)


def kwhl(lst):
    return ''.join(f'<li class="kw-hl">{html.escape(k)}</li>' for k in lst)


EXT = ' target="_blank" rel="noopener noreferrer"'


def links(lst):
    return ''.join(
        '<a href="%s"%s>%s</a>'
        % (u, '' if (u.startswith('#') or u.startswith('projects/')) else EXT, t)
        for t, u in lst
    )


PUBS = [
    (
        "Generative Retrieval &amp; Recommendation",
        "semantic IDs, train-inference alignment, RL post-training",
        [
            dict(
                id="wegr",
                first=True,
                venue="WWW 2027 submission",
                fig="wegr.png",
                figalt="WeGR framework: CoCo-VAE tokenization and DHPO preference alignment",
                title="WeGR: Unified Generative Retrieval for Industrial Search Systems in WeChat",
                url="https://arxiv.org/abs/2610.16979",
                hl=["Deployed in WeChat Search"],
                au="Jiajun Han*, ME*, Felix*, Liangsheng Xu, Ruiqi Yu, Yingdi Guo, Zongbing Wang, Xinhua Ye, Chenyan Hua, Xin Xie, Pengcheng Yang, Haijun Wu",
                kw=["Generative Retrieval", "Semantic ID", "CoCo-VAE", "RL Post-Training (DHPO)"],
                kw_hl=[],
                sm="Addresses collaborative signal loss, codebook collapse, and sparse RL rewards in industrial generative retrieval. Introduces CoCo-VAE to fuse Q2I/I2I collaborative signals with codebook refresh and complementary regularization, alongside DHPO for coarse-to-fine preference optimization across SID hierarchies without an external reward model. Deployed in WeChat Search, achieving +2.54% orders, +1.51% CTR, −25.5% CPU, and −26.1% GPU overhead.",
                ln=[("arXiv", "https://arxiv.org/abs/2610.16979")],
            ),
            dict(
                id="acerec",
                first=True,
                venue="DASFAA submission",
                fig="acerec.png",
                figalt="ACERec framework: Attentive Token Merger and Intent Token for long semantic IDs",
                title="Unleash the Potential of Long Semantic IDs for Generative Recommendation",
                url="https://arxiv.org/abs/2602.13573",
                hl=[],
                au="Ming Xia*, ME*, Zhiqin Zhou*, Dongmin Huang",
                kw=["Generative Recommendation", "Long Semantic ID", "OPQ", "Attentive Token Merger"],
                kw_hl=[],
                sm="Breaks the granularity–efficiency dilemma between expressive long semantic IDs and fast short-ID decoding. Builds long semantic IDs via OPQ, uses an Attentive Token Merger to compress them into compact latent tokens, and adds an Intent Token with dual-granularity supervision. Improves average NDCG@10 by +14.40% across 6 Amazon datasets, +44.48% Recall@10 over short-ID baselines at matched compute, and ~2.2× inference speedup.",
                ln=[("arXiv", "https://arxiv.org/abs/2602.13573")],
            ),
        ],
    ),
    (
        "Context &amp; Reasoning Compression",
        "long-context compression, scaling laws, CoT efficiency",
        [
            dict(
                id="ccor",
                first=True,
                venue="ICLR 2027 submission",
                fig="ccor.png",
                figalt="CCoR framework: reasoning-aware chunk selection and adaptive hybrid compression",
                title="CCoR: Reasoning-Aware Context Compression via Submodular Information Gain",
                url="https://openreview.net/forum?id=1yd42Deiyw",
                hl=[],
                au="Chengzhengxu Li*, ME*, Ruishan Guo, Xingyilang Yin, Xian Guo, Ming Xia",
                kw=["Reasoning-Aware Compression", "Submodular Information Gain", "Hybrid Context", "RL Post-Training"],
                kw_hl=[],
                sm="Preserves multi-step reasoning evidence under aggressive long-context compression. Selects critical chunks via submodular information gain jointly modeling reasoning sufficiency and necessity, and combines hybrid context compression with reinforcement learning to optimize post-compression generation. Achieves +9.23% average F1 over SOTA at 8× compression on NaturalQA, 2WikiMQA, and HotpotQA.",
                ln=[("OpenReview", "https://openreview.net/forum?id=1yd42Deiyw")],
            ),
            dict(
                id="tac",
                first=True,
                venue="ICLR 2027 submission",
                fig="tac.png",
                figalt="TaC-C framework: Thinking as Compression with reward-driven budget control",
                title="Thinking as Compression: Your Reasoning Model is Secretly a Context Compressor",
                url="https://arxiv.org/abs/2605.28713",
                hl=[],
                au="ME, Yibing Liu, Chengzhengxu Li, Yu Liang, Yan Wang, Yueyang Zhang, Kecheng Chen, Zhaohan Zhang, Zhiyuan Sun, Daiting Shi",
                kw=["Long-Context LLM", "Context Compression", "Reasoning Models", "RL Optimization"],
                kw_hl=[],
                sm="Proposes Thinking as Compression (TaC), revealing that reasoning models can natively condense long inputs into reusable compressed thinking traces without auxiliary compression modules. Using multi-dimensional reward-driven optimization (TaC-C), lifts average F1 by +17.4%–23.4% and EM by +15.7%–21.7% at 4× and 8× compression on Qwen3-8B and LLaMA-3.1-8B-Instruct while lowering latency and generalizing across downstream models.",
                ln=[("arXiv", "https://arxiv.org/abs/2605.28713")],
            ),
            dict(
                id="whenless",
                first=False,
                venue="NeurIPS 2026",
                fig="whenless.png",
                figalt="The LLM scaling paradox in context compression",
                title="When Less is More: The LLM Scaling Paradox in Context Compression",
                url="https://arxiv.org/abs/2602.09789",
                hl=["CCF-A"],
                au="Ruishan Guo*, Yibing Liu*, ME, Yan Wang, Yueyang Zhang, Long Xia, Kecheng Chen, Zhiyuan Sun, Daiting Shi",
                kw=["Long-Context LLM", "Context Compression", "Scaling Laws", "Diagnostic Benchmark"],
                kw_hl=[],
                sm="Systematically studies compressor scaling versus information faithfulness and uncovers the Size-Fidelity Paradox: larger compressors achieve lower training loss and higher surface reconstruction scores yet lose factual fidelity. Introduces diagnostic evaluations locating knowledge overwriting and semantic drift as core distortion modes, alongside the CoFiBench benchmark.",
                ln=[
                    ("arXiv", "https://arxiv.org/abs/2602.09789"),
                    ("Project page", "https://rshnnn.github.io/When-Less-Is-More/"),
                    ("Code", "https://github.com/Rshnnn/When-Less-Is-More"),
                    ("Dataset", "https://huggingface.co/datasets/Rshnn/CoFiBench"),
                ],
            ),
            dict(
                id="ucot",
                first=False,
                venue="ACL 2026",
                fig="ucot.png",
                figalt="Upfront Chain-of-Thought (UCoT) cooperative compression framework",
                title="Can Reasoning Path still be Effective as Input? Bridging Post-Reasoning to Chain-of-Thought Compression",
                url="https://aclanthology.org/2026.acl-long.1810/",
                hl=["CCF-A"],
                au="Chengzhengxu Li, Xiaoming Liu, Zhaohan Zhang, Shengchao Liu, ME, Yu Lan, Cong Wang, Chao Shen",
                kw=["CoT Compression", "Post-Reasoning", "Latent Reasoning", "LLM Efficiency"],
                kw_hl=[],
                sm="Proposes Upfront Chain-of-Thought (UCoT), a small-compressor / large-executor workflow that distills reasoning paths into dense continuous upfront-thinking embeddings and trains the executor with semantic alignment loss and reward optimization. On Qwen2.5-7B with GSM8K, cuts reasoning token usage by 50% while beating TokenSkip by +3.08% accuracy, generalizing strongly to HumanEval.",
                ln=[
                    ("Paper (ACL)", "https://aclanthology.org/2026.acl-long.1810/"),
                    ("arXiv", "https://arxiv.org/abs/2510.08647"),
                    ("Code", "https://github.com/czx-li/UCoT"),
                ],
            ),
        ],
    ),
    (
        "Machine-Generated Text Detection",
        "domain generalization, disentangled MoE, spectral alignment",
        [
            dict(
                id="deer",
                first=True,
                venue="ARR Oct submission",
                fig="deer.png",
                figalt="DEER framework: Disentangled Mixture of Experts with RL instance-adaptive routing",
                title="DEER: Disentangled Mixture of Experts with Instance-Adaptive Routing for Generalizable Machine-Generated Text Detection",
                url="https://arxiv.org/abs/2511.01192",
                hl=[],
                au="ME, Xiaoming Liu, Hongyang Chen, Chengzhengxu Li, Zhaohan Zhang, Shengchao Liu, Yu Lan, Cong Wang, Chao Shen",
                kw=["MGT Detection", "Disentangled MoE", "RL Routing", "Domain Generalization"],
                kw_hl=[],
                sm="Mitigates severe cross-domain degradation in LLM-generated text detection under distribution shift. Combines a Disentangled Mixture-of-Experts architecture—separating shared cross-domain representations from domain-specific complementary cues—with an RL router for instance-adaptive expert selection. Across 10 benchmarks, improves cross-domain F1 by +5.32% and in-domain F1 by +1.39% over SOTA.",
                ln=[("arXiv", "https://arxiv.org/abs/2511.01192")],
            ),
            dict(
                id="mgtprism",
                first=False,
                venue="AAAI 2026",
                fig="mgtprism.svg",
                figalt="MGT-Prism framework: frequency-domain low-frequency filtering and spectral alignment",
                title="MGT-Prism: Enhancing Domain Generalization for Machine-Generated Text Detection via Spectral Alignment",
                url="https://ojs.aaai.org/index.php/AAAI/article/view/40485",
                hl=["CCF-A"],
                au="Shengchao Liu, Xiaoming Liu, Chengzhengxu Li, Zhaohan Zhang, ME, Yu Lan, Shuai Xiao",
                kw=["MGT Detection", "Frequency Domain", "Spectral Alignment", "Domain Generalization"],
                kw_hl=[],
                sm="Tackles cross-domain and cross-generator MGT detection from the frequency domain using Discrete Fourier Transform. Introduces low-frequency filtering to discard domain-sensitive style and topic shifts alongside spectral alignment and feature-alignment losses to align intra-class distributions. Outperforms prior SOTA across 11 benchmarks by +0.90% accuracy and +0.92% F1 on average.",
                ln=[
                    ("Paper (AAAI)", "https://ojs.aaai.org/index.php/AAAI/article/view/40485"),
                    ("arXiv", "https://arxiv.org/abs/2508.13768"),
                    ("Code", "https://github.com/lsc-1/MGT-Prism"),
                ],
            ),
        ],
    ),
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
