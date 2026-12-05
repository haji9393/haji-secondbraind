---
type: workflow
name: Lifecycle - Mục tiêu ra journey (kèm kiểm luật nước sở tại)
slug: lifecycle-muc-tieu-ra-journey
status: 'off'
group: Marketing
description: "Biến mục tiêu kinh doanh thành journey lifecycle có nguồn, rồi bắt buộc kiểm luật và chính sách nước sở tại trước go-live khi áp playbook sang thị trường khác Việt Nam."
steps:
  - agent: cmo
    task: >-
      Chẩn đoán và thiết kế cho {{input}} theo skill marketing-strategy, file references/lifecycle-strategy.md
      (câu lệnh To/By/To/At, ROAD, PSAT, stage lượng hoá, ma trận khả thi) và references/bfsi-lifecycle-theo-nganh.md
      (câu hỏi baseline 3.3, use case theo tầng). Ghi rõ thị trường đích. Mỗi use case một dòng theo mẫu đặc tả
      Sacombank. Làm theo mục "Cách xử lý task" và trả đúng mẫu đầu ra của từng file. Mọi mức số ghi nguồn; chỗ nguồn cho nhiều dải thì trình hết làm tham khảo, không chấm đúng sai. Không đặt trần tần suất thương mại trừ khi có dữ liệu churn/unsub báo động.
      Cuối bản, lập BẢNG QUY TẮC MƯỢN: liệt kê mọi quy tắc lấy từ playbook (giới hạn liên lạc theo luật, khung giờ gửi, kênh,
      cơ chế đồng ý, lưu trú dữ liệu, nội dung chào tín dụng, nhắc nợ, đăng ký sender/template) kèm nguồn gốc.
      Không go-live, không gửi gì ra ngoài.
  - agent: agency-research-synthesist
    task: >-
      BƯỚC BẮT BUỘC: KIỂM LUẬT VÀ CHÍNH SÁCH NƯỚC SỞ TẠI. Playbook lấy Việt Nam và các thị trường trong PSTKB 6.4 làm
      ví dụ; thị trường đích khác thì phải kiểm lại. Theo kenh-tan-suat-compliance-bfsi.md mục 6, với từng dòng
      trong BẢNG QUY TẮC MƯỢN: tìm văn bản gốc của nước sở tại (luật, quy định cơ quan quản lý, chính sách nhà mạng
      và nền tảng), ghi Giữ nguyên / Phải đổi / Chưa rõ, kèm URL, tên văn bản, ngày hiệu lực, ngày kiểm.
      Với Philippines, tối thiểu kiểm: Data Privacy Act 2012 và yêu cầu NPC; quy định BSP và SEC về cho vay,
      quảng bá tín dụng, thu nợ; đăng ký sender và template SMS, giờ liên lạc khi nhắc nợ; opt-in WhatsApp;
      đồng ý theo kênh; lưu trú dữ liệu. Ưu tiên nguồn chính thức; nguồn thứ cấp ghi rõ là thứ cấp.
      Không kết luận pháp lý thay Legal: mọi dòng Chưa rõ hoặc chỉ có nguồn thứ cấp đổi thành câu hỏi cho
      Legal/Compliance của doanh nghiệp. Bàn giao bảng đối chiếu và danh sách câu hỏi.
    tools: [WebSearch, WebFetch]
  - agent: nd-kiem-chung
    task: >-
      Phản biện độc lập bản thiết kế và bảng đối chiếu luật. Kiểm: mỗi con số có nguồn; quy tắc mượn nào chưa được
      đối chiếu; dòng "Giữ nguyên" nào thiếu văn bản gốc; use case nào cần chuyển sang ô Không khả thi vì xung đột
      quy định; lịch triển khai đã đặt việc kiểm luật ở tuần đầu, song song kỹ thuật chưa (privacy sign-off 4-8
      tuần theo PSTKB 6.4). Chỉ trả lỗi Chặn và lỗi Nên sửa, kèm chỗ sửa.
    verify_agent: nd-kiem-chung
    max_retries: 1
  - agent: cmo
    task: >-
      Sửa theo phản biện, rồi trình Haji: bản journey, bảng đối chiếu luật, danh sách câu hỏi gửi Legal/Compliance.
      Ghi rõ: journey CHƯA được go-live cho tới khi Legal/Compliance trả lời bằng văn bản mọi dòng Chưa rõ.
      Dừng ở đây chờ Haji duyệt.
updated: '2026-12-05'
---
# Lifecycle - Mục tiêu ra journey

Dùng khi cần thiết kế một hệ journey lifecycle từ mục tiêu kinh doanh, đặc biệt khi đem playbook (ví dụ Việt Nam) sang thị trường khác như Philippines.

**Bước 2 là cổng bắt buộc.** Cơ sở trong nguồn:
- Mỗi thị trường cần cấu hình compliance riêng dù dùng lại playbook (PSTKB 5.2).
- Checklist compliance không thay sign-off pháp lý; privacy sign-off 4-8 tuần, chạy song song từ ngày 1 (PSTKB 6.4).
- PSTKB 1.6 và 6.4 không có Philippines.
- Đổi chính sách từng tạo thêm vòng sign-off (MBS update); xung đột pháp lý là ô Không khả thi (MBS Training).

Workflow để `status: 'off'`. Bật trên trang Workflows khi muốn dùng.
