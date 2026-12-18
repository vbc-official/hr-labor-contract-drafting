#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="051"
SKILL_SLUG="hr-labor-contract-drafting"
REPO_URL="https://github.com/vbc-official/hr-labor-contract-drafting.git"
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
  printf '  - %s: %s\n' "Thông tin người sử dụng lao động" "Tên công ty, mã số thuế, địa chỉ trụ sở, người đại diện theo pháp luật hoặc người được ủy quyền ký."
  printf '  - %s: %s\n' "Thông tin người lao động" "Họ tên, ngày sinh, số CCCD/hộ chiếu, địa chỉ thường trú, trình độ chuyên môn."
  printf '  - %s: %s\n' "Loại HĐLĐ và thời hạn" "HĐLĐ không xác định thời hạn hoặc xác định thời hạn (ghi rõ số tháng, tối đa 36 tháng)."
  printf '  - %s: %s\n' "Công việc, địa điểm, thu nhập" "Chức danh, mô tả công việc, địa điểm làm việc, mức lương chính, phụ cấp lương, các khoản bổ sung khác và kỳ trả lương."
  printf '  - %s: %s\n' "Thời giờ làm việc và chế độ" "Giờ làm việc/ngày, ngày nghỉ hàng tuần, phép năm, tỷ lệ đóng BHXH/BHYT/BHTN và trang bị bảo hộ (nếu có)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản dự thảo HĐLĐ hoàn chỉnh (hoặc Phụ lục HĐLĐ) đúng mẫu pháp luật hiện hành."
  printf '%s\n' "2. [ ] Bảng phân tách cơ cấu lương - phụ cấp - khoản bổ sung phục vụ tính lương và BHXH."
  printf '%s\n' "3. [ ] Phiếu kiểm tra điều khoản vô hiệu (0 lỗi vi phạm Điều 15, Điều 17, Điều 49 BLLĐ 2019)."
  printf '%s\n' "4. [ ] Biên bản giao nhận 01 bản HĐLĐ cho người lao động và cập nhật sổ quản lý lao động."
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
