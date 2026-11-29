---
type: workflow
name: Career - Viết và phản biện hồ sơ
slug: career-viet-va-phan-bien-ho-so
status: active
group: Sự nghiệp
description: "Trợ lý viết nháp theo trang chiến lược, Người phản biện đọc như hiring manager, GPT chuốt câu, Trợ lý kiểm Red List rồi giao link."
steps:
  - agent: tro-ly-su-nghiep
    verify_agent: nd-kiem-chung
    max_retries: 1
    task: >-
      TẦNG 2, THỰC THI. Đọc {{input}}, mở hồ sơ cơ hội và kiểm trang chiến lược Haji đã duyệt (phiên bản). Nếu hồ sơ có trang
      chiến lược mới hơn phiên bản trong {{input}} hoặc CV đã giao link sau khi {{input}} được tạo, trả LƯỢT CŨ và dừng. Nếu thiếu
      xác nhận hoặc phản hồi làm đổi định vị, trả CHỜ CHỐT BRIEF kèm việc cần Haji chốt. Nếu ĐÃ CHỐT: đọc
      skills/haji-career/references/haji-cv-builder.md mục 1-3, haji-cv-evidence-bank.md và haji-cv-review-rubric.md. Sao chép bản
      nền đã chốt trong thư mục CV trên Drive (tên CV_Phuong Hoang_Apply for [Company]) nếu chưa có bản sao, ghi ngay link và phiên
      bản vào hồ sơ. Viết bản nháp theo kiến trúc thông điệp đã duyệt: mỗi khối một vai, mỗi ý một lần, Highlights không tên client,
      mọi khẳng định trong Summary có bullet chứng minh, bản nền là sàn. Trả bàn giao gồm link, revision, bảng ý nào nằm ở khối nào.
      Không xuất PDF, không đổi quyền chia sẻ, không liên hệ nhà tuyển dụng.
      TIÊU CHÍ ĐỌC LẠI (Người phản biện độc lập, haji-cv-review-rubric.md mục 1-3): mở đầu bằng Góc nhìn (hiring manager đúng
      vị trí), Quan điểm (trang chiến lược đã duyệt, phiên bản), Cơ sở. Đọc CV trên Drive TRƯỚC khi mở trang chiến lược, viết lại 3
      câu Haji làm gì, ở tầm nào, mạnh nhất ở đâu, rồi so với luận điểm và chân dung ứng viên. Chấm theo thứ tự chiến lược, rồi thực
      thi (vai khối, ý lặp, Summary không có bằng chứng, tên client trong Highlights). Không chấm câu chữ hay quy trình. Mỗi nhận xét
      ghi vị trí, câu trích, cơ sở, mức, cách sửa. pass=false CHỈ khi còn lỗi Chặn. Với LƯỢT CŨ hay CHỜ CHỐT BRIEF, pass=true chỉ khi
      điều kiện dừng là đúng.
  - agent: copywriter
    verify_agent: tro-ly-su-nghiep
    max_retries: 1
    task: >-
      TẦNG 3, CHUỐT CÂU. Đọc {{prev}}. Nếu LƯỢT CŨ hoặc CHỜ CHỐT BRIEF, chuyển nguyên trạng thái, không sửa Drive. Nếu có lỗi Nên sửa
      từ lượt đọc lại, sửa trước. Rồi chuốt từng câu trên cùng file Drive theo skills/haji-writing/references/humanizer.md và giọng
      của bản nền: không thêm hay bớt ý, không dài hơn bản nháp, giữ nghĩa nghiệp vụ, bỏ chữ thừa và ý lặp nhưng không cắt mệnh đề
      mục đích hay bằng chứng, không đổi cấu trúc khối, headline đã duyệt, hình, màu, font. Trả link, revision và bảng câu trước và
      sau cho mọi câu đã đổi.
      TIÊU CHÍ KIỂM CUỐI (tầng 4, Trợ lý sự nghiệp, haji-cv-review-rubric.md mục 2 vòng 2): Góc nhìn (người kiểm sự thật), Quan điểm
      (trang chiến lược đã duyệt), Cơ sở (haji-cv-evidence-bank.md mục cụ thể, Red List và Framing mục F). Mở CV trên Drive, so bảng
      trước và sau xem có lệch nghĩa hay thêm ý không, kiểm từng số (kỳ, mẫu số, chủ thể), Red List, chức danh và mốc, headline, tràn
      chữ, 2 trang và format. pass=false CHỈ khi có lỗi Chặn (sai sự thật, Red List, lệch nghĩa, hỏng hiển thị, sai mẫu).
  - agent: tro-ly-su-nghiep
    task: >-
      Đọc {{prev}} và {{input}}. Nếu LƯỢT CŨ, dừng kèm một dòng lý do. Nếu CHỜ CHỐT BRIEF, báo nội dung Haji cần chốt và dừng. Với bản
      đạt, đối chiếu đúng link và revision đã kiểm, ghi link, phiên bản, trạng thái chờ Haji duyệt và bước tiếp theo vào hồ sơ cơ hội
      và projects/career/tien-do-ung-tuyen.md. Trình Haji link CV online kèm 2-3 điểm cần duyệt. Chỉ xuất PDF khi Haji yêu cầu. Chỉ
      ghi đã nộp khi Haji xác nhận.
updated: '2026-11-29'
---
Dùng sau khi Haji duyệt trang chiến lược (tầng 1). Tầng 2: Trợ lý viết nháp, Người phản biện độc lập đọc như hiring manager. Tầng 3: Copywriter (GPT) chuốt câu kèm Humanizer. Tầng 4: Trợ lý kiểm Red List, sự thật, lệch nghĩa và hiển thị. Chỉ lỗi Chặn mới trả bản, mỗi tầng sửa tối đa 1 lần. Thước đo: [[skills/haji-career/references/haji-cv-review-rubric]].
