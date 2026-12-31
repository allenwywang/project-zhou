#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""茶馆杂谈 MD 排版规则（纯函数：零路径依赖、零第三方依赖）。

用途：PDF -> MD 转换器在落盘前把「页面物理行」还原成逻辑自然段。

双份实现约定
- 本模块 = project-zhou 转换器侧实现。
- 历史学习知识库另持一份 ``ops/scripts/format_chaguan_md.py``（负责存量批处理
  与全量验收）。两份规则由 ``scripts/test_md_layout.py`` 的黄金样本逐例比对，
  任一侧改动导致输出不一致即测试失败，防止规则漂移。
- 改动规则时两侧必须同步，并同时 bump RULE_VERSION。

规则版本：RULE_VERSION
"""
import re

RULE_VERSION = "2026-12-31.1"

# 行尾出现这些字符时视为段落结束
TERMINATORS = set('。！？!?；;：:…~～—）)》」』】”"\'．.')
# 句末标点（用于标题变体判断，冒号不算）
SENT_END = set('。！？!?…')
# 头部元数据引用行
META_RE = re.compile(r'^>\s*(来源|原文件|说明|备注|出处)\s*[：:]')
# 空行密度超过此值视为「已排版 / OCR 长截图型」
BLANK_DENSITY_THRESHOLD = 0.15
# 硬换行门禁阈值
HARD_WRAP_THRESHOLD = 0.25


def visible(s):
    return ''.join(ch for ch in s if not ch.isspace())


def norm(s):
    return re.sub(r'\s+', '', s)


def title_from_filename(name):
    s = name
    if s.lower().endswith('.md'):
        s = s[:-3]
    s = re.sub(r'^\d{2}\.\d{2}月-', '', s)
    s = re.sub(r'^\d{4}年\d{1,2}月_', '', s)
    s = s.replace('JM早期文章-', '')
    s = re.sub(r'^JM(\d+)[-\s]', r'JM\1 ', s)
    return s.strip() or name


def blank_density(body_lines):
    nb = sum(1 for l in body_lines if l.strip())
    bl = sum(1 for l in body_lines if not l.strip())
    return bl / max(1, nb)


def parse(text, name):
    """返回 title, meta(list), body_lines(list), removed(list)"""
    lines = text.split('\n')
    while lines and (not lines[0].strip() or lines[0].strip() == '---'):
        lines.pop(0)
    title = None
    meta = []
    removed = []
    had_h1 = bool(lines and lines[0].startswith('# '))
    i = 0

    if had_h1:
        title = lines[0][2:].strip()
        i = 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        while i < len(lines) and lines[i].lstrip().startswith('>'):
            meta.append(lines[i].strip())
            i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i < len(lines) and lines[i].strip() == '---':
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
    else:
        first = lines[0].strip() if lines else ''
        derived = title_from_filename(name)
        like_title = bool(first) and (
            first[-1] not in TERMINATORS or norm(first) == norm(derived))
        if (first and len(first) <= 60 and like_title
                and not first.startswith(('#', '>', '*', '-'))):
            title = first
            i = 1
            while i < len(lines) and not lines[i].strip():
                i += 1
        else:
            title = derived
            i = 0

    body_lines = lines[i:]

    # 早期 OCR 文件把 `> 原文件` / `> 说明` 夹在正文里，统一提取到头部
    extra_meta = []
    kept = []
    for l in body_lines:
        s = l.strip()
        if s.startswith('> ') and s.startswith(('> 原文件', '> 说明', '> 来源')):
            extra_meta.append(s)
        else:
            kept.append(l)
    meta = meta + extra_meta
    body_lines = kept

    # 去掉正文首行的重复标题。完全相同的重复一律移除；日期/编号变体
    # 仅在有头部元数据时才移除，且必须骨架一致（避免丢掉【内部版】等信息）。
    for j, l in enumerate(body_lines):
        if not l.strip():
            continue
        s, t = norm(l), norm(title)
        skel = lambda x: re.sub(r'[\d\s\-—_（）()【】“”"，,。.！!？?]', '', x)
        variant = (0 < len(s) <= 30 and s != t
                   and not any(c in s for c in SENT_END)
                   and skel(s) == skel(t)
                   and (s[:8] == t[:8] or s in t or t in s))
        if s == t or ((meta or had_h1) and variant):
            removed.append(l.strip())
            body_lines = body_lines[:j] + body_lines[j + 1:]
        break

    return title, meta, body_lines, removed


def rebuild(body_lines, strict_blank=False):
    """物理行 -> 逻辑段落。strict_blank=True 时原空行一律为段落边界。"""
    paras = []
    buf = ''
    for raw in body_lines:
        line = raw.strip()
        if not line:
            if buf and (strict_blank or buf[-1] in TERMINATORS):
                paras.append(buf)
                buf = ''
            # 否则：PDF 分页恰好切断段落，忽略空行继续拼接
            continue
        buf += line
        if line[-1] in TERMINATORS:
            paras.append(buf)
            buf = ''
    if buf:
        paras.append(buf)
    return paras


def render(title, meta, paras, enhancements=None):
    enhancements = enhancements or {}
    out = ['# ' + title, '']
    if meta:
        for m in meta:
            out.append(m if m.startswith('>') else '> ' + m)
        out += ['', '---', '']
    for idx, p in enumerate(paras):
        kind = enhancements.get(idx)
        if kind == 'heading':
            out.append('## ' + p)
        elif kind == 'quote':
            out.append('> ' + p)
        else:
            out.append(p)
        out.append('')
    return '\n'.join(out).rstrip() + '\n'


def body_chars(text):
    """剥离所有 Markdown 结构标记后的正文可见字符"""
    res = []
    for l in text.split('\n'):
        s = l.strip()
        if not s:
            continue
        if s.startswith('# '):
            continue
        if s.startswith('## '):
            s = s[3:]
        elif s.startswith('### '):
            s = s[4:]
        if s.startswith('> '):
            if META_RE.match(s):
                continue
            s = s[2:]
        if s == '---':
            continue
        res.append(s)
    return visible(''.join(res))


def hard_wrap_ratio(text):
    lines = [l.rstrip() for l in text.split('\n') if l.strip()]
    body = [l for l in lines if not l.startswith(('#', '>', '---'))]
    if not body:
        return 0.0
    return sum(1 for l in body if l[-1] not in TERMINATORS) / len(body)


def parse_frontmatter(text):
    """切分 YAML frontmatter，返回 (frontmatter, body)。

    R1/R2：第一行 strip 后为 --- 且其后存在独立成行 --- 才算 frontmatter；
    R3：frontmatter 含首尾 --- 分隔行原文（保留原始换行符）；
    R4：body 跳过 frontmatter 之后的前导空行；无 frontmatter 返回 ("", text)。
    """
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != '---':
        return '', text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            end = i
            break
    if end is None:
        return '', text
    fm = ''.join(lines[:end + 1])
    rest = lines[end + 1:]
    while rest and not rest[0].strip():
        rest.pop(0)
    return fm, ''.join(rest)


def _fm_title(fm):
    for line in fm.split('\n')[1:-1]:
        s = line.strip()
        if s.startswith('title:'):
            val = s[6:].strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                val = val[1:-1]
            return val.strip()
    return ''


def _parse_fm_body(fm, body, name):
    """frontmatter 后正文解析：正文已有 H1 则保留（R11），无 H1 按 R9 补 fm title/文件名 H1。"""
    first = body.split('\n', 1)[0].strip() if body else ''
    if not first.startswith('# '):
        h1 = _fm_title(fm) or title_from_filename(name)
        body = '# ' + h1 + '\n\n' + body
    lines = body.split('\n')
    title = lines[0][2:].strip()
    rest = lines[1:]
    i = 0
    while i < len(rest) and not rest[i].strip():
        i += 1
    meta = []
    while i < len(rest) and META_RE.match(rest[i].strip()):
        meta.append(rest[i].strip())
        i += 1
    while i < len(rest) and not rest[i].strip():
        i += 1
    if meta and i < len(rest) and rest[i].strip() == '---':
        i += 1
        while i < len(rest) and not rest[i].strip():
            i += 1

    extra_meta = []
    body_lines = []
    for l in rest[i:]:
        s = l.strip()
        if s.startswith('> ') and s.startswith(('> 原文件', '> 说明', '> 来源')):
            extra_meta.append(s)
        else:
            body_lines.append(l)
    return title, meta + extra_meta, body_lines


def _fm_format_parts(fm, body, name):
    """frontmatter 逐字保留；正文排版规则（rebuild/strict_blank/render）不变。"""
    title, meta, body_lines = _parse_fm_body(fm, body, name)
    strict = blank_density(body_lines) > BLANK_DENSITY_THRESHOLD
    paras = []
    enhancements = {}
    seg = []
    seg_kind = None

    def flush():
        if not seg:
            return
        if seg_kind == 'quote':
            qlines = [l.strip()[1:].lstrip() for l in seg]
            for p in rebuild(qlines, strict):
                enhancements[len(paras)] = 'quote'
                paras.append(p)
        else:
            for p in rebuild(seg, strict):
                paras.append(p)
        del seg[:]

    for l in body_lines:
        s = l.strip()
        if s == '---':
            flush()
            seg_kind = None
            paras.append('---')
            continue
        kind = 'quote' if s.startswith('>') else 'plain'
        if seg and kind != seg_kind:
            flush()
        seg_kind = kind
        seg.append(l)
    flush()
    rendered = render(title, meta, paras, enhancements)
    sep = '\n' if fm.endswith('\n') else '\n\n'
    return fm + sep + rendered


def _verify_fm(fm_raw, body_raw, formatted_text, name, raw_text=None):
    """frontmatter 门禁：两侧均剥离 frontmatter，只对正文做字符守恒（R6）。

    raw_text: 完整原始输入（用于「排版未生效」判定）；缺省时退回用 fm_raw+body_raw 拼接。
    """
    fm_out, body_out = parse_frontmatter(formatted_text)
    _, _, body_lines = _parse_fm_body(fm_raw, body_raw, name)
    src = body_chars('\n'.join(body_lines))
    dst = body_chars(body_out)

    raw_ratio = hard_wrap_ratio(body_raw)
    fmt_ratio = hard_wrap_ratio(body_out)
    reasons = []
    if src != dst:
        reasons.append('正文字符不守恒 src=%d dst=%d' % (len(src), len(dst)))
    if fm_out != fm_raw:
        reasons.append('frontmatter 未逐字保留')
    heading_ok = body_out.startswith('# ')
    if not heading_ok:
        reasons.append('缺少 H1 标题')
    no_double_blank = '\n\n\n' not in formatted_text
    if not no_double_blank:
        reasons.append('存在连续空行')
    # 排版链路被绕过的硬特征：物理行输入（硬换行率高）却原样输出。
    # 判定必须是「输出 == 输入」——若用 body_out == body_raw（排版后 vs 排版前）
    # 则条件恒为 False，这条检查形同虚设（2026-12-31 复核发现）。
    if raw_text is None:
        raw_text = fm_raw + body_raw
    if formatted_text == raw_text and raw_ratio > HARD_WRAP_THRESHOLD:
        reasons.append('排版未生效（输出与原始物理行一致，硬换行率 %.2f）' % raw_ratio)

    return {
        'ok': not reasons,
        'rule_version': RULE_VERSION,
        'conserved': src == dst,
        'src_chars': len(src),
        'dst_chars': len(dst),
        'heading_ok': heading_ok,
        'no_double_blank': no_double_blank,
        'raw_hard_ratio': round(raw_ratio, 3),
        'formatted_hard_ratio': round(fmt_ratio, 3),
        'paras': sum(1 for l in body_out.split('\n')
                     if l.strip() and not l.startswith(('#', '>', '---'))),
        'reasons': reasons,
    }


def format_markdown(raw_text, name):
    """把原始（物理行）MD 文本排版为自然段。"""
    fm, body = parse_frontmatter(raw_text)
    if fm:
        return _fm_format_parts(fm, body, name)
    title, meta, body_lines, removed = parse(raw_text, name)
    strict = blank_density(body_lines) > BLANK_DENSITY_THRESHOLD
    paras = rebuild(body_lines, strict)
    return render(title, meta, paras, {})


def verify(raw_text, formatted_text, name):
    """排版门禁：字符守恒 + 结构 + 排版确实生效。"""
    fm_raw, body_raw = parse_frontmatter(raw_text)
    if fm_raw:
        return _verify_fm(fm_raw, body_raw, formatted_text, name, raw_text=raw_text)
    title, meta, body, removed = parse(raw_text, name)
    src = visible(''.join(body))
    dashes = sum(1 for l in body if l.strip() == '---')
    if dashes:
        src = src.replace('---', '', dashes)
    dst = body_chars(formatted_text)

    raw_ratio = hard_wrap_ratio(raw_text)
    fmt_ratio = hard_wrap_ratio(formatted_text)
    reasons = []
    if src != dst:
        reasons.append('正文字符不守恒 src=%d dst=%d' % (len(src), len(dst)))
    if not formatted_text.startswith('# '):
        reasons.append('缺少 H1 标题')
    if '\n\n\n' in formatted_text:
        reasons.append('存在连续空行')
    # 排版链路被绕过的硬特征：物理行输入（硬换行率高）却原样输出。
    # 已排版文本幂等重排时 raw_ratio 已很低，不误判；OCR 型只要输出有变化即放行。
    if formatted_text == raw_text and raw_ratio > HARD_WRAP_THRESHOLD:
        reasons.append('排版未生效（输出与原始物理行一致，硬换行率 %.2f）' % raw_ratio)

    return {
        'ok': not reasons,
        'rule_version': RULE_VERSION,
        'conserved': src == dst,
        'src_chars': len(src),
        'dst_chars': len(dst),
        'heading_ok': formatted_text.startswith('# '),
        'no_double_blank': '\n\n\n' not in formatted_text,
        'raw_hard_ratio': round(raw_ratio, 3),
        'formatted_hard_ratio': round(fmt_ratio, 3),
        'paras': sum(1 for l in formatted_text.split('\n')
                     if l.strip() and not l.startswith(('#', '>', '---'))),
        'reasons': reasons,
    }


def layout(raw_text, name):
    """一步完成排版 + 校验，返回 (formatted_text, report)。转换器用这个。"""
    formatted = format_markdown(raw_text, name)
    return formatted, verify(raw_text, formatted, name)
