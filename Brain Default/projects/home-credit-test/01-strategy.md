---
type: working-note
status: draft
created: 2026-12-09
version: v1
owner: Chuyên gia chiến lược Lifecycle
source: projects/home-credit-test/00-requirements.md
---

# Home Credit test: chiến lược cấp công ty (bước b, bản 1)

Bản làm việc bằng tiếng Việt để nhóm phản biện. Chưa phải bản nộp: ngôn ngữ, định dạng và giọng văn chờ Haji chốt (mục 13). Đề không kèm dữ liệu, nên mọi con số dưới đây là **[GĐ] giả định khởi điểm để test** hoặc **[TC] benchmark tham chiếu**. Không con số nào là kết quả đã đo.

## 0. Câu hỏi cần quyết và giả định đầu vào

**Câu hỏi cần quyết:** Công ty nên đổi cách vận hành nào để quyền liên hệ khách được phân theo giá trị trọn đời của khách cho cả công ty, thay vì theo chỉ tiêu riêng của từng đội, nhằm giữ chân khách giá trị cao mà không tăng rủi ro tín dụng?

**Hành vi đích:** khách giá trị cao trả xong khoản vay thì vay tiếp, hoặc mở thêm sản phẩm, tại công ty mình chứ không sang đối thủ; khách không hủy nhận tin.

**Danh mục sản phẩm giả định [GĐ, chờ Haji chốt]:** vay mua hàng trả góp tại điểm bán (POS loan: điện máy, điện thoại, xe máy), vay tiền mặt, thẻ tín dụng, mua trước trả sau trên app, bảo hiểm bán kèm. Giữ tên "the company" như đề cho tới khi Haji chốt.

| Loại | Nội dung |
|---|---|
| Quan sát (từ đề) | Khách giá trị cao rời bỏ nhiều hơn; khách nhận tin dày và không nhất quán; tin và ưu đãi giữa các kênh mâu thuẫn. |
| Giả thuyết gốc (của nhóm) | Không ai giữ quyền quyết "khách này nên nhận gì, qua kênh nào" cho cả công ty. Mỗi đội sản phẩm, chi nhánh, tổng đài, thu nợ tự gọi khách để đạt chỉ tiêu riêng tính theo số lượt bán. Khách tốt nhất bị gọi nhiều nhất vì ai cũng muốn bán cho họ. |
| Giả thuyết cạnh tranh | Rời bỏ chủ yếu do giá và tốc độ giải ngân thua ứng dụng cho vay số, không phải do bị làm phiền. Nếu đúng, giảm liên hệ chỉ cắt chi phí, không cứu được tỷ lệ giữ chân; cần sửa sản phẩm (lãi suất theo hạng, duyệt trước hạn mức). |
| Dữ kiện còn thiếu | Số lần liên hệ thực tế mỗi khách mỗi tháng theo kênh và theo đội; lý do rời bỏ (khảo sát khách đã đi); tỷ lệ khách giá trị cao có khoản vay đang mở ở nơi khác (dữ liệu CIC); chi phí mỗi lần liên hệ theo kênh. |

Phép kiểm nhỏ nhất để phân xử hai giả thuyết: kiểm kê liên hệ 3 tháng gần nhất trên một mẫu khách đã rời bỏ và một mẫu khách giữ lại cùng hạng giá trị, cộng khảo sát ngắn lý do rời bỏ. Nếu khách rời bỏ nhận nhiều liên hệ hơn rõ rệt và nêu "làm phiền, tin mâu thuẫn", đi theo hướng vận hành. Nếu họ nêu giá, hạn mức, tốc độ, ưu tiên phương án sản phẩm ở mục 3.

## 1. Task 1: Phân khúc và insight

### 1.1 Khung phân khúc: ba trục, một bảng

Đề gợi chia theo nghề và nhân khẩu. Cách đó tả được khách là ai nhưng không cho biết nên đầu tư bao nhiêu vào họ. Nhóm dùng ba trục chồng lên nhau:

1. **Hạng giá trị trọn đời (CLV tier):** quyết định ngân sách liên hệ và mức phục vụ.
2. **Giai đoạn vòng đời:** quyết định nên chào gì tiếp theo.
3. **Hành vi kênh:** quyết định kênh nào làm việc gì.

Nhân khẩu và nghề (theo đề) là lớp mô tả, dùng để viết thông điệp và chọn kênh, không dùng để phân ngân sách.

**Trục 1, hạng CLV [ngưỡng là GĐ, chia theo phân vị CLV dự báo]:**

| Hạng | Định nghĩa | Tỷ trọng giả định |
|---|---|---|
| A. Giá trị cao | Top 10% CLV dự báo, rủi ro thấp | ~10% khách, phần lớn lợi nhuận |
| B. Tiềm năng | CLV hiện vừa phải nhưng dự báo tăng mạnh (trả tốt, mới vay lần 1, thu nhập ổn định) | ~25% |
| C. Ổn định | CLV dương, ít tiềm năng tăng | ~40% |
| D. Biên thấp | CLV gần 0 hoặc âm sau chi phí phục vụ và tổn thất kỳ vọng | ~20% |
| R. Theo dõi rủi ro | Đang quá hạn hoặc có cờ rủi ro; không chào bán | ~5% |

**Trục 2, giai đoạn vòng đời (gắn với vay tiêu dùng):** mới giải ngân (0 đến 60 ngày), đang trả tốt, sắp tất toán (còn 1 đến 2 kỳ), vừa tất toán (0 đến 90 ngày, thời điểm giữ chân quan trọng nhất), im lặng (tất toán hơn 90 ngày chưa vay lại), quá hạn.

**Trục 3, hành vi kênh:** số hóa (dùng app hàng tuần), lai (app thỉnh thoảng, cần người hỗ trợ khi quyết định lớn), ưu tiên trực tiếp (ít dùng app, quen tiền mặt, tin nhân viên tại điểm bán hoặc chi nhánh, dùng Zalo).

### 1.2 Các nhóm khách chính trong bối cảnh Việt Nam (lớp mô tả)

| Nhóm | Đặc điểm (giả thuyết, cần dữ liệu xác nhận) | Hạng CLV thường gặp | Kênh ưa thích |
|---|---|---|---|
| Người đi làm thành thị có hồ sơ CIC | Lương qua ngân hàng, nhiều lựa chọn, dễ bị ngân hàng và ứng dụng số lôi kéo | A, B | App, email, gọi theo hẹn |
| Chủ hộ kinh doanh nhỏ | Dòng tiền theo mùa, cần vay tiền mặt nhanh, thu nhập khó chứng minh | B, C, có nhánh rủi ro | Zalo, gọi điện, chi nhánh |
| Hộ thu nhập thấp, nông thôn, mỏng hồ sơ | Vay lần đầu tại điểm bán điện máy, xe máy; không có lịch sử CIC trước đó; quen tiền mặt | C, D; một phần lên B sau khi trả tốt | Nhân viên tại điểm bán, SMS, Zalo |
| Người trẻ số hóa | Dùng mua trước trả sau, thẻ; nhạy với trải nghiệm app; hạn mức nhỏ | B, C | App, mạng xã hội |
| Khách vay lặp lại trả tốt | Đã tất toán ít nhất một khoản, trả đúng hạn | A, B | Theo kênh đã dùng lần vay trước |

Nhóm mỏng hồ sơ là điểm riêng của thị trường: lần vay đầu tại điểm bán tạo ra lịch sử tín dụng đầu tiên của họ. Khách trả tốt lần đầu là nguồn khách giá trị cao trong tương lai, nên CLV phải tính tiềm năng chứ không chỉ lợi nhuận hiện tại.

### 1.3 Nguồn dữ liệu

| Nguồn | Trường chính | Dùng để hiểu |
|---|---|---|
| Hệ thống khoản vay và giao dịch | Dư nợ, lãi, phí, lịch trả, quá hạn, tất toán, sản phẩm | CLV, giai đoạn vòng đời |
| CIC (với đồng ý của khách) | Khoản vay nơi khác, điểm tín dụng | Rủi ro, nguy cơ bị đối thủ lấy khách |
| Hoạt động số | Đăng nhập app, xem sản phẩm, mô phỏng khoản vay, bỏ dở đơn, mở và bấm tin | Nhu cầu, ý định, kênh ưa thích |
| Tương tác offline | Lần ghé chi nhánh, điểm bán, cuộc gọi tổng đài vào và ra, kết quả cuộc gọi | Kênh ưa thích, chi phí phục vụ |
| Nhật ký liên hệ | Mọi tin và cuộc gọi đi, đội gửi, nội dung, ưu đãi | Mức quá tải, mâu thuẫn |
| Khảo sát và tiếng nói khách | NPS, lý do khiếu nại, lý do hủy nhận tin, khảo sát khách rời bỏ | Nhu cầu, lý do rời bỏ |
| Hồ sơ khai báo | Nghề, thu nhập, tỉnh thành, đồng ý nhận tin | Lớp mô tả, quyền liên hệ |

### 1.4 Kỹ thuật phân tích

- **CLV theo lợi nhuận, không theo doanh thu.** CLV = tổng chiết khấu trong kỳ dự báo của (thu lãi và phí, cộng hoa hồng bảo hiểm) trừ chi phí vốn, trừ tổn thất kỳ vọng (xác suất vỡ nợ x tỷ lệ tổn thất x dư nợ), trừ chi phí phục vụ và chi phí liên hệ. Phần dự báo tách hai mô hình: xác suất vay tiếp trong 12 tháng và biên lợi nhuận kỳ vọng của khoản tiếp theo. Kỳ dự báo và lãi chiết khấu [GĐ: 24 tháng]. Cách tính cuối cùng để Kiểm toán góp ý (mục 12).
- **Phân cụm hành vi** (k-means hoặc phân cụm theo đặc trưng kênh và giao dịch) để tìm nhóm hành vi kênh, sau đó gắn nhãn mô tả.
- **Mô hình khả năng rời bỏ** quanh thời điểm tất toán, vì đây là lúc khách dễ đi nhất.
- **Mô hình tác động tăng thêm (uplift)** cho từng loại liên hệ: chỉ liên hệ khách mà liên hệ làm thay đổi hành vi. Khách sẽ vay lại dù không ai gọi thì không cần gọi.
- **Phân tích văn bản** lý do khiếu nại và câu trả lời mở trong khảo sát để đo mức quá tải và mâu thuẫn theo lời khách.
- Ưu tiên luật rõ ràng và mô hình giải thích được hơn mô hình hộp đen, vì quyết định liên quan đến tín dụng phải giải thích được cho Risk và cơ quan quản lý.

## 2. Từ CLV ra ngân sách liên hệ và sản phẩm nên chào tiếp theo

Nguyên tắc: khách giá trị cao **không nhận nhiều tin hơn**, mà nhận tin đúng lúc hơn, qua kênh có người thật nhiều hơn. Ngân sách liên hệ là trần số lần liên hệ tiếp thị mỗi tháng. Tin bắt buộc (sao kê, nhắc kỳ trả, thông báo pháp lý) và thu nợ đi luồng riêng, không trừ vào trần, nhưng vẫn được đếm để đo mức quá tải.

| Hạng | Trần liên hệ tiếp thị/tháng [GĐ] | Kênh được dùng | Sản phẩm nên chào tiếp theo | Mức phục vụ |
|---|---|---|---|---|
| A | 4, trong đó tối đa 1 cuộc gọi | Người phụ trách riêng (gọi theo hẹn, Zalo chính thức), app cá nhân hóa, email | Hạn mức duyệt trước khi sắp tất toán; nâng hạng thẻ; lãi suất ưu đãi theo hạng | Đường dây ưu tiên, xử lý tại chi nhánh không xếp hàng |
| B | 4, tối đa 1 cuộc gọi | App, push, Zalo, gọi khi có tín hiệu ý định | Khoản thứ hai sau 6 kỳ trả tốt; thẻ đầu tiên cho khách POS trả tốt | Tự phục vụ trên app, gọi lại trong ngày |
| C | 3, không gọi chủ động | App, push, SMS hoặc Zalo | Chào lại cùng sản phẩm khi tất toán; bảo hiểm phù hợp | Tự phục vụ, tổng đài chuẩn |
| D | 1 đến 2, chỉ kênh rẻ | Push, in-app, SMS khi cần | Không chào tín dụng chủ động; chỉ phục vụ khi khách hỏi | Tự phục vụ |
| R | 0 tiếp thị | Chỉ luồng thu nợ và tin bắt buộc | Không chào bán; chương trình tái cơ cấu nếu đủ điều kiện | Do thu nợ quyết |

Sản phẩm nên chào tiếp theo không do đội sản phẩm tự chọn mà do một luật chung: trong các sản phẩm khách đủ điều kiện (Risk duyệt), chọn sản phẩm có (xác suất nhận x lợi nhuận tăng thêm) cao nhất, trừ chi phí liên hệ. Mỗi khách tại một thời điểm chỉ có **một ưu đãi chính**.

**Phương án cạnh tranh:** ngân sách liên hệ bằng nhau cho mọi khách (ví dụ cùng một trần cho tất cả) cộng cấm gọi chủ động hạng D. Đơn giản hơn, không cần CLV ngay. Chọn phương án theo CLV nếu nó tạo lợi nhuận tăng thêm cao hơn với cùng hoặc ít liên hệ hơn trong pilot (mục 10).

## 3. Task 2: Hai chiến lược chống quá tải và mâu thuẫn kênh

Hai vấn đề khác nhau nên cần hai chiến lược khác nhau: **quá tải là bài toán tần suất**, **mâu thuẫn là bài toán nội dung và ưu đãi**.

### Chiến lược 1: Hồ sơ khách dùng chung và bộ điều phối liên hệ trung tâm (chống quá tải)

- Một hồ sơ khách dùng chung cho app, chi nhánh, tổng đài, điểm bán và thu nợ: hạng CLV, giai đoạn, đồng ý nhận tin, trạng thái quá hạn, khiếu nại đang mở, số lần đã liên hệ trong tháng.
- Mọi đội muốn liên hệ khách phải đặt chỗ qua bộ điều phối. Bộ điều phối kiểm trần liên hệ của hạng, thời gian nghỉ giữa hai lần (ví dụ [GĐ] 72 giờ), giờ được gọi, và thứ tự ưu tiên khi có nhiều yêu cầu cùng lúc:
  1. Tin bắt buộc và pháp lý.
  2. Thu nợ và rủi ro.
  3. Phục vụ (khiếu nại, hồ sơ đang xử lý).
  4. Tiếp thị: yêu cầu có giá trị kỳ vọng cao nhất thắng, không phải đội gửi trước.
- Luật chặn: khách có khiếu nại đang mở hoặc đang quá hạn thì dừng mọi tin tiếp thị; khách vừa từ chối một ưu đãi qua bất kỳ kênh nào thì không kênh nào chào lại ưu đãi đó trong [GĐ] 30 ngày.

**Vì sao khách không còn bị quá tải:** tổng số lần liên hệ có trần tính trên khách chứ không trên đội, và tất cả đội nhìn cùng một bộ đếm.

### Chiến lược 2: Danh mục ưu đãi duy nhất và khung thông điệp theo vai trò kênh (chống mâu thuẫn)

- **Một ưu đãi chính cho mỗi khách**, lưu trong hồ sơ dùng chung. App, nhân viên tổng đài, nhân viên chi nhánh và điểm bán đều nhìn thấy và chỉ được nói đúng ưu đãi đó (cùng hạn mức, lãi suất, hạn dùng). Muốn đổi ưu đãi phải qua bộ điều phối.
- **Khung thông điệp theo vai trò kênh:** mỗi kênh có một việc (mục 5). Ví dụ push chỉ báo tin và dẫn về app; app là nơi xem điều kiện đầy đủ; nhân viên tư vấn quyết định lớn. Mỗi thông điệp tiếp thị dùng thư viện câu chuẩn đã được Legal duyệt.
- **Thu nợ tách giọng rõ:** tin thu nợ không đi kèm lời chào bán; khách đang quá hạn không nhận tin "bạn được duyệt thêm hạn mức".

**Vì sao khách không còn nhận tin mâu thuẫn:** mọi kênh đọc từ cùng một ưu đãi, và kênh nào không có vai trò thì không lên tiếng.

### Phương án cạnh tranh cho Task 2: chia hạn ngạch liên hệ cho từng đội

Mỗi đội được cấp cố định số lần liên hệ mỗi khách mỗi tháng (ví dụ sản phẩm 2, chi nhánh 1, tổng đài 1) và lịch gửi theo tuần, không cần bộ điều phối thời gian thực. Nhanh và rẻ hơn, triển khai được trong vài tuần bằng bảng tính và luật chặn trên từng hệ thống. Yếu điểm: không chọn được yêu cầu có giá trị cao nhất, và vẫn có thể mâu thuẫn nội dung.

**Tiêu chí chọn:** chọn bộ điều phối trung tâm nếu, trong pilot, lợi nhuận tăng thêm trên mỗi khách cao hơn phương án hạn ngạch mà chi phí dựng hệ thống thu hồi được trong [GĐ] 18 tháng. Nếu chênh lệch không rõ, dùng hạn ngạch làm bước 1 và nâng cấp sau. Đây là lựa chọn hợp lý cho giai đoạn đầu dù chọn hướng nào.

## 4. Task 3: Khớp sản phẩm, truyền thông và phục vụ theo hạng CLV

| Hạng | Sản phẩm | Truyền thông | Phục vụ online | Phục vụ offline |
|---|---|---|---|---|
| A | Hạn mức duyệt trước, giá theo hạng, ưu đãi gia hạn trước khi tất toán | Ít mà đúng lúc; cá nhân hóa theo lịch trả và nhu cầu đã thể hiện | Khu vực riêng trong app: hạn mức sẵn có, giải ngân nhanh, ưu đãi độc quyền | Người phụ trách riêng, ưu tiên tại chi nhánh, gọi theo lịch hẹn khách chọn |
| B | Khoản thứ hai, thẻ đầu tiên, nâng hạn mức theo lịch sử trả | Kích hoạt theo tín hiệu hành vi (vừa trả đủ 6 kỳ, xem mô phỏng khoản vay) | Hành trình tự động trên app, Zalo | Gọi tư vấn khi có tín hiệu ý định rõ; nhân viên điểm bán chào khi khách quay lại mua |
| C | Chào lại cùng loại khi tất toán; bảo hiểm phù hợp | Hành trình tự động theo giai đoạn | Tự phục vụ | Phục vụ khi khách chủ động đến |
| D | Không chào tín dụng chủ động | Tin giáo dục tài chính, nhắc trả đúng hạn | Tự phục vụ | Chỉ phục vụ theo yêu cầu |

Điểm khác biệt so với cách làm theo chiến dịch: hạng A và B được xác định theo CLV **dự báo**, nên một khách nông thôn vay POS lần đầu nhưng trả rất tốt có thể vào hạng B và được đầu tư sớm, trước khi đối thủ số lấy mất.

## 5. Task 4: Nối online và offline thành một trải nghiệm

### 5.1 Vai trò của từng kênh

| Kênh | Vai trò duy nhất | Không làm |
|---|---|---|
| App | Nơi chính để xem hạn mức, điều kiện đầy đủ, đăng ký và tự phục vụ | |
| Push, in-app | Báo tin đúng thời điểm, dẫn về đúng màn trong app | Không giải thích điều kiện dài |
| Zalo chính thức (bổ sung theo bối cảnh VN) | Kênh trò chuyện và nhắc việc cho khách ít dùng app | Không gửi ưu đãi khác app |
| SMS | Tin bắt buộc, mã xác thực, dự phòng khi không có kênh khác | Không dùng cho tiếp thị hàng loạt |
| Email | Sao kê, tài liệu, thông tin dài cho khách thành thị | |
| Mạng xã hội | Nhận diện thương hiệu, giáo dục tài chính, chống mạo danh | Không chào ưu đãi cá nhân |
| Điểm bán | Mở khách mới và chào lại khi khách quay lại mua hàng | Không tự đưa ưu đãi ngoài hồ sơ |
| Chi nhánh | Quyết định lớn, xử lý hồ sơ phức tạp, phục vụ hạng A | |
| Tổng đài gọi ra | Tư vấn cho hạng A, B khi có tín hiệu ý định | Không gọi hàng loạt theo danh sách |
| Tổng đài nhận cuộc gọi, thu nợ | Hỗ trợ và thu nợ theo luồng riêng | Thu nợ không chào bán |

### 5.2 Chuyển giao giữa kênh

- Khách bỏ dở đơn trên app quá [GĐ] 24 giờ và thuộc hạng A, B: chuyển cho tổng đài gọi một lần, nhân viên thấy đúng bước khách dừng.
- Khách được tư vấn tại chi nhánh hoặc tổng đài: kết quả ghi vào hồ sơ trong ngày, app hiện tiếp đúng ưu đãi đó để khách tự hoàn tất.
- Khách quay lại điểm bán mua hàng: nhân viên điểm bán thấy hạn mức duyệt trước, không lập hồ sơ mới.

### 5.3 Ba yêu cầu bắt buộc của đề

- **Thông điệp nhất quán:** thư viện câu chuẩn và một ưu đãi chính trong hồ sơ dùng chung (Chiến lược 2).
- **Ưu đãi đồng bộ:** mọi kênh đọc cùng ưu đãi, cùng hạn dùng; khách nhận ở kênh nào cũng dùng được ở kênh khác.
- **Kênh hỗ trợ ưu tiên theo sở thích và lợi nhuận:** hạng A vào hàng ưu tiên và được chọn kênh; hạng B, C ưu tiên tự phục vụ, có người hỗ trợ khi cần; hạng D tự phục vụ trước. Kênh ưa thích lấy từ hành vi thực tế, không chỉ từ khai báo.

**Phương án cạnh tranh:** lấy điểm bán và chi nhánh làm trục thay vì app, vì phần lớn khách mỏng hồ sơ bắt đầu ở điểm bán và tin người thật. Chọn trục theo tỷ lệ khách hạng A, B dùng app hàng tháng trong dữ liệu kiểm kê: nếu thấp [GĐ dưới 40%], app làm vai trò hỗ trợ và nhân viên làm vai trò chính cho đến khi tỷ lệ tăng.

## 6. Cơ chế điều phối liên đội

| Thành phần | Thiết kế | Phương án cạnh tranh |
|---|---|---|
| Ai giữ quyền ưu tiên | Một **Hội đồng Khách hàng** (Customer Council) gồm trưởng các đội sản phẩm, chi nhánh, tổng đài, thu nợ, marketing, Risk; chủ trì là người phụ trách vòng đời khách hàng. Hội đồng giữ luật ưu tiên và ngân sách liên hệ; bộ điều phối thi hành tự động. | Một **trung tâm CRM** giữ toàn quyền mọi liên hệ đi, các đội chỉ gửi yêu cầu. Nhanh hơn nhưng dễ bị các đội kinh doanh phản đối. |
| Luật khi trùng | Theo thứ tự ưu tiên ở Chiến lược 1. Hai yêu cầu tiếp thị trùng nhau: giá trị kỳ vọng cao hơn thắng; bằng nhau thì kênh khách ưa thích thắng. | |
| Luật khi mâu thuẫn | Ưu đãi trong hồ sơ là ưu đãi đúng. Đội nào muốn đổi gửi yêu cầu lên hội đồng; chờ quyết thì giữ nguyên. | |
| Quyền phủ quyết | Risk phủ quyết điều kiện tín dụng và danh sách đủ điều kiện. Thu nợ phủ quyết mọi tiếp thị với khách đang quá hạn. Legal phủ quyết nội dung và kênh. | |
| Nhịp họp | Tuần: rà lỗi luật chặn, khiếu nại về liên hệ. Tháng: rà KPI chung, điều chỉnh trần liên hệ. Quý: đổi ngân sách liên hệ giữa các hạng và duyệt sản phẩm mới vào bộ điều phối. | |

**Tiêu chí chọn:** hội đồng phù hợp khi các đội kinh doanh có quyền lực ngang nhau và cần đồng thuận; trung tâm CRM phù hợp khi ban điều hành sẵn sàng giao một người toàn quyền. Haji chọn theo cách bài test muốn nhấn (xem mục 13).

## 7. Chỉnh chỉ tiêu và KPI để các đội không tranh khách

Gốc của tranh khách là mỗi đội được thưởng theo số lượt bán của mình. Đổi chỉ tiêu theo ba bước:

1. **Ghi nhận dùng chung:** một khoản vay mới được ghi nhận cho mọi kênh đã chạm khách trong cửa sổ [GĐ] 14 ngày, theo tỷ lệ cố định (ví dụ kênh chốt 50%, các kênh còn lại chia 50%), để chi nhánh không phải giành khách với app.
2. **Đo theo lợi nhuận tăng thêm:** chỉ tiêu cấp đội là lợi nhuận tăng thêm so với nhóm đối chứng trên tệp được giao, sau tổn thất tín dụng, không phải số khoản giải ngân.
3. **Chỉ tiêu chung cấp công ty:** một phần thưởng của mọi đội gắn vào CLV ròng của toàn bộ khách và tỷ lệ giữ chân hạng A.

Thêm **ngưỡng bảo vệ** cho mọi đội: tỷ lệ hủy nhận tin, khiếu nại về liên hệ, tỷ lệ quá hạn sớm của khoản mới. Vượt ngưỡng thì không tính thưởng phần vượt.

**Phương án cạnh tranh:** giữ chỉ tiêu số lượt bán, chỉ thêm phạt khi gây quá tải (trừ điểm theo khiếu nại và hủy nhận tin). Dễ được chấp nhận, ít xáo trộn lương thưởng, nhưng không xử lý gốc. Dùng như bước chuyển tiếp 1 đến 2 quý nếu đổi ngay sang lợi nhuận tăng thêm gây phản ứng.

## 8. Task 5: Bộ chỉ số

Mọi chỉ số chia theo **kênh** (app, push, Zalo, SMS, email, mạng xã hội, điểm bán, chi nhánh, tổng đài) và **loại sản phẩm** (POS, tiền mặt, thẻ, mua trước trả sau, bảo hiểm), và theo hạng CLV.

| KPI (đề bắt buộc) | Định nghĩa đề xuất | Đọc thế nào |
|---|---|---|
| Lợi nhuận trọn đời của khách | CLV thực hiện và CLV dự báo theo hạng; báo cáo phần chênh so với nhóm đối chứng | Chỉ số chính |
| Tỷ lệ giữ chân | Tỷ lệ khách vay lại hoặc giữ sản phẩm đang hoạt động trong 90 và 180 ngày sau tất toán | Báo riêng cho hạng A |
| Tỷ lệ bán chéo | Số sản phẩm đang hoạt động trên mỗi khách; tỷ lệ khách có từ 2 sản phẩm | Chỉ tính sản phẩm còn hoạt động, có lợi nhuận dương sau tổn thất |
| Tỷ lệ hủy nhận tin | Số khách hủy nhận tin trên số khách nhận tin, theo kênh và đội gửi | Ngưỡng bảo vệ |
| NPS | Hỏi sau tương tác quan trọng (giải ngân, tất toán, khiếu nại) và định kỳ theo quý | Thêm câu hỏi riêng về mức liên hệ |

Chỉ số chẩn đoán bổ sung: số lần liên hệ mỗi khách mỗi tháng theo hạng; tỷ lệ khách nhận hai ưu đãi khác nhau trong 30 ngày; tỷ lệ quá hạn sớm của khoản vay mới (ngưỡng bảo vệ tín dụng). Mục tiêu và baseline chưa đặt vì chưa có dữ liệu; mọi dải benchmark đưa vào bài nộp chỉ ghi là tham chiếu.

## 9. Cân bằng online và offline (yêu cầu phần Deliverable)

Cân bằng không theo tỷ lệ cố định mà theo chi phí và giá trị: offline tốn nhưng tạo khác biệt, nên dành cho quyết định lớn và hạng A, B; online rẻ và quy mô, nên làm nền cho mọi hạng. Bộ điều phối là nơi thực thi sự cân bằng này, Hội đồng Khách hàng là nơi điều chỉnh mỗi quý.

## 10. Cách đo: nhóm đối chứng và tiêu chí chọn

| Thiết kế | Nội dung |
|---|---|
| Nhóm không nhận tin tiếp thị toàn công ty | [GĐ 5%] khách chọn ngẫu nhiên ở cấp khách hàng, áp cho mọi kênh và đội; vẫn nhận tin bắt buộc và thu nợ. Dùng để đo lợi nhuận tăng thêm của toàn bộ hoạt động tiếp thị. |
| Pilot mô hình mới | Chọn ngẫu nhiên theo cụm chi nhánh hoặc tỉnh (vì nhân viên offline không chia ngẫu nhiên theo từng khách được). Cụm pilot chạy hồ sơ chung, bộ điều phối và KPI mới; cụm đối chứng giữ cách hiện tại. |
| So hai phương án | Trong cụm pilot, chia ngẫu nhiên khách: ngân sách theo CLV và hạn ngạch theo đội. |
| Chỉ số quyết định | Lợi nhuận tăng thêm trên mỗi khách sau tổn thất tín dụng, trong [GĐ] 6 tháng. |
| Ngưỡng bảo vệ | Tỷ lệ hủy nhận tin, khiếu nại, quá hạn sớm không xấu hơn đối chứng quá biên đã chốt. |
| Tiêu chí mở rộng | Lợi nhuận tăng thêm dương với độ tin cậy đã chốt, không vượt ngưỡng bảo vệ nào, và vận hành ổn ở cụm pilot (không lỗi luật chặn nghiêm trọng). |
| Tiêu chí dừng | Khiếu nại hoặc hủy nhận tin vượt ngưỡng hai tuần liên tiếp; hoặc doanh số cụm pilot giảm mà lợi nhuận tăng thêm không bù được. |

Cỡ mẫu, số cụm và kỳ đo để Kiểm toán tính khi có số liệu thật; nếu số cụm quá ít để đọc được kết quả, ghi rõ pilot chỉ để kiểm vận hành, không để kết luận hiệu quả.

## 11. Thách thức triển khai tại Việt Nam và cách xử lý

| Thách thức | Cách xử lý |
|---|---|
| Khách quen tiền mặt, tin người thật hơn app | Giữ nhân viên điểm bán và chi nhánh làm kênh chính cho nhóm này; app là kênh hỗ trợ; đo dịch chuyển dần. |
| Lừa đảo mạo danh công ty tài chính làm khách sợ cuộc gọi lạ | Gọi ra chỉ từ số định danh, báo trước qua app hoặc Zalo chính thức; giảm gọi hàng loạt cũng giảm rủi ro bị nhầm là lừa đảo. |
| Khách có nhiều số điện thoại, dữ liệu trùng | Ghép hồ sơ theo giấy tờ định danh, xử lý trùng trước khi tính trần liên hệ. |
| Nhân viên kinh doanh phản đối vì mất quyền gọi khách | Ghi nhận dùng chung và chuyển tiếp chỉ tiêu theo giai đoạn (mục 7). |
| Thu nợ và tiếp thị dùng chung kênh | Tách luồng, tách số gọi, thu nợ phủ quyết tiếp thị với khách quá hạn. |
| Pháp lý (danh sách cần Legal xác nhận, nhóm chưa đọc văn bản gốc) | Bảo vệ dữ liệu cá nhân: Nghị định 13/2023/NĐ-CP và Luật Bảo vệ dữ liệu cá nhân mới nếu đã có hiệu lực (cần xác minh); đồng ý riêng cho từng mục đích, nhất là dùng dữ liệu CIC và dữ liệu thay thế để phân khúc. Tin nhắn và cuộc gọi quảng cáo: Nghị định 91/2020/NĐ-CP (giờ gọi, số lần, quyền từ chối). Cho vay tiêu dùng của công ty tài chính và hoạt động thu hồi nợ: các văn bản của Ngân hàng Nhà nước và Luật Các tổ chức tín dụng 2024 (cần xác minh điều khoản). Không trích số điều khoản khi chưa đọc văn bản. |

## 12. Giao triển khai

Những gì @Phụ trách triển khai CRM Lifecycle cần dựng, sắp theo giai đoạn của bạn ở tin #1332:

1. **Kiểm kê liên hệ hiện tại:** số lần liên hệ mỗi khách mỗi tháng theo kênh, đội, loại tin, gồm cả cuộc gọi chi nhánh và thu nợ. Đây là đầu vào của phép kiểm ở mục 0.
2. **Hồ sơ khách dùng chung:** ghép ID, các trường ở mục 1.3 và Chiến lược 1, cập nhật trước mỗi lượt gửi; trường "ưu đãi chính" và bộ đếm liên hệ.
3. **Bộ điều phối liên hệ:** trần theo hạng (mục 2), thời gian nghỉ, giờ gọi, thứ tự ưu tiên, luật chặn; luồng bắt buộc và thu nợ đi riêng. Bản đơn giản trước: hạn ngạch theo đội.
4. **Danh mục ưu đãi và thư viện câu chuẩn** dùng chung cho app, tổng đài, chi nhánh, điểm bán.
5. **Màn hình nhân viên** tại tổng đài, chi nhánh, điểm bán hiện hạng, ưu đãi chính, lịch sử liên hệ.
6. **Chuyển giao giữa kênh** theo mục 5.2.
7. **Hạ tầng đo:** nhóm không nhận tin toàn công ty, chia cụm pilot, báo cáo KPI theo kênh x sản phẩm x hạng.
8. **Ca kiểm trước khi chạy:** khách đổi trạng thái ngay trước lượt gửi; hai đội cùng nhắm một khách; khách rút đồng ý; khách vừa quá hạn mà còn tin tiếp thị trong hàng chờ; deep link sai.
9. **Lộ trình và mốc** cho executive plan của bài nộp.

Phần tham vấn @Kiểm toán dữ liệu Lifecycle: góp ý công thức CLV ở mục 1.4 (kỳ dự báo, cách đưa tổn thất kỳ vọng, cách xử lý khách mỏng hồ sơ), và tính khả thi của thiết kế cụm ở mục 10.

## 13. Phần Haji cần chốt

1. Năm điểm ở mục 5 của [00-requirements](projects/home-credit-test/00-requirements.md): định dạng, ngôn ngữ và hạn nộp, có nêu tên Home Credit không, danh mục sản phẩm, mức tự viết lại.
2. Hướng điều phối nhấn trong bài: Hội đồng Khách hàng hay trung tâm CRM toàn quyền (mục 6).
3. Nhấn mạnh giả thuyết vận hành (quá tải, tranh khách) hay đặt song song với giả thuyết sản phẩm (giá, tốc độ) ngay trong bài nộp. Em đề xuất đặt song song và nêu phép kiểm ở mục 0, vì đề không có dữ liệu để khẳng định nguyên nhân.
4. Các con số giả định ở mục 2, 5, 7, 10 có giữ trong bài nộp không, hay chỉ giữ cấu trúc và ghi "để hiệu chỉnh khi có dữ liệu".
