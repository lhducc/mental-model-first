# Web setup / Cài đặt trên Web

Skill: 0.5.0-alpha.4; distribution: 0.5.0-alpha.4.brand.1 (experimental candidate; runtime verification pending).

You do not need Git, a terminal, a GitHub connector, or an AI that can read GitHub. / Không cần Git, terminal, kết nối GitHub hay AI đọc được link GitHub.

## 1. Get the package / Tải bộ cài

1. Open [candidate builds](https://github.com/lhducc/mental-model-first/actions/workflows/build-skill.yml?query=branch%3Aexperiment%2F0.5-branded-plugin). Choose a successful run for the intended commit and version, not simply the newest run. / Mở trang build, chọn lần chạy thành công đúng commit và phiên bản.
2. Sign in to GitHub if required. In Artifacts, download the artifact named mental-model-first followed by the commit SHA. Extract the outer ZIP. / Đăng nhập nếu cần, tải artifact đúng SHA và giải nén ZIP bên ngoài.
3. Open manifest.json to check skill_version (0.5.0-alpha.4). The folder contains mental-model-first-plugin.zip, mental-model-first.zip, project-instructions.md, references.zip, setup-bundle.zip, manifest.json and SHA256SUMS.txt. / Kiểm tra phiên bản trong manifest; không tải source ZIP lên trình cài skill.
4. If the artifact expired or is unavailable, use a package supplied from the same verified revision by the maintainer, or follow [manual packaging](packaging.md). Do not use a mismatched archive or let AI reconstruct missing content. / Nếu không tải được, dùng bộ cài đúng revision từ tác giả hoặc hướng dẫn đóng gói. Không tự viết lại nội dung thiếu.

Candidate artifacts may expire and require sign-in. There is no approved GitHub Release yet. Video/PDF guides are planned, not published. / Artifact thử nghiệm có thể hết hạn, cần đăng nhập. Chưa có release, video hoặc PDF chính thức.

## 2. Choose your AI / Chọn nền tảng

### ChatGPT — Branded personal plugin (if Plugin Creator is available)

1. Extract the outer CI artifact and upload `mental-model-first-plugin.zip` to a fresh ChatGPT chat.
2. Select `@Plugin Creator` and request: "Create a private plugin from this package as supplied. Preserve its manifest, icon, skill and all references without rewriting them."
3. Review the creation confirmation. Check the display name **Mental Model First**, icon, one skill and three references in the resulting plugin. Open a fresh chat and explicitly invoke it.
4. If unavailable or the branding is not preserved, record the limitation and use native Skills or Projects. Do not assume availability from the account plan.

This package contains no MCP servers or external integrations. Package validation does not prove installation, icon rendering or activation on a particular account.

Tiếng Việt: giải nén artifact, tải `mental-model-first-plugin.zip` vào chat mới, chọn `@Plugin Creator`, yêu cầu tạo plugin cá nhân từ nguyên bộ cài, không viết lại manifest, icon, skill hay references. Kiểm tra tên, icon, đủ một skill và ba references rồi gọi plugin trong chat mới. Nếu không hỗ trợ, dùng Kỹ năng hoặc Dự án.

### ChatGPT — Native Skills, if exposed

1. Open Plugins > Skills (or the corresponding menu on your account). Check actual availability; do not assume based on plan.
2. Add/Create > Upload from your computer; select mental-model-first.zip (not the outer artifact or source ZIP).
3. Review the package and confirm/enable if prompted.
4. Open a fresh chat and test the skill. See [ChatGPT guide](chatgpt.md).

Tiếng Việt: mở Tiện ích > Kỹ năng nếu có; chọn Thêm > tải từ máy, chọn mental-model-first.zip; kiểm tra và xác nhận, rồi mở chat mới.

### ChatGPT — Projects, if native Skills unavailable

1. Create a clean Project named Mental Model First.
2. Open Project Instructions. Paste the entire exact text from project-instructions.md; do not paste YAML or a rewritten summary. Save.
3. Extract references.zip and upload the three Markdown files individually as Project Sources: patterns.md, visual-design.md and dynamic-interactive.md. The core already names these files. Do not paste references into Instructions.
4. Open a fresh chat inside the Project. This is Project-scoped configuration, not global native installation.

Tiếng Việt: tạo Dự án mới, dán nguyên nội dung project-instructions.md vào Hướng dẫn dự án và lưu. Giải nén references.zip, tải ba file .md vào Nguồn. Mở chat mới trong Dự án. Nếu không lưu được, ghi nhận lỗi thay vì cắt nội dung.

### Claude — Native Skills, if exposed

1. Check Skills and required execution/file creation capabilities in your account.
2. Open Customize > Skills, add/upload a skill and select mental-model-first.zip. If a supported native skill artifact is available from the full original package, Save is an alternative.
3. Review and enable. Start a fresh chat. See [Claude guide](claude.md).

Tiếng Việt: kiểm tra mục Kỹ năng và quyền cần thiết; tải mental-model-first.zip hoặc lưu artifact đầy đủ nếu có; bật skill và mở chat mới.

### Gemini — Gems, if available

1. Open the Gems manager and create a new Gem.
2. Name it Mental Model First. Paste the exact project-instructions.md body into instructions.
3. Extract references.zip and attach the three Markdown files to the Gem's knowledge/files if supported. Save.
4. Open a new conversation with the Gem. See [Gemini guide](gemini.md). This is a platform adaptation, not native skill installation. If reference upload or Gem access is unavailable, record incomplete setup rather than claim equivalence.

Tiếng Việt: tạo Gem, dán nguyên hướng dẫn, tải ba file tham chiếu nếu giao diện hỗ trợ, lưu và mở chat mới trong Gem.

## 3. Verify / Kiểm tra

Confirm package version and saved configuration. In a fresh chat ask a conceptual question normally, then separately test explicit invocation if supported. Observe actual behavior and any activation signal; do not infer native activation solely from style. If an older skill exists, back it up and avoid enabling two versions together. If a route is unavailable, do not pay or connect accounts merely to proceed: use a supported fallback or mark it blocked.

Kiểm tra phiên bản và cấu hình đã lưu. Thử hỏi bình thường trong chat mới; nếu hỗ trợ, thử gọi skill rõ ràng ở lượt riêng. Không suy ra đã kích hoạt chỉ vì câu trả lời có phong cách tương tự. Sao lưu bản cũ và tránh bật hai phiên bản cùng lúc.
