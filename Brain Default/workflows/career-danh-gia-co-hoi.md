---
type: workflow
name: Career - Đánh giá cơ hội
slug: career-danh-gia-co-hoi
status: active
group: Sự nghiệp
description: "Gemini nghiên cứu công việc, công ty và lương. Trợ lý sự nghiệp đối chiếu kinh nghiệm và trình hướng CV để Haji duyệt."
steps:
  - agent: agency-research-synthesist
    task: >-
      Nghiên cứu cơ hội trong {{input}}. Tìm JD chính thức, mã tin, địa điểm, ngày, hạn và tình trạng tuyển nếu có.
      Tìm hiểu nhiệm vụ, phạm vi quyết định, đội, công ty, mô hình kinh doanh và tín hiệu về lý do tuyển.
      Kiểm tra lương công bố; nếu thiếu, tìm mốc tham chiếu sát cấp bậc và địa điểm, ghi nguồn, kỳ, tiền tệ,
      gross/net và phần cố định/thưởng nếu biết. Nếu nguồn chưa đủ, ghi chưa xác minh; tách ngân sách của công ty
      khỏi dữ liệu so sánh. Ưu tiên nguồn gốc và ghi URL, ngày kiểm; phân biệt dữ kiện với giả thuyết.
      Bàn giao tóm tắt, nguồn và câu hỏi có thể đổi quyết định. Không chấm Haji, hướng CV hay liên hệ bên ngoài.
    tools: [WebSearch, WebFetch]
  - agent: tro-ly-su-nghiep
    task: >-
      TẦNG 1, CHIẾN LƯỢC, theo skills/haji-career/references/haji-cv-builder.md mục 0-1 (mẫu trang chiến lược).
      Đọc {{input}} và bàn giao nghiên cứu {{prev}}, kiểm lại nguồn có thể đổi kết luận. Nếu hồ sơ cơ hội đã có trang chiến lược
      Haji duyệt mới hơn {{input}}, trả LƯỢT CŨ và dừng. Mở brief Career, hồ sơ cơ hội nếu có, haji-cv-evidence-bank.md và
      haji-job-targeting.md, đối chiếu lịch sử ứng tuyển cùng công ty. Viết trang chiến lược: góc nhìn tuyển dụng (bài toán và nỗi
      lo của hiring manager), chân dung ứng viên họ hình dung, luận điểm 1 câu, bảng bằng chứng tương đương khớp theo bản chất bài
      toán và framework chứ không theo tên gọi JD, 3 điểm khoe, kiến trúc thông điệp (vai từng khối, Highlights không tên client),
      bẫy Red List riêng của JD, rồi quyết định cần duyệt: Capability/Direction, bản nền, format, kênh, 2-3 headline, tối đa 3 câu hỏi.
      Lưu vào hồ sơ cơ hội có phiên bản chờ duyệt, thêm hoặc sửa dòng trong projects/career/tien-do-ung-tuyen.md. Gửi Haji link hồ
      sơ, bản tóm và kết luận lương theo độ chắc của nguồn. Dừng ở đây.
    tools: [WebSearch, WebFetch]
updated: '2026-11-29'
---
Dùng khi có JD cần theo sâu. Người nghiên cứu bàn giao cho Trợ lý sự nghiệp. Sau khi Haji chốt phiên bản brief, dùng workflow viết CV.
