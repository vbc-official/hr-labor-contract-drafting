#!/usr/bin/env python3
"""Python runner and input validator for hr-labor-contract-drafting."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "051",
  "slug": "hr-labor-contract-drafting",
  "title": "Soạn thảo Hợp đồng lao động chuẩn Bộ luật Lao động",
  "description": "Hướng dẫn soạn thảo, rà soát và chuẩn hóa Hợp đồng lao động (HĐLĐ) xác định thời hạn, không xác định thời hạn và phụ lục HĐLĐ tuân thủ Bộ luật Lao động 2019 và Nghị định 145/2020/NĐ-CP.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin người sử dụng lao động",
      "detail": "Tên công ty, mã số thuế, địa chỉ trụ sở, người đại diện theo pháp luật hoặc người được ủy quyền ký."
    },
    {
      "field": "Thông tin người lao động",
      "detail": "Họ tên, ngày sinh, số CCCD/hộ chiếu, địa chỉ thường trú, trình độ chuyên môn."
    },
    {
      "field": "Loại HĐLĐ và thời hạn",
      "detail": "HĐLĐ không xác định thời hạn hoặc xác định thời hạn (ghi rõ số tháng, tối đa 36 tháng)."
    },
    {
      "field": "Công việc, địa điểm, thu nhập",
      "detail": "Chức danh, mô tả công việc, địa điểm làm việc, mức lương chính, phụ cấp lương, các khoản bổ sung khác và kỳ trả lương."
    },
    {
      "field": "Thời giờ làm việc và chế độ",
      "detail": "Giờ làm việc/ngày, ngày nghỉ hàng tuần, phép năm, tỷ lệ đóng BHXH/BHYT/BHTN và trang bị bảo hộ (nếu có)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định loại HĐLĐ và thẩm quyền ký kết",
      "actions": [
        "Kiểm tra lịch sử ký HĐLĐ của người lao động (NLĐ): chỉ được ký tối đa 2 lần HĐLĐ xác định thời hạn liên tiếp (trừ trường hợp đặc biệt như NLĐ cao tuổi, người nước ngoài, giám đốc thuê).",
        "Xác minh người ký phía công ty là người đại diện theo pháp luật hoặc có giấy ủy quyền hợp lệ bằng văn bản."
      ]
    },
    {
      "stepTitle": "Tách bạch cấu trúc lương và phụ cấp trên HĐLĐ",
      "actions": [
        "Ghi rõ Mức lương theo công việc hoặc chức danh (không thấp hơn lương tối thiểu vùng hiện hành).",
        "Phân tách rõ Phụ cấp lương (tính đóng BHXH) và Các khoản bổ sung khác (hỗ trợ xăng xe, điện thoại, ăn trưa) theo Thông tư 10/2020/TT-BLĐTBXH."
      ]
    },
    {
      "stepTitle": "Soạn đủ 10 nội dung chủ yếu bắt buộc",
      "actions": [
        "Đảm bảo có đầy đủ: thông tin hai bên, công việc và địa điểm, thời hạn, mức lương và hình thức trả, chế độ nâng lương, thời giờ làm việc nghỉ ngơi, BHLĐ, BHXH/BHYT/BHTN, đào tạo nâng cao trình độ.",
        "Kiểm tra ngôn ngữ hợp đồng (tiếng Việt hoặc song ngữ với NLĐ nước ngoài, quy định rõ bản tiếng Việt ưu tiên khi có tranh chấp)."
      ]
    },
    {
      "stepTitle": "Rà soát các điều khoản dễ bị tuyên vô hiệu",
      "actions": [
        "Loại bỏ điều khoản cấm kết hôn, sinh con, giữ bản chính giấy tờ tùy thân, hoặc bắt đặt cọc tiền/tài sản đảm bảo thực hiện HĐLĐ.",
        "Kiểm tra điều khoản phạt tiền thay cho xử lý kỷ luật hoặc trừ lương vượt quá giới hạn 30% tiền lương thực trả hàng tháng."
      ]
    },
    {
      "stepTitle": "Hoàn thiện ký kết và lưu trữ hồ sơ",
      "actions": [
        "Lập thành 02 bản có giá trị pháp lý như nhau, ký nháy từng trang và đóng dấu giáp lai (hoặc ký số hợp lệ với HĐLĐ điện tử).",
        "Giao 01 bản cho NLĐ ngay sau khi ký và cập nhật sổ quản lý lao động, khai báo tăng BHXH đúng hạn."
      ]
    }
  ],
  "rules": [
    "Quy tắc chuyển loại HĐLĐ (Điều 20 BLLĐ 2019): Hết hạn HĐLĐ xác định thời hạn mà NLĐ tiếp tục làm việc, trong 30 ngày hai bên phải ký HĐLĐ mới; nếu không ký thì trở thành HĐLĐ không xác định thời hạn.",
    "Giới hạn ký HĐLĐ xác định thời hạn: Tối đa 02 lần liên tiếp với thời hạn mỗi lần không quá 36 tháng; lần thứ 03 bắt buộc ký không xác định thời hạn (trừ ngoại lệ luật định).",
    "Mức lương trên HĐLĐ: Lương công việc/chức danh >= Mức lương tối thiểu vùng (theo Nghị định quy định mức lương tối thiểu vùng đang có hiệu lực)."
  ],
  "pitfalls": [
    "Ghi gộp tất cả thu nhập vào một dòng 'Tổng thu nhập' khiến cơ quan BHXH ấn định đóng BHXH trên toàn bộ thu nhập hoặc cơ quan thuế xuất toán phụ cấp ăn trưa, điện thoại.",
    "Ký HĐLĐ xác định thời hạn lần thứ 3 liên tiếp trái quy định, dẫn đến tranh chấp đơn phương chấm dứt HĐLĐ.",
    "Chậm ký HĐLĐ chính thức quá 30 ngày sau khi hết hạn HĐLĐ cũ hoặc sau khi kết thúc thời gian thử việc."
  ],
  "checklist": [
    "Bản dự thảo HĐLĐ hoàn chỉnh (hoặc Phụ lục HĐLĐ) đúng mẫu pháp luật hiện hành.",
    "Bảng phân tách cơ cấu lương - phụ cấp - khoản bổ sung phục vụ tính lương và BHXH.",
    "Phiếu kiểm tra điều khoản vô hiệu (0 lỗi vi phạm Điều 15, Điều 17, Điều 49 BLLĐ 2019).",
    "Biên bản giao nhận 01 bản HĐLĐ cho người lao động và cập nhật sổ quản lý lao động."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
