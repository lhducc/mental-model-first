<div align="center">

<img src="assets/motion/untangling-v3-mobile.gif" alt="mental-model-first — From Chaos to Clarity." width="720">

# mental-model-first

*Hiểu sâu bản chất. Hình thành tư duy độc lập.*

Agent Skill giúp AI giải thích kiến thức phức tạp bằng mô hình tư duy trực quan, dễ hiểu và chính xác.

**v0.5.0-alpha.5.d · Style Contract · bản thử nghiệm có nhận diện**

Revision phân phối: `0.5.0-alpha.5.d`. Với ChatGPT Plugin Creator, tải nguyên ZIP repository hoặc dùng riêng `mental-model-first-plugin.zip` có tên và icon thương hiệu. ZIP skill chứa core đã cải tiến và bốn tài liệu tham chiếu đồng bộ. Cần kiểm tra cài đặt và hiển thị icon trên tài khoản thực tế.

### ChatGPT Plugin Creator — tải ZIP trực tiếp (thử nghiệm)

1. [Tải ZIP repository](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.5-style-contract.zip) (hoặc Code > Download ZIP trên nhánh này).
2. Đính kèm nguyên ZIP vào chat mới, không cần giải nén hay nén lại. Chọn `@Plugin Creator` nếu có.
3. Gửi: "Tạo plugin cá nhân từ ZIP repository đính kèm. Dùng plugin.json ở thư mục gốc, icon được khai báo và đúng năm file trong skills/mental-model-first/. Giữ nguyên đường dẫn và nội dung từng byte; chỉ đóng gói bảy file đó, bỏ qua mọi file khác. Không chạy script trong repo hoặc tự tạo lại file thiếu. Nếu thiếu file, báo lỗi."
4. Kiểm tra tên Mental Model First, logo, icon trong khung chat, một skill và bốn references. Đây là luồng AI lọc và đóng gói lại, không phải tải ZIP repository vào trình cài native Skills. Nếu không xử lý được source ZIP, dùng bộ plugin ZIP đóng sẵn. Chưa xác minh cài đặt thực tế.



[Cài đặt](#cài-đặt) · [Phương pháp](#phương-pháp) · [Đánh giá](#đánh-giá) · [English](README.md)

</div>

---

> **Bắt đầu — không cần lập trình.** [Hướng dẫn cài trên Web](installation/web-quickstart.md) · [Bộ cài thử nghiệm](https://github.com/lhducc/mental-model-first/actions/workflows/build-skill.yml?query=branch%3Aexperiment%2F0.5-style-contract). Tải bộ cài đã kiểm tra rồi làm theo từng bước cho nền tảng của bạn. AI có thể hỗ trợ khi khả dụng; không cần kết nối GitHub để cài thủ công. Đây là bản thử nghiệm, chưa phát hành chính thức.


## Biết chưa chắc đã hiểu.

Bạn đã bao giờ đọc một lời giải thích, hiểu từng câu chữ, nhưng khi được hỏi lại bằng một cách khác thì không biết phải trả lời như thế nào?

Bạn có thể biết một định nghĩa nhưng chưa hiểu tại sao nó đúng. Bạn có thể nhớ một công thức nhưng chưa biết khi nào nên sử dụng. Bạn có thể nhận được một câu trả lời chính xác nhưng vẫn chưa thể tự mình suy luận.

Trong một thế giới mà thông tin ngày càng dễ tiếp cận, việc có được câu trả lời không còn là trở ngại duy nhất. Thách thức nằm ở cách chúng ta biến thông tin thành sự hiểu biết.

**mental-model-first** được tạo ra với một mục tiêu: giúp AI xây dựng sự hiểu biết cùng người học, thay vì chỉ cung cấp lời giải thích.

Bắt đầu từ những gì bạn đã biết. Khám phá những mối liên hệ. Hiểu cách mọi thứ vận hành. Và từng bước hình thành khả năng tư duy độc lập.

**From Chaos to Clarity.**

Understand deeply. Think independently.

*Visualization helps you see.*  
*A mental model helps you understand.*

## Trải nghiệm sự khác biệt

**Tại sao chia cho ½ lại làm một số tăng gấp đôi?**

Bình thường, khi thực hiện phép chia, chúng ta thường nghĩ kết quả sẽ nhỏ đi. Nhưng tại sao 3 chia cho ½ lại bằng 6?

**Without Skill:** Muốn chia cho một phân số, ta nhân với nghịch đảo của phân số đó: 3 ÷ ½ = 3 × 2 = 6.

**With Skill:** Hãy tưởng tượng bạn có 3 ly nước, mỗi ly chứa 1 lít. Bây giờ, bạn rót toàn bộ nước sang những chiếc ly nhỏ hơn, mỗi ly chỉ chứa nửa lít.

<p align="center">
  <img src="assets/visuals/experience-the-difference.gif" width="1000" alt="So sánh: Without Skill — ghi nhớ 3 ÷ ½ = 3 × 2 = 6. With Skill — ba ly đầy, mỗi ly 1 lít, lần lượt chia thành sáu ly đầy, mỗi ly 0,5 lít. Tổng lượng nước vẫn là 3 lít.">
</p>

Từ 3 ly lớn, bạn có được 6 ly nhỏ.

**Lượng nước không tăng lên. Chỉ có số lượng ly tăng lên vì mỗi ly chứa ít nước hơn.**

Đó chính là lý do tại sao 3 chia cho ½ lại bằng 6.

*Ví dụ minh họa phương pháp, không phải kết quả benchmark.*

## Sự tò mò không có giới hạn

<p align="center">
  <img src="assets/visuals/curiosity-vi.svg" width="900" alt="mental-model-first kết nối sự hiểu biết với khoa học, kinh tế, tâm lý học, đời sống, công nghệ và toán học.">
</p>

<details>
<summary>Khám phá các câu hỏi gợi ý</summary>

- **Khoa học:** Tại sao nước đá nổi trên mặt nước?
- **Kinh tế:** Tại sao lạm phát làm giảm sức mua?
- **Tâm lý học:** Tại sao đôi khi chúng ta trì hoãn?
- **Toán học:** Tại sao chia cho phân số lại nhân với nghịch đảo?
- **Công nghệ:** Tại sao Java cần bytecode?
- **Đời sống:** Tại sao nồi áp suất nấu thức ăn nhanh hơn?

</details>

## Phương pháp

![Từ kiến thức đã biết đến vấn đề, mô hình, thuật ngữ và vận dụng](assets/visuals/methodology-vi.svg)

Đây là các bước có thể sử dụng linh hoạt, không phải khuôn mẫu bắt buộc. Skill thích nghi theo câu hỏi, bối cảnh và độ sâu người học cần; câu hỏi đơn giản có thể được trả lời trực tiếp.

Xem [skill](skills/mental-model-first/SKILL.md), [phương pháp](framework/methodology.md) và [hướng dẫn trực quan hóa](skills/mental-model-first/references/visual-design.md).

## Cài đặt

**Dùng ChatGPT, Claude hoặc Gemini trên web?** Làm theo [hướng dẫn từng bước](installation/web-quickstart.md). Nếu AI đọc được repository, nó có thể hỗ trợ [tìm hiểu](DISCOVERY.md), [kiểm tra phiên bản](manifest.json) và [cài đặt](INSTALL.md). Không phụ thuộc vào khả năng đọc link hay cài tự động.

Skill không cần API key, server hoặc dependency riêng.

Với bản thử nghiệm này, dùng [bộ cài từ CI](https://github.com/lhducc/mental-model-first/actions?query=branch%3Aexperiment%2F0.5-style-contract) của lượt chạy thành công đúng commit. Tải artifact, giải nén và dùng ZIP plugin, ZIP skill hoặc file cho Project/Gem tùy nền tảng. Artifact có thể cần đăng nhập GitHub và có hạn sử dụng; nếu không tải được, dùng hướng dẫn đóng gói.

| Nền tảng | Hướng dẫn |
|---|---|
| Codex | [Cài đặt](installation/codex.md) |
| ChatGPT | [Cài đặt](installation/chatgpt.md) |
| Claude | [Cài đặt](installation/claude.md) |
| Gemini | [Cài đặt](installation/gemini.md) |
| Claude Code | [Cài đặt](installation/claude-code.md) |
| Cursor | [Cài đặt](installation/cursor.md) |
| GitHub Copilot | [Cài đặt](installation/github-copilot.md) |
| Agent khác | [Cài đặt](installation/generic.md) |

[Tải source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.5-style-contract.zip) · [Đóng gói skill ZIP](installation/packaging.md)

Hướng dẫn dựa trên tài liệu nền tảng; kiểm thử runtime vẫn đang chờ ghi nhận. Kích hoạt skill tự nhiên và cung cấp prompt thủ công là hai chế độ khác nhau.

## Đánh giá

Dễ đọc không đồng nghĩa với đã hiểu. Quy trình đánh giá hướng tới độ chính xác, rõ ràng, hiểu cơ chế, thích nghi ngữ cảnh, hiệu quả và khả năng áp dụng kiến thức.

Repo chưa ghi nhận kết quả thử nghiệm; chưa có điểm benchmark hay kết luận tương thích đa nền tảng.

[Quy trình đánh giá](evaluations/README.md) · [Ma trận tương thích](evaluations/compatibility-matrix.md)

## Điểm mới v0.5.0-alpha.5.d

- Trải nghiệm giảng dạy thống nhất khi bật skill, ngôn ngữ cụ thể xuyên suốt, trực quan chủ động và mở rộng hữu ích.
- Bốn mẫu trình tự giảng dạy và ví dụ hoàn chỉnh; ưu tiên native skill/plugin, không giới hạn core theo Project.
- Giữ nhận diện thương hiệu; chưa xác minh runtime, chưa phát hành chính thức.

## Điểm mới v0.5.0-alpha.5.c

- Siết lập kế hoạch đọc tài liệu, mặc định tương tác cho cơ chế phụ thuộc biến liên tục, thứ tự hiển thị và kiểm tra đầu ra.
- Chỉ mở rộng để sửa hiểu lầm hoặc nêu giới hạn ảnh hưởng cách áp dụng. Bản thử nghiệm kết hợp, chưa kiểm chứng runtime.

## Điểm mới v0.5.0-alpha.5.a.1

- Làm rõ trình tự dẫn dắt, đặt hình sau kiến thức cần để hiểu hình và duy trì ngôn ngữ gần gũi khi giải thích cơ chế.
- Giữ phần mở rộng hữu ích, thứ tự ưu tiên định dạng, tài liệu tham chiếu, quality gate hiện tại và nhận diện thương hiệu. Chưa kiểm chứng runtime.

## Điểm mới v0.5.0-alpha.5.a

- Xác định quy tắc áp dụng trước khi soạn: mặc định dùng phương pháp cho câu hỏi khái niệm, ngoại lệ hợp lệ và phương án thay thế được hỗ trợ.
- Giữ trình tự giảng dạy, ba tài liệu tham chiếu và bước kiểm tra chất lượng hiện có. Gói có nhận diện giữ nguyên skill Alpha 5.a; chưa xác minh runtime.

## Điểm mới v0.5.0-alpha.4

- Kích hoạt tùy chọn; khi dùng skill, bắt buộc tuân thủ quy tắc áp dụng.
- Mở đầu cụ thể, phân cấp nội dung rõ, trực quan hóa theo mục tiêu học tập.
- Đọc tài liệu tham chiếu phù hợp và kiểm tra chất lượng trước khi trả lời.
- Giữ tiến trình giảng dạy bảy bước, ba tài liệu tham chiếu và giới hạn 7.000 ký tự. Chưa xác minh runtime.


## Điểm mới v0.4.1-alpha

Khôi phục đầy đủ core v0.3.0-alpha, bao gồm trực quan hóa động và tương tác. Giữ nguyên khả năng khám phá, đề xuất model, minh bạch giới hạn và hỗ trợ cài đặt từ v0.4.0-alpha. Đang chờ kiểm thử runtime.

## Behind the project

Created by [@lhducc](https://github.com/lhducc).

Born from a simple question: **Can AI help us understand better, not just answer faster?**

Developed with OpenAI's ChatGPT.

## Giấy phép

Dự án độc lập, không phải sản phẩm chính thức của OpenAI. Giấy phép đang chờ lựa chọn; repo public không tự động cấp quyền tái sử dụng mã nguồn.

[Nhận diện thương hiệu](BRAND.md) · [English README](README.md)
