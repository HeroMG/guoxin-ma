import sys, html, os, hashlib

out = sys.argv[1]
ME = '<strong class="me">Guoxin Ma</strong>'


def bi(en, zh):
    return f'<span data-en>{en}</span><span data-zh>{zh}</span>' if zh != en else en


def authors(s):
    return s.replace('ME', ME)


EXT = ' target="_blank" rel="noopener noreferrer"'

VENUE_ZH = {
    "WWW 2027 submission": "WWW 2027 在投",
    "DASFAA 2027 submission": "DASFAA 2027 在投",
    "ACL 2027 submission": "ACL 2027 在投",
    "NAACL 2027 submission": "NAACL 2027 在投",
}

HL_ZH = {
    "Deployed in WeChat Search": "已落地微信搜索",
}

LINK_ZH = {
    "Project page": "项目主页",
    "Code": "代码",
    "Dataset": "数据集",
    "Paper (ACL)": "论文 (ACL)",
    "Paper (AAAI)": "论文 (AAAI)",
}


def links(lst):
    return ''.join(
        '<a href="%s"%s>%s</a>'
        % (
            u,
            '' if (u.startswith('#') or u.startswith('projects/')) else EXT,
            bi(html.escape(t), html.escape(LINK_ZH.get(t, t))),
        )
        for t, u in lst
    )


PUBS = [
    (
        "Generative Retrieval &amp; Recommendation",
        "生成式检索与推荐",
        "Behavior-aware semantic IDs, long-ID compression, RL preference alignment",
        "行为感知语义 ID · 长序列压缩 · 强化学习偏好对齐",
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
                brief="End-to-end generative retrieval unifying behavior-aware quantization (CoCo-VAE) and hierarchical RL alignment (DHPO); deployed in WeChat Search with +2.54% orders, +1.51% CTR, and −25.5% CPU / −26.1% GPU.",
                brief_zh="融合行为感知量化（CoCo-VAE）与层次化强化学习偏好对齐（DHPO）的端到端生成式检索框架；已落地微信搜索，线上订单量 +2.54%、CTR +1.51%，CPU/GPU 开销降低 25.5%/26.1%。",
                ln=[("arXiv", "https://arxiv.org/abs/2610.16979")],
            ),
            dict(
                id="acerec",
                first=True,
                venue="DASFAA 2027 submission",
                fig="acerec.png",
                figalt="ACERec framework: Attentive Token Merger and Intent Token for long semantic IDs",
                title="Unleash the Potential of Long Semantic IDs for Generative Recommendation",
                url="https://arxiv.org/abs/2602.13573",
                hl=[],
                au="Ming Xia*, ME*, Zhiqin Zhou*, Dongmin Huang",
                brief="Decouples expressive long semantic IDs from compact sequence decoding via an Attentive Token Merger and Intent Token, lifting NDCG@10 by +12.92% and Recall@10 by +7.49% across 9 benchmarks.",
                brief_zh="通过 Attentive Token Merger 与 Intent Token 将长语义 ID 压缩为紧凑序列表示，打破粒度–效率权衡，在 9 个基准上 NDCG@10 与 Recall@10 平均相对提升 12.92% 和 7.49%。",
                ln=[("arXiv", "https://arxiv.org/abs/2602.13573")],
            ),
        ],
    ),
    (
        "Context &amp; Reasoning Compression",
        "上下文与推理压缩",
        "Reasoning-aware compression, thinking traces, CoT efficiency, scaling laws",
        "推理感知压缩 · 思维轨迹复用 · 思维链高效化 · 保真缩放规律",
        [
            dict(
                id="ccor",
                first=True,
                venue="ICLR 2027",
                fig="ccor.png",
                figalt="CCoR framework: reasoning-aware chunk selection and adaptive hybrid compression",
                title="CCoR: Reasoning-Aware Context Compression via Submodular Information Gain",
                url="https://openreview.net/forum?id=1yd42Deiyw",
                hl=["CCF-A"],
                au="Chengzhengxu Li*, ME*†, Ruishan Guo, Xingyilang Yin, Ming Xia",
                brief="Reasoning-aware context compression via submodular information gain and RL-refined hybrid memory, improving average F1 by +9.23% over SOTA at 8× compression on Llama-3.1-8B-Instruct.",
                brief_zh="基于子模信息增益筛选关键多跳证据并结合强化学习优化混合压缩表示，在 Llama-3.1-8B-Instruct 与 8× 压缩比下较 SOTA 平均 F1 提升 9.23%。",
                ln=[("OpenReview", "https://openreview.net/forum?id=1yd42Deiyw")],
            ),
            dict(
                id="tac",
                first=True,
                venue="ACL 2027 submission",
                fig="tac.png",
                figalt="TaC-C framework: Thinking as Compression with reward-driven budget control",
                title="Thinking as Compression: Your Reasoning Model is Secretly a Context Compressor",
                url="https://arxiv.org/abs/2605.28713",
                hl=[],
                au="ME, Yibing Liu, Chengzhengxu Li, Yu Liang, Yan Wang, Yueyang Zhang, Kecheng Chen, Zhaohan Zhang, Zhiyuan Sun, Daiting Shi",
                brief="Turns reasoning LLMs into intrinsic context compressors via reward-controlled thinking traces (TaC-C), outperforming baselines by +17.4%/+23.4% F1 and +15.7%/+21.7% EM at 4×/8× compression.",
                brief_zh="提出 Thinking as Compression 范式，利用奖励优化的思维轨迹直接替代长原文（TaC-C），在 4×/8× 压缩下分别超最强基线 +17.4%/+23.4% F1 与 +15.7%/+21.7% EM。",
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
                brief="Uncovers the Size-Fidelity Paradox across 27 compressor setups: larger compressors reduce reconstruction loss yet worsen factual faithfulness due to knowledge overwriting and semantic drift (releases CoFiBench).",
                brief_zh="基于 27 组压缩配置揭示规模–保真悖论：更大压缩器虽降低重建损失，却因知识覆盖与语义偏移加剧事实失真，并开源诊断基准 CoFiBench。",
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
                venue="ACL 2026 Main",
                fig="ucot.png",
                figalt="Upfront Chain-of-Thought (UCoT) cooperative compression framework",
                title="Can Reasoning Path still be Effective as Input? Bridging Post-Reasoning to Chain-of-Thought Compression",
                url="https://aclanthology.org/2026.acl-long.1810/",
                hl=["CCF-A"],
                au="Chengzhengxu Li, Xiaoming Liu, Zhaohan Zhang, Shengchao Liu, ME, Yu Lan, Cong Wang, Chao Shen",
                brief="Introduces post-reasoning CoT compression via upfront soft tokens from a lightweight compressor, cutting GSM8K token usage by 50% on Qwen2.5-7B-Instruct while beating SOTA by +3.08% accuracy.",
                brief_zh="提出前置软 Token“后推理”思维链压缩框架，在 Qwen2.5-7B-Instruct 与 GSM8K 上将推理 Token 消耗减半，同时准确率超越此前最优方法 3.08%。",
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
        "机器生成文本检测",
        "Domain generalization, disentangled MoE routing, spectral alignment",
        "跨域泛化 · 解耦专家路由 · 频域谱对齐",
        [
            dict(
                id="deer",
                first=True,
                venue="NAACL 2027 submission",
                fig="deer.png",
                figalt="DEER framework: Disentangled Mixture of Experts with RL instance-adaptive routing",
                title="DEER: Disentangled Mixture of Experts with Instance-Adaptive Routing for Generalizable Machine-Generated Text Detection",
                url="https://arxiv.org/abs/2511.01192",
                hl=["Meta 3.5"],
                au="ME, Xiaoming Liu, Hongyang Chen, Chengzhengxu Li, Zhaohan Zhang, Shengchao Liu, Yu Lan, Cong Wang, Chao Shen",
                brief="Decouples domain-invariant and domain-local experts with an instance-adaptive RL router for generalizable MGT detection, gaining +2.92% OOD F1 (+2.26% Acc) and +1.28% ID F1 (+1.35% Acc).",
                brief_zh="结合解耦混合专家与强化学习实例自适应路由应对跨域偏移，在未见跨域与域内 MGT 检测基准上分别取得 +2.92%/+1.28% F1 与 +2.26%/+1.35% 准确率提升。",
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
                brief="Approaches cross-domain MGT detection in the frequency domain via low-frequency filtering and dynamic spectral alignment, improving accuracy by +0.90% and F1 by +0.92% across 11 benchmarks.",
                brief_zh="从频域视角通过低频滤波与动态频谱对齐剥离主题偏移，在 3 种跨域泛化设置、共 11 个基准数据集上平均提升 0.90% 准确率与 0.92% F1。",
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
    hl = ''.join(f'<span class="tag tag-hl">{bi(h, HL_ZH.get(h, h))}</span>' for h in p['hl'])
    cls = 'tag-submitted' if p['venue'].endswith(' submission') else 'tag-published'
    role = ''
    if p['first']:
        if 'ME*†' in p['au']:
            label = bi('Co-first &amp; Corresponding', '共同一作 · 通讯作者')
        elif 'ME*' in p['au']:
            label = bi('Co-first author', '共同一作')
        else:
            label = bi('First author', '第一作者')
        role = f'<span class="tag tag-role">{label}</span>'
    first = ' data-first="1"' if p['first'] else ''
    venue = bi(html.escape(p['venue']), html.escape(VENUE_ZH.get(p['venue'], p['venue'])))
    return f'''
        <article class="pub-row" id="paper-{p['id']}"{first}>
          <button class="pub-figure" type="button" data-lightbox="assets/papers/{p['fig']}" aria-label="Enlarge figure: {html.escape(p['figalt'])}">
            <img src="assets/papers/{p['fig']}" alt="{html.escape(p['figalt'])}" loading="lazy">
          </button>
          <div class="pub-body">
            <p class="pub-tags"><span class="tag {cls}">{venue}</span>{role}{hl}</p>
            <h4><a href="{p['url']}" target="_blank" rel="noopener noreferrer">{p['title']}</a></h4>
            <p class="pub-authors">{authors(p['au'])}</p>
            <p class="pub-summary"><strong>TL;DR</strong> {bi(html.escape(p['brief']), html.escape(p['brief_zh']))}</p>
            <p class="pub-links">{links(p['ln'])}</p>
          </div>
        </article>'''


pubs_html = ''
for area_en, area_zh, sub_en, sub_zh, items in PUBS:
    pubs_html += f'''
      <section class="pub-group">
        <header class="pub-area"><h3>{bi(area_en, area_zh)}</h3><span class="pub-sub">{bi(sub_en, sub_zh)}</span></header>{''.join(pub_row(p) for p in items)}
      </section>'''


def asset_ver(out_dir, rel):
    path = os.path.join(out_dir, rel)
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()[:8]


out_dir = os.path.dirname(os.path.abspath(out))
tpl = open(sys.argv[2], encoding='utf-8').read()
papers = [p for *_, items in PUBS for p in items]
for mode in ('all', 'first'):
    count = sum(mode == 'all' or p[mode] for p in papers)
    tpl = tpl.replace('{{' + mode + '}}', str(count))
rendered = tpl.replace('<!--PUBS-->', pubs_html)
rendered = rendered.replace('href="site.css"', f'href="site.css?v={asset_ver(out_dir, "site.css")}"')
rendered = rendered.replace('src="site.js"', f'src="site.js?v={asset_ver(out_dir, "site.js")}"')
open(out, 'w', encoding='utf-8').write(rendered)
print('written', out, len(pubs_html))
