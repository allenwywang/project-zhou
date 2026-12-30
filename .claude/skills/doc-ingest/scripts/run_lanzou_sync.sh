#!/bin/bash
# 蓝奏云+坚果云通道启动器（茶馆杂谈 JM/python 系列文档同步）
#
# 为什么有这个封装：sync.py 必须在 project-zhou/scripts/ 下运行（progress.json/
# 下载目录都是项目相对路径），且 AI 会话里要规避 WorkBuddy 沙箱注入
# （PYTHONPATH shim 会把 mkdir 伪报 EEXIST）、并保证 7z 在 PATH 里。
# 本脚本把这三件事一次做对，用户侧永远不需要记参数。
#
# 用法（参数原样透传给 sync.py）：
#   scripts/run_lanzou_sync.sh               # 从 progress.json 续跑（约每半月一次）
#   scripts/run_lanzou_sync.sh 0624          # 首次/强制指定起点
#   scripts/run_lanzou_sync.sh --headless    # 后台跑（隐藏浏览器窗口）
set -u

PROJ="${DOC_INGEST_PROJECT_ROOT:-/Users/allenwywang/allen个人项目/project-zhou}"
cd "$PROJ/scripts" || { echo "找不到 $PROJ/scripts"; exit 1; }

# 前置自检：解释器依赖 + 7z
if ! env -u PYTHONPATH /usr/bin/python3 -c "import playwright, fitz, pdfplumber" 2>/dev/null; then
  echo "[错误] /usr/bin/python3 缺 playwright/fitz/pdfplumber，先装依赖"; exit 2
fi
if ! /opt/homebrew/bin/7z >/dev/null 2>&1 && ! command -v 7z >/dev/null 2>&1; then
  echo "[错误] 找不到 7z（brew install p7zip）"; exit 3
fi

# 1) 主同步（坚果云 → 蓝奏云 → 下载 → 转 MD → 归档 → 验证）
env -u PYTHONPATH PATH="/opt/homebrew/bin:/usr/bin:/bin" \
     /usr/bin/python3 sync.py "$@"
sync_rc=$?

# 2) 系列管线：C++ / Python 两系列的日期、Markdown、资料库 PDF（带配图）、书稿与 EPUB。
#    sync.py 已把新 PDF 归档进资料库并刷新坚果云快照，这里只做增量。
#    退出码约定：0 全成功；4 同步成功但系列管线失败。
if [ ! -f series_update.py ]; then
  echo "[WARN] 未找到 series_update.py，跳过系列管线"
  exit $sync_rc
fi
echo
echo "=== 系列管线（C++ / Python） ==="
env -u PYTHONPATH PATH="/opt/homebrew/bin:/usr/bin:/bin" \
     /usr/bin/python3 series_update.py
series_rc=$?

if [ $sync_rc -ne 0 ]; then
  echo "[WARN] 同步退出码 $sync_rc（系列管线退出码 $series_rc）"
  exit $sync_rc
fi

# 3) 知识库 frontmatter 回填与校验（入库不留白）。
#    JM Markdown 由 pdf_to_md.py 转出时不带 frontmatter，写作日期/来源要靠知识库侧
#    jm_frontmatter_dates.py 按蓝奏云目录登记日推算。缺了就等于入库即漏填。
#    退出码约定：0 全部合规；5 有 md 完全没有 frontmatter（同步本身已完成）。
echo
echo "=== 知识库 frontmatter 回填与校验 ==="
env -u PYTHONPATH PATH="/opt/homebrew/bin:/usr/bin:/bin" \
     /usr/bin/python3 backfill_frontmatter.py --apply
fm_rc=$?
if [ $fm_rc -ne 0 ]; then
  echo "[FAIL] 知识库 frontmatter 校验未通过（退出码 $fm_rc），同步与系列管线已完成"
  exit 5
fi

if [ $series_rc -ne 0 ]; then
  echo "[FAIL] 系列管线失败（退出码 $series_rc），同步本身已完成"
  exit 4
fi
exit 0
