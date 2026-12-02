#!/usr/bin/env bash
# loc-stats.sh —— 代码规模统计（L1 / L2 三层口径，跨样本同一把尺子）
#
# 用法：
#   ./loc-stats.sh <repo_dir> [ts|rs] [src_roots...]
#   例：./loc-stats.sh ~/Code/person/github/kimi-code ts apps packages
#       ./loc-stats.sh ~/Code/person/sid-code ts src
#       ./loc-stats.sh ~/Code/person/github/codex rs codex-rs
#
# 口径定义（与《代码规模横向对比分析》§2.5 一致）：
#   L1 毛行数 = 各 src_root 下所有 **/src/** 内目标扩展名文件的物理行数（wc -l 口径）
#   L2 纯自研 = L1 − src/ 内 test 文件 − src/ 内生成代码
#
# 两个必须避开的坑（旧版文档附录 A.2 的内联命令踩过，会导致数字错但不报错）：
#   坑 1：`find A -exec find {} ... \; -not -name X` 中，-exec 之后的 -not 作用在【外层】
#         find 上（匹配的是 src 目录路径），剥离条件完全失效 → L2 恒等于 L1。
#         本脚本改用单次 find + `-path '*/src/*'`。
#   坑 2：`xargs wc -l | tail -1` 在文件数超过 xargs 单批上限时会分批输出多个 total，
#         `tail -1` 只取到最后一批 → 结果严重偏小（实测 5,632 个文件时把 129 万行报成 10 万行）。
#         本脚本改用 awk 累加所有非 total 行，分批安全。
#
# 说明：Rust 的 src/ 内联 #[cfg(test)] 测试无法按文件名剥离，本脚本给出「从首个
#       #[cfg(test)] 到文件末尾」的上界估算，并在输出中明确标注为估算值。

set -uo pipefail

REPO=${1:?用法: loc-stats.sh <repo_dir> [ts|rs] [src_roots...]}
LANG_KIND=${2:-ts}
shift 2 2>/dev/null || shift 1
ROOTS=("$@")
[ ${#ROOTS[@]} -eq 0 ] && ROOTS=(.)

cd "$REPO" || { echo "无法进入目录: $REPO" >&2; exit 1; }

# 规范化：把裸路径补成 ./ 前缀，保证 -path '*/src/*' 能匹配
for i in "${!ROOTS[@]}"; do
  case "${ROOTS[i]}" in
    /*|./*) ;;
    *) ROOTS[i]="./${ROOTS[i]}" ;;
  esac
done

# 精确求和：逐文件 wc -l 后累加（跳过 total 行；对分批和缺尾换行都安全）
# 已知边缘：文件名恰为 `total` 时该行会被跳过（极其罕见，本仓不存在）
sum_lines() { xargs -0 wc -l 2>/dev/null | awk '$NF!="total"{s+=$1} END{printf "%d\n", s+0}'; }

case "$LANG_KIND" in
  ts) EXT=( \( -name '*.ts' -o -name '*.tsx' \) )
      # src/tests/ 目录整体视为测试（与 TEST_IN_SRC 的判定保持一致，
      # 否则该目录下非 *.test.ts 命名的文件会让 L1−test−gen 与 L2 对不上）
      TEST=( -not -name '*.test.ts' -not -name '*.test.tsx' -not -name '*.spec.ts' -not -name '*.spec.tsx' -not -path '*/src/tests/*' ) ;;
  rs) EXT=( -name '*.rs' )
      TEST=( -not -path '*/src/tests/*' ) ;;
  *)  echo "不支持的语言类型: $LANG_KIND（支持 ts / rs）" >&2; exit 1 ;;
esac

# SRC_ONLY 的排除列表与 module-complexity.py 的 walk_ts 保持一致
SRC_ONLY=( -path '*/src/*' -not -path '*/node_modules/*' -not -path '*/vendor/*' -not -path '*/build/*' -not -path '*/dist/*' )
GEN=( -not -path '*/generated/*' -not -path '*/gen/*' )
ALL_EXCLUDE=( -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/build/*' -not -path '*/dist/*' -not -path '*/vendor/*' )

echo "=== 代码规模统计 ==="
echo "仓库:   $(pwd)"
echo "语言:   $LANG_KIND   统计根: ${ROOTS[*]}"
if git rev-parse --git-dir >/dev/null 2>&1; then
  echo "HEAD:   $(git log -1 --format='%h %ad %s' --date=short 2>/dev/null)"
fi
echo "时间:   $(date '+%Y-%m-%d %H:%M')"
echo

L1=$(find "${ROOTS[@]}" -type f "${EXT[@]}" "${SRC_ONLY[@]}" -print0 | sum_lines)
if [ "$LANG_KIND" = "ts" ]; then
  TEST_IN_SRC=$(find "${ROOTS[@]}" -type f "${EXT[@]}" "${SRC_ONLY[@]}" \( -name '*.test.ts' -o -name '*.test.tsx' -o -name '*.spec.ts' -o -name '*.spec.tsx' -o -path '*/src/tests/*' \) -print0 | sum_lines)
else
  # Rust 内联 #[cfg(test)] 无法按文件名剥离，不计入该列（另见下方上界估算）
  TEST_IN_SRC=0
fi
# gen 统计排除 test 文件：同一文件既在 generated/ 下又是 test 命名时，
# L1 − TEST − GEN 会重复扣减，导致自校验误报
GEN_IN_SRC=$(find "${ROOTS[@]}" -type f "${EXT[@]}" "${SRC_ONLY[@]}" \( -path '*/generated/*' -o -path '*/gen/*' \) "${TEST[@]}" -print0 | sum_lines)

# L2 独立过滤计算，用于与 L1−test−gen 做交叉校验
L2=$(find "${ROOTS[@]}" -type f "${EXT[@]}" "${SRC_ONLY[@]}" "${TEST[@]}" "${GEN[@]}" -print0 | sum_lines)

echo "--- 三层口径 ---"
printf "  L1 毛行数（src/ 全量）      %10s\n" "$L1"
printf "  ├ src/ 内 test 文件         %10s\n" "$TEST_IN_SRC"
printf "  └ src/ 内生成代码           %10s\n" "$GEN_IN_SRC"
printf "  L2 纯自研                   %10s\n" "$L2"

EXPECT=$((L1 - TEST_IN_SRC - GEN_IN_SRC))
if [ "$EXPECT" -eq "$L2" ]; then
  echo "  校验: L1 − test − gen = $EXPECT = L2 ✓ 一致"
else
  echo "  校验: ⚠ 不一致（L1−test−gen=$EXPECT，独立过滤 L2=$L2），需人工排查"
fi
[ "$L1" -gt 0 ] && echo "  L1→L2 落差: $(awk -v a=$L1 -v b=$L2 'BEGIN{printf "%.1f%%", (a-b)*100/a}')"
echo

# 全仓参考：不受 */src/* 限制，用于回答「这个仓库一共有多少 TS」
ALL=$(find . -type f "${EXT[@]}" "${ALL_EXCLUDE[@]}" -print0 | sum_lines)
printf '%s\n' "--- 全仓 $LANG_KIND 行数（排除 node_modules/build/dist/vendor）: $ALL"
echo

if [ "$LANG_KIND" = "rs" ]; then
  echo "--- Rust src/ 内联 #[cfg(test)] 测试（上界估算）---"
  # 每个文件独立判断：从首个 #[cfg(test)] 所在行计到文件末尾（上界）。
  # FNR==1 时结算上一个文件，避免跨文件串味；xargs 分批时每批各自输出，最后再累加。
  INLINE=$(find "${ROOTS[@]}" -type f -name '*.rs' "${SRC_ONLY[@]}" -print0 \
    | xargs -0 awk '
        FNR==1 { if (NR>1) s += (seen ? last - start + 1 : 0); seen=0; start=0 }
        /#\[cfg\(test\)\]/ { if (!seen) { seen=1; start=FNR } }
        { last=FNR }
        END { s += (seen ? last - start + 1 : 0); print s+0 }
      ' 2>/dev/null | awk '{t+=$1} END{printf "%d\n", t+0}')
  echo "  估算方法：每个含标记的文件按「首个 #[cfg(test)] 所在行 → 文件末尾」计，是上界"
  echo "  内联测试估算: $INLINE"
  echo
fi

echo "--- 各 src/ 目录明细（L1 毛行数，降序）---"
find "${ROOTS[@]}" -type d -name src -not -path '*/node_modules/*' -not -path '*/vendor/*' 2>/dev/null | sort | while IFS= read -r d; do
  n=$(find "$d" -type f "${EXT[@]}" -print0 2>/dev/null | sum_lines)
  printf "%9s  %s\n" "$n" "$d"
done | sort -rn
