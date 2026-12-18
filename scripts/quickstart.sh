#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="158"
SKILL_SLUG="mkt-content-refresh-decay-recovery"
REPO_URL="https://github.com/vbc-official/mkt-content-refresh-decay-recovery.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Dữ liệu Google Search Console" "So sánh Clicks, Impressions, CTR, Average Position của các URL trong 3 tháng gần nhất vs. cùng kỳ trước đó."
  printf '  - %s: %s\n' "Danh sách URL tụt hạng hoặc trùng lặp" "Các bài viết có lượt xem giảm > 20% hoặc nhiều URL cùng xuất hiện cho 1 từ khóa chính."
  printf '  - %s: %s\n' "Thông tin cập nhật mới của ngành" "Quy định pháp luật mới, bảng giá mới, tính năng mới hoặc số liệu năm hiện hành."
  printf '  - %s: %s\n' "Hồ sơ Backlink & Chuyển đổi của URL" "Số lượng backlink đang trỏ về từng URL và vai trò chuyển đổi (Lead/Đơn hàng) để quyết định giữ hay gộp."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng Content Audit phân loại rõ hành động cho từng URL (Update / Merge + 301 / Keep / Prune)."
  printf '%s\n' "2. [ ] Bản phân tích từ khóa cơ hội (Impressions cao, hạng 5-15) trích xuất từ GSC cho từng bài cần làm mới."
  printf '%s\n' "3. [ ] Nội dung bổ sung/cập nhật chi tiết kèm Title/Meta mới tối ưu CTR."
  printf '%s\n' "4. [ ] Checklist nghiệm thu kỹ thuật (301 Redirect, `dateModified`, Internal Link, Request Indexing)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
