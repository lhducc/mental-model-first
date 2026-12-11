# Web setup / Cài đặt trên Web

Version / Phiên bản: `0.5.0-alpha.6.draft.3` — experimental candidate / bản thử nghiệm.

## 1. Download / Tải bộ cài

- [Original source ZIP / ZIP gốc](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.6-cognitive-guidance.zip) — attach unchanged to a supported skill or plugin creator; the creator extracts the canonical files.
- [Version-matched build / Bộ cài đúng phiên bản](https://github.com/lhducc/mental-model-first/actions/workflows/build-skill.yml?query=branch%3Aexperiment%2F0.6-cognitive-guidance) — select a successful run for your intended commit, download its artifact and extract the outer ZIP. Use `mental-model-first-plugin.zip` for a supported plugin route or the canonical skill files/skill-only ZIP for native Skills in the host-accepted layout. The manifest and SHA-256 checksums identify the package contents.

Creator-assisted setup and native upload are different routes. Do not submit the entire repository directly to a native skill uploader. If an artifact is unavailable, see [packaging / đóng gói](packaging.md).

Luồng tạo plugin/skill từ ZIP gốc khác với tải ZIP vào trình cài native. Khi dùng bộ cài đóng gói, giải nén artifact bên ngoài và chọn đúng gói cho nền tảng.

## 2. Choose your platform / Chọn nền tảng

| Platform / Nền tảng | Native route / Luồng ưu tiên | Guide / Hướng dẫn |
|---|---|---|
| ChatGPT | Plugin Creator or native Skills | [ChatGPT](chatgpt.md) |
| Claude | Skill Creator or skill-only upload | [Claude](claude.md) |
| Gemini | Skill creation or native skill upload | [Gemini](gemini.md) |

Each route depends on the actual account capabilities. All use the same six canonical skill files. Projects and Gems are conditional fallbacks, described in their respective guides.

Mỗi luồng phụ thuộc vào tính năng thực tế của tài khoản. Cả ba sử dụng cùng sáu file skill. Project và Gem là phương án dự phòng có điều kiện.

## 3. Verify / Kiểm tra

Check the skill name, version and five references before saving or enabling. Keep only the intended version active. In a fresh conversation, explicitly invoke the skill where supported and check the result. Installation, activation, visual rendering and teaching quality are distinct; a saved skill alone does not establish runtime compatibility.

Kiểm tra tên, phiên bản và năm tài liệu tham chiếu trước khi lưu hoặc bật skill. Chỉ bật phiên bản muốn sử dụng. Mở chat mới, gọi skill rõ ràng nếu được hỗ trợ và kiểm tra kết quả. Cài đặt thành công không đồng nghĩa với đã xác minh khả năng thực thi.
