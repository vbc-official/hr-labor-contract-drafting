# Soạn thảo Hợp đồng lao động chuẩn Bộ luật Lao động

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-labor-contract-drafting` | **Giấy phép:** MIT

Hướng dẫn soạn thảo, rà soát và chuẩn hóa Hợp đồng lao động (HĐLĐ) xác định thời hạn, không xác định thời hạn và phụ lục HĐLĐ tuân thủ Bộ luật Lao động 2019 và Nghị định 145/2020/NĐ-CP.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Hợp đồng lao động chuẩn Bộ luật Lao động** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi doanh nghiệp ký mới HĐLĐ sau khi ứng viên hoàn tất thử việc đạt yêu cầu hoặc tuyển thẳng.
- Khi gia hạn, chuyển đổi từ HĐLĐ xác định thời hạn sang không xác định thời hạn hoặc lập Phụ lục điều chỉnh lương, chức danh.
- Khi rà soát bộ mẫu HĐLĐ hiện hành để loại bỏ các điều khoản vô hiệu theo pháp luật lao động Việt Nam.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-labor-contract-drafting` để thực hiện: Soạn thảo Hợp đồng lao động chuẩn Bộ luật Lao động."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Hợp đồng lao động chuẩn Bộ luật Lao động."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Hợp đồng lao động chuẩn Bộ luật Lao động."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Lao động số 45/2019/QH14 (Điều 13 đến Điều 23 về giao kết, loại hợp đồng và nội dung chủ yếu của HĐLĐ).
- Nghị định 145/2020/NĐ-CP quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động.
- Thông tư 10/2020/TT-BLĐTBXH hướng dẫn chi tiết một số điều của Bộ luật Lao động về nội dung của HĐLĐ.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin người sử dụng lao động** | Tên công ty, mã số thuế, địa chỉ trụ sở, người đại diện theo pháp luật hoặc người được ủy quyền ký. |
| **Thông tin người lao động** | Họ tên, ngày sinh, số CCCD/hộ chiếu, địa chỉ thường trú, trình độ chuyên môn. |
| **Loại HĐLĐ và thời hạn** | HĐLĐ không xác định thời hạn hoặc xác định thời hạn (ghi rõ số tháng, tối đa 36 tháng). |
| **Công việc, địa điểm, thu nhập** | Chức danh, mô tả công việc, địa điểm làm việc, mức lương chính, phụ cấp lương, các khoản bổ sung khác và kỳ trả lương. |
| **Thời giờ làm việc và chế độ** | Giờ làm việc/ngày, ngày nghỉ hàng tuần, phép năm, tỷ lệ đóng BHXH/BHYT/BHTN và trang bị bảo hộ (nếu có). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin người sử dụng lao động": "<Tên công ty, mã số thuế, địa chỉ trụ sở, người đ>",
  "Thông tin người lao động": "<Họ tên, ngày sinh, số CCCD/hộ chiếu, địa chỉ thư>",
  "Loại HĐLĐ và thời hạn": "<HĐLĐ không xác định thời hạn hoặc xác định thời >",
  "Công việc, địa điểm, thu nhập": "<Chức danh, mô tả công việc, địa điểm làm việc, m>",
  "Thời giờ làm việc và chế độ": "<Giờ làm việc/ngày, ngày nghỉ hàng tuần, phép năm>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định loại HĐLĐ và thẩm quyền ký kết
  - Kiểm tra lịch sử ký HĐLĐ của người lao động (NLĐ): chỉ được ký tối đa 2 lần HĐLĐ xác định thời hạn liên tiếp (trừ trường hợp đặc biệt như NLĐ cao tuổi, người nước ngoài, giám đốc thuê).
  - Xác minh người ký phía công ty là người đại diện theo pháp luật hoặc có giấy ủy quyền hợp lệ bằng văn bản.

### Bước 2: Tách bạch cấu trúc lương và phụ cấp trên HĐLĐ
  - Ghi rõ Mức lương theo công việc hoặc chức danh (không thấp hơn lương tối thiểu vùng hiện hành).
  - Phân tách rõ Phụ cấp lương (tính đóng BHXH) và Các khoản bổ sung khác (hỗ trợ xăng xe, điện thoại, ăn trưa) theo Thông tư 10/2020/TT-BLĐTBXH.

### Bước 3: Soạn đủ 10 nội dung chủ yếu bắt buộc
  - Đảm bảo có đầy đủ: thông tin hai bên, công việc và địa điểm, thời hạn, mức lương và hình thức trả, chế độ nâng lương, thời giờ làm việc nghỉ ngơi, BHLĐ, BHXH/BHYT/BHTN, đào tạo nâng cao trình độ.
  - Kiểm tra ngôn ngữ hợp đồng (tiếng Việt hoặc song ngữ với NLĐ nước ngoài, quy định rõ bản tiếng Việt ưu tiên khi có tranh chấp).

### Bước 4: Rà soát các điều khoản dễ bị tuyên vô hiệu
  - Loại bỏ điều khoản cấm kết hôn, sinh con, giữ bản chính giấy tờ tùy thân, hoặc bắt đặt cọc tiền/tài sản đảm bảo thực hiện HĐLĐ.
  - Kiểm tra điều khoản phạt tiền thay cho xử lý kỷ luật hoặc trừ lương vượt quá giới hạn 30% tiền lương thực trả hàng tháng.

### Bước 5: Hoàn thiện ký kết và lưu trữ hồ sơ
  - Lập thành 02 bản có giá trị pháp lý như nhau, ký nháy từng trang và đóng dấu giáp lai (hoặc ký số hợp lệ với HĐLĐ điện tử).
  - Giao 01 bản cho NLĐ ngay sau khi ký và cập nhật sổ quản lý lao động, khai báo tăng BHXH đúng hạn.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc chuyển loại HĐLĐ (Điều 20 BLLĐ 2019): Hết hạn HĐLĐ xác định thời hạn mà NLĐ tiếp tục làm việc, trong 30 ngày hai bên phải ký HĐLĐ mới; nếu không ký thì trở thành HĐLĐ không xác định thời hạn.
- Giới hạn ký HĐLĐ xác định thời hạn: Tối đa 02 lần liên tiếp với thời hạn mỗi lần không quá 36 tháng; lần thứ 03 bắt buộc ký không xác định thời hạn (trừ ngoại lệ luật định).
- Mức lương trên HĐLĐ: Lương công việc/chức danh >= Mức lương tối thiểu vùng (theo Nghị định quy định mức lương tối thiểu vùng đang có hiệu lực).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ghi gộp tất cả thu nhập vào một dòng 'Tổng thu nhập' khiến cơ quan BHXH ấn định đóng BHXH trên toàn bộ thu nhập hoặc cơ quan thuế xuất toán phụ cấp ăn trưa, điện thoại.
- [!] Ký HĐLĐ xác định thời hạn lần thứ 3 liên tiếp trái quy định, dẫn đến tranh chấp đơn phương chấm dứt HĐLĐ.
- [!] Chậm ký HĐLĐ chính thức quá 30 ngày sau khi hết hạn HĐLĐ cũ hoặc sau khi kết thúc thời gian thử việc.

### Checklist đầu ra bắt buộc
- [ ] Bản dự thảo HĐLĐ hoàn chỉnh (hoặc Phụ lục HĐLĐ) đúng mẫu pháp luật hiện hành.
- [ ] Bảng phân tách cơ cấu lương - phụ cấp - khoản bổ sung phục vụ tính lương và BHXH.
- [ ] Phiếu kiểm tra điều khoản vô hiệu (0 lỗi vi phạm Điều 15, Điều 17, Điều 49 BLLĐ 2019).
- [ ] Biên bản giao nhận 01 bản HĐLĐ cho người lao động và cập nhật sổ quản lý lao động.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-labor-contract-drafting.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-labor-contract-drafting` (Windows) hoặc `~/.gemini/config/plugins/hr-labor-contract-drafting` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-labor-contract-drafting/` vào `.agents/skills/hr-labor-contract-drafting` hoặc `.claude/skills/hr-labor-contract-drafting`.

### Cấu trúc tệp trong Repository
```text
hr-labor-contract-drafting/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-labor-contract-drafting/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
