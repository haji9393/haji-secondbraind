# KPI và benchmark BFSI

Dùng khi đặt chỉ số cho chiến dịch lifecycle, dựng cây chỉ số, viết business case hoặc readout cho khối tài chính.

## Cách xử lý task với file này

### Task A: Đặt KPI hoặc dựng cây chỉ số
**Cần có:** mục tiêu kinh doanh, sản phẩm, baseline thật (số hiện tại và kỳ đo), nguồn dữ liệu đo được. Không có baseline thì ghi "chưa có baseline": việc đầu tiên là đo, không đặt mục tiêu bằng benchmark.

1. Chọn chỉ số kinh doanh cấp trên (doanh thu, dư nợ, kích hoạt, D30, tái tục), không lấy open hay CTR.
2. Tách ra chỉ số dẫn dắt theo phễu: FTT, eKYC, T2T, kích hoạt hạn mức...
3. Dưới cùng là chỉ số kênh (CTR, delivery), chỉ để vận hành.
4. Ghi baseline; đặt mục tiêu từ baseline.
5. Đặt dải tham chiếu ngành cạnh baseline để thấy mình ở đâu (dưới dải, trong dải, gần top). Nguồn có nhiều dải thì trình hết, không chấm đúng sai.

**Đầu ra:**
```
| Tầng | Chỉ số | Định nghĩa (event) | Baseline (kỳ) | Mục tiêu (hạn) | Dải tham chiếu (nguồn) | Nguồn dữ liệu |
Giả định: ...   Chỉ số chưa đo được: ...
```

### Task B: Business case trước CFO
**Cần có:** use case, tệp đếm được, chi phí. Mỗi ô chưa có số thật ghi rõ là giả định.

1. Dựng theo công thức mục 8 (DAFC). Ghi nguồn hoặc giả định ở từng ô.
2. Đưa dạng khoảng: mức thận trọng trước, kèm dải tham chiếu để so.
3. Diễn đạt bằng ngôn ngữ CFO (mục 8, PSTKB 5.6).
4. Kiểm công thức trước khi trình.

**Đầu ra:** bảng `Use case | Tệp | Lượt gửi/tháng | CTR | CR | Giá trị | Doanh thu (thận trọng - cơ sở) | Nguồn hoặc giả định`, sau đó là 3-5 dòng kết luận cho CFO.

### Task C: Readout sau thử nghiệm hoặc chiến dịch
**Cần có:** baseline trước, thiết kế nhóm đối chứng, dữ liệu kết quả.

1. Đi qua checklist readout ở mục 8 (PSTKB 3.6).
2. Gán kết quả theo khung E2E 3 bước (BIDV).
3. Kiểm các bẫy ở mục 7: conversion đặt sai, click-through và view-through, cửa sổ đo, nhóm tự chọn.

**Đầu ra:**
```
Kết luận 1 câu: tăng/giảm bao nhiêu so nhóm đối chứng, có ý nghĩa thống kê không
| Chỉ số | Nhóm test | Nhóm đối chứng | Chênh | Độ tin cậy |
Giới hạn của kết quả: ...   Đề xuất: scale | sửa | dừng
```

## Quy tắc dùng benchmark
- Luôn đưa khoảng, dùng mức thận trọng, trình khoảng ngành trước. (PSTKB 2.6)
- Benchmark là tổng hợp ngành từ tài liệu nội bộ vendor, chỉ chứng minh cơ hội tồn tại, không chứng minh năng lực. Dự phóng chỉ đáng tin khi neo vào bằng chứng. (PSTKB 3.6)
- Đặt mục tiêu theo baseline thật; báo cáo định kỳ dùng số thật của doanh nghiệp, không dùng benchmark. (PSTKB 5.1)
- Đặt ROI phi thực tế là nguyên nhân hàng đầu khiến dự án thất bại năm đầu. (PSTKB Part II Summary)
- Chỉ số cấp board là kích hoạt, cross-hold, tái tục, D30; không phải open hay CTR. (PSTKB Part I Summary)
- Số trong file khách (MBS, BIDV, Sacombank, NCB, DAFC) là ví dụ cách đọc, không làm benchmark.

## 1. Ví điện tử, thanh toán, BNPL (PSTKB 6.2 trừ khi ghi khác)
| Chỉ số | Định nghĩa | Ngành | Top quartile |
|---|---|---|---|
| Giữ chân D30 | % người mới còn ≥ 1 giao dịch ở ngày 30 | 25-35% | 55-70% (super-app) |
| FTT | Giờ từ đăng ký tới nạp/giao dịch đầu | 28-48 giờ | < 6 giờ |
| T2T | Ngày giữa giao dịch 1 và 2 | 8-14 ngày | < 3 ngày |
| Hoàn tất eKYC | % đăng ký định danh thành công | 55-65% (SEA, chụp camera) | > 82% |
| Kích hoạt BNPL | % người đủ điều kiện kích hoạt hạn mức | 18-28% không có journey | 40-50% có journey |
| Trả nợ BNPL đúng hạn | % kỳ trả đúng hoặc trước hạn; đo `bnpl_repayment_completed` so `bnpl_payment_overdue` | 78-85% | > 92% |
| Tần suất giao dịch | Giao dịch/người active/tháng | 4-8 | > 15 |
| Độ phủ danh mục merchant | % active giao dịch ở ≥ 3 nhóm | 25-35% | > 55% |
| Gỡ app 30 ngày | % người mới gỡ | 35-45% | < 15% |
| Dùng hạn mức | % hạn mức đã dùng | 30-50% | 55-70% |
| CAC digital | Chi phí có một khách | USD 25-80 | Neobank < USD 20 |

Trigger upsell BNPL: dùng dưới 30% hạn mức trong 60+ ngày. (PSTKB 6.2)

**Hai bảng trong cùng bộ cho dải khác nhau.** Đây là các nguồn tham khảo để đặt baseline của mình vào bối cảnh; trình cả hai dải, không dùng để chấm số nào đúng hay sai:

| Chỉ số | PSTKB 6.2 | PSTKB 2.6 (không automation / có automation / top) |
|---|---|---|
| FTT | 28-48 giờ; top < 6 giờ | 72-96 giờ / 24-48 giờ / < 12 giờ |
| Hoàn tất eKYC | 55-65%; top > 82% | 55-70% / 72-82% / 85-92% |
| Kích hoạt 30 ngày (ngân hàng) | 35-55%; top 65-75% | 35-50% / 55-70% / 75-85% |

Các số khác cùng chủ đề: FTT top < 12 giờ, trung bình 3-7 ngày; T2T < 48 giờ là thói quen, > 7 ngày là rơi; bỏ eKYC 35-45% (PSTKB 1.4). Gần 40% người dùng ở một số thị trường SEA bỏ eKYC trước khi xong (PSTKB 6.5).

## 2. Ngân hàng bán lẻ và số (PSTKB 6.2)
| Chỉ số | Ngành | Top quartile |
|---|---|---|
| Kích hoạt 30 ngày | 35-55% | 65-75% |
| MAU / đăng ký số | 45-65%; DAU 8-15% MAU | DAU/MAU > 25% (neobank) |
| Sản phẩm/khách | 2,3 | 4,1 |
| Chuyển đổi đăng ký thẻ tín dụng | 3-8% cả phễu số | 15-22% có retargeting |
| Tỷ trọng giao dịch kênh số | 50-65% | > 80% |
| Churn/quý | 2-5% | < 1,5% |
| NPS | 28-42 | > 60 |
| Trả góp đúng hạn (EMI) | 82-90% | > 95% |
| Phễu giải ngân khoản vay | 8-15% | 20-30% |

## 3. Bảo hiểm và chứng khoán (rút gọn, PSTKB 6.2)
- Bảo hiểm: tái tục 65-72% → 82-88%; thu phí đúng hạn 86-92% → > 96%; báo giá thành hợp đồng 5-12% (trực tiếp), 22-35% (đại lý hỗ trợ); mất hiệu lực 8-14% → < 4%; NPS sau bồi thường 25-38 → > 55.
- Chứng khoán: lệnh đầu trong 30 ngày 25-40% → 55-65%; ngủ đông 90 ngày 35-50% → < 20%; active trader 18-28% → > 40%.

## 4. Benchmark kênh (PSTKB 2.6)
| Kênh | Chung | Cá nhân hoá | Ghi chú |
|---|---|---|---|
| Email marketing | Open 18-24% | 28-35% | Giáo dục tài chính thắng đẩy sản phẩm; tránh "Vay ngay" |
| App Push | CTR 2-4% | 6-12%; tối ưu giờ gửi 10-18% | Trần tần suất xem file kênh |
| Web Push | CTR 1-3% | 4-8% | Không xin opt-in ở lần ghé đầu |
| In-app | Tương tác 5-8% | 10-18% | |
| On-site | Banner 1-2% | Overlay 5-12% | |

## 5. Hiệu quả kỳ vọng từ automation (PSTKB 2.6)
| Hạng mục | Khoảng |
|---|---|
| Cứu form bỏ dở | 8-15% người bỏ dở được cứu (so 0-3% nếu không làm) |
| Cross-sell | 8-12% → 18-28% có CEP |
| Win-back | Giảm churn 15-25% |
| Tái tục bảo hiểm | +12-20% |
| Thời gian tới chiến dịch đầu | 6-8 tuần |

Mọi uplift phải chứng minh bằng nhóm đối chứng trên KPI kinh doanh chính (PSTKB 5.1). Thiết kế holdout dùng skill `data-analytics`.

## 6. Ngưỡng sức khoẻ journey (PSTKB 5.5)
- Tỷ lệ thoát > 30%; delivery < 80% (Email/SMS) hoặc < 60% (Push) là journey xuống cấp.
- Lượt gửi giảm > 20% so tháng trước, 2 tháng liền: Amber.
- 60+ ngày không có use case mới: bão hoà.
- ROI không rõ ở tháng 6 là rủi ro số 1; can thiệp bằng nhóm đối chứng, dashboard ROI tháng, nối KPI kinh doanh.

## 7. Bẫy đo lường gặp thực tế
- Khoảng 40% chiến dịch đặt Conversion sai, chưa chuẩn đặt tên; event Purchase = 0 trên App Push là tracking hỏng. (MBS update)
- Dashboard chỉ có reach → click → transaction là "activity-driven, not business-driven"; phải trả lời doanh thu, dư nợ, user mới theo campaign, journey, use case. (MBS update)
- Theo dõi phân bổ chiến dịch theo stage mỗi quý; stage bị bỏ trống (vd Reactivation = 0) hoặc onboarding giảm là rủi ro pipeline quý sau. Ví dụ Sacombank game: khoảng 90% campaign ở Awareness, Retention chỉ 3. (MBS update, báo cáo Game Xây nhà)
- Tách click-through và view-through conversion; đối chiếu định nghĩa event và cách tính hai loại này với dữ liệu nội bộ. (BIDV, báo cáo Game Xây nhà)
- Đặt cửa sổ đo theo độ sâu hành vi: ví dụ push → đăng nhập game trung bình ~23 giờ, push → nâng cấp nhà trung bình ~2 ngày. (báo cáo Game Xây nhà)
- So người tham gia với người không tham gia (vd Gamer vs Non-game) là nhóm tự chọn, chỉ là tương quan, không phải uplift. (suy luận phương pháp từ báo cáo Game Xây nhà; cần nhóm đối chứng ngẫu nhiên)

## 8. Readout và business case
Readout phải có baseline trước, timeline thực tế, thiết kế nhóm đối chứng và cỡ mẫu, kênh và tần suất, kết quả có bối cảnh thống kê, hiệu quả duy trì chứ không chỉ đỉnh tuần đầu. (PSTKB 3.6)

Khung đánh giá hiệu quả E2E (BIDV): (1) xác định giao dịch được tính là do chiến dịch đóng góp, (2) đối chiếu doanh thu với dữ liệu nội bộ, (3) ra doanh thu và ROI. Chỉ số: user conversion rate (user có giao dịch / user được tương tác, theo nhóm chiến dịch hoặc theo sản phẩm), thu nhập thuần tháng T trừ T-1, uplift quy mô chuyển đổi sản phẩm.

Công thức ước lượng business case theo use case (DAFC, phương pháp): tệp (đếm trong CRM) × số lượt gửi/tháng × CTR × CR online, cộng CR offline khớp email/SĐT trong T+30, × giá trị đơn → doanh thu; cộng tiết kiệm chi phí vận hành; ROI = (doanh thu + tiết kiệm) / chi phí. Bản gốc có ô `#REF!`, kiểm công thức trước khi trình.

Ngôn ngữ theo người nghe (PSTKB 5.6):
- CFO: Efficiency Ratio (chi phí hoạt động/doanh thu, ngân hàng quản trị tốt 50-60%); cứu eKYC và form để thu hồi CAC đã chi; nén FTT; kéo dài LTV (giảm churn 15-25% so nhóm đối chứng sạch); giảm tải tổng đài. Neo vào unit economics, không vào yếu tố vĩ mô marketing không kiểm soát.
- CMO: DAU/MAU, contribution margin chiến dịch so nhóm đối chứng, tốc độ ra chiến dịch.
- CTO: TCO, nợ kỹ thuật (20-40% ngân sách IT), sai lệch dữ liệu gần 0.

Glossary 6.5: neobank Efficiency Ratio 35-50%, ngân hàng truyền thống 55-65%.

## Nguồn
- PSTKB 1.4, 2.6, 3.6, 5.1, 5.5, 5.6, 6.2, 6.5, Part I và Part II Summary
- MBS Project update; BIDV Business Review Q1.2026; báo cáo tổng kết Game Xây nhà (Woay x Sacombank); DAFC business case
