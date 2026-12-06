# Web setup / Cài đặt trên Web

Skill: 0.5.0-alpha.5.d; distribution: 0.5.0-alpha.5.d (experimental candidate; runtime verification pending).

You do not need Git, a terminal, a GitHub connector, or an AI that can read GitHub. / Không cần Git, terminal, kết nối GitHub hay AI đọc được link GitHub.

## 1. Get the package / Tải bộ cài

For supported creator-assisted routes on ChatGPT, Claude and Gemini, attach the original source ZIP unchanged; no CI download is needed. / Với công cụ tạo plugin/skill được hỗ trợ, có thể đính kèm ZIP repository nguyên bản.

1. Open [candidate builds](https://github.com/lhducc/mental-model-first/actions/workflows/build-skill.yml?query=branch%3Aexperiment%2F0.5-style-contract). Choose a successful run for the intended commit and version, not simply the newest run. / Mở trang build, chọn lần chạy thành công đúng commit và phiên bản.
2. Sign in to GitHub if required. In Artifacts, download the artifact named mental-model-first followed by the commit SHA. Extract the outer ZIP. / Đăng nhập nếu cần, tải artifact đúng SHA và giải nén ZIP bên ngoài.
3. Open manifest.json to check skill_version (0.5.0-alpha.5.d). The folder contains mental-model-first-plugin.zip, mental-model-first.zip, project-instructions.md, references.zip, setup-bundle.zip, manifest.json and SHA256SUMS.txt. / Kiểm tra phiên bản trong manifest; không tải source ZIP lên trình cài skill.
4. If the artifact expired or is unavailable, use a package supplied from the same verified revision by the maintainer, or follow [manual packaging](packaging.md). Do not use a mismatched archive or let AI reconstruct missing content. / Nếu không tải được, dùng bộ cài đúng revision từ tác giả hoặc hướng dẫn đóng gói. Không tự viết lại nội dung thiếu.

Candidate artifacts may expire and require sign-in. There is no approved GitHub Release yet. Video/PDF guides are planned, not published. / Artifact thử nghiệm có thể hết hạn, cần đăng nhập. Chưa có release, video hoặc PDF chính thức.

## 2. Choose your AI / Chọn nền tảng

### ChatGPT — Branded personal plugin (if Plugin Creator is available)

1. Download the [source ZIP](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.5-style-contract.zip) and attach it unchanged in a fresh chat. Alternatively extract the outer CI artifact and upload `mental-model-first-plugin.zip`.
2. Select `@Plugin Creator` and request: "Create a private plugin from the attached repository ZIP. Use its root plugin.json, referenced icon, and exactly the five files under skills/mental-model-first/. Preserve their paths and bytes; ignore all other repository files. Repackage those seven files only, without executing repository code or inventing missing content. If any are missing, report the blocker."
3. Review the creation confirmation. Check the display name **Mental Model First**, icon, one skill and four references in the resulting plugin. Open a fresh chat and explicitly invoke it.
4. If source processing fails, use the prebuilt plugin ZIP. If Plugin Creator is unavailable or branding is not preserved, record the limitation and use native Skills or Projects. Do not assume availability from the account plan.

This package contains no MCP servers or external integrations. Package validation does not prove installation, icon rendering or activation on a particular account.

Tiếng Việt: tải [ZIP repository](https://github.com/lhducc/mental-model-first/archive/refs/heads/experiment/0.5-style-contract.zip), đính kèm nguyên file vào chat mới, không giải nén hay nén lại. Chọn `@Plugin Creator` và gửi: "Tạo plugin cá nhân từ ZIP repository đính kèm. Dùng plugin.json ở thư mục gốc, icon được khai báo và đúng năm file trong skills/mental-model-first/. Giữ nguyên đường dẫn và nội dung từng byte; chỉ đóng gói bảy file đó, bỏ qua mọi file khác. Không chạy script trong repo hoặc tự tạo lại file thiếu. Nếu thiếu file, báo lỗi." Nếu không đọc được ZIP, dùng plugin ZIP đóng sẵn từ CI. Kiểm tra tên, icon, đủ một skill và bốn references rồi gọi plugin trong chat mới. Nếu không hỗ trợ, dùng Kỹ năng hoặc Dự án.

### ChatGPT — Native Skills, if exposed

1. Open Plugins > Skills (or the corresponding menu on your account). Check actual availability; do not assume based on plan.
2. Add/Create > Upload from your computer; select mental-model-first.zip (not the outer artifact or source ZIP).
3. Review the package and confirm/enable if prompted.
4. Open a fresh chat and test the skill. See [ChatGPT guide](chatgpt.md).

Tiếng Việt: mở Tiện ích > Kỹ năng nếu có; chọn Thêm > tải từ máy, chọn mental-model-first.zip; kiểm tra và xác nhận, rồi mở chat mới.

### ChatGPT — Projects, conditional legacy fallback

1. Create a clean Project named Mental Model First.
2. Open Project Instructions. Paste the entire exact text from project-instructions.md; do not paste YAML or a rewritten summary. Save only if the host accepts the full body; do not truncate.
3. Extract references.zip and upload the four Markdown files individually as Project Sources: patterns.md, visual-design.md, dynamic-interactive.md and examples.md. The core already names these files. Do not paste references into Instructions.
4. Open a fresh chat inside the Project. This is Project-scoped configuration, not global native installation.

Tiếng Việt: tạo Dự án mới, dán nguyên nội dung project-instructions.md vào Hướng dẫn dự án và lưu. Giải nén references.zip, tải bốn file .md vào Nguồn. Mở chat mới trong Dự án. Nếu không lưu được, ghi nhận lỗi thay vì cắt nội dung.

### Claude — Native Skills, if exposed

1. Check Skills and required execution/file creation capabilities in your account. If Skill Creator is available, attach the original source ZIP and ask it to extract only the five canonical files, preserve their relative paths and bytes, and present the complete artifact for Save.
2. Open Customize > Skills, add/upload a skill and select mental-model-first.zip. If a supported native skill artifact is available from the full original package, Save is an alternative.
3. Review and enable. Start a fresh chat. See [Claude guide](claude.md).

Tiếng Việt: kiểm tra mục Kỹ năng và quyền cần thiết; tải mental-model-first.zip hoặc lưu artifact đầy đủ nếu có; bật skill và mở chat mới.

### Gemini — Native Skills, if available

Attach the original source ZIP to a supported skill-creation conversation; ask Gemini to extract only the five canonical files and preserve their relative paths and bytes. Review and save the skill, verify all four references and test in a fresh chat. Direct upload needs a skill-root SKILL.md and references, not the entire repository ZIP. See [Gemini guide](gemini.md).

Tiếng Việt: đính kèm ZIP gốc vào công cụ tạo skill nếu có, yêu cầu giữ đúng năm file và nội dung; kiểm tra bốn tài liệu tham chiếu rồi lưu.

### Gemini — Gems, conditional legacy fallback

1. Open the Gems manager and create a new Gem.
2. Name it Mental Model First. Paste the exact project-instructions.md body into instructions only if accepted in full.
3. Extract references.zip and attach the four Markdown files to the Gem's knowledge/files if supported. Save.
4. Open a new conversation with the Gem. See [Gemini guide](gemini.md). This is a platform adaptation, not native skill installation. If reference upload or Gem access is unavailable, record incomplete setup rather than claim equivalence.

Tiếng Việt: tạo Gem, dán nguyên hướng dẫn, tải bốn file tham chiếu nếu giao diện hỗ trợ, lưu và mở chat mới trong Gem.

## 3. Verify / Kiểm tra

Confirm package version and saved configuration. In a fresh chat ask a conceptual question normally, then separately test explicit invocation if supported. Observe actual behavior and any activation signal; do not infer native activation solely from style. If an older skill exists, back it up and avoid enabling two versions together. If a route is unavailable, do not pay or connect accounts merely to proceed: use a supported fallback or mark it blocked.

Kiểm tra phiên bản và cấu hình đã lưu. Thử hỏi bình thường trong chat mới; nếu hỗ trợ, thử gọi skill rõ ràng ở lượt riêng. Không suy ra đã kích hoạt chỉ vì câu trả lời có phong cách tương tự. Sao lưu bản cũ và tránh bật hai phiên bản cùng lúc.
