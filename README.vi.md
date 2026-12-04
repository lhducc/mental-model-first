<div align="center">

<img src="assets/motion/untangling-v3.gif" alt="mental-model-first — From Chaos to Clarity." width="720">

# mental-model-first

*Hiểu sâu bản chất. Hình thành tư duy độc lập.*

Agent Skill giúp AI giải thích kiến thức phức tạp bằng mô hình tư duy trực quan, dễ hiểu và chính xác.

**v0.2.0-alpha · Đang trong giai đoạn đánh giá**

[Cài đặt](#cài-đặt) · [Phương pháp](#phương-pháp) · [Đánh giá](#đánh-giá) · [English](README.md)

</div>

---

## Biết chưa chắc đã hiểu.

Bạn đã bao giờ đọc một lời giải thích, hiểu từng câu chữ, nhưng khi được hỏi lại bằng một cách khác thì không biết phải trả lời như thế nào?

Bạn có thể biết một định nghĩa nhưng chưa hiểu tại sao nó đúng. Bạn có thể nhớ một công thức nhưng chưa biết khi nào nên sử dụng. Bạn có thể nhận được một câu trả lời chính xác nhưng vẫn chưa thể tự mình suy luận.

Trong một thế giới mà thông tin ngày càng dễ tiếp cận, việc có được câu trả lời không còn là trở ngại duy nhất. Thách thức nằm ở cách chúng ta biến thông tin thành sự hiểu biết.

**mental-model-first** được tạo ra với một mục tiêu: giúp AI xây dựng sự hiểu biết cùng người học, thay vì chỉ cung cấp lời giải thích.

Bắt đầu từ những gì bạn đã biết. Khám phá những mối liên hệ. Hiểu cách mọi thứ vận hành. Và từng bước hình thành khả năng tư duy độc lập.

**From Chaos to Clarity.**

## Trải nghiệm sự khác biệt

**Tại sao chia cho ½ lại làm một số tăng gấp đôi?**

<table width="100%">
  <thead>
    <tr>
      <th width="35%" align="left">Without Skill — Biết quy tắc</th>
      <th width="65%" align="left">With Skill — Hiểu bản chất</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        <p>Muốn chia cho một phân số, ta nhân với nghịch đảo của nó.</p>
        <h3>3 ÷ ½ = 3 × 2 = 6</h3>
        <p>Chia cho ½ tương đương với nhân 2.</p>
      </td>
      <td valign="top">
        <p>Nếu có ba ly nước, mỗi ly 1 lít, bạn rót được bao nhiêu ly ½ lít?</p>
        <img src="assets/visuals/fraction-division.gif" width="560" alt="Ba ly đầy, mỗi ly 1 lít, lần lượt chia thành sáu ly đầy, mỗi ly 0,5 lít. Tổng lượng nước vẫn là 3 lít. 3 chia 0,5 bằng 6.">
        <p>Mỗi lít rót đầy hai ly nửa lít. Ba lít rót đầy sáu ly. Phép chia đang hỏi có bao nhiêu phần ½ lít trong 3 lít nước.</p>
      </td>
    </tr>
  </tbody>
</table>

**Thử vận dụng:** Nếu mỗi ly chỉ chứa ¼ lít, bạn có thể tự suy ra kết quả không?

*Hai cách giải thích được biên soạn để minh họa phương pháp, không phải kết quả benchmark.*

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

Skill không cần API key, server hoặc dependency riêng.

| Nền tảng | Hướng dẫn |
|---|---|
| Codex | [Cài đặt](installation/codex.md) |
| ChatGPT | [Cài đặt](installation/chatgpt.md) |
| Claude | [Cài đặt](installation/claude.md) |
| Claude Code | [Cài đặt](installation/claude-code.md) |
| Cursor | [Cài đặt](installation/cursor.md) |
| GitHub Copilot | [Cài đặt](installation/github-copilot.md) |
| Agent khác | [Cài đặt](installation/generic.md) |

[Tải source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/main.zip) · [Đóng gói skill ZIP](installation/packaging.md)

Hướng dẫn dựa trên tài liệu nền tảng; kiểm thử runtime vẫn đang chờ ghi nhận. Kích hoạt skill tự nhiên và cung cấp prompt thủ công là hai chế độ khác nhau.

## Đánh giá

Dễ đọc không đồng nghĩa với đã hiểu. Quy trình đánh giá hướng tới độ chính xác, rõ ràng, hiểu cơ chế, thích nghi ngữ cảnh, hiệu quả và khả năng áp dụng kiến thức.

Repo chưa ghi nhận kết quả thử nghiệm; chưa có điểm benchmark hay kết luận tương thích đa nền tảng.

[Quy trình đánh giá](evaluations/README.md) · [Ma trận tương thích](evaluations/compatibility-matrix.md)

## Điểm mới v0.2.0-alpha

Dẫn dắt suy luận, kiểm soát độ sâu, diễn đạt tự nhiên và chủ động trực quan hóa phù hợp nền tảng. Đây là giả thuyết cải tiến từ một quan sát ban đầu, chưa được kiểm chứng.

## Behind the project

Created by [@lhducc](https://github.com/lhducc).

Born from a simple question: **Can AI help us understand better, not just answer faster?**

Developed with OpenAI's ChatGPT.

## Giấy phép

Dự án độc lập, không phải sản phẩm chính thức của OpenAI. Giấy phép đang chờ lựa chọn; repo public không tự động cấp quyền tái sử dụng mã nguồn.

[Nhận diện thương hiệu](BRAND.md) · [English README](README.md)
