# Lifecycle strategy: từ mục tiêu kinh doanh ra kịch bản chạy được

Khung Haji dạy và triển khai cho khối ngân hàng, chứng khoán, ví điện tử khi làm ở Insider. Dùng khi phải biến một mục tiêu (tăng giao dịch, tăng số dư, giảm ngủ đông, cross-sell) thành hệ kịch bản CRM tự động có đo lường.

Nguyên tắc gốc: "80% team nhận brief rồi nghĩ campaign; cần hiểu business rồi thiết kế hệ kích hoạt hành vi" (MBS Training). Ba nguyên tắc vận hành: đúng thời điểm hơn nhiều lượt gửi; trigger theo hành vi hơn batch; giá trị trước, tính năng sau (MBS update).

## Cách xử lý task với file này

**Task: Từ một mục tiêu kinh doanh ra hệ kịch bản lifecycle** (ví dụ: tăng kích hoạt BNPL 30 ngày, giảm ngủ đông, tăng giao dịch lặp).

**Cần có:** mục tiêu có số và hạn, sản phẩm, thị trường, event đang track, kênh đang có. Thiếu mục tiêu có số thì hỏi lại trước khi làm. Thiếu phần khác thì ghi giả định và làm tiếp.

1. Viết câu lệnh kế hoạch (mục 1).
2. ROAD-R: mục tiêu đó cần hành vi nào, hành vi ấy thuộc stage nào (mục 2, mục 4).
3. ROAD-O: tách 2-3 tệp, ghi rào cản và volume của từng tệp. Chưa đếm được thì ghi "chưa đếm".
4. PSAT cho từng tệp (mục 3). Mỗi Treatment đủ 4 ý. Rà lại bằng danh sách lỗi "Thực trạng".
5. Xếp từng treatment vào ma trận khả thi (mục 5), giữ ít nhất 1 quick win.
6. Use case được chọn: viết đặc tả theo mẫu ở mục 8.
7. Chuyển tiếp: đặt KPI ở `kpi-benchmark-bfsi`, duyệt kênh và luật ở `kenh-tan-suat-compliance-bfsi`.

**Đầu ra:**
```
Câu lệnh: To ... by ... to ... at ...
Chẩn đoán: | Tệp | Hành vi thiếu | Stage | Rào cản | Volume (nguồn) |
PSAT: | Tệp | Persona | Stage | Activity (tín hiệu) | Kênh | Thời điểm | Thông điệp | Hành vi mục tiêu |
Khả thi: | Use case | Ô | Thiếu gì | Cần ai | Dự kiến |
Đặc tả bàn giao: bảng theo mục 8
Giả định và câu hỏi mở: ...
```

## 1. Câu lệnh kế hoạch (MBS Training)
> **To** [làm gì, có số] **by** [cách nào, dữ liệu gì] **to** [tệp nào] **at** [kênh nào]

Ví dụ: tăng giao dịch tiết kiệm bằng lịch sử giao dịch, offer cá nhân hoá cho nhóm Affluent trên app. Mục tiêu nào chưa có chỉ số và thời hạn thì chưa phải mục tiêu.

## 2. ROAD: chẩn đoán trước khi thiết kế (MBS Training)
| Bước | Câu hỏi |
|---|---|
| **R** Root problem | Mục tiêu là bao nhiêu? Vấn đề kinh doanh thật là gì? Khách thiếu hành vi nào? Thuộc stage nào: acquisition, activation, retention, monetization? |
| **O** Owner & gap | Tệp cụ thể nào? Hành vi nào thiếu hoặc đứt? Rào cản là thiếu thông tin, sợ rủi ro hay thiếu động lực? Tệp con nào có rào cản khác? |
| **A** Action design | PSAT (mục 3) |
| **D** Do-ability | Data và segment có chưa? Event đã track chưa? Cần IT, Data, Product, Legal phối hợp gì? Quick win song song là gì? |

Một bài toán thường có 2-3 tệp với rào cản khác nhau. Mọi bài toán có ít nhất một quick win.

## 3. PSAT: thiết kế kịch bản (MBS Training, NCB workshop)
| Thành phần | Câu hỏi dẫn (NCB) |
|---|---|
| **P** Persona | Data readiness: nguồn dữ liệu, trường nào, đếm được volume từng persona chưa? |
| **S** Stage | Khách đang ở stage nào? |
| **A** Activity | Tại thời điểm đó khách đang làm gì (tín hiệu hành vi lượng hoá, kể cả tín hiệu âm như 30 ngày không mở app)? |
| **T** Treatment | Thông điệp/kịch bản nào chuyển khách sang stage mới? Mỗi treatment trả lời đủ 4 ý: kênh, thời điểm, thông điệp cốt lõi, hành vi mục tiêu |

Công thức: **Context + Intent + Timing → Best Next Experience**. Khác cá nhân hoá truyền thống: 1:1 thay segment; context/intent/timing thay dữ liệu tĩnh; điều phối cả hành trình thay vì theo kênh. (MBS Training)

### 3 tiêu chí persona thực chiến (MBS Training)
1. Dữ liệu thu được và đủ dày: hành vi xem web track 100% thì dùng được; "có con" 5% không có cơ chế thu thì chưa.
2. Đủ lớn: biết persona phủ bao nhiêu % tệp.
3. Có nguồn lực làm chiến lược riêng cho persona đó.

Persona tài chính thường lấy từ core bank theo 3 trục: mức tài chính (Mass, Mass Affluent, Affluent), nhân khẩu (Gen Z, Millennials, Mid-lifer, Retiree), thói quen (Loanee, Selective, Prudent, Purchasing). (MBS Training)

### Lỗi "Thực trạng" cần tránh (NCB workshop)
- Persona chung chung, gom 1-2 nhóm.
- Chuẩn bị dữ liệu (tổng khách, tuổi, khu vực) không gắn với mục tiêu.
- Stage chỉ có "mới / hiện hữu / VIP".
- Activity dừng ở "gửi SMS remind".
- Một thông điệp cho mọi người, gửi trùng, lỡ thời điểm vàng.

## 4. Lượng hoá stage bằng hành vi (MBS Training)
| Stage | Tên | Ví dụ tiêu chí |
|---|---|---|
| 1 Acquisition | Khách ghé thăm | Lần đầu vào web/app |
| 2 Activation | Khách mới | Xem sản phẩm x lần |
| 3 Retention | Khách tích cực | Thanh toán thành công |
| 4 Monetization | Thường xuyên | X1 giao dịch / Y1 tiền / Z1 ngày |
| 5 Trung thành | | X2 / Y2 / Z2 |
| 6 Win-back | Im lặng | Không quay lại X ngày |
| 7 Rời bỏ | | |

Luồng: S1 → kiểm điều kiện đầu vào → T1 → kiểm điều kiện → T1.1 → điều kiện chuyển stage. Mỗi nhánh có điều kiện thoát khi khách đã làm hành vi mong muốn.

### Ví dụ tiết kiệm online (NCB workshop, số chỉ tham khảo)
- Tệp: A gửi quầy chưa online; B CASA lớn nằm im; C gửi kỳ hạn ngắn lặp lại; D chuyển tiền lớn sang ngân hàng khác; E đáo hạn rút không tái tục.
- Tín hiệu: CASA > X giữ > Y ngày; kỳ hạn 1-3 tháng ≥ 3 lần; T-7/T-3/T-1 đáo hạn; rút > 80% không mở sổ mới trong 7 ngày; xem mô phỏng lãi rồi thoát.
- Journey mẫu: B1 push/SMS cá nhân hoá → B2 in-app deeplink 1-2 thao tác → B3 sau 7 ngày chưa mở: email so sánh/mô phỏng → B4 sau chuyển đổi upsell.
- Kênh theo nhóm: digital-first (Gen Z) app + gamification; hybrid; ưa offline thì chi nhánh + SMS.

## 5. Ma trận khả thi (MBS Training)
| Mức | Điều kiện | Ví dụ |
|---|---|---|
| Quick win | Sẵn data, content, 1 kênh, không cần IT/Product | Push khách có tiền chưa giao dịch 7 ngày |
| Chuẩn bị 2-4 tuần | Thiếu content/logic segment, cần A/B | In-app cashback theo loại cổ phiếu |
| Phối hợp 1-3 tháng | Thiếu tracking, cần data core/CRM, API, predictive | Journey khi danh mục lỗ > 10% |
| Không khả thi | Data > 6 tháng, roadmap dài, ROI không xứng, **xung đột quy định pháp lý tài chính** | AI khuyến nghị cổ phiếu theo khẩu vị rủi ro (cần regulatory review) |

Ô "xung đột pháp lý" chỉ xác định được sau bước kiểm luật nước sở tại ([kenh-tan-suat-compliance-bfsi.md](skills/marketing-strategy/references/kenh-tan-suat-compliance-bfsi.md) mục 6).

## 6. Bốn tầng use case (PSTKB 5.3)
| Tầng | Thời điểm | Bản chất |
|---|---|---|
| 1 Foundation | Năm 1, tháng 1-6 | Bỏ dở (eKYC, form), kích hoạt 30 ngày, ngủ đông cơ bản, ngày lương |
| 2 Growth | Tháng 7-12 | Cross-sell theo sản phẩm đang giữ, win-back 90/180 ngày, hoá đơn |
| 3 Advanced | Năm 2-3 | Call API kiểm điều kiện, life-stage, NPS định tuyến |
| 4 Strategic | Năm 4-5 | Chặn khi cờ gian lận, lead sang RM, gamification dài hạn |

Segment theo độ trưởng thành (PSTKB 5.1): năm 1 rule-based và dynamic (bỏ đơn, mới chưa active, rơi form); năm 2 chia nhỏ theo hành vi thay vì một automation cho cả tệp; năm 3 persona đa chiều, CLV, cascading kênh (kênh chính → kiểm delivered → fallback).

Ưu tiên logic tất định hơn AI hộp đen: luật, event trigger, kiểm API, vì ở BFSI tính giải thích được là bắt buộc. (PSTKB Part V Summary)

Chi tiết use case từng ngành: [bfsi-lifecycle-theo-nganh.md](skills/marketing-strategy/references/bfsi-lifecycle-theo-nganh.md).

## 7. Đánh giá độ trưởng thành (BIDV QBR)
Ma trận 5 trục, mỗi trục 5 mức từ Beginner tới Best-in-class: Segmentation & personalization; Customer journey coverage (< 25%, 25-50%, 50-75%, 75-100%); Channels (1, 2-3, 4-5, 6-7, > 7); Usage of AI; Data strategy & synergy (silo → two-way + báo cáo E2E). Đo độ phủ kịch bản theo stage: Đăng ký & eKYC, Activation, Retention, Reactivation.

## 8. Mẫu đặc tả use case để bàn giao (Sacombank)
Cột: No / Objective / Kịch bản / Mô tả / Sản phẩm / Campaign link / Mục tiêu đo lường (event success) / Phân tập / Điều kiện gửi / Thời điểm gửi / Action / Tiêu đề + Mô tả bản A và B / Len (đếm ký tự) / Deeplink / Hình ảnh (spec) / Trạng thái (Đề xuất → Done) / Ghi chú.

Mẫu hay dùng nhất: "có event start nhưng không có event success sau N phút".

Kiểm dữ liệu trước khi build (Sacombank):
- EPA list: nguồn (Android/iOS/User API), mục đích, tên, nơi set và khi update, ví dụ, kiểu dữ liệu, PIC, bằng chứng, "Validated by", trạng thái Success/Failed/To Do.
- Tên custom attribute: chữ thường, tiếng Anh, ≤ 100 ký tự, không ký tự đặc biệt.
- Đặt tên journey có mã (vd `J_na_GAMI_ONB_Drop_GXN_27Nov25`).
- Kiểm trigger để tránh dùng hành vi quá khứ; khách cần kiểm deeplink từng màn.
- Đặt taxonomy và naming từ ngày 1; event không xoá được, đổi là tạo mới (PSTKB 2.3).

## 9. Vận hành và bài học thực tế
- Điểm tắc (MBS update): duyệt nội dung nội bộ chặn 3/8 kịch bản; đổi chính sách tạo thêm vòng sign-off; data chưa implement dù logic đã chốt. Đề xuất: deadline cứng cho vòng duyệt, SLA approval, working session định nghĩa data requirement.
- Bảng theo dõi kịch bản (MBS update): Use case / Sản phẩm / Owner / Data preparation / Content & Scheme / Trạng thái / Dự kiến live. Báo cáo 1 trang mỗi 1-2 tuần so target kinh doanh.
- Ma trận Product x Funnel để thấy ô trống và blueprint CR cao chưa scale (MBS update).
- Kênh đắt (SMS/ZNS): đừng dùng quá muộn chỉ cho inactive; ưu tiên Active > Push engaged > **Newly silent** > Inactive (MBS update).
- Re-entry (BIDV): luật "theo bám 1 lần", vào lại sớm nhất sau 30 ngày, khó nâng awareness; App Push click giảm dần qua các lần gửi còn In-app giữ ổn định, nên ưu tiên In-app cho nhóm chưa convert từ journey trước.
- Phối hợp 3 bên (BIDV): PIC kinh doanh ưu tiên use case, PIC martech duyệt kịch bản trước go-live; báo cáo tháng; họp tuần audit lỗi cài đặt. Data tracking cần planning trước 1-2 quý để vào sprint của team data.
- Phân bổ stage (báo cáo Game Xây nhà): Awareness CTR cao CR thấp; Retention CTR cao nhất; Reactivation CTR thấp nhưng CR cao nhất. Đừng dồn chiến dịch vào Awareness.
- Đổi nền tảng: chạy song song bắt buộc, đối soát dữ liệu migrate trước khi bắn, không để khách mất hoặc trùng tin (PSTKB 3.7, 3.9).

Ngưỡng sức khoẻ journey và đo ROI: [kpi-benchmark-bfsi.md](skills/marketing-strategy/references/kpi-benchmark-bfsi.md) mục 6-8. Holdout dùng skill `data-analytics`.

## Nguồn
- `Insider x MBS - Training Series 2026 - Ss 1` và MBS Project update
- `Insider x NCB - Bài tập thực hành Workshop 2026.xlsx`
- `[Shared] Insider x Sacombank - Marketing Automation use case.xlsx`; BIDV Business Review Q1.2026; báo cáo tổng kết Game Xây nhà
- PSTKB 2.3, 3.7, 3.9, 5.1, 5.3, Part V Summary
