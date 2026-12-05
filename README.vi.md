<div align="center">

<img src="assets/motion/untangling-v3-mobile.gif" alt="mental-model-first — From Chaos to Clarity." width="720">

# mental-model-first

*Hiểu sâu bản chất. Hình thành tư duy độc lập.*

Agent Skill giúp AI giải thích kiến thức phức tạp bằng mô hình tư duy trực quan, dễ hiểu và chính xác.

**v0.5.0-alpha.1 · Bản thử nghiệm tích hợp**

[Cài đặt](#cài-đặt) · [Phương pháp](#phương-pháp) · [Đánh giá](#đánh-giá) · [English](README.md)

</div>

---

> **Bắt đầu với AI Web (thử nghiệm):** Đọc [manifest.json](manifest.json), [DISCOVERY.md](DISCOVERY.md), [INSTALL.md](INSTALL.md) và [quy trình nền tảng](compatibility/PROTOCOL.md). Ưu tiên branch, tag hoặc commit được chỉ định; nếu không có, dùng branch mặc định. Chọn một commit, đọc đủ bốn file skill trong manifest và báo rõ file không truy cập được. Gửi link không phải là đồng ý cài đặt. Đề xuất cấu hình khả dụng, không khẳng định model tối ưu khi chưa có bằng chứng. Kiểm tra giao diện tài khoản và tài liệu chính thức trước khi chọn Skills, Projects hoặc Gems. Nếu không đọc được repo, thử link raw cùng commit hoặc yêu cầu người dùng cung cấp bộ cài đầy đủ đã kiểm tra; không tự bịa nội dung. [Đóng gói và xác minh](installation/packaging.md).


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

**Dùng ChatGPT, Claude hoặc Gemini trên web?** Gửi link repository cho AI để tìm hiểu skill, nhận gợi ý model và cách sử dụng có căn cứ, rồi yêu cầu hỗ trợ cài đặt. Xem [quy trình khám phá](DISCOVERY.md), [manifest](manifest.json) và [quy trình cài đặt](INSTALL.md). Đây là hướng thử nghiệm; giới hạn tài khoản và bước xác nhận vẫn áp dụng.

Skill không cần API key, server hoặc dependency riêng.

Với bản thử nghiệm này, dùng [bộ cài từ CI](https://github.com/lhducc/mental-model-first/actions?query=branch%3Aexperiment%2F0.5-integrated) của lượt chạy thành công đúng commit. Tải artifact, giải nén và dùng ZIP skill bên trong hoặc file cho Project/Gem. Artifact có thể cần đăng nhập GitHub và có hạn sử dụng; nếu không tải được, dùng hướng dẫn đóng gói.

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

[Tải source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.5-integrated.zip) · [Đóng gói skill ZIP](installation/packaging.md)

Hướng dẫn dựa trên tài liệu nền tảng; kiểm thử runtime vẫn đang chờ ghi nhận. Kích hoạt skill tự nhiên và cung cấp prompt thủ công là hai chế độ khác nhau.

## Đánh giá

Dễ đọc không đồng nghĩa với đã hiểu. Quy trình đánh giá hướng tới độ chính xác, rõ ràng, hiểu cơ chế, thích nghi ngữ cảnh, hiệu quả và khả năng áp dụng kiến thức.

Repo chưa ghi nhận kết quả thử nghiệm; chưa có điểm benchmark hay kết luận tương thích đa nền tảng.

[Quy trình đánh giá](evaluations/README.md) · [Ma trận tương thích](evaluations/compatibility-matrix.md)

## Điểm mới v0.5.0-alpha.1

Cải thiện điểm neo cụ thể, đầu mục theo tiến trình hiểu biết, tính liên tục của lời giải thích và hình ảnh, độ sâu theo mục tiêu; kết hợp khám phá theo revision, kiểm tra khả năng tài khoản và đóng gói tái lập. Đây là bản thử nghiệm tích hợp, chưa phát hành; đang chờ kiểm thử runtime.

## Điểm mới v0.4.1-alpha

Khôi phục đầy đủ core v0.3.0-alpha, bao gồm trực quan hóa động và tương tác. Giữ nguyên khả năng khám phá, đề xuất model, minh bạch giới hạn và hỗ trợ cài đặt từ v0.4.0-alpha. Đang chờ kiểm thử runtime.

## Behind the project

Created by [@lhducc](https://github.com/lhducc).

Born from a simple question: **Can AI help us understand better, not just answer faster?**

Developed with OpenAI's ChatGPT.

## Giấy phép

Dự án độc lập, không phải sản phẩm chính thức của OpenAI. Giấy phép đang chờ lựa chọn; repo public không tự động cấp quyền tái sử dụng mã nguồn.

[Nhận diện thương hiệu](BRAND.md) · [English README](README.md)
