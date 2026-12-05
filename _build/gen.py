import sys, html, os, hashlib

out = sys.argv[1]
ME = '<strong class="me">Guoxin Ma</strong>'


def bi(en, zh):
    return f'<span data-en>{en}</span><span data-zh>{zh}</span>' if zh != en else en


def authors(s):
    return s.replace('ME', ME)


def kws(lst):
    return ''.join(f'<li>{html.escape(k)}</li>' for k in lst)


def kwhl(lst):
    return ''.join(f'<li class="kw-hl">{html.escape(k)}</li>' for k in lst)


EXT = ' target="_blank" rel="noopener noreferrer"'

VENUE_ZH = {
    "WWW 2027 submission": "WWW 2027 在投",
    "DASFAA 2027 submission": "DASFAA 2027 在投",
    "ICLR 2027 submission": "ICLR 2027 在投",
    "ARR Oct submission": "ARR Oct 在投",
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
        "semantic IDs, train-inference alignment, RL post-training",
        "语义 ID、训推对齐、强化学习后训练",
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
                sm_zh="针对工业搜索场景中生成式召回面临的协同信息丢失、码本坍塌与强化学习奖励稀疏问题，提出 WeGR 统一生成式检索框架。设计 CoCo-VAE 行为感知语义量化方法融合 Q2I/I2I 协同信号，结合码本刷新与互补正则化提升 SID 表征质量，并提出 DHPO 动态视野策略优化算法基于 SID 层次结构实现由粗到细的偏好学习。方案已落地微信搜索业务，线上实现订单量 +2.54%、CTR +1.51%，同时降低 25.5% CPU 和 26.1% GPU 资源开销。",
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
                kw=["Generative Recommendation", "Long Semantic ID", "OPQ", "Attentive Token Merger"],
                kw_hl=[],
                sm="Breaks the granularity–efficiency dilemma between expressive long semantic IDs and fast short-ID decoding. Builds long semantic IDs via OPQ, uses an Attentive Token Merger to compress them into compact latent tokens, and adds an Intent Token with dual-granularity supervision. Improves average NDCG@10 by +14.40% across 6 Amazon datasets, +44.48% Recall@10 over short-ID baselines at matched compute, and ~2.2× inference speedup.",
                sm_zh="针对生成式推荐中长语义 ID 语义丰富但计算开销高、短语义 ID 推理高效但语义受限的矛盾，提出 ACERec 框架。基于 OPQ 构建长语义 ID 并设计 Attentive Token Merger 自适应压缩为紧凑隐表示，同时引入 Intent Token 与双粒度监督强化用户意图建模与语义对齐。在 6 个 Amazon 数据集上平均提升 14.40% NDCG@10，同算力下较短 ID 基线提升 44.48% Recall@10，并实现约 2.2× 推理加速。",
                ln=[("arXiv", "https://arxiv.org/abs/2602.13573")],
            ),
        ],
    ),
    (
        "Context &amp; Reasoning Compression",
        "上下文与推理压缩",
        "long-context compression, scaling laws, CoT efficiency",
        "长上下文压缩、缩放定律、思维链高效推理",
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
                sm_zh="针对大语言模型长上下文场景中的计算开销与推理证据丢失问题，提出 CCoR 推理感知上下文压缩框架。设计基于子模信息增益的 Chunk 选择机制，联合建模推理充分性与必要性以保留关键推理证据，并结合混合上下文压缩策略与强化学习优化压缩后生成能力。在 NaturalQA、2WikiMQA 和 HotpotQA 上，8× 压缩条件下相比 SOTA 平均 F1 提升 9.23%。",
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
                sm_zh="从模型自身推理能力视角提出 Thinking as Compression (TaC) 范式，揭示推理模型无需额外压缩模块即可原生压缩长上下文。进一步通过多维度奖励驱动优化（TaC-C）将思维轨迹转化为可复用压缩上下文，在 Qwen3-8B 与 LLaMA-3.1-8B-Instruct 的 4×/8× 压缩条件下平均 F1 提升 17.4%–23.4%、EM 提升 15.7%–21.7%，显著降低推理延迟并展现跨下游模型泛化能力。",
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
                sm_zh="围绕大语言模型上下文压缩任务系统研究模型规模与信息保真的关系，提出并验证 Size-Fidelity Paradox：更大压缩器虽可取得更低训练损失与更高表面重建指标，但在事实忠实性与细粒度语义上更易失真。构建诊断评测与 CoFiBench 基准，定位 knowledge overwriting 与 semantic drift 两类核心失真模式。",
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
                kw=["CoT Compression", "Post-Reasoning", "Latent Reasoning", "LLM Efficiency"],
                kw_hl=[],
                sm="Proposes Upfront Chain-of-Thought (UCoT), a small-compressor / large-executor workflow that distills reasoning paths into dense continuous upfront-thinking embeddings and trains the executor with semantic alignment loss and reward optimization. On Qwen2.5-7B with GSM8K, cuts reasoning token usage by 50% while beating TokenSkip by +3.08% accuracy, generalizing strongly to HumanEval.",
                sm_zh="针对长思维链推理的高计算成本与延迟问题，提出 Upfront Chain-of-Thought (UCoT) 小模型压缩器-大模型执行器协同框架：先将完整推理路径蒸馏为密集连续前置思维嵌入，再引入语义对齐损失与奖励机制训练执行器。在 Qwen2.5-7B 与 GSM8K 上减少 50% 推理 Token 消耗的同时，准确率超过 TokenSkip 3.08%，并在 HumanEval 上展现优异泛化。",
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
        "domain generalization, disentangled MoE, spectral alignment",
        "跨域泛化、解耦专家路由、频域对齐",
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
                sm_zh="针对机器生成文本检测在跨域分布偏移下的性能退化问题，提出 DEER 框架。设计解耦混合专家（DMoE）架构分别建模跨域共享知识与领域特定互补特征，并结合强化学习路由机制实现面向实例的自适应专家选择与组合。在 10 个基准数据集上相比最优方法跨域检测 F1 平均提升 5.32%、域内提升 1.39%。",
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
                sm_zh="从频域视角解决机器生成文本检测的跨域、跨生成器泛化难题。利用离散傅里叶变换分析文本表征频谱，设计低频滤波模块剔除对领域偏移敏感的风格与主题特征，并提出频域对齐模块与特征对齐损失缩小源域间差异。在 11 个基准数据集上准确率与 F1 较最优方法平均提升 0.90% 和 0.92%。",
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
    cls = 'tag-first' if p['first'] else 'tag-co'
    first = ' data-first="1"' if p['first'] else ''
    venue = bi(html.escape(p['venue']), html.escape(VENUE_ZH.get(p['venue'], p['venue'])))
    return f'''
        <article class="pub-row" id="paper-{p['id']}"{first}>
          <button class="pub-figure" type="button" data-lightbox="assets/papers/{p['fig']}" aria-label="Enlarge figure: {html.escape(p['figalt'])}">
            <img src="assets/papers/{p['fig']}" alt="{html.escape(p['figalt'])}" loading="lazy">
          </button>
          <div class="pub-body">
            <p class="pub-tags"><span class="tag {cls}">{venue}</span>{hl}</p>
            <h4><a href="{p['url']}" target="_blank" rel="noopener noreferrer">{p['title']}</a></h4>
            <p class="pub-authors">{authors(p['au'])}</p>
            <ul class="kw">{kwhl(p.get('kw_hl', []))}{kws(p['kw'])}</ul>
            <p class="pub-summary" data-en>{html.escape(p['sm'])}</p>
            <p class="pub-summary" data-zh>{html.escape(p['sm_zh'])}</p>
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
rendered = tpl.replace('<!--PUBS-->', pubs_html)
rendered = rendered.replace('href="site.css"', f'href="site.css?v={asset_ver(out_dir, "site.css")}"')
rendered = rendered.replace('src="site.js"', f'src="site.js?v={asset_ver(out_dir, "site.js")}"')
open(out, 'w', encoding='utf-8').write(rendered)
print('written', out, len(pubs_html))
