import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
