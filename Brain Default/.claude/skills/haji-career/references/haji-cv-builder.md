> Gộp từ skill cũ `haji-cv-builder` ngày 2026-11-18. Mô tả gốc: Viết hoặc chỉnh CV cho Haji theo JD: chọn kênh, chấm độ phù hợp, chọn lane, ráp nội dung từ kho dữ kiện, chạy checklist, xuất bản 2 cột.


# Haji CV Builder - cách làm và cách viết

## Khi nào dùng

Viết hoặc chỉnh CV cho Haji theo JD: chọn kênh nộp, chấm độ phù hợp, chọn lane, ráp nội dung từ kho dữ kiện, viết đúng văn phong, chạy checklist rồi xuất bản 2 cột.

Skill này là quy trình. Dữ kiện nằm ở `haji-cv-evidence-bank`, định hướng, kênh nộp và lịch sử nộp nằm ở `haji-job-targeting`. Luôn load cả hai trước khi viết (trong Javis: đọc `skills/haji-career/references/haji-cv-evidence-bank.md` và `skills/haji-career/references/haji-job-targeting.md`).

CV là một lập luận tuyển dụng được xây từ dữ kiện đã kiểm. Bản nền giúp giữ cấu trúc và câu đã tốt. Lý do tuyển, tiêu chí JD và bằng chứng quyết định câu nào được chọn, sửa hoặc bỏ. Số chưa có trong Evidence Bank cần Haji xác nhận trước khi dùng.

## 0. Lõi: bản v1 phải sát ngay từ đầu

Chuẩn đo là ca TNEX: v1 chỉ cần 1 vòng sửa lớn và 2-3 câu nhỏ. Ca Zalo Open Platform (11/2026) sai toàn bộ từ v1 vì đọc Haji theo chức danh, lane có sẵn và đi săn khoảng trống, rồi tốn 6 phiên bản. Vì vậy:

- **Đối chiếu việc thật trước, chọn lane sau.** Với từng chức năng trong JD, ghi Haji đã làm việc gì giống vậy, ở đâu, kết quả gì (lấy từ kho dữ kiện và CV gốc). Bắt đầu từ điểm mạnh khớp, khoảng trống xếp sau. Không đóng khung Haji theo chức danh (CS Lead) hay theo phía vendor/in-house.
- **Nếu không lane nào khớp**, dựng khung nhóm năng lực theo chuỗi giá trị của chính JD, ghi rõ là khung mới, viết 1 khối Insider mẫu để Haji duyệt trước khi viết cả CV.
- **Nghĩ như Haji kể việc của mình**: câu chữ phải là việc Haji nhận ra mình đã làm. Nếu Haji phải giải thích lại bản chất công việc, lỗi nằm ở trục kể, chốt lại trục chứ không vá câu.

## 1. Quy trình 4 tầng, 2 điểm duyệt

Thứ tự tư duy cố định: **Chiến lược -> Thực thi -> Chuốt câu -> Red List và sự thật**. Lỗi tầng trên không vá được bằng câu chữ tầng dưới; bị chê ở tầng nào thì quay về đúng tầng đó (chốt 29/11/2026).

| Tầng | Làm gì | Ai | Đầu ra |
|---|---|---|---|
| 1. Chiến lược | Góc nhìn tuyển dụng, chân dung ứng viên, luận điểm, bằng chứng tương đương | Trợ lý sự nghiệp, sau bàn giao của Người nghiên cứu | Trang chiến lược trong hồ sơ cơ hội. **Haji duyệt (điểm 1)** |
| 2. Thực thi | Kiến trúc thông điệp, bản nháp trên bản sao Drive từ bản nền | Trợ lý sự nghiệp, Người phản biện độc lập đọc lại | Bản nháp v1 |
| 3. Chuốt câu | GPT chuốt kèm Humanizer: không thêm bớt ý, không dài hơn nháp, giữ nghĩa nghiệp vụ | Copywriter (GPT) | Bản chuốt trên cùng file |
| 4. Red List và sự thật | Số, kỳ, mẫu số, chủ thể, Red List, hiển thị | Trợ lý sự nghiệp | Link giao Haji. **Haji duyệt (điểm 2)** |

Người viết nháp là người giữ chiến lược (Trợ lý), để ý định không rơi khi bàn giao. GPT chỉ chuốt, không viết lại cấu trúc.

### Trang chiến lược (tầng 1), mẫu

1. **Góc nhìn tuyển dụng:** hiring manager là ai, bài toán họ phải giải trong 6-12 tháng đầu, họ sợ tuyển sai ở điểm nào. 2-4 dòng, suy từ JD và bàn giao nghiên cứu.
2. **Chân dung ứng viên họ hình dung:** nền tảng, ngành, tầm, tín hiệu họ cần thấy trong 6 giây đầu.
3. **Luận điểm:** 1 câu, vì sao Haji giải được đúng bài toán đó.
4. **Bằng chứng tương đương:** bảng `bài toán JD | việc thật Haji cùng bản chất, cách làm hoặc framework | client ví dụ | mức khớp`. Hiếm việc nào gọi tên hay làm y hệt JD; khớp theo bản chất bài toán và cách tiếp cận, không theo tên gọi. Có việc cùng bản chất thì viết là năng lực, không ghi thành khoảng trống. Mỗi chức năng là năng lực lặp lại trên nhiều client, client chỉ là ví dụ.
5. **3 điểm khoe:** bằng chứng mạnh nhất, đặt ở nơi người đọc thấy trong 6 giây.
6. **Kiến trúc thông điệp:** vai của từng khối (mục 3, "Kiến trúc thông điệp") và ý nào nằm ở khối nào. Mỗi ý xuất hiện đúng một lần.
7. **Bẫy Red List và framing riêng của JD này:** chỗ JD gọi đúng chữ nằm trong Red List, và cách nói thay đã có trong kho dữ kiện.
8. **Quyết định cần Haji duyệt:** bản nền, format (2 cột hay ATS), kênh nộp, 2-3 headline, Capability/Direction, tối đa 3 câu hỏi. Rồi DỪNG.

**Tầng 1, một lượt trả lời, rồi DỪNG:**
1. **Nhận đầu vào.** JD (text, link hoặc ảnh), công ty, kênh dự kiến. Với workflow, đọc bàn giao nghiên cứu trước khi chấm. Khi lọc nhanh trong chat, tra thêm phần có thể đổi kết luận. Với CV đang chỉnh, mở đúng bản hiện hành (link Slides trong hồ sơ cơ hội).
2. **Chọn kênh trước khi viết** (theo mục Kênh nộp trong `haji-job-targeting`):
   - Vị trí Head / Director / Senior Manager in-house: tìm referral trước. Kiểm tra trong mạng lưới 70+ tổ chức cũ, Insider alumni, người quen ở công ty đích. Đề xuất 1-3 người có thể đưa CV vào.
   - Portal ATS: chỉ khi khoảng cách chức danh nhỏ, hoặc không có đường referral. Trước khi nộp, soạn sẵn câu trả lời knockout.
   - LinkedIn: nộp kèm message cho recruiter/hiring manager trong 24 giờ.
3. **Viết trang chiến lược** theo mẫu trên, lưu vào `projects/career/co-hoi/<cong-ty-vi-tri>.md`. Ngắn, không trích nguyên văn nguồn dài. Rồi DỪNG chờ Haji duyệt.

**Tầng 2-4, sau khi Haji duyệt trang chiến lược:**
5. **Chọn và đọc bản nền nội dung** theo công việc cần chứng minh. Ưu tiên bản Haji chỉ định. Ghi đoạn có thể giữ nguyên, đoạn cần chuyển hoặc chỉnh và lý do. Mẫu hai cột hoặc ATS đã có được chọn riêng theo kênh. Tra thư mục CV trên máy (`Downloads/02_Sự nghiệp/CV & Ứng tuyển 2026`) hoặc thư mục tương ứng trên Drive. Dùng thế hệ từ 19/10/2026 trở đi, áp dụng Evidence Bank hiện hành trước khi tái sử dụng bất kỳ bản nào:
   - CS: `CV_Phuong Hoang_Apply for Younet Media` (benchmark văn phong experience). Trước khi dùng phải sửa: "kept NPS above 90" → "90%+ client satisfaction rate"; bỏ "2 to 6 months"; "Account & Project Executive" → "Senior Project Management Specialist".
   - CX: `CV_Phuong Hoang_Apply for ILA`
   - CRM / CVM: `CV_Phuong Hoang_Apply for Home Credit` hoặc KFC
   - Growth / Lifecycle: MoMo, Billease, TNEX (TNEX là bản đã duyệt gần nhất, ráp từ MoMo + Billease)
   - Platform / Ecosystem: chưa có bản nền đúng lane; dùng bản gần nhất về nghiệp vụ (MKC, MoMo B2B2C) và khung mục 4
   - Transformation / Product: `CV_Phuong Hoang_Apply for Phuc Long` (sửa "2 to 6 months" và dòng team theo mục G của evidence bank)
   - BFSI Transformation: `Phuong_Hoang_Transformation_CX Strategy_BFSI.pptx`
   - Chọn bản tháng 11 khi sát nhiệm vụ: Billease (giao dịch lại và dùng thêm sản phẩm tài chính), NAB (cá nhân hóa đa kênh, một cột), STERRY (email/SMS và mua lại), WinCommerce WinX (membership và loyalty), MoMo User Growth & B2B2C (người dùng và đối tác), GBIA (CX, điểm chạm và RFP), Merap (CX governance, một cột), Carlsberg (PMO và theo dõi giá trị), MKC (tư vấn giải pháp MarTech), Freestar (quản trị khách hàng SaaS).
   - **Không dùng làm nền:** `CV_Phuong Hoang_Apply for Chubb Vietnam`, `CV_Phuong Hoang_Apply for AIA Vietnam`, `Phuong Hoang_CV_ Apply for AIA` và mọi bản trước 19/10. Các bản này chạm Red List và trái quy tắc hiện tại.
   - Mọi bản nền: rà lại số Sacombank theo mục E3 evidence bank (bản ILA và Home Credit trước 29/10 còn ghi "digital transactions 65%" như tăng trưởng).
6. **Biên tập từ bản gốc.** Giữ câu hoặc đoạn đã có chiều sâu. Chuyển thứ tự, sửa phần cần đổi theo vai hoặc bổ sung bằng nguồn đã xác nhận. Khi rút một ca, giữ chi tiết cho thấy Haji đã phán đoán, trực tiếp làm hoặc chịu trách nhiệm gì và kết quả đi đến đâu. Xếp ý theo kiến trúc thông điệp đã duyệt trước khi sửa câu.
7. **Đặt nội dung vào mẫu có sẵn.** Giữ đường đọc dễ quét của mẫu đã chọn. Dành phần đầu cho phạm vi thật và bằng chứng mạnh, đưa chi tiết bổ trợ xuống sau.
8. **Tầng 3, chuốt câu (Copywriter dùng GPT).** Chuốt theo [Humanizer](../../haji-writing/references/humanizer.md) và giọng của bản nền. Không thêm hay bớt ý, không dài hơn bản nháp, mỗi câu đổi phải giữ nghĩa nghiệp vụ. Ngắn gọn nghĩa là bỏ ý lặp và chữ thừa, không cắt mệnh đề mục đích ("để làm gì") hay bằng chứng.
9. **Tầng 4, Red List và sự thật (Trợ lý).** Đối chiếu từng số với kho dữ kiện (kỳ, mẫu số, chủ thể kết quả), Red List và Framing mục F, so độ chuốt với bản nháp xem có lệch nghĩa, rồi kiểm hiển thị (tràn chữ, 2 trang). Không đưa bảng kiểm dài vào chat. Thước đo: [thước đo phản biện CV](haji-cv-review-rubric.md).
10. **Bản nền là sàn, không phải gợi ý.** JD cùng lane với một CV đã gửi (vd ShopBack và BillEase): sao chép đúng bản đó, giữ nguyên mọi dòng, chỉ sửa phần lệch (headline, câu cuối summary, dòng chạm Red List hay luật mới). Mỗi dòng cắt hoặc thay phải ghi lý do trong hồ sơ cơ hội. Phản biện vòng 2 đối chiếu từng dòng với bản nền; độ dài hụt quá ~10% là lỗi Chặn. (Haji chỉ ra 27/11/2026: bản ShopBack viết lại từ đầu hụt 1/3 nội dung, mất ROI 4-6x, playbook khu vực, FPT Shop/CellphoneS.) Trước khi giao, đối chiếu bộ điểm nổi bật cố định: summary có số và việc dẫn đa chức năng về doanh thu; ROI 4-6x kèm đỉnh 18x/50x; 73% gia hạn 2-3 chu kỳ; playbook khu vực hoặc 13 thị trường; 300+ người đào tạo; sản phẩm 2 lên 40+ và migration nền tảng khi khớp JD. Thiếu mục nào phải ghi lý do. (Haji chê lần nữa 30/11/2026 ở Binance: v1 lấy nhầm nền Home Credit, summary không số.)
11. **Giao bản duyệt trong ngày, tối đa 30 phút mỗi CV.** Sao chép deck CV nền trong thư mục CV trên Drive, viết thẳng trên bản sao Google Slides, kiểm hiển thị (tràn chữ, 2 trang) rồi gửi link. Chỉ xuất PDF khi Haji xác nhận. Dùng bản một cột khi kênh ATS yêu cầu.
12. **Vòng sửa: sửa tại chỗ.** Haji góp ý câu nào sửa câu đó trên cùng file, giữ nguyên link. Không tạo phiên bản mới mỗi vòng, không viết lại phần Haji không chê. Khi một headline hoặc câu bị chê, chẩn đoán lỗi thuộc tầng nào (chiến lược, thực thi hay câu chữ) và neo vào câu đã duyệt trước khi đưa phương án mới.
13. **Sau khi xong:** ghi phiên bản và trạng thái nháp hoặc đã duyệt vào hồ sơ cơ hội. Ghi đã nộp trong [bảng tiến độ](projects/career/tien-do-ung-tuyen.md) khi có xác nhận nộp, kèm kênh và ngày. Khi có phản hồi, ghi điều quan sát được và bài học có thể kiểm trước khi đề xuất thay đổi định hướng. Nêu các dữ kiện mới cần Haji xác nhận để bổ sung kho bằng chứng.

## 2. Gợi ý cấu trúc CV 2 trang, 2 cột

**Trang 1**
- Phần đầu dùng chung: TÊN (dòng riêng) → Headline (dòng riêng) → Contact (1 dòng) → Summary (3-4 câu).
- Cột chính: PROFESSIONAL EXPERIENCE → Consultant (2-3 bullet sát JD) → Insider One (descriptor, chức danh, Scope và những nhóm năng lực quan trọng nhất). Nếu bằng chứng Insider One mạnh hơn hẳn và vai trò Consultant ít liên quan, có thể mở thẳng bằng Insider One như bản MKC.
- Cột phụ: AT A GLANCE (6-7 dòng) → TOP SKILLS (3-4 nhóm, mỗi nhóm 3-5 keyword). Đưa PORTFOLIO lên ngay sau TOP SKILLS khi độ phủ ngành là bằng chứng tuyển dụng chính (GBIA, Carlsberg). Đưa TOOLS lên vị trí đó khi nền tảng hoặc kênh là tiêu chí sàng lọc (Billease, WinX, MKC). Kiểm chỗ thực tế sau khi ráp.

**Trang 2**
- Cột phụ: PORTFOLIO và TOOLS nếu chưa xuất hiện ở trang 1 → EDUCATION → LANGUAGES. Rút hoặc bỏ PORTFOLIO nếu bằng chứng ngành và khách hàng đã rõ trong Experience, như Freestar.
- Cột chính: PROFESSIONAL EXPERIENCE (CONTINUED): các nhóm còn lại → Team leadership → dòng 3rd Shareholder → DIGITAL AGENCIES.

Nhóm năng lực khớp JD nhất và client example mạnh nhất phải nằm trọn trên trang 1.

**Xếp bằng chứng theo đường đọc:** Headline nêu nhiệm vụ tuyển dụng và kết quả → Summary giải thích cách Haji từng tạo kết quả → Scope xác định phạm vi trách nhiệm → nhóm Experience và case cho thấy cách làm → At a Glance đưa các số giúp người đọc quét nhanh. Có thể dùng Scope/Impact như GBIA và Billease, hoặc Mandate/Approach/Impact như WinX khi cần làm rõ phần việc phía Insider One và phần làm cùng đội khách hàng. Chọn các dòng có thông tin riêng, tránh lặp cùng một số ở Summary, Impact, At a Glance và case.

**Bản ATS:** 1 cột, Calibri/Aptos 10.5-11pt, lề 1.5-1.7cm, không bảng/icon/thanh kỹ năng, contact trong body (không header/footer), tiêu đề chuẩn (Summary, Experience, Skills, Education), ngày MM/YYYY. **Tên và chức danh luôn ở hai dòng/đoạn riêng**, không chung một dòng in đậm, vì parser sẽ đọc cả dòng là tên.

### Mẫu ATS 1 cột

Mẫu cấu trúc ATS: [CV ShopBack bản Claude](../../../projects/career/mau-cv/mau-ats-crm-shopback-claude.txt) (file gốc `.docx` cùng thư mục). Thứ tự: tên, headline, contact, Summary, Highlights, Experience Insider chia theo nhóm năng lực (mỗi nhóm 1 câu năng lực chung rồi ca ví dụ), dòng Portfolio, Agencies, Skills, Tools, Education & Languages. Dùng cấu trúc và độ sâu của mẫu; riêng Highlights của mẫu còn tên client, khi dùng lại phải đưa về tầm danh mục theo mục 3.

## 3. Từng khối, công thức viết

**Headline:** công thức `[DIRECTION] | [VISION của direction đó]`, viết hoa, khớp tên vị trí. Vế vision là góc nhìn nghề của Haji về giá trị tạo ra (thường mang doanh thu hoặc giá trị đo được), KHÔNG mô tả sản phẩm hay khách hàng của nhà tuyển dụng, KHÔNG nhịp khẩu hiệu hay hình ảnh, KHÔNG tự xưng. Lane không phải CS thì không mở bằng "Customer Success". Lời hứa trong headline phải có bằng chứng trong thân CV. Đã duyệt:
- CUSTOMER GROWTH | TURNING CUSTOMER DATA INTO MEASURABLE REVENUE (TNEX)
- CRM & LOYALTY | TURNING RELATIONSHIPS INTO RECURRING REVENUE
- CUSTOMER SUCCESS | SUSTAINABLE CLIENT GROWTH & BUSINESS IMPACT
- CUSTOMER EXPERIENCE | CONSISTENT, MEASURABLE, BUILT TO SCALE
- CVM & LIFECYCLE | RIGHT CUSTOMER, RIGHT CHANNEL, RIGHT COST
- DIGITAL TRANSFORMATION | FROM VISION TO EXECUTION, ALWAYS IMPROVING
- Transformation & CX Strategy Lead | Banking & Financial Services
- CRM & LIFECYCLE | TURNING EXISTING CUSTOMERS INTO REPEAT REVENUE (Billease)
- EMAIL & SMS LIFECYCLE | TURNING FIRST-TIME BUYERS INTO REPEAT CUSTOMERS (STERRY)
- MEMBERSHIP & LOYALTY | TURNING MEMBERS INTO RECURRING REVENUE (WinX)
- USER GROWTH & B2B2C | GROWTH THAT COMPOUNDS ACROSS MERCHANTS & USERS (MoMo)
- STRATEGY & TRANSFORMATION PMO | FROM PLAN TO MEASURED VALUE (Carlsberg)

**Cách chọn headline:** đề xuất 2-3 phương án cùng khuôn với headline đã duyệt. Có thể dùng một dòng mô tả trực tiếp như `Channel Personalisation & Lifecycle Marketing` của NAB. Haji đã từ chối: "growth that costs less because customers come back", "turning insight into how the business operates" và 5 headline TNEX trong evidence bank mục H ("more products per customer...", "wallet share...", "more of each customer's finances in one app", "when the second product comes easily", "active users who stay and use more"). Bị chê thì không đổi chữ vòng vòng: nêu lỗi (mô tả sản phẩm của họ, khẩu hiệu, thiếu giá trị) rồi neo lại khuôn đã duyệt.

**Contact:** `+84 81 222 6707 · hoangphuong9393@gmail.com · linkedin.com/in/haji9393 · Ho Chi Minh City`. Requirement cứng trả lời được bằng 1 dòng (onsite, múi giờ, travel, ngày bắt đầu) thì thêm ngay dưới contact.

**Summary (3-4 câu ngắn, ngôi thứ ba, mở bằng cụm danh từ):**
1. **Định vị và phạm vi:** `[Direction] professional with an 11-year career, including 7 years [làm gì] across 70+ organizations in [ngành khớp JD].` Chọn ngành và phạm vi giúp đọc đúng kinh nghiệm. Giữ tách 11 năm sự nghiệp và 7 năm chuyên môn liên quan, có thể đặt 70+ ở câu sau hoặc Scope nếu câu mở quá tải. Công thức này chỉ dùng cho cấp Manager trở xuống (như mẫu ATS ShopBack). Cấp Head trở lên không dùng: viết ở tầm người sở hữu kết quả kinh doanh (Zalo 26/11/2026).
2. **Cách làm:** chọn 2-3 động tác theo thứ tự công việc và mục tiêu. Ví dụ Billease chọn phân khúc, đề xuất ưu đãi và kích hoạt lại; GBIA đi từ khung trải nghiệm và business case đến triển khai và cải tiến; Carlsberg đi từ kế hoạch đến mốc triển khai, báo cáo và quyết định.
3. **Bằng chứng hoặc thước đo:** lấy một kết quả đã có trong Evidence Bank, đúng KPI và đúng phép so sánh; hoặc nêu KPI dùng để đánh giá nếu một con số cần thêm ngữ cảnh. CS có thể dùng ARR hay độ rộng danh mục; Lifecycle ưu tiên giao dịch lại, chuyển đổi hoặc doanh thu tăng thêm; CX/PMO ưu tiên adoption, độ bền hoặc lợi ích đã đo.
4. **Bước chuyển, khi cần:** nói rõ phạm vi muốn đảm nhận ở vị trí mới, nhất là chuyển từ partner-side vào in-house, sang bài toán sản phẩm mới hoặc làm remote khi JD yêu cầu. Kết thúc bằng việc muốn làm cho doanh nghiệp, chẳng hạn xây trải nghiệm khách tại một sân bay mới (GBIA). Nếu đã khớp vai trò như Freestar, có thể dừng sau định vị, bằng chứng và cách làm.

Cấm trong summary: chữ "I", tên client, chữ "clients", giọng agency/vendor, "SaaS" trong danh sách ngành, "experienced in", "strong background in", "skilled in", liệt kê dài, câu nối nhiều "and", số không liên quan JD (renewal, NPS, ví dụ AI không thuộc summary CX/Transformation).

**Khối Consultant:** tiêu đề `CONSULTANT`, dòng phụ `[Mảng theo lane] & Business Operations, 07/2026 – Present`, 2-3 dòng `[Tổ chức]: [đã làm gì]`, chọn theo lane. Golf House: nêu tên khi Haji đã xác nhận cho CV đó. Có thể bỏ cả khối khi CV cần dừng ở Insider One để tập trung (TNEX đã bỏ).

**Khối Insider One:**
- `INSIDER ONE`
- `Global CDP and customer engagement platform, Gartner Magic Quadrant Leader 5 years running`
- `Customer Success Lead, 06/2022 – 06/2026 · promoted from Customer Success Manager (01/2019 – 05/2022)`
- Dòng Scope theo lane, ví dụ: `Scope: accountable for [strategy, implementation, adoption and results] across a 70+ organization portfolio in Vietnam, Laos and Myanmar, from the first workshop to renewal.`
- Chọn đoạn văn hoặc bullet theo mạch nghiệp vụ. Nhóm các ca theo quyết định hoặc trách nhiệm khi cách nhóm giúp đọc nhanh.

**Bullet năng lực:** nói rõ hành động, phạm vi và kết quả nếu đã có bằng chứng. Tối đa 2 dòng. Thêm ngữ cảnh khi người đọc cần biết vì sao Haji chọn cách làm đó hoặc nhóm nào có quyền quyết. Mẫu độ sát đã duyệt: evidence bank mục H (activation journeys, paid-to-owned data points, journey theo ưu tiên kinh doanh, review số trước khi lên leadership).

**Client example:** 1 dòng ngắn `[Client]: [đã làm X], [kết quả]`. Kết quả kinh doanh của client dùng `contributing to`. Không rải tên client vào bullet năng lực. Số phải đúng phép so sánh gốc (ví dụ Sacombank: "players made 65% more digital transactions than non-players", không phải "grew 65%").

**Phạm vi trong RFP và thương mại:** dùng hành động đã xác nhận như `co-drafted RFP requirements and evaluation criteria`, `ran bidder-side proofs of concept`, `provided pricing input` hoặc `negotiated renewal and expansion terms`. Giữ vai trò góp ý giá, đàm phán và quyền phê duyệt theo bằng chứng của từng case. Khi dùng ROI hay incremental lift, kiểm mẫu số, kỳ đo, baseline và nhóm đối chứng theo từng claim.

**Dòng ghi nhận:** `Named 3rd Shareholder at Insider One Vietnam in 2022, with headquarters recognizing a market playbook other regions went on to use.` Một dòng, cuối khối Insider, không nêu giá trị cổ phần. **Chỉ xuất hiện 1 lần, không lặp ở At a Glance.**

**Agency:** `DIGITAL AGENCIES · IDM, Alpha Leapers, Climax Interactive, Biz-Eyes` / `Senior Project Management Specialist, 09/2015 – 12/2018` / 2 bullet (15+ dự án; website đặt vé VNA + revamp 4,584 trang; SEO VNA nếu JD cần).

**Tên file:** `CV_Phuong Hoang_Apply for [Company]`.

**At a Glance:** số nổi bật và năng lực khác biệt khớp JD (kênh, ngành, tăng trưởng, kết quả). Không dùng số đếm chung chung kiểu "70+ organizations". Không đặt 3rd Shareholder. Format: `[số]  [nhãn ngắn]`. Dòng kinh nghiệm viết `11 years  career, 7 in [lane]`.

**Top Skills:** keyword ngắn, đúng kỹ năng thật, 3-4 nhóm có tên. Không văn xuôi, không jargon chung chung (RAID, SteerCo facilitation nếu không có bằng chứng), không ghi tên nền tảng (Insider One) như một skill.

**Portfolio:** tên client nhóm theo ngành, tên nhóm theo góc JD (vd CX: Multi-site service brands, High-consideration purchases, Trust & compliance-sensitive, Membership & lifecycle).

### Kiến trúc thông điệp (tầng 2)

Mỗi khối một vai, mỗi ý xuất hiện một lần:
- **Headline:** định vị hoặc vision, không phải nhãn nghề hay mô tả sản phẩm của nhà tuyển dụng.
- **Summary:** Haji là ai, ở tầm nào, cách làm, một bằng chứng. Mọi khẳng định trong Summary phải có bullet chứng minh bên dưới.
- **Highlights:** tầm danh mục (thị trường, ngành, kênh, quy mô, ROI trung bình). **Không tên client**: ca cụ thể thuộc Experience (Haji chê ở ShopBack 28/11/2026).
- **Câu mở khối Insider:** phạm vi và cách làm việc với các team của client; không nhắc lại Summary.
- **Experience:** bằng chứng theo nhóm năng lực, mỗi ca chỉ kể ở một chỗ.
- **Skills/Tools:** từ khóa ATS, không lặp câu kể.

"Dài dòng" nghĩa là ý lặp giữa các khối, không phải số chữ. Sửa bằng cách giao lại vai cho từng khối, không cắt bằng chứng hay mệnh đề mục đích.

## 4. Gợi ý nhóm năng lực theo lane

Nhóm phải tách bạch, không trùng tên hay nội dung.

**CS:** Onboarding and adoption · Retention, renewal and account growth · Client governance and stakeholder management · Team leadership and CS operations · Product and company growth · CX, CRM strategy and enablement.

**CX:** CX strategy and journey design · Service standards and consistency · Voice of customer, risk and measurement · CX technology and channel deployment · Stakeholder alignment and change adoption · Team, product and operating model.

**CRM / CVM / Lifecycle:** Lifecycle strategy and segmentation · Campaign orchestration, cross-sell and upsell · Measurement, data and product feedback · Technology and channel efficiency · Stakeholder alignment and digital sales · Team leadership.

**Growth** (đã dùng trong CV TNEX được duyệt, MoMo, Billease): Growth strategy and funnel ownership · Paid-to-owned orchestration and budget efficiency · Gamification, activation and MAU · Cross-sell and lifecycle revenue · Experimentation and measurement · Cross-functional leadership.

**Platform / Ecosystem** (khung mới từ ca Zalo, CẦN Haji duyệt trước khi dùng; dựng lại theo chuỗi giá trị của từng JD): Vertical insight and use case selection · New products from shared client needs · Go-to-market for new products in Vietnam · Adoption and two-sided value (merchant, end-user) · Cross-functional delivery and renewal accountability · Partners and ecosystem. Bằng chứng chính ở evidence bank E8, E1 (product, playbook), E3 (B2B2C).

**Digital Transformation / Product mindset:** Product discovery and roadmap · Pilot, delivery and portfolio management · Data standards and platform integration · Adoption, training and change · Retail, loyalty and conversion (đổi theo ngành JD) · Value tracking, reporting and AI · Team leadership.

**BFSI Transformation:** dùng khối BFSI trong evidence bank; thứ tự client mặc định MBS → TP Bank → Generali → Sacombank → ACB → Wavemoney/U-money/Unitel → Vietnam Airlines.

**Năng lực phải có mặt rõ ràng ở các lane CX / CRM / Transformation** (không nhắc lướt):
- Channel deployment: tư vấn kênh theo giai đoạn lifecycle, triển khai trọn 9 kênh, Zalo ZNS + Mini App là điểm khác biệt.
- Quản trị rủi ro chủ động như một scope of work: theo dõi tín hiệu, call out rủi ro sớm, prevention plan; client example FPT Shop.
- Product ở mức nhận định nhu cầu chung, ưu tiên, business case, thuyết phục product.
- Playbook từ pattern chung, cộng thiết kế kịch bản đặc thù cho từng công ty.
- Đào tạo cân bằng độ rộng (300+) và độ sâu (MBS Journey Makers, Bamboo).
- Tăng trưởng (4.3x, team 7-10 → 30+) khi CV nói về scale.

## 5. Quy tắc văn phong

- Không bao giờ dùng em dash. Dùng dấu phẩy, hai chấm, hoặc tách câu.
- American English. Số viết bằng chữ số.
- Viết câu gọn nhưng trọn nghĩa. Mở bullet bằng động từ cụ thể và nối hành động với phạm vi hoặc kết quả. Bỏ chuỗi câu ngắn vụn, tính từ chung chung, từ khóa nhồi và slogan có thể dán lên bất kỳ CV nào.
- Từ vựng: `client portfolio`, `account ARR`, `largest strategic account`, `maximize within allocated budget`, `among the first` (Generali), `SteerCo` reviews/advisory (không chaired).
- Tránh: "without authority", "teaching", "setting service standards and customer journeys" chung chung, "risk teams" mơ hồ (dùng tên phòng thật).
- **Độ sâu strategy → framework → execution, không dùng từ tuyệt đối về kết quả.** Muốn cho thấy Haji đi từ chiến lược, qua framework, tới thực thi thì viết chuỗi động từ theo 3 tầng trong cùng bullet (set the strategy/KPIs → built the framework/playbook/standard → ran, measured and optimized execution), và gắn phạm vi phương pháp khi đó đúng là cách làm chuẩn (`for each program`, `at every level`, `from strategy to go-live`). Không dùng từ tuyệt đối cho kết quả không kiểm chứng được: "every engagement", "no ... on any engagement", "a majority of accounts", "always", "never", "every team served to the same standard", "until each team ran it on its own". Thay bằng kết quả có thật hoặc client example.
- Kênh viết dạng channel deployment và journey orchestration, không liệt kê tool rời.
- Tránh chuỗi "from A to B to C" kéo dài, hay kết bằng danh từ gượng ("repeat use", "value realization"). Nói thẳng kết quả: "turned new sign-ups into active, transacting customers".
- Keyword JD lồng tự nhiên. Lặp nguyên cụm JD hay viết câu kiểu khẩu hiệu sẽ đọc cứng.
- Chẩn đoán ba phía: business, technical, product/platform. Viết gọn và đắt.
- Viết như người trong nhà, không giọng vendor bán hàng.
- Ở lane CX / Transformation / CRM: giữ chân khách hàng viết như độ bền trải nghiệm và chương trình, không dùng ngôn ngữ account manager.
- Không có mục AI Projects riêng. AI viết bằng tư duy và cách làm (tìm phần việc lặp lại để workflow/AI gánh, giữ thời gian của người cho phán đoán và khách hàng), không dẫn ví dụ số trên CV.
- Không đưa SQL, Python, Power BI (setup) vào skills. Power BI chỉ ghi "(reporting)".
- Ngôn ngữ tiền khớp JD: revenue/business case cho thương mại; adoption/benefits realization cho transformation; lifecycle revenue/retention cho CRM.

## 6. Hạ register theo JD

JD có scope thực thi thấp hơn trần (PMO, báo cáo SteerCo, Senior Manager in-house):
- Bỏ ngôn ngữ ARR/doanh thu và framing cố vấn C-level.
- Thừa nhận chuyển từ partner-side sang in-house trong summary.
- Đổi 73% renewal thành bằng chứng độ bền chương trình; không đặt renewal trong summary.

## 7. Thang quy kết công lao

- Mức 1 (Led, Designed, Built, Mapped): artifact Haji tự làm.
- Mức 2 (contributing to, helping): mọi kết quả kinh doanh của client.
- Mức 3 (Supported, Advised): volume hoặc hoạt động thuộc về client (Viettel 90M push/tháng, ACB).
- Thay đổi operating model nội bộ Insider: `Championed ... for the Vietnam market and led by example`, không `Led ... changes`.
- Tự hỏi từng bullet: bị khoan sâu có bảo vệ được không? Không thì hạ một bậc hoặc bỏ.

## 8. Checklist trước khi xuất

**Lõi:** đã có bảng đối chiếu chức năng JD với việc thật trước khi chọn lane? Người chưa đọc JD đọc CV có kể đúng việc Haji làm? Lane mới đã được Haji duyệt?
**Kênh:** đã thử tìm referral cho vị trí Head? Nếu nộp portal, đã soạn câu trả lời knockout?
**Sự thật:** mọi số có trong evidence bank? Không chạm Red List? Không dùng mục "cần chốt" khi chưa hỏi? Số Sacombank đúng phép so sánh? Đã hỏi Haji về tên Golf House?
**Summary:** 3-4 câu, ngôi thứ ba, giữ đúng phạm vi 11 năm sự nghiệp và 7 năm chuyên môn? Có cách làm cụ thể và thước đo khớp JD? Nêu bước chuyển nếu cần? Không tên client, không "clients", không "SaaS", không giọng vendor?
**Headline:** đúng khuôn `[DIRECTION] | [VISION]`, vision là góc nhìn nghề có giá trị, không mô tả sản phẩm nhà tuyển dụng, không khẩu hiệu, không trùng kiểu đã bị từ chối? Có bằng chứng trong thân CV? Tên và headline ở hai dòng riêng?
**Cấu trúc:** người chưa đọc JD có nói lại đúng công việc của Haji? Ca mạnh nhất có dễ tìm? Đoạn văn, bullet và cột phụ có giúp đọc đúng thứ tự? Mỗi số có chủ thể rõ?
**Quy kết:** kết quả client dùng contributing to? Không có từ tuyệt đối về kết quả? Operating model viết championed?
**Từ vựng:** đã quét nghĩa kép (retention, churn, conversion, growth, portfolio, account)? Không có ngôn ngữ account manager ở lane CX/Transformation/CRM?
**Framing bắt buộc:** VNA = first marketing automation channels on the path to personalization at scale; Generali among the first; 90%+ client satisfaction rate (không NPS); Vinpearl 2.75x; không Salesforce migration; không go-live "2 to 6 months" như chuẩn; chẩn đoán ba phía.
**Nhất quán:** agency = Senior Project Management Specialist 09/2015 – 12/2018; Insider CSM 01/2019 – 05/2022, Lead 06/2022 – 06/2026; một thay đổi đã lan đồng bộ summary, At a Glance, experience; dòng team theo mục G evidence bank; 3rd Shareholder chỉ 1 lần, cuối khối Insider.
**Format:** không em dash, American English, đọc lại toàn văn, tên file đúng và số trang phù hợp với bản đã chọn. So bố cục và nội dung trên file thật. Với bản ATS, kiểm văn bản trích xuất có đúng thứ tự và các yêu cầu thực tế của form có được trả lời bằng dữ kiện đã xác nhận.
