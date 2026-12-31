#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""排版规则回归测试：双份实现一致性 + fail-close 门禁。

用法（AI 会话按 AGENTS.md §7.6 清 PYTHONPATH）：
    cd scripts && env -u PYTHONPATH /usr/bin/python3 test_md_layout.py
退出码 0 = 全通过；1 = 有失败。状态标记一律 ASCII（§7.3）。

覆盖：
 1. project-zhou 与历史学习知识库两份实现的 RULE_VERSION / 输出逐字一致
 2. 黄金样本：物理行 -> 自然段、门禁、字符守恒、硬换行率下降、幂等
 3. 知识库现有已排版文件幂等（证明新规则不会改变存量成果）
 4. 门禁负例：排版被跳过 / 掉字 / 缺 H1 / 连续空行
"""
import importlib.util
import sys
from pathlib import Path

SCRIPTS = Path(__file__).parent
ALLEN_PROJECTS = SCRIPTS.parent.parent
KB_SCRIPTS = ALLEN_PROJECTS / "历史学习资料" / "历史学习" / "ops" / "scripts"
KB_RAW = ALLEN_PROJECTS / "历史学习资料" / "历史学习" / "raw" / "articles" / "茶馆杂谈" / "JM系列"

sys.path.insert(0, str(SCRIPTS))
import md_layout

_spec = importlib.util.spec_from_file_location(
    "kb_format", KB_SCRIPTS / "format_chaguan_md.py")
kb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kb)

FAILS = []
TOTAL = 0


def check(label, cond, extra=""):
    global TOTAL
    TOTAL += 1
    print("%s %s%s" % ("[OK]" if cond else "[FAIL]", label,
                       (" | " + extra) if extra else ""))
    if not cond:
        FAILS.append(label)


# ── 1. 规则版本一致 ────────────────────────────────────────
check("RULE_VERSION 两侧一致",
      md_layout.RULE_VERSION == kb.RULE_VERSION,
      "pz=%s kb=%s" % (md_layout.RULE_VERSION, kb.RULE_VERSION))

# ── 2. 黄金样本 ────────────────────────────────────────────
GOLDEN = [
    {
        "name": "26.10月-JM1141-秦楚之争（63）.md",
        "raw": """# JM1141 秦楚之争（63）

> 来源：茶馆杂谈系列
> 原文件：26.10月-JM1141-秦楚之争（63）.pdf

---

当然一旦进展到郡县制，一个必然要谈的问题是，如果流官和当地的贵族——很多是
土官，有冲突了咋办？到底听谁的？
最直接的问题是：谁厉害谁兵强马壮听谁的。但你是当地贵族你不一定有国君能打，
但如果所有的贵族反对国君，国君也坐不稳。
秦始皇因为嫪毐之类的因素，不信任宗室，因此直接一竿子插到底搞了几乎全盘的郡
县制，可是陈胜吴广起义之后，你惊奇的发现绝大部分郡县的官员并没有努力效忠，
真真拼死抵抗的，一个章邯不说了，一个是李斯的儿子李由，那换你你也会嘀咕，平
时我用流官还好，但是出事了，你们这帮基于客卿身份、靠拿工资的、权力是我赋予
的人，到底靠得住靠不住呢？

这个问题呢在后世西方经济学家拿出一个说法叫科斯定理，就是产权明晰那一套。但
是你如果按照这个推导下去，那就还是得分封，地盘是你的你才会卖力气嘛，积极性
嘛。你看，这样下去，不就两头堵了吗？
""",
    },
    {
        "name": "21.02月-JM151-刘禅投降事出有因.md",
        "raw": """JM151 刘禅投降事出有因
今天继续讲点圈里能说的吧。
三国里，邓艾偷渡阴平后，刘禅被谯周劝说投降这事情，一直让很多人痛心疾首。
现实是，姜维在剑阁已经把钟会耗到没耐心想撤了，阎宇已经带着江州军星夜驰援，南中还
有霍戈戳着。事实上并没有到不可挽回的地步。
古以来，无寄他国为天子者也，今若入吴，固当臣服。且政理不殊，则
大能吞小，此数之自然也。由此言之，则魏能并吴，吴不能并魏明矣。
""",
    },
    {
        "name": "25.09月-JM945-秦楚之争（15）.md",
        "raw": """# JM945 秦楚之争（15）

> 来源：茶馆杂谈系列

---

先讲结论：秦朝的失败不在制度，而在人事。

我们前文说过，项羽和刘邦在秦制楚制上大方向一致，但细节有偏差。哪怕刘邦做皇帝后还是基于现实，先是封了异性王，后来自己搭上一条命把异性王都干死了还是搞了白马之盟。

所以这个郡县制到最后其实就变成了君权是不是必须神圣不可侵犯这个议题了。
""",
    },
    {
        "name": "19.10月-JM早期文章-时间的玫瑰.md",
        "raw": """时间的玫瑰

> 原文件：19.10月-JM早期文章-时间的玫瑰.pdf（在项目资料库）
> 说明：图片版长截图，OCR 提取，准确率约 90%

周老师的茶

有阵子没聊驴乌了

如今，我说一句还是我先见之明，你们有意见吗 7

谁鞠成 谁反对?         钨 周老师的茶馆

我全网最早说她就是二五姐。出处 : 8月5日的《退场机制》
""",
    },
    {
        "name": "26.08月-JM1108-从冻省展开（31）.md",
        "raw": """# JM1108 从冻省展开（31）

> 来源：茶馆杂谈系列
> 原文件：26.08月-JM1108-从冻省展开（31）.pdf
---

JM1108 从冻省展开（31）
921大地震的细节，大家可以自行百度，反正非常惨烈，上千人罹难。那么一个现实
的问题是，这些年极端气候多了，突发事件多了，老马上台后又搞了六都，城乡不均
衡更严重了，但却缺乏这样一个议事协调机构，于是乎很多事情没人管了。
""",
    },
    {
        # 边界：源 PDF 无文本层时 MD 只有头部，排版无事可做，门禁不得误杀
        "name": "20.10月-JM早期文章-管猫.md",
        "raw": """# 管猫

> 来源：茶馆杂谈系列
> 原文件：管猫.pdf

---
""",
    },
]

for i, case in enumerate(GOLDEN, 1):
    name, raw = case["name"], case["raw"]
    a = md_layout.format_markdown(raw, name)
    b = kb.format_text(raw, name)
    rep = md_layout.verify(raw, a, name)
    check("样本%d 双份输出一致" % i, a == b)
    check("样本%d 门禁通过" % i, rep["ok"], "; ".join(rep["reasons"]))
    check("样本%d 字符守恒" % i, rep["conserved"])
    check("样本%d 硬换行下降或本已达标" % i,
          rep["raw_hard_ratio"] <= 0.25
          or rep["formatted_hard_ratio"] < rep["raw_hard_ratio"],
          "%.2f -> %.2f" % (rep["raw_hard_ratio"], rep["formatted_hard_ratio"]))
    check("样本%d 两侧门禁结论一致" % i,
          rep["ok"] == kb.verify_text(raw, b, name)["ok"])
    check("样本%d 转换器侧幂等" % i, md_layout.format_markdown(a, name) == a)
    check("样本%d 知识库侧幂等" % i, kb.format_text(b, name) == b)

# ── 3. 存量已排版文件幂等（spec R12：幂等 + layout 门禁 + 两侧一致） ──
EXISTING = [
    "26.10月-JM1141-秦楚之争（63）.md",
    "21.02月-JM151-刘禅投降事出有因.md",
    "25.06月-JM908-能力问题（下）.md",
    "19.11月-JM1-宏观政策不关你事.md",
    "26.12月-JM1159-抬高交易成本.md",
    "23.03月-JM514-张绣之死.md",
    "25.09月-JM945-秦楚之争（15）.md",
]
for name in EXISTING:
    p = KB_RAW / name
    if not p.is_file():
        hits = sorted(KB_RAW.rglob(name))
        if hits:
            p = hits[0]
    if not p.is_file():
        check("存量幂等 " + name[:22], False, "文件不存在")
        continue
    t = p.read_text(encoding="utf-8")
    a = md_layout.format_markdown(t, name)
    b = kb.format_text(t, name)
    _, rep_a = md_layout.layout(t, name)
    rep_kb = kb.verify_text(t, b, name)
    ok_r12 = (a == t and b == t and rep_a["ok"] is True
              and a == b and rep_a["ok"] == rep_kb["ok"])
    check("存量幂等 " + name[:22], ok_r12,
          "idem=%s/%s layout_ok=%s same=%s gate_same=%s" % (
              a == t, b == t, rep_a["ok"], a == b, rep_a["ok"] == rep_kb["ok"]))

# ── 4. 门禁负例 ────────────────────────────────────────────
raw0, name0 = GOLDEN[0]["raw"], GOLDEN[0]["name"]
good = md_layout.format_markdown(raw0, name0)
check("负例 排版被跳过应拒绝", md_layout.verify(raw0, raw0, name0)["ok"] is False)
check("负例 掉字应拒绝",
      md_layout.verify(raw0, good.replace("科斯定理", "科斯"), name0)["conserved"] is False)
check("负例 缺 H1 应拒绝",
      md_layout.verify(raw0, "\n".join(good.split("\n")[1:]), name0)["heading_ok"] is False)
check("负例 连续空行应拒绝",
      md_layout.verify(raw0, good.replace("\n\n", "\n\n\n", 1), name0)["no_double_blank"] is False)
check("负例 知识库侧同样拒绝", kb.verify_text(raw0, raw0, name0)["ok"] is False)
check("负例 两侧门禁结论一致",
      md_layout.verify(raw0, raw0, name0)["ok"] == kb.verify_text(raw0, raw0, name0)["ok"])

# ── 5. frontmatter 专项（spec R1~R14） ──────────────────────
def safe_fm_parse(mod, text):
    fn = getattr(mod, "parse_frontmatter", None)
    if fn is None:
        return None
    try:
        return fn(text)
    except Exception:
        return None


def visible_len(s):
    return len("".join(s.split()))


FM_A = '---\ntitle: "拐卖补遗"\nauthor: "周老师"\njm_number: 320\ndate: "2022-02-09"\ndate_note: "这是一段很长的考证备注文字，专门用来验证元数据字符绝不能混入正文字符守恒统计口径。"\n---\n'
FM_B = '---\ntitle: "时间的玫瑰"\nauthor: "周老师"\njm_number: 99\n---\n'
FM_C = '---\nauthor: "周老师"\njm_number: 321\n---\n'

GOLDEN_FM = [
    {
        # (a) 完整 frontmatter + > 引用块正文（无正文 H1，R9/R10 由 title 生成 H1）
        "label": "fm引用块无H1",
        "name": "22.02月-JM320-拐卖补遗.md",
        "raw": FM_A + '\n> 后花园3号那篇文章还是有点意思的。\n> 这里展开讲它的两个细节没有句号结尾\n> 继续补充说明完整。\n\n普通正文收尾段落。\n',
        "fm": FM_A,
        "body": '> 后花园3号那篇文章还是有点意思的。\n> 这里展开讲它的两个细节没有句号结尾\n> 继续补充说明完整。\n\n普通正文收尾段落。\n',
        "h1": "# 拐卖补遗",
        "body_texts": [
            "后花园3号那篇文章还是有点意思的。",
            "这里展开讲它的两个细节没有句号结尾继续补充说明完整。",
            "普通正文收尾段落。",
        ],
        "identity": False,
    },
    {
        # (b1) frontmatter + 正文已有等价 H1「# <title>」（R11 去重）
        "label": "fm等价H1纯标题去重",
        "name": "19.10月-JM99-时间的玫瑰.md",
        "raw": FM_B + '\n# 时间的玫瑰\n\n有阵子没聊驴乌了，如今我说一句还是我先见之明。\n',
        "fm": FM_B,
        "body": '# 时间的玫瑰\n\n有阵子没聊驴乌了，如今我说一句还是我先见之明。\n',
        "h1": "# 时间的玫瑰",
        "body_texts": ["有阵子没聊驴乌了，如今我说一句还是我先见之明。"],
        "identity": True,
    },
    {
        # (b2) frontmatter + 正文已有等价 H1「# JM<num> <title>」（R11 去重，存量主流形态）
        "label": "fm带编号H1去重",
        "name": "22.02月-JM320-拐卖补遗.md",
        "raw": FM_A + '\n# JM320 拐卖补遗\n\n后花园3号那篇文章，其实还是有点意思的地方可以展开。\n',
        "fm": FM_A,
        "body": '# JM320 拐卖补遗\n\n后花园3号那篇文章，其实还是有点意思的地方可以展开。\n',
        "h1": "# JM320 拐卖补遗",
        "body_texts": ["后花园3号那篇文章，其实还是有点意思的地方可以展开。"],
        "identity": True,
    },
    {
        # (c) frontmatter 有 title 但正文无 H1
        "label": "fm有title正文无H1",
        "name": "22.02月-JM320-拐卖补遗.md",
        "raw": FM_A + '\n第一条正文没有终止标点所以拼接\n第二条正文完整结束。\n',
        "fm": FM_A,
        "body": '第一条正文没有终止标点所以拼接\n第二条正文完整结束。\n',
        "h1": "# 拐卖补遗",
        "body_texts": ["第一条正文没有终止标点所以拼接第二条正文完整结束。"],
        "identity": False,
    },
    {
        # (e) frontmatter 缺失 title 字段，回退文件名推导（R9 回退）
        "label": "fm缺title回退文件名",
        "name": "22.02月-JM321-回退标题.md",
        "raw": FM_C + '\n正文第一行内容完整。\n',
        "fm": FM_C,
        "body": '正文第一行内容完整。\n',
        "h1": "# JM321 回退标题",
        "body_texts": ["正文第一行内容完整。"],
        "identity": False,
    },
]

for case in GOLDEN_FM:
    name, raw, label = case["name"], case["raw"], case["label"]
    exp_fm, exp_body, exp_h1 = case["fm"], case["body"], case["h1"]
    exp_src = sum(visible_len(s) for s in case["body_texts"])

    r_pz = safe_fm_parse(md_layout, raw)
    r_kb = safe_fm_parse(kb, raw)
    check("FM黄金 %s parse_frontmatter 逐字切分" % label,
          r_pz is not None and r_pz == (exp_fm, exp_body),
          repr(r_pz[0][-12:]) if r_pz else "None/异常")
    check("FM黄金 %s parse_frontmatter 两侧一致" % label,
          r_pz is not None and r_pz == r_kb)

    a = md_layout.format_markdown(raw, name)
    b = kb.format_text(raw, name)
    fm_out_pz = safe_fm_parse(md_layout, a)
    check("FM黄金 %s 双份输出一致" % label, a == b)
    check("FM黄金 %s frontmatter 原文逐字保留" % label,
          fm_out_pz is not None and fm_out_pz[0] == exp_fm)
    check("FM黄金 %s R7 输出幂等" % label,
          md_layout.format_markdown(a, name) == a
          and kb.format_text(b, name) == b)
    if case["identity"]:
        check("FM黄金 %s 已排版 frontmatter 原样返回" % label, a == raw)

    _, rep = md_layout.layout(raw, name)
    rep_kb = kb.verify_text(raw, b, name)
    check("FM黄金 %s layout 门禁通过" % label, rep["ok"] is True,
          "; ".join(rep["reasons"]))
    check("FM黄金 %s 两侧门禁结论一致" % label,
          rep["ok"] == rep_kb["ok"])
    check("FM黄金 %s frontmatter 不计入 src_chars" % label,
          rep["src_chars"] == exp_src and rep["dst_chars"] == exp_src,
          "src=%s dst=%s expected=%s" % (rep["src_chars"], rep["dst_chars"], exp_src))

    h1_lines = [l for l in a.split("\n") if l.startswith("# ")]
    check("FM黄金 %s H1 按 R9~R11 唯一生成" % label,
          h1_lines == [exp_h1], repr(h1_lines))

# 对「正文无 H1」黄金样本，验证插入 H1 后的带 frontmatter 成品原样幂等（R7）
for case in GOLDEN_FM:
    raw, name, label = case["raw"], case["name"], case["label"]
    formatted = md_layout.format_markdown(raw, name)
    check("FM黄金 %s 成品带 frontmatter 原样幂等" % label,
          md_layout.format_markdown(formatted, name) == formatted
          and kb.format_text(formatted, name) == formatted)

# frontmatter 负例（R1/R2/R5/R14 + 门禁不放宽）
NEG_UNCLOSED = (
    '---\ntitle: "未闭合样本"\nauthor: "周老师"\n\n'
    '正文第一行提到分隔符---内嵌在行中不算结束符。\n'
    '正文第二行继续说明情况完整。\n'
)
NEG_UNCLOSED_NAME = "22.02月-JM322-未闭合样本.md"
r_un_pz = safe_fm_parse(md_layout, NEG_UNCLOSED)
r_un_kb = safe_fm_parse(kb, NEG_UNCLOSED)
check("FM负例 未闭合不识别为 frontmatter",
      r_un_pz == ("", NEG_UNCLOSED) and r_un_kb == ("", NEG_UNCLOSED),
      repr(r_un_pz)[:60] if r_un_pz is not None else "None")
a_un = md_layout.format_markdown(NEG_UNCLOSED, NEG_UNCLOSED_NAME)
b_un = kb.format_text(NEG_UNCLOSED, NEG_UNCLOSED_NAME)
_, rep_un = md_layout.layout(NEG_UNCLOSED, NEG_UNCLOSED_NAME)
check("FM负例 未闭合正文不被吞且门禁通过",
      "分隔符---内嵌在行中不算结束符" in a_un
      and "正文第二行继续说明情况完整" in a_un
      and a_un == b_un and rep_un["ok"] is True)
check("FM负例 未闭合门禁仍拒绝掉字",
      md_layout.verify(NEG_UNCLOSED, a_un.replace("未闭合", ""), NEG_UNCLOSED_NAME)["conserved"] is False)

NEG_MID_DASH = (
    FM_A + '\n# JM320 拐卖补遗\n\n'
    '第一段正文内容完整保留。\n\n---\n\n'
    '分隔线之后的第二段正文也必须完整保留。\n'
)
r_mid_pz = safe_fm_parse(md_layout, NEG_MID_DASH)
r_mid_kb = safe_fm_parse(kb, NEG_MID_DASH)
check("FM负例 正文中间分隔线不吞进 frontmatter",
      r_mid_pz is not None and r_mid_pz[0] == FM_A
      and "---" in r_mid_pz[1] and r_mid_pz == r_mid_kb)
a_mid = md_layout.format_markdown(NEG_MID_DASH, "22.02月-JM320-拐卖补遗.md")
b_mid = kb.format_text(NEG_MID_DASH, "22.02月-JM320-拐卖补遗.md")
_, rep_mid = md_layout.layout(NEG_MID_DASH, "22.02月-JM320-拐卖补遗.md")
mid_body_out = a_mid[len(FM_A):]
check("FM负例 正文 --- 及后续正文完整保留且门禁通过",
      "\n---\n" in mid_body_out
      and "第一段正文内容完整保留" in a_mid
      and "分隔线之后的第二段正文也必须完整保留" in a_mid
      and a_mid.index("第一段正文") < a_mid.index("\n---\n", len(FM_A)) < a_mid.index("分隔线之后")
      and a_mid == b_mid and rep_mid["ok"] is True)
check("FM负例 掉分隔线后正文门禁拒绝",
      md_layout.verify(
          NEG_MID_DASH,
          a_mid.replace("分隔线之后的第二段正文也必须完整保留。", ""),
          "22.02月-JM320-拐卖补遗.md")["conserved"] is False)
FM_HARD_WRAP = (FM_A + '\n# 拐卖补遗\n\n'
                '物理行第一行没有句号结尾\n'
                '物理行第二行也没有句号结尾\n'
                '物理行第三行同样没有句号结尾\n'
                '物理行第四行还是没有句号结尾\n')
fm_hw_out = md_layout.format_markdown(FM_HARD_WRAP, "22.02月-JM320-拐卖补遗.md")
check("FM负例 物理行原样输出门禁拒绝",
      md_layout.verify(FM_HARD_WRAP, FM_HARD_WRAP, "x.md")["ok"] is False
      and md_layout.verify(FM_HARD_WRAP, fm_hw_out, "x.md")["ok"] is True
      and kb.verify_text(FM_HARD_WRAP, FM_HARD_WRAP, "x.md")["ok"] is False)
check("FM负例 篡改 frontmatter 字段门禁拒绝",
      md_layout.verify(
          NEG_MID_DASH,
          a_mid.replace('title: "拐卖补遗"', 'title: "别的标题"', 1),
          "22.02月-JM320-拐卖补遗.md")["ok"] is False)

# R1 行首与 R2 独立成行细节：--- 允许首尾空白，正文行中夹 --- 不算结束
FM_SPACED = '---   \ntitle: "首尾空白分隔符"\n---  \n\n# 首尾空白分隔符\n\n正文内容。\n'
r_sp = safe_fm_parse(md_layout, FM_SPACED)
check("FM细节 分隔符允许首尾空白且 frontmatter 逐字保留",
      r_sp is not None and r_sp[0] == '---   \ntitle: "首尾空白分隔符"\n---  \n'
      and md_layout.format_markdown(FM_SPACED, "x.md") == FM_SPACED
      and md_layout.verify(FM_SPACED, FM_SPACED, "x.md")["ok"] is True)

print("\n%s 共 %d 项，失败 %d 项" % (
    "[OK] 全部通过" if not FAILS else "[FAIL] 存在失败", TOTAL, len(FAILS)))
if FAILS:
    for f in FAILS:
        print("  [FAIL] " + f)
sys.exit(1 if FAILS else 0)
