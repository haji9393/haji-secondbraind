# PayLa Q1: khả năng triển khai CRM và bộ test trước launch

Bản 1, ngày 07/12/2026. Trạng thái: Thiết kế. Chưa xem nền tảng hay dữ liệu thật của PayLa. Số được tính tay từ đề bài, công thức ghi ở cuối. Nhóm tham vấn, Haji quyết.

## Kết luận

Nhắc trả nợ D-3/D-1 triển khai được trước khi cohort tháng 1 tới hạn, kể cả khi chưa có Eng, nếu Ops lấy được file trạng thái nợ hằng ngày. Đóng góp tối đa theo số cũ là khoảng +1,1 điểm phần trăm.

Onboarding chỉ phủ trọn cohort nếu journey tháng 10 còn bật lại được từ 01/01. Nếu phải chờ sprint Q1, sớm nhất 18/01 mới chạy, khi đó chỉ 14/31 ngày người dùng mới (khoảng 45%) được nhận từ D0.

Ba điểm có thể đổi mức cam kết:

1. Tính tới 07/12, chỉ người vào từ 08/10 trở về trước mới đủ 60 ngày. Nếu test onboarding nhận người trong tháng 10, mức 37,5% so với 34% chưa thể là repeat 60 ngày của cả 1.600 người. Cần Data cho ngày vào test và ngày chốt số.
2. Có thể nhắc nợ D-3/D-1 đang chạy sẵn. Nếu đúng, tác động đã nằm trong baseline 34% và lever này cộng thêm 0.
3. Tài liệu tham chiếu ghi duyệt dữ liệu thường mất 4-8 tuần. Tính từ 07/12, mốc xong rơi vào 04/01 đến 01/02. Muốn chạy từ 01/01 thì cần Legal xác nhận phê duyệt của test tháng 10 còn dùng được.

## Một sprint làm được gì

Giả định sprint dài 2 tuần và Q1 bắt đầu từ 04/01, tức xong sớm nhất 15/01. Eng cần xác nhận.

| Hạng mục | Trong 1 sprint | Khi chưa có Eng |
|---|---|---|
| Event đến hạn, đã trả, debit lỗi, khóa, mở khóa | Ưu tiên 1 | Data xuất file hằng ngày, ghi giờ cập nhật |
| Kiểm trạng thái ngay trước lượt gửi | Ưu tiên 2, cần Product xác minh nền tảng | Chốt lại file loại trừ sát giờ gửi |
| Deep link tới màn trả nợ | Ưu tiên 3 | Nội dung hướng dẫn tự mở app PayLa |
| Sửa gốc auto-debit | Không, cần 3 sprint | Trình Product đưa vào roadmap sau Q1 |

## Độ phủ kênh và chi phí SMS

Chưa biết bao nhiêu người vừa bật push vừa có Viber, nên độ phủ là một khoảng. Cần CRM Ops đếm số thật.

| Trường hợp | Push hoặc Viber | Còn lại cần SMS | Chi phí mỗi lượt SMS |
|---|---|---|---|
| Trùng hoàn toàn | 45% | 11.000 người | 5.500 PHP |
| Độc lập | 61,5% | 7.700 người | 3.850 PHP |
| Không trùng | 75% | 5.000 người | 2.500 PHP |

Gửi SMS cho cả 20.000 người ở D-3 và D-1 tốn 20.000 PHP. Tin dài thành 2 phần thì chi phí gấp đôi. Phí Viber chưa có trong đề.

Tôi đề xuất nhắc nợ dùng SMS cho mọi người đủ điều kiện, vì chi phí nhỏ và bật push chưa có nghĩa là đã đọc. Onboarding dùng push, rồi Viber, và chỉ dùng SMS cho người không có hai kênh kia.

## Luồng và loại trừ

- Nhắc nợ: vào khi còn 3 ngày tới hạn kỳ đầu. Thoát khi đã trả, đổi hạn hoặc khoản vay bị hủy. Mỗi khoản vay và kỳ hạn chỉ nhận một tin D-3 và một tin D-1. Nội dung không kèm khuyến mại.
- Onboarding: vào khi giao dịch đầu thành công. Thoát khi có giao dịch thứ hai hoặc qua D14. Không vào lại.
- Nếu hai luồng trùng ngày, nhắc nợ được ưu tiên và tin khuyến mại lùi lại.

| Rủi ro | Nguồn và độ mới đề xuất | Phương án loại trừ | Người xác minh |
|---|---|---|---|
| Rút đồng ý, opt-out | Hệ thống consent, theo kênh và mục đích, chốt sát giờ gửi | Loại khỏi tin khuyến mại. Legal xác nhận cách xử lý tin nhắc nợ | CRM Ops, Legal |
| Đang quá hạn hoặc ở Collections | Danh sách toàn bộ của Collections, trong ngày gửi | Loại khỏi onboarding, voucher và nhắc trước hạn. Collections liên hệ theo luồng riêng | Risk/Collections |
| Đang khóa, hoặc bị Risk từ chối | Trạng thái tài khoản và điều kiện tín dụng, trong ngày | Không mời mua. Chỉ mời lại khi đã trả, đã mở khóa và Risk còn cho phép | Risk, Product |
| Trạng thái trả thiếu hoặc trễ | Sổ khoản vay và kết quả GCash, kèm giờ cập nhật | Tách khỏi lượt gửi và đối soát. Không mặc định là chưa trả | Data, Payments |
| Đã trả sau lúc chốt tệp | Event trả nợ, kiểm trước từng lượt | Loại nếu kiểm được lúc gửi. Nếu không, rút ngắn khoảng chốt tệp tới gửi và thêm câu "bỏ qua nếu đã trả" | CRM Ops |
| Trùng chiến dịch | Lịch chung của mọi team, chốt trước 1 ngày | Một danh sách ưu tiên chung, dùng cùng ID khách | CRM Ops |
| Gian lận, tranh chấp | Cờ của Risk và CS, trong ngày | Loại khỏi tin khuyến mại. Tin nợ theo hướng dẫn của Risk | Risk, CS |

Hiện chưa xác nhận được quy tắc nào trong bảng đã có trên hệ thống.

## Test trước launch

### Bước 1: test logic bằng ID nội bộ

Bằng chứng cần thu cho mỗi ca: ảnh cấu hình, log vào/ra, log gửi và giờ của trạng thái.

| Ca | Đầu vào và hành động | Kết quả mong đợi |
|---|---|---|
| 1 | Đủ điều kiện, còn 3 ngày tới hạn | Nhận đúng 1 tin, đúng số tiền và hạn |
| 2 | Trả xong giữa D-3 và D-1 | Không nhận tin D-1 |
| 3 | Trả ngay sau lúc chốt tệp | Bị loại, hoặc ghi rõ khoảng hở theo phút |
| 4 | ID nằm trong danh sách Collections | Không có tin onboarding, voucher, nhắc trước hạn |
| 5 | Thiếu trạng thái, hoặc file quá hạn cập nhật | Không vào lượt gửi, vào danh sách đối soát |
| 6 | Rút đồng ý ngay trước lượt gửi khuyến mại | Không nhận tin khuyến mại |
| 7 | Event đến hai lần, hoặc sai thứ tự | Một lượt gửi, trạng thái cuối đúng |
| 8 | Onboarding và nhắc nợ trùng ngày | Chỉ nhận nhắc nợ |
| 9 | Debit lỗi, trả tay, mở khóa | Chỉ nhận lời mời mua sau mở khóa và Risk cho phép |
| 10 | Deep link trên iOS, Android, chưa đăng nhập, app cũ | Tới đúng màn, hoặc về màn chính an toàn |
| 11 | ID thuộc holdout | Không nhận lượt nào của luồng đang đo |

Đạt khi 11/11 ca đúng. Riêng ca 3, nếu nền tảng không kiểm được lúc gửi thì Haji quyết có chấp nhận khoảng hở hay không.

### Bước 2: đối chiếu toàn tệp

So từng ID của tệp gửi với tệp duyệt và mọi danh sách loại trừ. Đạt khi không có ID ngoài tệp duyệt, không có ID nằm trong danh sách loại trừ và không trùng ID. Tổng số khớp vẫn chưa đủ vì tệp có thể đúng số mà sai người.

### Bước 3: gửi mẫu có holdout

| Phép thử | Chỉ số chính | Cỡ mẫu | Lịch |
|---|---|---|---|
| Nhắc nợ, trên khách tới hạn kỳ đầu 05-10/01 | Debit lỗi, 7,9% xuống 5,53% | 1.750 người mỗi nhánh | Gửi từ 02/01, đọc 12/01 |
| Onboarding, trên cohort tháng 1 | Repeat 60 ngày | Holdout 20%: 4.000 người, phát hiện được từ 2,35 điểm | Từ 01/01, đọc số đủ 60 ngày sau 01/04 |

- Sáu ngày đến hạn có khoảng 3.870 người nếu phân bổ đều, đủ cho 3.500 người của mẫu. Ngày gửi đầu khoảng 320 người, đối chiếu log xong mới trình mở tiếp.
- Đo nhắc nợ bằng debit lỗi. Muốn thấy +1,1 điểm trên repeat cần khoảng 30.000 người mỗi nhánh, lớn hơn cả cohort.
- Holdout nhắc nợ chỉ giữ trong mẫu thử, vì người không được nhắc có thể bị khóa. Legal và Risk cần đồng ý cách này. Mọi thông báo bắt buộc vẫn gửi đủ hai nhánh.
- Holdout onboarding 10% chỉ phát hiện được từ 3,1 điểm. Mức 20% đo tốt hơn nhưng làm phần tăng thêm của cả cohort còn 80%, và mức cam kết phải trừ phần này.
- Repeat 60 ngày của mẫu tháng 12 không về kịp trước 01/01. Chạy onboarding rộng từ đầu tháng 1 là quyết định khi bằng chứng còn yếu.

### Đề xuất mở rộng nhắc nợ

| Kết quả ngày 12/01 | Khuyến nghị trình Haji |
|---|---|
| Đúng người nhận, debit lỗi giảm, khoảng tin cậy 95% không chứa 0 | Mở cho cohort tháng 1 |
| Vận hành đúng nhưng khoảng tin cậy còn chứa 0 | Tăng mẫu và tính lever này 0 điểm trong cam kết |
| Có người nhận sai, sai số tiền, hoặc khiếu nại "đã trả" được xác nhận | Chưa mở rộng, sửa quy tắc rồi chạy lại từ bước 1 |

Mốc 12/01 kịp cho cả hai kỳ hạn thường gặp: người vào 01/01 có D-3 vào 13/01 nếu kỳ đầu 15 ngày, và 28/01 nếu kỳ đầu 30 ngày. Đề chưa nêu kỳ hạn, cần Product xác nhận.

## Cách đọc số theo thời gian

1. Trong ngày gửi: đối chiếu từng ID theo chuỗi duyệt, vào luồng, gửi, nhận, lỗi. Phân tích hiệu quả trên toàn bộ người được chia nhóm, kể cả người không nhận được tin.
2. Sau 1-7 ngày: đọc khiếu nại trên 1.000 người nhận, unsub theo kênh và debit lỗi. CS cần cho baseline trước 18/12 để Haji chốt ngưỡng khiếu nại và unsub trước khi xem kết quả.
3. Đủ 60 ngày: đọc repeat so với holdout. Hết ngày 31/03, người vào ngày 31/01 còn thiếu 1 ngày. Báo cáo 31/03 ghi tạm tính, bản chốt ra sau khi dữ liệu 01/04 đã đồng bộ.
4. Từ tháng 4 tới tháng 6: Risk đọc nợ quá hạn 7, 30 và 60 ngày của giao dịch thứ hai theo từng nhánh. Giao dịch cuối tháng 3 chưa thể lộ hết nợ xấu ở mốc 31/03.

Mỗi giao dịch thu 128 PHP trên 3.200 PHP giải ngân. Nếu mất toàn bộ gốc, tỷ lệ vỡ nợ 4% đã xóa hết phần thu này. Nhóm vừa debit lỗi có thể rủi ro cao hơn, nên approval 77% là giả định lạc quan cho họ.

## Cần ai xác nhận gì

| Ai | Cần gì | Hạn |
|---|---|---|
| CRM Ops | Nhắc nợ có đang chạy không, journey tháng 10 còn bật được không, số người trùng push/Viber, khả năng kiểm lúc gửi | 11/12 |
| Product/Eng | Kỳ hạn trả đầu tiên, lịch sprint, lịch đóng băng code cuối năm, deep link | 11/12 |
| Data | Ngày vào test và ngày chốt số của test tháng 9, tháng 10; nguồn của mức giảm 30% | 11/12 |
| Risk/Collections | Định nghĩa loại trừ, file hằng ngày, approval và nợ xấu của nhóm từng debit lỗi | 16/12 |
| Legal/Compliance PH | Trả lời bằng văn bản các câu hỏi bên dưới | 18/12 |
| CS | Baseline khiếu nại, mã lý do "đã trả" và "sai người", kịch bản trả lời | 18/12 |
| CRM Ops và Product | Kết quả 11 ca test kèm log | 22/12 |

## Câu hỏi cho Legal/Compliance Philippines

Khung giờ và trần tần suất trong playbook Việt Nam không được mang sang thành quy định. Các nguồn dưới đây kiểm ngày 07/12/2026, chỉ để đặt câu hỏi.

1. PayLa thuộc giấy phép nào, và SEC MC 18 s.2019 có áp cho tin nhắc trước hạn không? [Bản tóm tắt của Conventus](https://conventuslaw.com/report/philippines-stop-debt-collection-harassment/) nói về giới hạn liên hệ trước 6h và sau 22h. Các nguồn nêu ngoại lệ khác nhau, cần đọc văn bản gốc.
2. Quy định NTC về tin khuyến mại hiện còn hiệu lực tới đâu? [Bản 2005](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/42711) yêu cầu đồng ý trước và không gửi 21h-7h. [Bản sửa 2009](https://www.philstar.com/headlines/2009/07/08/484421/ntc-bans-sending-push-messages) yêu cầu đồng ý bằng văn bản. Chưa xác minh được hiệu lực hiện tại.
3. Đồng ý lúc mở tài khoản có phủ Viber, SMS khuyến mại và việc dùng dữ liệu trả nợ để chọn người nhận không?
4. Người đã opt-out có được nhận nhắc nợ không? Nội dung nào được hiện trên màn khóa?
5. SMS có được chứa link không? Cần nhà cung cấp SMS xác nhận cùng quy định đăng ký sender.
6. Phê duyệt của test tháng 10 có dùng lại được cho cohort tháng 1 không?
7. Có được giữ holdout cho tin nhắc nợ trong mẫu thử không?

Trong lúc chờ trả lời, đề xuất thiết kế lịch gửi 8h-20h giờ Manila. Khung này nằm trong cả hai giới hạn giờ nêu trên, nhưng chưa thay được xác nhận của Legal.

## Haji cần chốt

1. Chấp nhận holdout onboarding 20% hay 10%.
2. Nếu Legal hoặc Ops chưa xác nhận trước 22/12, lùi onboarding và giảm mức cam kết, hay thu hẹp về kênh đã được duyệt.
3. Dùng sprint Q1 cho event thanh toán và kiểm trạng thái trước gửi như đề xuất, hay cho việc khác.

## Công thức

- Nhắc nợ: 7,9 × 30% × 60% × 77% = 1,09 điểm, khoảng 219 người trên 20.000.
- Độ phủ độc lập: 45% + 30% − 45% × 30% = 61,5%.
- Cỡ mẫu mỗi nhánh: 7,849 × [p1(1−p1) + p2(1−p2)] / (p1−p2)², mức ý nghĩa 5% hai phía, power 80%. Với 7,9% và 5,53% ra khoảng 1.747.
- Mức phát hiện nhỏ nhất: 2,802 × √[0,34 × 0,66 × (1/n1 + 1/n2)]. Với 16.000/4.000 ra 2,35 điểm, với 18.000/2.000 ra 3,13 điểm.
- Cỡ mẫu nhắc nợ dùng 7,9% trên toàn bộ user mới làm baseline debit lỗi. Cần Data thay bằng tỷ lệ trên khách thật sự tới hạn.
