# Kênh, tần suất và tuân thủ trong CRM tài chính

Dùng trước khi duyệt một journey hoặc một lượt gửi cho khách hàng tài chính. Mọi mức số ở đây lấy từ nguồn ghi cuối mỗi dòng. Ví dụ quy định trong playbook là **Việt Nam và các thị trường có trong tài liệu nguồn**. Đem sang thị trường khác (Philippines...) thì phải chạy bước kiểm luật nước sở tại ở mục 6 trước go-live.

## Cách xử lý task với file này

### Task A: Duyệt một journey hoặc một lượt gửi trước go-live
**Cần có:** đặc tả journey (tệp, trigger, kênh, nội dung, thời điểm), thị trường, loại tin (giao dịch hay khuyến mại), journey khác đang chạy cùng tệp. Thiếu đặc tả thì hỏi lại; thiếu thị trường thì coi là thị trường khác Việt Nam và chạy bước 5.

1. Phân loại từng tin: giao dịch, dịch vụ hay khuyến mại. Tin khuyến mại đang gộp chung lượt với tin giao dịch thì ghi Không đạt.
2. Đối chiếu từng kênh với bảng mục 2 (nên / không nên).
3. Đi qua luật nội dung tài chính ở mục 3, từng dòng.
4. Kiểm đồng ý theo kênh và theo mục đích (mục 4). Kiểm cờ chặn: gian lận, PEP, AML.
5. Thị trường khác Việt Nam: mọi quy tắc mượn từ playbook phải qua mục 6.
6. Tần suất: chỉ ghi số tin mỗi người nhận từ mọi journey cùng lúc. Có trần đang áp thì so với trần; không có thì ghi số để theo dõi, không chặn.

**Đầu ra:**
```
Kết luận: Duyệt | Duyệt kèm sửa | Chặn
| Hạng mục | Kết quả (Đạt / Không đạt / Chưa rõ) | Căn cứ (mục + nguồn) | Việc sửa |
Câu hỏi gửi Legal/Compliance: ...
Số tin mỗi người nhận/ngày theo kênh (từ mọi journey): ...
```
Chặn khi có ít nhất một dòng Không đạt ở mục 3, 4 hoặc một quy tắc luật chưa được kiểm (mục 6).

### Task B: Quyết định có cần trần tần suất không
**Cần có:** tỷ lệ unsub, opt-out, gỡ app hoặc churn theo kênh và theo tuần hay tháng, kèm số tin mỗi người đã nhận. Không có dữ liệu thì nói thiếu, không đặt trần theo cảm tính.

1. Lập baseline của từng tín hiệu trong giai đoạn bình thường.
2. Xác định có báo động không. Nguồn không cho ngưỡng unsub; ngưỡng báo động do doanh nghiệp đặt theo baseline và phải ghi rõ khi trình.
3. Chưa báo động: không đặt trần, tiếp tục theo dõi.
4. Báo động: tìm nhóm và kênh gây ra (số tin nhận so với tỷ lệ unsub, dùng skill `data-analytics`). Đề xuất trần cho đúng kênh và nhóm đó, so với bảng mức tham khảo ở mục 1, rồi thử bằng nhóm đối chứng trước khi áp cho cả tệp.

**Đầu ra:**
```
| Kênh | Tín hiệu | Baseline | Hiện tại | Báo động? | Nhóm gây ra |
Đề xuất: không đặt trần | đặt trần X cho kênh/nhóm Y (so mức tham khảo: ...)
Cách thử: nhóm đối chứng, thời gian, chỉ số theo dõi
```

## 1. Tần suất: mức tham khảo, chưa phải luật
Trần tần suất thương mại **không áp mặc định**. Chỉ xác định trần khi tín hiệu churn hoặc unsub ở mức báo động (quy ước của Haji, 05/12/2026). Giới hạn do luật đặt ra (giờ liên lạc, DND, đồng ý) là chuyện khác: luôn phải tuân thủ và kiểm ở mục 6.

Mức trong nguồn, dùng để so sánh khi cần đặt trần:

| Kênh | Mức tham khảo | Nơi ghi |
|---|---|---|
| App Push | 2/ngày | PSTKB 2.1, 2.6, 6.3, Part II Summary |
| App Push | 3/ngày | PSTKB 2.5 |
| App Push | 3-5/ngày, chỉ tin cá nhân hoá | PSTKB 5.3 |
| App Push | 5/ngày (kèm 3 email/tuần, 2 SMS/tuần), giai đoạn năm 3 | PSTKB 5.1 |
| SMS | 2-3 tin marketing/tuần | PSTKB 2.5, 5.3 |
| Email | 2-3 email marketing/tuần | PSTKB 2.1, 5.3 |
| Mọi kênh | ≤ 2 tin marketing/kênh/ngày, tính trên mọi journey | PSTKB 6.3 |

Ví dụ thực tế: Sacombank hạ cap push hằng ngày xuống 2 khi nhiều game chạy song song (file use case Sacombank).

Khi tín hiệu báo động và cần đặt trần (quy trình ở đầu file, task B):
- Đặt ở cấp tài khoản, tính trên mọi journey, không để từng chiến dịch tự quyết. (PSTKB 6.3)
- Mức trần lấy từ dữ liệu của chính doanh nghiệp (số tin nhận mỗi người so với tỷ lệ unsub, opt-out, gỡ app). Bảng trên chỉ để so xem mức mình chọn đang cao hay thấp so với tài liệu.

Luôn áp dụng, không phụ thuộc trần: tách tin giao dịch khỏi tin khuyến mại, không gộp chung một lượt. Email giao dịch có tỷ lệ mở 55-75%, đừng trộn khuyến mại vào. (PSTKB 2.1, 6.3)

## 2. Kênh: nên và không nên
| Kênh | Dùng cho | Nên | Không nên |
|---|---|---|---|
| App Push | Xác nhận giao dịch, số dư, nhắc EMI, KYC hết hạn, điểm sắp hết hạn | Cá nhân hoá; cảnh báo số dư chỉ khi khách opt-in; deeplink đúng màn | Gửi 23h-7h (ngoại lệ dịch vụ vay); > 1 push khuyến mại/ngày (mức tham khảo, xem mục 1); nội dung cần tuân thủ (dùng email) |
| Email | Sao kê, chứng từ, giáo dục, so sánh sản phẩm, tái tục | Có bản plain-text; luôn có huỷ đăng ký | Blast; tiêu đề gây hiểu lầm; file đính kèm lớn khi chưa đồng ý; chèn link/CTA ở nơi bị cấm (nguồn nêu ví dụ HK, VN) |
| WhatsApp | Hợp đồng, bồi thường, OTP, biên nhận, thu KYC | Chỉ template đã duyệt; double opt-in; hướng dẫn opt-out ở tin thương mại đầu; hai chiều chỉ cho support | Khuyến mại khi chưa double opt-in; hard sell; gửi hàng loạt không cấu trúc (rủi ro khoá tài khoản); dữ liệu tài chính nhạy cảm trong template |
| SMS/RCS | OTP, xác nhận, cảnh báo gấp, nhắc kỳ trả | ≤ 160 ký tự; kiểm DND/DNC; người đã opt-out chỉ nhận SMS giao dịch | Marketing tới số DND; gửi 21h-8h; URL không phải shortlink thương hiệu; nhiều SMS cho một sự kiện |
| Web Push | Kéo lại người chưa đăng nhập | Xin opt-in sau trang thứ 2 | Xin ngay lần ghé đầu; thay App Push cho khách đã định danh |
| On-site | Cứu đơn bỏ dở, offer theo profile | Thanh tiến độ cho người quay lại; ẩn sản phẩm khách đã có | So sánh đối thủ; giá real-time thiếu miễn trừ; cá nhân hoá dữ liệu nhạy cảm khi chưa đồng ý |
| In-app | Khám phá sản phẩm, giáo dục, game | 1 in-app/phiên | Bật khi khách nhập OTP, chuyển tiền, KYC |
| Call API | Kiểm điều kiện, cập nhật CRM, chuyển lead | Kiểm điều kiện trước khi hiện offer | Thiếu nhánh lỗi; trigger tần suất cao không tính rate limit |

Nguồn bảng: PSTKB 6.3, 2.1, 2.5. Kênh nội địa (LINE, Zalo, KakaoTalk) nối qua Call API (PSTKB 5.1).

Không sao chép chiến lược kênh EU hay LatAm sang APAC; map hành vi kênh địa phương lúc discovery (nguồn ví dụ: VN dùng Web, App Push, SMS; Trung Đông, Brazil dùng WhatsApp). Ở APAC, SMS là kênh chính thức, tin cậy pháp lý cho tin ngân hàng. (PSTKB 2.5)

## 3. Luật nội dung tài chính
- Không chen marketing vào luồng KYC, thanh toán, xác thực mạnh; không overlay chen bước SCA. (PSTKB 2.5, 6.4)
- Không hiện số thẻ đầy đủ, CVV, PIN; xác nhận giao dịch dùng dạng che. (PSTKB 6.4, PCI-DSS)
- Không target PEP. Cờ `aml_risk_band`, `pep_status` lấy từ hệ thống compliance của doanh nghiệp, CRM không tự tạo. (PSTKB 6.4)
- Cảnh báo giao dịch bất thường không đi qua kênh marketing (rủi ro tipping off). (PSTKB 6.4)
- Tài khoản có cờ gian lận: chặn mọi tin khuyến mại, chỉ cho cảnh báo bảo mật đi qua. (PSTKB 2.5)
- Chứng khoán: không lời khuyên đầu tư cá nhân hoá; có miễn trừ; template động qua Legal. (PSTKB 1.3, 1.6)
- Offer tín dụng: chỉ gửi cho người đã qua kiểm điều kiện. Ví dụ quy định: OJK Indonesia yêu cầu đồng ý trước khi chào tín dụng trực tiếp qua SMS và hạn chế quảng bá tín dụng không mời. (PSTKB 6.4)

## 4. Checklist tuân thủ trước khi khởi động
Đây là checklist lượt đầu, **không thay sign-off pháp lý**; mỗi doanh nghiệp tài chính cần review riêng. Phê duyệt bảo mật dữ liệu mất 4-8 tuần, chạy song song từ ngày 1. Câu nào không trả lời được thì escalate trước khi lên kế hoạch tích hợp. (PSTKB 6.4)

| Mảng | Câu hỏi |
|---|---|
| Kiến trúc đồng ý | Đồng ý lưu ở đâu, có những loại nào (marketing, phân tích, profiling), cập nhật lan sang hệ thống khác ra sao? |
| Lưu trú dữ liệu | Có bắt buộc lưu trong nước không, loại dữ liệu nào, cơ quan nào? |
| PII nhạy cảm | Trường nào nhạy cảm (thu nhập, sức khoẻ, điểm tín dụng), có hạn chế dùng để cá nhân hoá không? |
| Giới hạn liên lạc | Kênh và khung giờ được phép, kiểm DND, sản phẩm nào cấm chào qua kênh nào? |
| Chứng nhận bảo mật | Yêu cầu ISO 27001, SOC2, PCI-DSS nào? (nguồn gọi đây là deal blocker số 1) |
| Lưu giữ dữ liệu | Phải giữ event và dữ liệu chiến dịch bao lâu, quy trình xoá? |

Bổ sung từ nguồn:
- Đồng ý tách theo kênh và theo mục đích: ví dụ attribute `gdpr_optin`, `email_optin`, `sms_optin` (DAFC), `push_optin`, `gdpr_optin` (Sacombank); OJK tách đồng ý marketing khỏi đồng ý dịch vụ (PSTKB 6.4).
- Cờ đồng ý riêng khi dùng dữ liệu tài chính để chấm tín dụng. (PSTKB 2.2)
- Xoá hoặc ẩn danh dữ liệu khi khách đóng tài khoản hoặc rút đồng ý. (PSTKB 2.2)
- Hỏi sớm "Ai ký duyệt bảo mật cho martech?". Trong RACI, review tuân thủ do Compliance chịu trách nhiệm và phê duyệt, CISO được hỏi ý kiến. (PSTKB 1.6, 3.2)

## 5. Ví dụ quy định Việt Nam (ngữ cảnh mẫu của playbook)
- Luật Bảo vệ dữ liệu cá nhân: 1.6 ghi Nghị định 13/2023 rồi Luật 91/2025/QH15; 6.4 ghi "hiệu lực 07/2023". Hai mốc này là của hai văn bản khác nhau, khi trích phải ghi đúng văn bản. (PSTKB 1.6, 6.4)
- Đồng ý tường minh, tự nguyện, rút dễ; marketing số cần đồng ý; lưu ở VN hoặc có phê duyệt chuyển ra nước ngoài. (PSTKB 6.4)
- Xử lý trên cloud nước ngoài cần Đánh giá tác động xử lý dữ liệu và Đánh giá tác động chuyển dữ liệu ra nước ngoài. (PSTKB 2.2)
- Truyền thông tài chính theo quy định NHNN. (PSTKB 6.4)
- Kích hoạt kênh: đăng ký brandname SMS với nhà mạng khoảng 1-2 tuần, nhà mạng duyệt tin mẫu, Zalo duyệt template ZNS, tách template quảng cáo và chăm sóc khách hàng; email cần cấu hình DNS. (DAFC timeline)
- Khung giờ gửi khách thực tế đặt: 9:00-20:00 cho reactivation, 7AM-8PM cho game (Sacombank). Đây là lựa chọn của một khách, không phải quy định.

Các thị trường khác có trong nguồn: EU GDPR, Thổ Nhĩ Kỳ KVKK, PDPA Thái và Singapore, DPDP Ấn Độ, Indonesia OJK. (PSTKB 6.4) **Philippines không có trong nguồn.**

## 6. Bước bắt buộc: kiểm luật và chính sách nước sở tại
Áp dụng mỗi khi đưa journey, mẫu hay quy tắc từ playbook sang một thị trường. Cơ sở trong nguồn:
- Mỗi thị trường cần cấu hình compliance riêng (lưu trú dữ liệu, yêu cầu đồng ý) dù dùng lại playbook và mẫu journey. (PSTKB 5.2)
- Map luồng đồng ý và trần tần suất theo quy định địa phương. (PSTKB 3.2)
- Checklist không thay sign-off; privacy sign-off 4-8 tuần. (PSTKB 6.4)
- Thực tế: thay đổi chính sách tạo thêm vòng sign-off kéo dài timeline (MBS update); xung đột quy định pháp lý xếp vào ô "Không khả thi" (MBS training).

Cách làm:
1. Liệt kê mọi quy tắc đang mượn từ playbook: trần tần suất, khung giờ gửi, kênh, cơ chế đồng ý, lưu trú dữ liệu, nội dung chào tín dụng, nhắc nợ, đăng ký sender/template.
2. Với từng quy tắc, tìm văn bản gốc của nước sở tại và ghi: giữ nguyên, phải đổi, hay chưa rõ. Mọi dòng ghi nguồn và ngày kiểm.
3. Dòng "chưa rõ" thành câu hỏi gửi Legal/Compliance của doanh nghiệp. Chưa có trả lời bằng văn bản thì journey không go-live.
4. Lịch: đặt việc này ở tuần đầu, song song phần kỹ thuật, không xếp sau.

Với Philippines, các chủ đề phải hỏi (danh sách việc cần kiểm, chưa phải kết luận, mọi mục **cần xác minh**): Data Privacy Act 2012 và yêu cầu của NPC; quy định BSP và SEC về cho vay, quảng bá tín dụng và thu nợ; đăng ký sender và template SMS với nhà mạng, giờ liên lạc khi nhắc nợ; opt-in WhatsApp; đồng ý theo từng kênh; lưu trú dữ liệu. Không tự điền mức cụ thể khi chưa có văn bản.

Workflow có bước này: [workflows/lifecycle-muc-tieu-ra-journey.md](workflows/lifecycle-muc-tieu-ra-journey.md).

## Nguồn
- PSTKB 1.3, 1.6, 2.1, 2.2, 2.5, 2.6, 3.2, 5.1, 5.2, 5.3, 6.3, 6.4, Part II Summary
- `Insider x MBS - Training Ss1` và MBS Project update
- `Insider x DAFC` (timeline triển khai, bảng attribute) và `Insider x Sacombank - Marketing Automation use case.xlsx`
