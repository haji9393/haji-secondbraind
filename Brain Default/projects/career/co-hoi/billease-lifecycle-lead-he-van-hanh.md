---
type: project-note
status: draft
tags: [career, billease, lifecycle, bnpl, philippines]
created: 2026-12-05
updated: 2026-12-05
source:
  - JD Lifecycle Lead: https://billease.careers-page.com/jobs/3c2d1bff-3227-40dd-9523-0c58703921bb (đọc lại 05/12/2026)
  - "attachments/teams/tm_80932bb02f9e54af/Lifecycle Lead_ take-home (candidate) (1) (1) (1) (1).txt"
  - Bài nộp 25/11/2026: Hoang Thi Ngoc Phuong _ Lifecycle Lead take-home.pdf
  - skills/haji-career/references/haji-cv-evidence-bank.md (E3, E4, E5, E7, E8)
---

# BillEase Lifecycle Lead: hệ vận hành giả định khi Haji nhận việc

Tài liệu này giả định Haji đã nhận vai Lifecycle Lead ở BillEase (BNPL và tín dụng tiêu dùng, Philippines). Mục tiêu là biến JD, 5 bài take-home và kinh nghiệm Martech/CS của Haji thành một dự án có metric, quy trình, cổng kiểm và lịch 90 ngày. Mọi chi tiết nội bộ BillEase (stack, số liệu, cơ cấu đội) đều **chưa biết, cần xác minh** khi vào làm.

## 1. JD thật sự chấm điều gì

Câu một dòng của JD: sở hữu **repeat business** và **mức dùng sản phẩm thứ hai, trước hết là card và banking**, cho khách đã có hạn mức BillEase.

| Trách nhiệm trong JD | Ý nghĩa vận hành | Bài take-home kiểm tra |
|---|---|---|
| The repeat-business number (cross-sell, win-back, never-transacted, limit utilization, credit line) | Sở hữu một con số doanh thu, không chỉ báo cáo | Bài 1, Bài 4 |
| Card and banking adoption (activate, dùng tuần đầu, dùng tiếp) | Phễu "có thẻ" sang "dùng hằng tuần"; tách lỗi thông điệp khỏi lỗi app | Bài 5 |
| Quality of customer comms | Mọi push, SMS, email, in-app qua tay Lifecycle Lead; có quyền dừng send | Bài 5 |
| Revenue growth, làm cùng Risk | Chấm theo doanh thu tăng thêm; Risk cùng quyết ai được đẩy, ai giữ lại | Bài 4 |
| Campaign strategy | Quyết audience, offer, message, lịch wave; Campaign Ops chạy | Bài 5 |
| Experiments | Control, readout date, decision rule viết TRƯỚC khi launch | Bài 3, Bài 4 |
| Briefs and specs | Brief cho AI, Campaign Ops, Design, Product/Eng | Toàn bộ |
| Data judgement, AI hằng ngày | Đọc SQL, cohort definition, biết khi nào con số không thể đúng | Bài 2 |

Điểm phải bù khi vào làm (JD ghi nice to have): credit risk literacy (PD, FPD, vintage curve, limit strategy), copy Taglish, thị trường Philippines. Risk là gap thật trong kho dữ kiện, không claim.

## 2. Năm bài tập là năm việc lặp lại hằng tuần

| Bài | Việc lặp lại khi làm thật | Bài học rút ra (kèm điểm Haji tự sửa) |
|---|---|---|
| 1. Loans giảm 12% | **Weekly Business Review** theo cây driver: số ngày x đơn/ngày x tỷ lệ duyệt, tách theo kênh | Phân rã có thứ tự; đảo thứ tự để kiểm độ vững (approval 49% lên 56%, vẫn đứng đầu). Muốn biết VÌ SAO phải hỏi Risk về chính sách, cơ cấu hồ sơ, định nghĩa approval và disbursement |
| 2. SQL của AI | **Cổng kiểm dữ liệu** trước khi số vào báo cáo | Lỗi ngày (so `=` với timestamp ra NULL), join nhân dòng (ra 540), quy tắc giá thứ hai, hàng trả. Đáp án 270. Kiểm bằng tính tay từng giao dịch |
| 3. Push có hại không | **Readout thử nghiệm** theo phân nhóm ngẫu nhiên (intention-to-treat) | So nhóm gửi với control (₱700 vs ₱650, +₱50/khách, +₱2,25tr). Không dùng so trước sau, không dùng "người mở chi gấp 3" để chọn đối tượng |
| 4. SMS cross-sell | **Readout theo phân khúc** và thiết kế holdout | Mỗi tầng +1 điểm %, cộng 785 khoản vay và ₱2,215tr. Gộp chung bị Simpson's paradox vì cơ cấu control lệch. Sửa: không chia 10% đồng loạt, tính cỡ holdout theo tỷ lệ nền và MDE |
| 5. Đợt kích hoạt thẻ | **Cổng kiểm comms và lịch gửi** trước giờ G | Link staging, ưu đãi 0% chưa xác minh, trùng lịch Cash Loan, không có điều kiện thoát khi đã kích hoạt, nhóm control phải loại khỏi mọi điểm chạm đang đo |

## 3. Kinh nghiệm Martech/CS của Haji ánh xạ vào vai

| Năng lực BillEase cần | Bằng chứng đã có (kho dữ kiện) | Dùng vào đâu ở BillEase |
|---|---|---|
| Adoption sản phẩm thứ hai | TP Bank: nhóm onboarding có cross-sell có tỷ lệ dùng từ 2 sản phẩm số trở lên cao hơn 68% so với nhóm mở thẻ thông thường (E3, E5) | Hành trình card activation và banking cross-sell |
| Phân khúc và gamification giao dịch | Sacombank: phân khúc 4 tầng trên hơn 350.000 bản ghi, gắn QR vào thử thách, MAU +35% so với giai đoạn trước (E3) | Thúc giao dịch QR Ph đầu tiên sau kích hoạt |
| Đo tăng thêm bằng holdout | Baseline và holdout, đọc theo phễu và cohort hằng tuần (E3, E7) | Chuẩn thử nghiệm mục 6 |
| Dashboard theo vòng đời | MBS: CEO dashboard 5 giai đoạn x 7 dòng sản phẩm, CEO dùng để reset KPI (E4) | Lifecycle scorecard mục 4 |
| Chuẩn dữ liệu và event | Bamboo Airways: master data framework (schema, naming, event logic), thống nhất data ownership (E4) | Metric dictionary, spec event gửi Product/Eng |
| Nền tảng engagement | Hiểu sâu CleverTap, MoEngage, có làm migration sang Insider (E8) | JD nice to have: MoEngage, Braze, CleverTap |
| Đi qua Security, Audit, Compliance | TP Bank 3-5 vòng security review (E5) | Làm việc với Risk, Compliance ở công ty tín dụng |
| Khung nội dung duyệt sẵn | Pre-approved campaign content framework (Wavemoney, U-money, Unitel) (E5) | Thư viện mẫu tin đã duyệt để Campaign Ops chạy nhanh |
| Điều phối đa chức năng | Kéo Marketing, Product, Tech, Data, Compliance về một mục tiêu doanh thu; PMO, decision log (E4, E8) | Nhịp vận hành và RACI mục 5 |

## 4. Kiến trúc dự án: Lifecycle Operating System

### 4.1 Cây metric

**North star:** doanh thu tăng thêm từ khách hiện hữu, sau chi phí chiến dịch và tổn thất tín dụng dự kiến, đo so với holdout.

Hai nhánh con:

1. **Repeat business**
   - Khách có hạn mức đang hoạt động -> đủ điều kiện (Risk duyệt) -> được tiếp cận -> giao dịch trong 14 ngày -> giao dịch lại trong 30/60 ngày.
   - Theo dõi: limit utilization theo dải, tần suất, giá trị đơn, revenue/khách.
2. **Card và banking adoption**
   - Thẻ phát hành -> đã nhận -> kích hoạt -> giao dịch đầu tiên (QR Ph) trong 7/14 ngày -> dùng ở tuần 4 và tuần 8 -> dùng hằng tuần.
   - Banking: mở -> nạp tiền đầu tiên -> số dư hoặc giao dịch lặp lại (định nghĩa cần chốt với Product).

**Guardrail (bắt buộc đọc cùng mọi readout):** FPD và DPD30 theo vintage, tỷ lệ opt-out, khiếu nại, tần suất chạm/khách/tuần, chi phí kênh.

### 4.2 Phân khúc vận hành (always-on)

| Phân khúc | Mục tiêu | Ghi chú Risk |
|---|---|---|
| Never-transacted (có hạn mức, chưa giao dịch) | Giao dịch đầu tiên | Kiểm vì sao chưa dùng: không biết, không cần, hay kẹt app |
| Active, utilization thấp | Tăng tần suất | Cùng Risk chọn dải được đẩy |
| Lapsed (ngừng giao dịch) | Win-back | Loại nhóm đang nợ quá hạn |
| Card received, not activated | Kích hoạt | Tự thoát khỏi hành trình ngay khi kích hoạt |
| Card activated, chưa giao dịch | QR Ph đầu tiên | Luồng riêng, không gộp với kích hoạt |
| Card active | Dùng hằng tuần, cross-sell banking | Đo theo cohort tuần |
| Limit increase | Dùng hạn mức mới có trách nhiệm | Phối hợp team Cash Loan, tránh trùng lịch |

## 5. Workflow vận hành

### 5.1 Vòng đời một chiến dịch: 7 cổng

| Cổng | Đầu ra bắt buộc | Người duyệt | Rút từ bài |
|---|---|---|---|
| G0 Giả thuyết và sizing | Vấn đề, phân khúc, quy mô, MDE, doanh thu kỳ vọng | Lifecycle Lead | 1 |
| G1 Brief | Audience, offer, message, kênh, control, **readout date, decision rule**, guardrail | Lifecycle Lead, VP Lifecycle | 3, 4 |
| G2 Eligibility | Danh sách được đẩy và bị giữ lại | Risk | 4 |
| G3 Data và query | Định nghĩa cohort tại thời điểm phân nhóm, kiểm query (mục 6.1) | Lifecycle Lead, Data/BI | 2 |
| G4 Comms QA | Checklist mục 6.3, bản Taglish | Lifecycle Lead (quyền dừng) | 5 |
| G5 Lịch và va chạm | Không trùng chiến dịch team khác, giới hạn tần suất, điều kiện thoát | Lifecycle Lead, Campaign Ops, team liên quan | 5 |
| G6 Readout | Đúng ngày đã hẹn, theo phân khúc, có khoảng tin cậy | Lifecycle Lead, Data | 3, 4 |
| G7 Quyết định | Scale, sửa hay dừng; ghi vào decision log và playbook | VP Lifecycle | Toàn bộ |

### 5.2 Nhịp tuần và tháng

- **Thứ Hai: Weekly Business Review.** Cây driver repeat và adoption, so tuần trước và cùng kỳ tháng trước; chỉ ra 1-2 driver lệch nhất (cách làm Bài 1).
- **Thứ Ba: Brief và thiết kế.** Brief cho Campaign Ops, Design; spec event cho Product nếu thiếu dữ liệu.
- **Thứ Tư - Thứ Năm: Cổng G3 đến G5** cho các wave tuần sau.
- **Thứ Sáu: Readout** các thử nghiệm đến hạn, cập nhật decision log.
- **Hằng tháng:** review với Risk (guardrail theo vintage, danh sách eligibility), lịch wave tháng sau, rà global holdout.

### 5.3 RACI rút gọn

| Việc | Lifecycle Lead | Campaign Ops | Design | Product/Eng | Risk | Data/BI |
|---|---|---|---|---|---|---|
| Chiến lược, audience, offer | A/R | C | I | C | C | C |
| Eligibility | R | I | | | A | C |
| Sản xuất nội dung | A | R | R | | | |
| Gửi và lịch | A | R | | | | |
| Lỗi trong app | C | | C | A/R | | |
| Định nghĩa metric, query | A | | | C | C | R |
| Readout | A/R | | | | C | R |

## 6. Bộ chuẩn kiểm (phần audit Haji tự làm)

### 6.1 Kiểm query và cohort (từ Bài 2)

1. **Ngày và giờ:** lọc theo khoảng `>= ngày AND < ngày+1`, đúng múi giờ Philippines (UTC+8).
2. **Join nhân dòng:** đếm số dòng trước và sau join; bảng tra phải duy nhất theo khoá.
3. **Trùng lặp:** giao dịch lặp, bản ghi gửi lại.
4. **Hoàn, hủy, đảo:** quyết định tính gộp hay tách, ghi rõ.
5. **Thiếu dữ liệu:** đếm dòng NULL, đánh dấu tổng là chưa đầy đủ thay vì im lặng bỏ.
6. **Cohort:** điều kiện chọn khách phải đo TRƯỚC thời điểm phân nhóm; không lọc theo hành vi sau gửi (lỗi "người mở" ở Bài 3).
7. **Đối chiếu:** tổng phải khớp nguồn tài chính hoặc báo cáo chuẩn trong biên độ đã thỏa thuận.
8. **Kiểm hợp lý:** con số có thể đúng không (tỷ lệ > 100%, doanh thu/khách vượt hạn mức, tăng đột biến không có sự kiện).

### 6.2 Chuẩn thử nghiệm (từ Bài 3, 4)

- Đo theo nhóm được phân, không theo nhóm phản hồi.
- Holdout tính theo từng phân khúc. Công thức nhanh (alpha 5%, power 80%, hai nhóm bằng nhau): **n mỗi nhóm ≈ 16 x p x (1 - p) / MDE²**.
  - Ví dụ từ Bài 4: Low limit, p = 3%, muốn phát hiện +1 điểm % cần khoảng **4.700 khách mỗi nhóm**, control thực tế chỉ 2.000.
  - High limit, p = 14%, cần khoảng **19.300 mỗi nhóm**, control thực tế 3.000. Nghĩa là High cần holdout LỚN hơn, không nhỏ hơn. Khi nhóm không cân, công thức phải điều chỉnh; con số trên chỉ để định hướng.
- Ghi trước: readout date, decision rule, mức tăng tối thiểu đáng hành động, guardrail.
- Biết khi nào quá sớm để đọc: chưa đủ cỡ mẫu, chưa qua chu kỳ trả nợ đầu tiên với các chỉ số Risk.
- Giữ một global holdout nhỏ để đo hiệu ứng cộng dồn của toàn bộ chương trình lifecycle.
- Doanh thu tăng thêm phải trừ chi phí kênh và tổn thất dự kiến trước khi gọi là thắng.

### 6.3 Checklist comms (từ Bài 5)

- Link production, deep link mở đúng màn hình, đã bấm thử trên máy thật.
- Ưu đãi đúng điều khoản, Legal/Product xác nhận.
- Biến cá nhân hóa có giá trị dự phòng.
- Thông điệp đúng mục tiêu của phân khúc (không chèn promo bills vào đợt kích hoạt).
- Một mục tiêu, một CTA rõ; tiêu đề không la hét.
- Taglish tự nhiên, đúng giọng thương hiệu, trong giới hạn ký tự.
- Không xung đột với chiến dịch team khác cùng ngày; giới hạn tần suất.
- Điều kiện thoát: dừng nhắc ngay khi khách đã làm hành động.
- Control loại khỏi mọi điểm chạm thuộc hành trình đang đo.
- An toàn: không yêu cầu nhập PIN qua link (chống lừa đảo).

### 6.4 Quy tắc dùng AI

- AI dùng cho: nháp brief, nháp query, biến thể copy Taglish, tóm tắt readout.
- Người kiểm: tính tay một mẫu nhỏ, chạy query trên bộ dữ liệu thử có ca biên (giá trùng, thiếu giá, hàng trả, giao dịch 23:59:59).
- Lưu prompt kèm kết quả vào decision log để người khác dựng lại được.

## 7. Lộ trình 90 ngày

| Giai đoạn | Việc chính | Đầu ra |
|---|---|---|
| Ngày 1-30: Hiểu và kiểm | Đọc định nghĩa metric, kiểm lại 3 báo cáo đang dùng theo mục 6.1; phỏng vấn Risk, Product, Campaign Ops; rà toàn bộ hành trình đang chạy; vẽ phễu card và repeat với số thật | Metric dictionary, bản đồ hành trình, danh sách 5 điểm nghẽn lớn nhất có số |
| Ngày 31-60: Chuẩn hóa và thử | Áp 7 cổng cho mọi chiến dịch mới; dựng scorecard tuần; chạy 2-3 thử nghiệm ưu tiên | Scorecard, decision log, readout đầu tiên đúng hạn |
| Ngày 61-90: Nhân rộng | Đưa phương án thắng vào always-on; thư viện mẫu tin đã duyệt; kế hoạch quý với VP và Risk | Kế hoạch quý có doanh thu tăng thêm mục tiêu và guardrail |

## 8. Backlog thử nghiệm đầu tiên (giả thuyết, cần dữ liệu thật để xếp hạng)

1. **Card activation:** sửa hành trình theo Bài 5 (một mục tiêu, thoát khi kích hoạt, Taglish), đo tỷ lệ kích hoạt 7 ngày so với holdout.
2. **QR Ph đầu tiên:** luồng riêng sau kích hoạt, thử thách giao dịch nhỏ kiểu Sacombank.
3. **Never-transacted:** chẩn đoán lý do trước, rồi thử offer giao dịch đầu tiên với nhóm Risk duyệt.
4. **Lapsed win-back:** tách theo thời gian ngừng và lịch sử trả nợ.
5. **Banking cross-sell:** gợi ý tại khoảnh khắc liên quan (sau giao dịch thẻ, khi nhận tiền), học từ TP Bank.

## 9. Cần xác minh khi vào làm

- Stack engagement và nguồn dữ liệu BillEase đang dùng.
- Định nghĩa chính thức của repeat, active, adoption.
- Khung Risk: ai duyệt eligibility, guardrail nào đang áp.
- Quy định Philippines về tin nhắn marketing và đồng thuận (cần đọc với Compliance, chưa tra trong tài liệu này).

## 10. Dùng trong phỏng vấn vòng 2

Câu "Bạn sẽ làm gì trong 90 ngày đầu?" trả lời theo mục 7. Câu "Bạn audit dữ liệu thế nào?" trả lời theo mục 6.1 kèm ví dụ Bài 2. Câu "Holdout bao nhiêu là đủ?" dùng ví dụ cỡ mẫu ở mục 6.2, đây cũng là cách sửa đề xuất 10% trong bài đã nộp.
