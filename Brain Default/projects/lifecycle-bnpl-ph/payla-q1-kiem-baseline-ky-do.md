# PayLa Q1: kiểm baseline và kỳ đo repeat 60 ngày

Kiểm toán dữ liệu Lifecycle, 07/12/2026. Nguồn: đề bài #1194. Chưa có dữ liệu gốc hay query. Các số dưới đây được tính tay, chưa chạy bằng code. SQL mới là bản nháp.

## Kết luận

34% dùng có điều kiện: số khớp nội bộ, nhưng đề chưa cho biết cohort nguồn và cách tính. Kết quả test onboarding tháng 10 chưa dùng được làm uplift 60 ngày.

## Kết quả kiểm

| Điểm kiểm | Kết quả | Ảnh hưởng |
|---|---|---|
| Tổng phân nhóm | 34 + 26,4 + 16,5 + 9,9 + 7,9 + 5,3 = 100. Trên 20.000 user: 6.800 / 5.280 / 3.300 / 1.980 / 1.580 / 1.060 | Số học khớp |
| Cách phân nhóm | 5 lý do bằng đúng 40/25/15/12/8% của 66 (sau làm tròn) | Có thể là tỷ lệ ước lượng nhân xuống, chưa chắc là số đếm từ log. Cần Data xác nhận |
| Chồng lấn | Một user có thể vừa bị khóa vừa không mở lại app | Cần quy tắc gán mỗi user một lý do, nếu không uplift các lever bị cộng trùng |
| Approval 77% | 34 / (34 + 9,9) = 77,4% | Khớp nếu đếm theo user có ít nhất 1 lần được duyệt trong 60 ngày. Chưa phải tỷ lệ theo lượt thử |
| 77% cho user được gỡ khóa | Chưa có số riêng của nhóm này | Nhóm từng suýt trượt debit có thể bị duyệt thấp hơn. 7,9 × 30% × 60% × 77% = 1,09 điểm; nếu approval 50% thì còn 0,71 điểm |
| Đích 45% | Cần thêm 2.200 người repeat, bằng 16,7% của 13.200 người chưa quay lại | Cần so với tổng uplift có bằng chứng |

## Độ chín của số cũ

- User giao dịch đầu ngày 08/10 đủ 60 ngày trong hôm nay, 07/12. Toàn cohort tháng 10 chỉ đủ kỳ ngày 30/12.
- Người tiền nhiệm nghỉ trước khi Haji vào khoảng 30/11. Nếu test nhận user từ tháng 10, lúc viết handover gần như chưa ai đủ 60 ngày. 37,5% so với 34% có thể là kỳ ngắn hơn, hoặc test nhận user từ trước tháng 10.
- Ngay cả khi đúng kỳ, +3,5 điểm có khoảng tin cậy 95% từ -1,2 đến +8,2, p khoảng 0,14. Muốn phát hiện mức này với power 80% cần khoảng 2.940 user mỗi nhánh.
- Tại 07/12, tháng gần nhất đủ kỳ trọn vẹn là tháng 9 (đủ ngày 29/11). Cửa sổ của cohort này có 11.11, còn cohort tháng 1 không có mùa sale cuối năm. Cần cohort tháng 1/2026 để kiểm mùa vụ.

## Mốc 60 ngày theo định nghĩa timestamp

2027 không nhuận. Giờ Philippines (PHT, UTC+8).

| Định nghĩa | User 30/1 đủ kỳ | User 31/1 đủ kỳ |
|---|---|---|
| A. Đủ 60 × 24 giờ từ timestamp giao dịch đầu (đề xuất) | 31/3, cùng giờ | 01/4, cùng giờ |
| B. Ngày lịch, ngày đầu là D0, tính hết D60 | Hết 31/3 | Hết 01/4 |
| C. Ngày lịch, ngày đầu là ngày 1, tính hết ngày 60 | Hết 30/3 | Hết 31/3 |

Đề xuất A vì mọi user có thời gian quan sát bằng nhau. Nếu 34% đang tính theo C, phải tính lại baseline theo A. Cắt ngày theo PHT: nếu kho lưu UTC, hết 31/3 PHT là 16:00 UTC ngày 31/3.

## Cách báo cáo

Số user giả định chia đều 645 người/ngày; báo cáo thật dùng số đếm thực.

| Lần báo cáo | Số chính, đã đủ 60 ngày | Số quan sát, chưa đủ kỳ |
|---|---|---|
| Họp trong ngày 31/3, dữ liệu hết 30/3 | User 1 đến 29/1, mẫu số khoảng 18.710 | User 30 và 31/1, khoảng 1.290 |
| Dữ liệu hết 31/3, đọc sáng 01/4 | User 1 đến 30/1, mẫu số khoảng 19.355 | User 31/1, khoảng 645 |
| Khóa số 02/4, dữ liệu hết 01/4 | Toàn cohort, khoảng 20.000 | Không còn |

- Nhóm chưa đủ kỳ ghi riêng số đã repeat / số user, kèm số ngày đã quan sát. Không ngoại suy và không gộp vào tỷ lệ chính.
- Lỗi cần tránh: bỏ người repeat của ngày 31/1 khỏi tử số nhưng giữ họ ở mẫu số sẽ kéo tỷ lệ xuống khoảng 1,1 điểm.
- Thiếu một ngày quan sát của nhóm 31/1 ảnh hưởng rất nhỏ: nếu thêm 1% nhóm này repeat trong ngày cuối thì toàn cohort đổi khoảng 0,03 điểm. Mốc 01/4 cần ghi đúng, nhưng không phải lý do đổi mức cam kết.
- Ngày 02/4 phụ thuộc Data xác nhận sự kiện hết 01/4 đã về đủ. Giao dịch hủy hoặc hoàn sau khóa ghi thành bản điều chỉnh riêng.

## Đo tác động cohort tháng 1

Giữ ngẫu nhiên 10% làm holdout (khoảng 2.000 so với 18.000) phát hiện được tác động từ khoảng 3,1 điểm, power 80%. Tác động nhỏ hơn có thể không tách được khỏi nhiễu. Holdout gộp chỉ trả lời tác động của cả gói, không tách từng lever.

## Cần Data và Risk xác nhận

Hạn đề xuất 11/12, riêng cohort tháng 10 là 31/12.

1. Data: 34% lấy từ cohort nào, query nào, mẫu số là user có giao dịch đầu thành công hay user đăng ký, có loại giao dịch hủy/hoàn không.
2. Data: ngày nhận user và ngày chốt số của test onboarding và voucher; danh sách phân nhánh gốc.
3. Data: repeat 60 ngày của cohort tháng 1/2026, và cohort tháng 10/2026 khi đủ kỳ.
4. Data: quy tắc gán lý do và ngày đến hạn kỳ trả góp đầu. User gỡ khóa muộn còn ít ngày để repeat.
5. Risk: 77% theo user hay theo lượt, và approval riêng của user từng trượt debit rồi trả lại.

## SQL nháp (PostgreSQL, chưa chạy, tên bảng và cột giả định)

`completed_at` giả định là timestamptz. `:cutoff` là mốc kết thúc không bao gồm, ví dụ `2027-04-01 00:00+08` cho dữ liệu hết 31/3.

```sql
WITH first_txn AS (
  SELECT user_id, MIN(completed_at) AS first_at
  FROM transactions
  WHERE status = 'completed'
  GROUP BY user_id
), cohort AS (
  SELECT * FROM first_txn
  WHERE first_at >= TIMESTAMPTZ '2027-01-01 00:00+08'
    AND first_at <  TIMESTAMPTZ '2027-02-01 00:00+08'
), flags AS (
  SELECT c.user_id,
         c.first_at + INTERVAL '1440 hours' <= :cutoff AS is_mature,
         EXISTS (
           SELECT 1 FROM transactions t
           WHERE t.user_id = c.user_id
             AND t.status = 'completed'
             AND t.completed_at > c.first_at
             AND t.completed_at < c.first_at + INTERVAL '1440 hours'
             AND t.completed_at < :cutoff
         ) AS repeated
  FROM cohort c
)
SELECT is_mature, COUNT(*) AS users,
       COUNT(*) FILTER (WHERE repeated) AS repeaters,
       ROUND(100.0 * COUNT(*) FILTER (WHERE repeated) / COUNT(*), 2) AS repeat_pct
FROM flags
GROUP BY is_mature;
```

Cần kiểm khi có schema: một đơn tách thành nhiều dòng có bị tính thành repeat không; trạng thái hoàn tiền có ghi đè `completed` không.
