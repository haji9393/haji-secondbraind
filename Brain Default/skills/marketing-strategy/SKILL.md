---
name: marketing-strategy
description: "Chiến lược và đo lường marketing: brief chiến dịch, lifecycle/CRM cho BFSI và BNPL, KPI benchmark, đối thủ, báo cáo hiệu quả, audit SEO."
group: Marketing
---
# Chiến lược và đo lường marketing

Skill gộp khung marketing chung (bản tiếng Anh từ bộ marketing của Anthropic) và khung lifecycle/CRM Haji soạn khi làm ở Insider cho khối tài chính. Mở đúng file theo việc.

## Khi nào dùng
| Việc | Mở file |
|---|---|
| Lên brief chiến dịch: mục tiêu, tệp, thông điệp, kênh, lịch nội dung, chỉ số thành công | [references/campaign-plan.md](skills/marketing-strategy/references/campaign-plan.md) |
| Biến mục tiêu kinh doanh thành hệ kịch bản lifecycle: ROAD, PSAT, stage theo hành vi, ma trận khả thi, mẫu đặc tả use case, kiểm sức khoẻ journey | [references/lifecycle-strategy.md](skills/marketing-strategy/references/lifecycle-strategy.md) |
| Chọn use case theo ngành (ví điện tử, BNPL, ngân hàng, bảo hiểm, chứng khoán), phễu FTT/T2T, lịch chiến dịch 12 tháng, gamification | [references/bfsi-lifecycle-theo-nganh.md](skills/marketing-strategy/references/bfsi-lifecycle-theo-nganh.md) |
| Đặt KPI, cây chỉ số, benchmark ngành và kênh, business case trước CFO | [references/kpi-benchmark-bfsi.md](skills/marketing-strategy/references/kpi-benchmark-bfsi.md) |
| Duyệt journey hoặc lượt gửi: nên/không nên theo kênh, trần tần suất, checklist tuân thủ, cờ chặn | [references/kenh-tan-suat-compliance-bfsi.md](skills/marketing-strategy/references/kenh-tan-suat-compliance-bfsi.md) |
| Nghiên cứu đối thủ, so sánh định vị và thông điệp, khoảng trống, battlecard | [references/competitive-brief.md](skills/marketing-strategy/references/competitive-brief.md) |
| Báo cáo hiệu quả marketing: chỉ số chính, xu hướng, được và chưa được, đề xuất tối ưu | [references/performance-report.md](skills/marketing-strategy/references/performance-report.md) |
| Audit SEO: từ khoá, on-page, khoảng trống nội dung, kỹ thuật, so đối thủ | [references/seo-audit.md](skills/marketing-strategy/references/seo-audit.md) |

Bài lifecycle thường đi theo thứ tự: `lifecycle-strategy` (chẩn đoán, thiết kế) → `bfsi-lifecycle-theo-nganh` (chọn use case) → `kenh-tan-suat-compliance-bfsi` (duyệt kênh, kiểm luật nước sở tại) → `kpi-benchmark-bfsi` (đặt chỉ số). Đo uplift và holdout dùng skill `data-analytics`. Chạy cả chuỗi bằng workflow [lifecycle-muc-tieu-ra-journey](workflows/lifecycle-muc-tieu-ra-journey.md).

## Khi nhận một task lifecycle
1. **Xếp loại task** theo bảng dưới. Task gồm nhiều loại thì làm lần lượt theo cột "Chuỗi file".
2. **Kiểm đầu vào** theo mục "Cách xử lý task" ở đầu file tương ứng. Thiếu mục tiêu có số hoặc thiếu đặc tả cần duyệt thì hỏi lại. Thiếu phần khác thì ghi giả định rồi làm tiếp.
3. **Làm theo các bước** trong file và trả đúng mẫu đầu ra của file đó.
4. **Tự kiểm trước khi trả:** số nào cũng có nguồn hoặc ghi là giả định; số của khách không đem làm benchmark; dải tham chiếu chỉ dùng để so sánh, không chấm đúng sai; thị trường khác Việt Nam thì đã qua bước kiểm luật.

| Task bạn đưa | Loại | Chuỗi file | Đầu ra chính |
|---|---|---|---|
| "Tăng X lên Y trong Z tháng", "thiết kế journey cho..." | Mục tiêu ra kịch bản | lifecycle-strategy → kpi (A) → compliance (A) | Câu lệnh, chẩn đoán, PSAT, khả thi, đặc tả |
| "Nên làm use case nào", "roadmap", "lịch chiến dịch" | Ưu tiên use case | bfsi-theo-nganh → lifecycle-strategy mục 5 | Baseline, phễu, shortlist có thứ tự |
| "Duyệt journey/lượt gửi này" | Duyệt trước go-live | compliance (A) | Duyệt / Duyệt kèm sửa / Chặn + bảng kiểm |
| "Unsub/churn tăng", "có cần trần push không" | Quyết định tần suất | compliance (B) → `data-analytics` | Có hay không đặt trần, kênh nào, cách thử |
| "Đặt KPI", "cây chỉ số" | KPI | kpi (A) | Cây chỉ số có baseline và dải tham chiếu |
| "Business case", "trình CFO" | Business case | kpi (B) | Bảng ước tính theo khoảng + kết luận CFO |
| "Đọc kết quả thử nghiệm/chiến dịch" | Readout | kpi (C) → `data-analytics` | Kết luận so nhóm đối chứng + giới hạn |
| Bất kỳ task nào cho thị trường khác Việt Nam | Kiểm luật | compliance mục 6 hoặc workflow | Bảng đối chiếu luật + câu hỏi Legal |

## Rà trước khi cam kết

Đối chiếu mục tiêu, ngân sách, khả năng tiếp cận đúng đối tượng, sức chứa của khâu chuyển đổi và khả năng đo. Kiểm tín hiệu có thể báo sớm lệch mục tiêu, như tracking thiếu sự kiện hoặc dự báo lượng khách vượt năng lực phục vụ. Nêu ngưỡng xem lại, ảnh hưởng và cách thu hẹp, thử lại hoặc đổi hướng trước khi tăng ngân sách.

## Lưu ý
- Báo cáo tháng cho khách hàng Insider: dùng skill `insider-cs` (có bước xác nhận bắt buộc riêng), file này chỉ để tham khảo thêm khung.
- Số liệu phải lấy từ nguồn đã kết nối; thiếu nguồn thì nói rõ, không bịa.
- Mọi câu trong các file lifecycle ghi nguồn cuối dòng: PSTKB (benchmark ngành từ tài liệu nội bộ vendor) hoặc file khách (MBS, NCB, Sacombank, BIDV, DAFC, Woay). Số của khách là ví dụ cách đọc, không làm benchmark. Chỗ nguồn cho nhiều mức (trần push, FTT, eKYC, kích hoạt 30 ngày) được giữ hết làm tham khảo để so sánh, không chấm đúng sai. Trần tần suất không áp mặc định, chỉ đặt khi churn hoặc unsub báo động.
- Quy định trong playbook lấy Việt Nam làm ví dụ. Áp sang Philippines hay thị trường khác: bắt buộc chạy bước kiểm luật và chính sách nước sở tại (kenh-tan-suat-compliance-bfsi mục 6) trước go-live; chưa có trả lời bằng văn bản của Legal/Compliance thì không go-live.
- Nội dung khung chung gốc tiếng Anh; vẫn trả lời người dùng bằng ngôn ngữ họ đang dùng.
