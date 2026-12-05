# Lifecycle BFSI theo ngành: use case, phễu, lịch chiến dịch

Thư viện use case chia 4 tầng cho ví điện tử/BNPL, ngân hàng, bảo hiểm, chứng khoán. Nguồn tự ghi đây là "gợi ý, có thể không hợp khách; xét từng use case và tự quyết chiến lược" (PSTKB 5.3). Mỗi use case phải qua bước Do-ability trong [lifecycle-strategy.md](skills/marketing-strategy/references/lifecycle-strategy.md) và bước kiểm luật nước sở tại trong [kenh-tan-suat-compliance-bfsi.md](skills/marketing-strategy/references/kenh-tan-suat-compliance-bfsi.md) trước khi chọn.

Ký hiệu: `event_a` là tên event mẫu, đổi theo tracking thật.

## Cách xử lý task với file này

**Task: Chọn và xếp ưu tiên use case, lên roadmap hoặc lịch chiến dịch cho một sản phẩm.**

**Cần có:** ngành và sản phẩm, mục tiêu, các use case đang chạy (để biết đang ở tầng nào), số liệu phễu. Thiếu số thì ghi "chưa có", không lấy benchmark thế vào.

1. Trả lời các câu hỏi baseline ở mục 0.
2. Vẽ phễu của sản phẩm (ví/BNPL ở mục 1) với số thật từng bước, rồi tìm chỗ rơi lớn nhất.
3. Lấy use case ở tầng hiện tại và tầng kế, chỉ chọn những cái giải đúng chỗ rơi đó.
4. Đưa từng use case qua ma trận khả thi ([lifecycle-strategy.md](skills/marketing-strategy/references/lifecycle-strategy.md) mục 5). Giữ ít nhất 1 quick win.
5. Xếp theo: chỗ rơi lớn và volume lớn, khả thi sớm thì lên trước. Đây là cách xếp của skill, không lấy từ nguồn.
6. Lịch: lấy mốc từ dữ liệu giao dịch thật (ngày lương, mùa cao điểm); bảng mục 5 chỉ là gợi ý.

**Đầu ra:**
```
Baseline: | Chỉ số | Số hiện tại | Kỳ | Chưa có |
Phễu: | Bước | Số người | % sang bước sau |  → chỗ rơi lớn nhất: ...
Shortlist: | Thứ tự | Use case | Chỗ rơi giải | Tầng | Ô khả thi | Lý do | Nguồn logic |
Lịch (nếu được hỏi): | Tháng | Mốc của khách (nguồn dữ liệu) | Use case |
```

## 0. Câu hỏi lấy baseline trước khi chọn use case (PSTKB 3.3)
- Ví/fintech: D30, FTT, T2T, tỷ lệ hoàn tất eKYC và rơi ở bước nào, độ thâm nhập BNPL/lending trong ví, lộ trình super-app, volume event/ngày, fraud scoring có liên quan trigger không.
- Ngân hàng bán lẻ: top 3 KPI, kích hoạt 30 ngày, sản phẩm/khách, % mobile-active, đang đo ROI thế nào, định danh chính (CRM ID/email/phone), thời gian từ brief tới live.
- Mọi ngành: lưu trú dữ liệu, quy định nào ảnh hưởng truyền thông.

## 1. Ví điện tử, fintech, BNPL

### Kinh tế ngành (PSTKB 1.4)
- Cài app tài chính tăng 27% năm 2024, nhưng giữ chân 30 ngày trung bình khoảng 8,03%; GCash, GoPay, Paytm cao hơn. Nguồn 2.5 ghi con số 8,03% "không rõ nguồn gốc", dùng thận trọng.
- Dòng doanh thu: phí giao dịch 0,5-1,5%; MDR QR 1-3%; thu từ số dư (đang bị siết); BNPL/tín dụng (lãi + phí trễ, tăng nhanh nhất, rủi ro cao, biên cao); phí thanh toán hoá đơn (giữ chân); phân phối bảo hiểm/đầu tư (cần giấy phép).
- Lộ trình super-app: thanh toán → vay → bảo hiểm → đầu tư.
- Dùng hằng tuần gắn với khoảng 90% giữ chân dài hạn; onboarding cá nhân hoá kèm in-app đưa giữ chân 28 ngày lên 61-74%.
- CAC fintech tăng từ USD 19 (2020) lên USD 34 (2024).
- BNPL: 42% Gen Z dùng vay online cho nhu cầu hằng ngày. Lợi thế là đưa offer BNPL đúng lúc có ý định mua, không batch sau vài giờ.
- Khi không sở hữu giao diện (tài chính nhúng), tương tác đi qua API, event streaming, WhatsApp/SMS.

### Chỉ số dự báo (PSTKB 1.4)
| Chỉ số | Ngưỡng nguồn ghi |
|---|---|
| FTT | Top < 12 giờ; trung bình 3-7 ngày |
| T2T | < 48 giờ là thói quen; > 7 ngày là rơi |
| Bỏ eKYC | 35-45%, do giấy tờ, ánh sáng; nhắn theo bước rơi bằng funnel analytics, không nhắc chung |
| Feature adoption | 24,5%, kéo bằng in-app |

FTT và eKYC còn có dải khác ở bảng 2.6 và 6.2 (tham khảo để so sánh), xem [kpi-benchmark-bfsi.md](skills/marketing-strategy/references/kpi-benchmark-bfsi.md) mục 1.

Phễu: **Tải app → Đăng ký → eKYC → Liên kết ngân hàng → Nạp đầu → Thanh toán đầu** (PSTKB 1.4). Nén T2T: chúc mừng giao dịch 1, ưu đãi giao dịch 2, gợi ý theo loại giao dịch đầu (PSTKB 1.4).

### Use case theo tầng (PSTKB 5.3)
| Tầng | Use case | Logic |
|---|---|---|
| 1 | FTT | `sign_up_completed` không `top_up` trong 24 giờ → In-app thưởng chào mừng → chờ 12 giờ → Push |
| 1 | Cứu eKYC | `kyc_start` không success trong 15 phút → Push/SMS "hoàn tất để mở khoá ví" |
| 1 | Nạp khi số dư thấp | Số dư dưới ngưỡng (đổi attribute) |
| 2 | T2T | Giao dịch 1 không có giao dịch 2 trong 72 giờ → Push gợi ý tiện ích khác (P2P → trả hoá đơn) |
| 2 | Referral | Ở giao dịch thứ 5 |
| 2 | Nhắc hoá đơn | Theo `bill_due_date` |
| 3 | Kích hoạt BNPL có kiểm tín dụng real-time | `transaction_count` > 20 → Call API lending → Đạt: offer kích hoạt; Trượt: thoát im lặng |
| 3 | Gamification mốc | 50/100/500 giao dịch |
| 4 | Ví sang vay | Nhận lương qua ví > 3 tháng → giáo dục vay cá nhân, hạn mức duyệt sẵn qua API |

**Hai phương án chuỗi FTT trong nguồn:** 5.3 ghi In-app → 12 giờ → Push; 2.5 ghi In-app → 6 giờ → Push → 12 giờ → SMS deeplink. Cả hai là tham khảo, có thể A/B để chọn theo dữ liệu thật.

### Use case tín dụng trong ví (PSTKB 1.4 trừ khi ghi khác)
| Use case | Trigger | Kênh |
|---|---|---|
| Vay vi mô | Số dư thấp khi đang giao dịch | In-app overlay; Push nếu bỏ dở |
| Tăng hạn mức | Trả đúng hạn + tần suất đạt ngưỡng | Push + WhatsApp, offer duyệt trước; A/B cách đóng khung |
| Gợi ý trả góp (EMI) | Mua món giá trị cao | In-app; exit-intent nhắc BNPL |
| Nhắc thanh toán dịch vụ định kỳ (subscription, hoá đơn) | Sắp hoặc đã trễ kỳ | D-1, D+1, D+3; leo thang WhatsApp nếu Push không tới |
| Giáo dục tín dụng | Nhóm điểm thấp/trung bình | Email, in-app |
| Upsell hạn mức | Dùng < 30% hạn mức trong 60+ ngày | (PSTKB 6.2) |

Lưu ý: chuỗi D-1/D+1/D+3 trong nguồn viết cho dịch vụ trả định kỳ, không phải nhắc trả nợ BNPL. Nguồn chỉ nói BNPL repayment đo bằng `bnpl_repayment_completed` so `bnpl_payment_overdue`, có journey nhắc trả (PSTKB 6.2). Lịch nhắc nợ BNPL cụ thể phải lấy từ Risk/Collections và qua bước kiểm luật nước sở tại.

Kết hợp ngành (PSTKB 5.2): ví + lender kích hoạt BNPL cho người giao dịch thường xuyên có lịch sử trả tốt; tích hợp chấm điểm tín dụng qua API.

## 2. Ngân hàng bán lẻ và số (PSTKB 5.3)
| Tầng | Use case | Logic |
|---|---|---|
| 1 | eKYC bỏ dở | `ekyc_started` không `ekyc_success` trong 30 phút → Push/In-app; tách theo bước rơi |
| 1 | Bỏ form | `application_started` không completed 30 phút → exit-intent on-site → chờ 2 giờ → Push |
| 1 | Kích hoạt 30 ngày | Từ `ekyc_success`: mốc đăng nhập, tải app, kích hoạt thẻ; Check Event chỉ nhắc người chưa làm |
| 1 | Ngủ đông cơ bản | 30 ngày không login → Push |
| 1 | Ngày lương | `salary_credit_date` → cross-sell đơn giản |
| 1 | Nạp CASA | eKYC xong chưa nạp |
| 2 | Cross-sell nối tầng | Tiền gửi → thẻ → vay theo sản phẩm đang giữ |
| 2 | Win-back | 90 ngày Push; 180 ngày Email + SMS |
| 2 | Web sang app | Chưa cài app, `web_login` > 5 |
| 2 | Hoá đơn | Liên kết điện nước rồi nhắc cuối tháng |
| 2 | Mở tiết kiệm | CASA vượt ngưỡng X → báo lãi suất |
| 3 | Cross-sell duyệt sẵn | Call API + Check API Response: đủ điều kiện → offer; không → giáo dục |
| 3 | Life-stage | Xem trang vay mua nhà ≥ 3 lần trong 7 ngày |
| 3 | NPS định tuyến | 9-10 mời giới thiệu; 0-6 tạo ticket qua API |
| 4 | Chặn khi cờ gian lận | Call API hệ thống fraud |
| 4 | Lead cho RM | Số dư > ngưỡng VIP 3 tháng liền |
| 4 | Gamification | Ngắn hạn (vòng quay, hộp quà), dài hạn (xây thành phố); nhiệm vụ là giao dịch thật |

Ví dụ triển khai thực tế (Sacombank Pay, file use case):
- Onboarding sau `eKYC_success`: push đầu sau 10 phút, rẽ nhánh theo event đã có (đã gửi tiết kiệm, trả hoá đơn, mua vé, chuyển tiền, chưa làm gì) → mốc 1/7/14/21 ngày, mỗi nhánh gợi ý dịch vụ kế tiếp khác nhau.
- Bỏ dở giao dịch: `*_start` không `*_success` sau 10 phút → push.
- Tăng tần suất: sau giao dịch chờ 7 ngày gợi ý dịch vụ liền kề; 14 ngày không giao dịch → nhắc; 30 ngày chưa trả hoá đơn → nhắc.
- Reactivation: không mở app 14 ngày và không giao dịch 30 ngày; gửi 9:00-20:00; rẽ nhánh sau 1 ngày.

Định hướng từ BIDV QBR: re-onboarding định kỳ nhóm rớt onboarding; luồng 60D/90D sau KYC; reactivate 15D-30D-60D theo sản phẩm; O2O (giao dịch tại quầy qua API → mời survey trên app); Call Center (ghi nhận → chuyển lead → đo chuyển đổi).

### Gamification (Sacombank, báo cáo Game Xây nhà)
- Phễu riêng: Awareness → Onboarding (nhắc 5-10 phút, 30 phút, 1/3/7 ngày theo bước đăng ký) → Activation → Retention.
- Tách Gamer và Non-gamer (đang giao dịch, inactive/silent, mới với ngân hàng); re-eligibility 7 ngày; nhánh "không gửi push" khi khách đã làm hành động.
- Cohort theo mức chơi Curiosity / Casual / Active / Power; 56,3% là Curiosity. Return rate từ 48,18% (tuần 1-2) xuống 14,01% sau 2 tháng: cửa sổ hình thành thói quen là 1-4 tuần đầu.
- Nhiệm vụ giá trị cao (vay, tiết kiệm, thẻ) chiếm tỷ trọng thấp → tăng thưởng cho các nhiệm vụ này.

## 3. Bảo hiểm (PSTKB 5.3, 1.2)
- Tầng 1: tái tục D-30 email; bỏ báo giá 1 giờ → SMS/email lưu báo giá; NPS sau bồi thường 48 giờ.
- Tầng 2: tái tục D-60 Email, D-30 Email + Push, D-15 WhatsApp, D-7 SMS, dừng khi đã tái tục; cross-sell 15 ngày sau mua motor; chống mất hiệu lực D-7, D-1, D+15; lead score (`view_policy_details` > 3 trong 7 ngày, chưa báo giá).
- Tầng 3-4: tái tục theo từng hợp đồng; cá nhân hoá theo risk band từ backend; khách đến từ đại lý chỉ nhận tin dịch vụ; lead nóng cho broker; claims lifecycle lấy trạng thái qua API; telematics.
- Hành trình tái tục bắt đầu D-90, không phải D-30; giáo dục D-90/D-60 trước thông báo tăng phí (PSTKB 1.2).

## 4. Chứng khoán (PSTKB 5.3, 1.3)
Không đưa lời khuyên đầu tư tự động; mọi template động qua Legal.
- Tầng 1: lệnh đầu 14 ngày; ngủ đông 30 ngày push tin thị trường chung; cảnh báo giá watchlist.
- Tầng 2: SIP theo ngày lương; IPO; giáo dục margin (`monthly_trades` > 20).
- Tầng 3-4: cảnh báo biến động (chỉ thông tin); mùa thuế; HNI loại khỏi blast, báo RM; KYC hết hạn D-30 leo kênh.
- Trigger theo sự kiện thị trường, không theo lịch; chỉ gửi trong giờ giao dịch hoặc 30 phút sau đóng cửa (PSTKB 1.3).

## 5. Lịch chiến dịch
Lên lịch theo lịch tài chính của khách (thuế, cụm tái tục, chu kỳ lương, sự kiện thị trường), không theo lịch nội bộ. (PSTKB 6.3)

| Quý | Ngân hàng | Ví điện tử / BNPL |
|---|---|---|
| Q1 | Mục tiêu năm mới, tiết kiệm thuế, điều chỉnh lương | Tết âm/CNY, reset cashback, khuyến mại BNPL |
| Q2 | Mùa thuế APAC, vay giữa năm, chi tiêu thẻ hè | Ramadan/lễ (SEA), thói quen trả hoá đơn |
| Q3 | Vay học phí, đáo hạn tiền gửi | Giữ chân, referral, adoption tính năng |
| Q4 | Chi tiêu lễ, nâng hạng thẻ, vay lễ | Black Friday, đổi điểm, BNPL mùa lễ |

Nguồn: PSTKB 5.3. Lịch 6.3 viết chủ yếu cho Ấn Độ, MENA, SEA chung. **Nguồn không có lịch riêng của Philippines**; mốc lương, lễ, mùa vụ phải lấy từ dữ liệu giao dịch thật của doanh nghiệp.

## Nguồn
- PSTKB 1.2, 1.3, 1.4, 2.5, 3.3, 5.2, 5.3, 6.2, 6.3
- `[Shared] Insider x Sacombank - Marketing Automation use case.xlsx`; báo cáo tổng kết Game Xây nhà (Woay x Sacombank); BIDV Business Review Q1.2026
