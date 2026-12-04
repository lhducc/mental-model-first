<div align="center">

# mental-model-first

**From Chaos to Clarity.**

*Hiểu sâu bản chất. Hình thành tư duy độc lập.*

Agent Skill thử nghiệm giúp AI xây dựng sự hiểu biết thay vì chỉ cung cấp lời giải thích.

**v0.2.0-alpha · Đang trong giai đoạn đánh giá**

[Cài đặt](#cài-đặt) · [Phương pháp](#phương-pháp) · [Đánh giá](#đánh-giá) · [English](README.md)

</div>

---

## Biết chưa chắc đã hiểu.

Hãy tưởng tượng bạn hỏi tại sao Java cần bytecode. Câu trả lời bắt đầu bằng JVM, mã trung gian và JIT. Các thuật ngữ có thể đúng, nhưng mỗi thuật ngữ lại đòi hỏi bạn hiểu thêm một thứ khác.

Nếu bắt đầu bằng một vấn đề quen thuộc — chạy cùng một chương trình trên nhiều môi trường thực thi khác nhau — bạn sẽ có lý do để tìm hiểu mã trung gian và runtime trước khi đi sâu vào định nghĩa.

Đó là tinh thần của Mental Model First: xây dựng cầu nối từ kiến thức đã có đến kiến thức cần hiểu, rồi chuẩn hóa bằng thuật ngữ chính xác.

## Trải nghiệm sự khác biệt

Ví dụ minh họa do tác giả biên soạn, **không phải kết quả benchmark**:

| Giải thích từ định nghĩa | Mental-model-first |
|---|---|
| Index là cấu trúc dữ liệu phụ trợ giúp truy xuất dữ liệu nhanh hơn. | Tưởng tượng tìm một khách hàng trong một triệu bản ghi. Index phù hợp có thể giúp database tìm đến các dòng liên quan nhanh hơn. |
| Duy trì index làm tăng chi phí ghi. | Khi thêm khách hàng hoặc sửa giá trị đã được đánh index, database cũng phải cập nhật index. Tìm nhanh hơn có thể đánh đổi bằng thêm công việc khi ghi. |

Mục tiêu là giúp người học tự suy luận được, chẳng hạn khi cân nhắc tạo index cho bảng thường xuyên ghi dữ liệu.

## Phương pháp

```mermaid
flowchart LR
 A[Kiến thức đã có] --> B[Vấn đề cụ thể]
 B --> C[Mô hình tư duy]
 C --> D[Thuật ngữ chính xác]
 D --> E[Áp dụng tình huống mới]
```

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

## Credits

- **[@lhducc](https://github.com/lhducc):** người khởi xướng và quản trị dự án, testing, feedback và chia sẻ cộng đồng.
- **ChatGPT:** đối tác AI thiết kế phương pháp, phát triển skill, tài liệu và quy trình đánh giá.

Dự án độc lập, không phải sản phẩm chính thức của OpenAI. Người quản trị chịu trách nhiệm về quyết định phát hành. Giấy phép đang chờ lựa chọn; repo public không tự động cấp quyền tái sử dụng mã nguồn.

[Nhận diện thương hiệu](BRAND.md) · [English README](README.md)
