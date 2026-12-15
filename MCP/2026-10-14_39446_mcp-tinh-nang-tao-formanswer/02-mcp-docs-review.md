# 02 — Review docs MCP

> Report cho Leader đọc — sinh bởi `/review-docs-mcp` (lần 1: 2026-10-14 · chạy lại 2026-11-26 · **chạy lại 2026-11-27** theo docs Dev cập nhật tới #46834). Task MCP: `MCP/2026-10-14_39446_mcp-tinh-nang-tao-formanswer/`.
>
> **Không lệnh nào đọc / gate file này** — `/write-tc-mcp` và `/review-tc-mcp` bám thẳng docs ở `spec-features/mcp/docs/`.
> Docs sai / thiếu → Leader yêu cầu cập nhật docs ở `spec-features/mcp/docs/` (lần chạy sau của 2 lệnh trên tự bám bản mới).
> Chạy lại `/review-docs-mcp` → **giữ nguyên** ghi chú đã điền (merge theo mã `DOC-*`), chỉ thêm dòng mới.
>
> Cột `Quyết định Leader` = **ghi chú tuỳ chọn** của Leader (vd `Theo docs` · `Theo spec` · `Khác: …`), không phải đầu vào của lệnh nào.
>
> ℹ️ Lần chạy 2026-11-27: giữ nguyên mọi dòng và quyết định Leader. Dòng docs mới đã sửa hết → ghi `(docs mới đã sửa — …)` ở cột đầu, không xoá. Dòng mới sửa được 1 phần → ghi `(sửa 1 phần)`. Dòng mới đánh số tiếp: DOC-INT-14 → 17 · DOC-SPEC-16 → 17. Mục `DOC-EXTRA` (docs có, spec không có) đã bỏ theo yêu cầu Leader 2026-11-26. **Leader bỏ khỏi report 2026-11-26: DOC-SPEC-2 · DOC-SPEC-3 (MCP đúng — đã bổ sung mã -4 / -5 / -11 vào spec BR-05) · DOC-SPEC-6 · DOC-SPEC-8 (kho sai — đã sửa kho TC-FORM-192) · DOC-SPEC-10 (MCP đúng — đã sửa kho TC-FORM-190) · DOC-SPEC-12 · DOC-SPEC-13 · DOC-SPEC-14 · DOC-SPEC-15 (MCP đúng — đã sửa spec 15b) · 2026-11-27: DOC-SPEC-7 (Dev đã sửa MCP, Leader chạy lại đúng)** (mã không dùng lại). `L<n>` = số dòng trong `spec-features/mcp/docs/04-form-survey.md` **bản 2026-11-27**.

## 0. Nguồn

| Trường | Giá trị |
|---|---|
| Docs MCP | `spec-features/mcp/docs/04-form-survey.md` — **bản tiếng Nhật, Dev cập nhật 2026-11-27 tới #46834** (thêm #46751 · #46752 · #46753 · #46830 · #46831 · #46832 · #46834), ghi đè bản 2026-11-26. Bản 2026-11-26 không lưu lại (chưa commit) → so theo nội dung từng dòng `DOC-*`, không diff máy |
| Spec đối chiếu | `spec-features/admin/form-answer/feature-spec.md` (bản sửa 2026-11-13 + BR-15 ngày 2026-11-20 + 15b / BR-05 ngày 2026-11-26) · `db/db-mapping.md` · `spec-features/admin/tag-management/feature-spec.md` (tên tag trùng) — đọc targeted |
| Kho TCs đối chiếu | `kho-tcs/fa011-taobieumau-フォーム作成.md` (MT-00 → MT-24 + TC-FORM-xx targeted, thêm TC-FORM-213 / 217 / 218 / 309 cho phần page + タイトル) |
| Rule MCP | `framework/mcp-rules.md` mục 1 (MCP-RULE-01 → 08) |
| Quy mô | `5 tool · 262 param · 40 param ID` (bản 2026-11-26: 252 · 35) — chi tiết ở `_tool-inventory.md` (đã sinh lại 2026-11-27) |
| Input khác | `01-bug-task.md` + `03-dev-impact.md` có sẵn (folder tạo tay 2026-10-14). TC gốc ở Studio task #361 |

**Docs bản 2026-11-27 đã sửa so với bản 2026-11-26:**

| Mã | Đã sửa | Chỗ trong docs mới |
|---|---|---|
| DOC-INT-1 | Ghi rõ: `title` lúc tạo lưu vào cả フォーム名 và タイトル, sau đó là 2 giá trị riêng; `title` ở list / get = タイトル | L9–12, L113, L392 |
| DOC-INT-2 | `name` và `system_name` cùng là 管理名; `list_forms` tìm theo 管理名 hoặc タイトル | L9–12, L112, L125, L954 |
| DOC-INT-4 | Tiêu đề mục đã ghi `css_*` áp cả HEADING / DIVIDER | L1092 |
| DOC-INT-6 | Bảng 制限一覧 đã có đủ các limit còn thiếu | L1464–1476 |
| DOC-INT-7 | HTML ≤ 20.000 ở cả 2 chỗ | L1233, L1471 |
| DOC-INT-8 | Bảng tổng hợp tách riêng 5.000 / 20.000 / 50 | L1472–1474 |
| DOC-INT-9 | 50 step tính theo form | L1477 |
| DOC-INT-10 | Có `RENAME_PAGE` (trong enum + mục định nghĩa) | L479, L652–664 |
| DOC-INT-11 | `settings` trả đủ 12 khối (có thêm `is_public`) | L125, L195–208 |
| DOC-INT-12 | Ví dụ output: `label` = loại item, `title` = câu hỏi, có `field` | L218–256, L264–265 |
| DOC-SPEC-1 | Câu 性別 必須 dùng làm câu rẽ nhánh được (theo quyết định Leader 2026-11-27) | L711, L715, L1495 |
| DOC-SPEC-9 | FILE_UPLOAD luôn `false`, gửi `true` ⇒ lỗi (theo quyết định Leader 2026-11-26) | L1104, L1150 |
| DOC-MISS-27 | Thêm thao tác `SET_PUBLIC`; get trả `settings.is_public` | L738–750, L125 |
| Sửa 1 phần | DOC-SPEC-4 (đã nhận `tag_id`, không tự tạo tag — vẫn chặn trùng label) · DOC-SPEC-11 (sửa câu thì giữ 記録する — thêm câu mới vẫn mặc định 記録しない) · DOC-MISS-4 (thêm kiểm `tag_id` + `folder_id` của `UPDATE_SETTINGS`) · DOC-MISS-26 (thêm `SET_START_PAGE`) | xem từng dòng |
| Chưa sửa | DOC-INT-13 · DOC-SPEC-5 · DOC-MISS-1 / 2 / 3 / 5 / 6 / 7 / 9 / 10 / 13 / 14 / 15 / 16 / 17 / 18 / 19 / 20 / 21 / 22 / 23 / 24 / 25 | — |

Bản 2026-11-26 đã sửa so với bản 2026-10-14: DOC-INT-3 · DOC-INT-5 · DOC-MISS-8 · DOC-MISS-11 · DOC-MISS-12 (+ DOC-SPEC-2 đã bỏ khỏi report).

DOC-SPEC-7 (đã bỏ khỏi report 2026-11-27): docs mới cũng đã sửa — mọi đáp án phải có trang đích, thiếu ⇒ lỗi (L712, L716–718).

---

## 1. Tóm tắt inventory

| Tool | Thao tác | Số param | Bắt buộc | Tính năng LME (FA-xxx) |
|---|---|---|---|---|
| `list_forms` | đọc (list) | 4 | 1 | `FA-011 Tạo biểu mẫu (フォーム作成)` |
| `get_form_detail` | đọc (get) | 2 | 2 | `FA-011 Tạo biểu mẫu (フォーム作成)` |
| `get_form_responses` | đọc (get) | 4 | 2 | `FA-011 Tạo biểu mẫu (フォーム作成)` — 回答一覧 |
| `create_form_survey` | tạo | 5 | 3 | `FA-011 Tạo biểu mẫu (フォーム作成)` — 新規作成 |
| `update_form_survey` | sửa (**15** thao tác — thêm `RENAME_PAGE` · `SET_START_PAGE` · `SET_PUBLIC`) · xoá field / page | 247 | 57 (gồm `type` của 15 thao tác) | `FA-011 Tạo biểu mẫu (フォーム作成)` — フォーム編集 + 4 tab |

Ticket #39446 chỉ làm `create_form_survey` / `update_form_survey`; 3 tool đọc dùng làm bước "get sau ghi" (MCP-RULE-05) và rule quyền (MCP-RULE-02). Docs mới ghi thêm message lỗi (`folder_id`, `tag_id`, `branches`, `SET_START_PAGE`, FILE_UPLOAD) nhưng **vẫn chỉ ghi 1 mã HTTP** (403 khi staff mất quyền, L397) — xem DOC-MISS-22.

---

## 2. Mâu thuẫn nội tại docs MCP (`DOC-INT`)

> Trong chính file docs có 2 chỗ nói về **cùng 1 thứ** nhưng **nói khác nhau** → không biết lấy expected theo chỗ nào.

| # | Chỗ A | Chỗ B | Mâu thuẫn là gì | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| DOC-INT-1 | (docs mới đã sửa — L392 + L113 + L9–12)<br>**L392** `create_form_survey.title`:<br>"作成時は フォーム名（`line_display_name`）と … タイトル（`line_talk_title`）の両方に保存。作成後は別々の値" | **L113** `get_form_detail.title`:<br>"タイトル（`line_talk_title`）— フォーム名ではない; フォーム名は `settings.line_display_name`" | ✅ Hết mâu thuẫn: lúc tạo, `title` ghi vào cả フォーム名 và タイトル; sau đó sửa cái nào thì chỉ cái đó đổi. Khớp spec field #2 (EP-04 ghi cả `line_name` và `title`) | — | — | — | |
| DOC-INT-2 | (docs mới đã sửa — L9–12 + L112 + L125 + L954)<br>**L9–12** `list_forms`:<br>"`name` = 管理名 … `names` は 管理名 または タイトル で検索 … フォーム名だけを変更した後 … 見つからない" | **L954** `UPDATE_SETTINGS.system_name`: "管理名 … 重複不可"<br>**L112 / L125** get trả `name` = 管理名 và `settings.system_name` = 管理名 | ✅ Hết mâu thuẫn: `name` và `system_name` cùng là 管理名. Đổi 管理名 xong thì `list_forms` tìm được theo tên mới; chỉ đổi フォーム名 thì không tìm được. Khi test: đổi `system_name` → `list_forms(names=[tên mới])` phải ra form | — | — | — | |
| DOC-INT-3 | (docs mới đã sửa — L858 + L880)<br>**L858** `reminders`: "1要素のみ — 複数送ると拒否される" | **L880** ghi chú: "2要素目は1要素目のステップを削除してしまうため拒否" | ✅ Hết mâu thuẫn: 2 chỗ cùng nói gửi > 1 phần tử bị từ chối | — | — | — | |
| DOC-INT-4 | (docs mới đã sửa — L1092)<br>**L1092** tiêu đề mục:<br>"共通フィールド（グループ1・2の質問に適用; `css_*` パラメータは 見出し（HEADING）と 区切り線（DIVIDER）にも適用）" | **L1101–1103** param css:<br>"（質問 + HEADING）" · "区切り線（DIVIDER）" | ✅ Hết mâu thuẫn: tiêu đề và mô tả param cùng nói `css_*` áp cả HEADING / DIVIDER | — | — | — | |
| DOC-INT-5 | (docs mới đã sửa — L711 + L715 + L1495–1497)<br>**L711** `SET_NEXT_PAGE.field_id`: "必須の SELECT … 必須の GENDER … 必須の DIAGNOSTIC（radio 表示）" | **L715 / L1497** ràng buộc: "CHECKBOX（および checkbox 表示の DIAGNOSTIC）は分岐の基準にできない" | ✅ Hết mâu thuẫn nội tại. 性別 cũng đã thêm (DOC-SPEC-1) | — | — | — | |
| DOC-INT-6 | (docs mới đã sửa — L1464–1476)<br>**L1464–1476** `制限一覧` | Bảng param: L953, L956–957, L852, L829–830, L995, L973 | ✅ Hết mâu thuẫn: bảng tổng hợp đã có フォーム名 / タイトル ≤ 20 · 説明 ≤ 50 · `reply_message` ≤ 5.000 · CSS / JS ≤ 20.000 · trang sau trả lời ≤ 20.000 · URL ≤ 255 | — | — | — | |
| DOC-INT-7 | (docs mới đã sửa — L1233 + L1471)<br>**L1233** `CUSTOM_HTML.html`: "20,000文字以内" | **L1471** `制限一覧`: "カスタムHTML（html）≤ 20,000文字" | ✅ Hết mâu thuẫn: cả 2 chỗ ghi 20.000, khớp web (kho TC-FORM-119 / MT-03) | — | — | — | |
| DOC-INT-8 | (docs mới đã sửa — L1472–1474)<br>**L1472–1474** `制限一覧`: 5.000 / 20.000 / 50 ghi thành 3 dòng riêng | **L852** `reply_message` 5000 · **L972 / L981 / L988** message 50 · **L995 / L1011** 20000 | ✅ Hết mâu thuẫn: bảng tổng hợp khớp bảng param | — | — | — | |
| DOC-INT-9 | (docs mới đã sửa — L1477)<br>**L1477**: "フォームあたりのリマインドステップ ≤ 50 … REMINDER 質問ごとではない" | **L858 / L879**: step lưu theo form | ✅ Hết mâu thuẫn: 50 step tính theo form | — | — | — | |
| DOC-INT-10 | (docs mới đã sửa — L479 + L652–664)<br>**L639** `ADD_PAGE.page_name`: "… `RENAME_PAGE` も同様" | **L479** enum có `RENAME_PAGE` · **L652–664** mục định nghĩa `RENAME_PAGE` | ✅ Hết mâu thuẫn. Còn việc `RENAME_PAGE` đổi được tên スタートページ → DOC-SPEC-16 | — | — | — | |
| DOC-INT-11 | (docs mới đã sửa — L125 + L1026)<br>**L125** `get_form_detail.settings`: "12ブロック … `system_name` · `line_talk_title` · `line_talk_description` · … `is_public` … `show_duration`" | **L1026**: "`get_form_detail` は `show_duration.enabled` … を返す" | ✅ Hết mâu thuẫn: get trả đủ các khối của `UPDATE_SETTINGS` (trừ `folder_id`, có ở `folder_id` cấp form L116) → kiểm được sau khi sửa | — | — | — | |
| DOC-INT-12 | (docs mới đã sửa — L218–256 + L264–265)<br>**L156–157** "`label` — 項目種類ラベル … 質問文ではない" · "`title` — 質問文" | **L222–223 / L242–243** ví dụ: `label` = "複数選択肢（タグ用）" / "メールアドレス", `title` = câu hỏi; có `field` | ✅ Hết mâu thuẫn: ví dụ khớp bảng. Ví dụ cũng đã có `folder_id`, `form_url`, `field` | — | — | — | |
| DOC-INT-13 | **L154** `fields[].type` và **L306** `answers[].type`:<br>"(text/email/phone/select/radio/checkbox/date)" | **L240** chính ví dụ output: `"type": "text_new"` (không có trong 7 giá trị)<br>**L1058–1090** bảng DB: `text_new` · `address` · `friend_info_file` · `diagnostic_content` · `reminder` · `policy` · `description_1` · `upload_file` · `video` · `line` · `custom_html` | Danh sách 7 giá trị không đủ — ngay ví dụ của docs cũng trả `text_new`. AI lọc / đọc câu trả lời theo `type` sẽ bỏ sót | Dev liệt kê đủ giá trị `type` có thể trả | Dev ghi rõ "ví dụ, không đầy đủ" | `[MINOR]` | |
| DOC-INT-14 | **L287** `get_form_responses.form_name`:<br>"フォーム/アンケート名" | **L9–12, L113, L392**: docs đã tách 3 tên — 管理名 (`name`) · フォーム名 (`line_display_name`) · タイトル (`title`)<br>**L315** ví dụ `form_name` = "お客様アンケート" = `name` (管理名) của form 2001 ở ví dụ `list_forms` (L49) | Docs tách 3 tên nhưng `form_name` không nói là tên nào. TC "đổi tên form rồi xem câu trả lời" không biết kiểm tên nào | `form_name` = 管理名 → Dev ghi rõ | `form_name` là フォーム名 / タイトル → Dev ghi rõ | `[NIT]` | |
| DOC-INT-15 | **L163** `get_form_detail.field.options[].tag_id`:<br>"`value` に保存されたタグ名で検索、**同名は最小の id**、タグが存在しない場合は `tag_id` を省略" | **L1133** `record_mode=tags`:<br>"他ボットのタグ・**削除済み**・存在しない ⇒ エラー" · "get_form_detail は各選択肢の `tag_id` を返す — **そのまま送り返しても変更なし**"<br>Spec tag-management: tên tag không trùng trong số tag **đang dùng** — tag đã xoá có thể cùng tên | Ví dụ: tag「VIP」(id 10) đã xoá, tạo lại tag「VIP」(id 25) và gắn vào đáp án. Nếu get tìm theo tên mà tính cả tag đã xoá → trả id 10 (nhỏ nhất) → AI gửi lại nguyên field bị lỗi "削除済み", trái câu "gửi lại không đổi" | Get chỉ tìm trong tag đang dùng của bot → Dev ghi rõ, bỏ câu "同名は最小の id" | Get có thể trả tag đã xoá → Dev ghi rõ cách xử lý khi gửi lại | `[MINOR]` | |
| DOC-INT-16 | **L393** `create_form_survey.folder_id`:<br>"他ボットのフォルダ・存在しないフォルダ ⇒ エラー `folder_not_found: <id>`" | **L955** `UPDATE_SETTINGS.folder_id`:<br>"負の値 ⇒ エラー; ボットに属さない／存在しない／**削除済み**のフォルダ ⇒ `… is not a form folder of this bot`" | Cùng param `folder_id`: lúc tạo form chỉ nói chặn 2 trường hợp, lúc sửa form chặn 4 (thêm số âm · folder đã xoá · folder không phải loại form, vd folder tag), message cũng khác. Không biết tạo form với folder đã xoá / folder tag có bị chặn không | Tạo form chặn giống sửa form → Dev bổ sung L393 | Tạo form cho qua → form nằm trong folder không hiển thị → Dev sửa code cho giống sửa form | `[MINOR]` | |
| DOC-INT-17 | **L1164** REMINDER `end_date`:<br>"YYYY-MM-DD、**当日以降**" | **L1316–1317** ví dụ: `end_date` "2026-10-14" / "2026-10-21" — đã qua (hôm nay 2026-11-27) | Chạy nguyên ví dụ sẽ bị từ chối | Dev đổi ví dụ sang ngày tương lai, hoặc ghi "thay ngày khi chạy" | — | `[NIT]` | |

---

## 3. Docs trái spec-features / kho-tcs (`DOC-SPEC`)

> Docs ghi **trái** Business rule ở `spec-features/`, trái quyết định Leader trong kho (`MT-xx`) hoặc trái `mcp-rules.md`. **KHÔNG tự chọn bên.**

| # | Docs ghi | Spec / kho / rule ghi | Mâu thuẫn là gì | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| DOC-SPEC-1 | (docs mới đã sửa — L711 + L715 + L1495)<br>**L711** `SET_NEXT_PAGE.field_id`: "必須の SELECT（単一選択）または **必須の GENDER（性別）** — radio/dropdown — または 必須の DIAGNOSTIC（radio 表示）" | Web (kho TC-FORM-232): câu rẽ nhánh là radio / dropdown / 診断 単一選択 / **性別**, đều phải 必須 | ✅ Hết mâu thuẫn trong docs — docs đã sửa theo quyết định. Leader đã test MCP từ chối câu 性別 (2026-11-27) → cần chạy lại xem code đã sửa theo docs chưa | ✅ Leader chọn — MCP nhận GENDER 必須 làm câu rẽ nhánh, Dev sửa code + docs | — | `[MAJOR]` ✅ đã chốt 2026-11-27 — docs đã sửa, chờ chạy lại | Đã test thử, MCP bị bug. Sửa MCP cho rẽ nhánh được theo câu 性別 必須, giống web. |
| DOC-SPEC-4 | (sửa 1 phần)<br>Đã sửa — **L1133** `record_mode=tags`: "`tag_id` **必須** … **タグは自動作成しない**"; ví dụ L588 / L1280 dùng `tag_id`<br>Chưa sửa — **L1132** SELECT options: "label 必須、**重複不可**。`record_mode=tags` のときは各要素 `{label, tag_id}`" · **L1140** CHECKBOX: "label 必須・重複不可" · **L1469**: "label 重複不可" | Web (kho TC-FORM-138 / 140 / 141): mỗi đáp án chọn tag có sẵn ở 連携するタグ, thiếu tag báo lỗi, **cho trùng text đáp án** | Docs mới đã sửa phần tag (nhận `tag_id`, không tự tạo tag). Còn 1 điểm: ở chế độ tags, docs vẫn chặn 2 đáp án trùng label, web cho trùng | ✅ Leader chọn — MCP nhận `tag_id` từng đáp án, thiếu tag thì chặn, không tự tạo tag, cho trùng label ở chế độ tags; Dev sửa code + docs | — | `[MAJOR]` ✅ đã chốt 2026-11-27 — docs còn thiếu phần trùng label | Đã test thử, MCP bị bug. Sửa MCP cho giống web: mỗi đáp án chọn tag có sẵn, không tự tạo tag theo tên đáp án. |
| DOC-SPEC-5 | **L864** `reminders[].steps`: "既存ステップを**全置換**（送らないステップは削除される）"<br>**L869** `steps[].id`: "省略 = 新規作成"<br>Không nói gì về lịch nhắc đã đặt cho bạn bè | Kho **TC-FORM-290**: web xoá step phải bấm xác nhận, chỉ xoá lịch của đúng step đó<br>Kho **TC-FORM-288**: step mới chỉ thêm lịch cho người đã trả lời nếu còn kịp giờ<br>`03-dev-impact.md` **T3**: "không phá step tạo từ web" | Ví dụ: form có 2 step tạo trên web, 50 bạn đã có 100 lịch nhắc. AI chỉ gửi 1 step mới → 2 step web bị xoá ngầm, không hỏi lại; 100 lịch bị huỷ hay vẫn gửi thì docs không nói.<br>AI gửi lại step mà thiếu `id` → step bị xoá rồi tạo mới, người đã trả lời có thể mất nhắc hoặc bị nhắc 2 lần. Docs 2026-11-27 chưa sửa | Giữ kiểu thay toàn bộ → Dev ghi rõ trong docs: step không gửi bị xoá + huỷ lịch chưa gửi của step đó như web; thiếu `id` = step mới | Không cho xoá ngầm → Dev đổi sang chỉ thêm / sửa step gửi lên; muốn xoá phải khai báo rõ (vd `remove_step_ids`) | `[BLOCKER]` (mất cấu hình step + sai lịch gửi cho bạn bè) | |
| DOC-SPEC-9 | (docs mới đã sửa — L1104 + L1150)<br>**L1104** `prefill_friend_info`: "**FILE_UPLOAD（ファイル）は常に false で保存**（ON の旧項目も UPDATE_FIELD で false になる）… `true` を指定 ⇒ エラー `... is always off for FILE_UPLOAD`" | Spec **BR-15**: mục 友だち情報 loại 画像 / PDF không có tuỳ chọn điền sẵn | ✅ Hết mâu thuẫn trong docs — docs đã sửa theo quyết định: FILE_UPLOAD luôn `false`, gửi `true` bị lỗi, câu cũ đang bật sửa qua MCP sẽ thành `false`. Cần chạy lại MCP để xác nhận code | ✅ Leader chọn — FILE_UPLOAD luôn `false`, Dev sửa MCP | — | `[BLOCKER]` ✅ đã chốt 2026-11-26 — docs đã sửa, chờ chạy lại | FILE_UPLOAD luôn false, giống web. Cần sửa lại bên MCP. |
| DOC-SPEC-11 | (sửa 1 phần)<br>Đã sửa — **L541–544** `UPDATE_FIELD`: câu 記録する không gửi liên kết / gửi lại nguyên field / gửi `true` hoặc `-11` ⇒ **giữ 記録する**; chỉ gửi `false` mới thành 記録しない<br>Chưa sửa — **L544 / L1075 / L1178 / L1186** ADD_FIELD: "`link_friend_info` 省略または `false` = **記録しない** … ウェブとは異なる" | Web (kho TC-FORM-188 / 189): item 住所 mặc định 記録する — 都道府県 vào hồ sơ bạn bè, 4 ô còn lại vào friend info | Docs mới đã sửa phần sửa câu (không tự mất liên kết). Còn 1 điểm: thêm câu 住所 mới qua MCP mà không gửi `link_friend_info` vẫn thành 記録しない, web mặc định 記録する | ✅ Leader chọn — MCP mặc định 記録する như web, gửi lại nguyên field đọc ra (`friend_info_id=-11`) thì giữ liên kết; Dev sửa code + docs | — | `[MAJOR]` ✅ đã chốt 2026-11-27 — docs còn thiếu phần mặc định | Đã test thử, MCP bị bug. Sửa MCP cho câu 住所 mặc định 記録する và không tự mất liên kết khi sửa câu, giống web. |
| DOC-SPEC-16 | **L659** `RENAME_PAGE.page_id`: "省略 = **先頭ページ**" — đổi được tên スタートページ, kể cả khi quên `page_id`<br>**L1500**: "ページ管理は … `RENAME_PAGE` …" — không loại trừ スタートページ | Web (kho **TC-FORM-217**): スタートページ bị khoá — sửa tên: **DISABLE** | Ví dụ: AI gửi `RENAME_PAGE` mà quên `page_id` → MCP đổi tên スタートページ, việc web không cho làm | Docs / code MCP sai → MCP chặn đổi tên スタートページ; Dev bỏ mặc định "省略 = 先頭ページ" (bắt buộc `page_id`) | Web bản mới đã cho đổi tên スタートページ → kho TC-FORM-217 cũ, cần update | `[MINOR]` | |
| DOC-SPEC-17 | **L666–670** `SET_START_PAGE`: "そのページと現在のスタートページを**入れ替える**（ウェブと同じ）"<br>Không nói gì về "次のページ" / rẽ nhánh của 2 page sau khi đổi | Web (kho **TC-FORM-217**): スタートページ **không di chuyển được**<br>Kho **TC-FORM-218**: page 2 không sang trái được — "start page luôn ở đầu" | Docs nói web có chức năng đổi スタートページ, kho ghi web khoá vị trí スタートページ.<br>Ví dụ rủi ro: P1 (start, next → P2), P2 (回答完了). Đổi P2 thành start → nếu next page giữ nguyên thì bạn bè mở form vào P2 rồi kết thúc, P1 không bao giờ hiện. Docs không nói | Web không có chức năng này → MCP thêm chức năng web không có → Dev bỏ `SET_START_PAGE` | Web bản mới đã có (kho TC-FORM-217 / 218 cũ) → update kho; Dev ghi rõ "次のページ" / rẽ nhánh của 2 page sau khi đổi | `[MAJOR]` (đổi luồng trả lời của bạn bè) | |

---

## 4. Docs thiếu so với spec-features (`DOC-MISS`)

> **(a)** setting web có mà docs không có · **(b)** validate spec / kho có mà docs không ghi · **(c)** docs im lặng về 4 rule bắt buộc (MCP-RULE-01 bot A ↔ B · 02 staff · 03 limit Free · 04 trùng tên quản lý).

| # | Nhóm | Tool · param / setting | Spec / web có | Docs MCP | Câu hỏi cho Leader | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| DOC-MISS-1 | `(c) MCP-RULE-01` | `get_form_detail.form_ids` · `get_form_responses.form_id` · `bot_id` không thuộc user | `mcp-rules.md` 2.1 | Chỉ `update_form_survey` có "ボットに属さない form_id ⇒ 常に "Form not found"" (L549); 2 tool đọc (L105, L278) im lặng. Docs 2026-11-27 chưa sửa | Form của bot B (cùng account / account khác / không tồn tại) truyền với `bot_id` bot A → 403 / 404, không lộ dữ liệu? `form_ids` trộn ID hợp lệ + ID bot B → bỏ ID lạ hay chặn cả request? | `[BLOCKER]` | |
| DOC-MISS-2 | `(b) validate` | `UPDATE_SETTINGS.line_talk_title` · `line_talk_description` | Kho **TC-FORM-309 / 310**: cả 2 **bắt buộc**; タイトル ≤ 20; 説明 ≤ 50 mặc định 「こちらから回答してください。」<br>Lưu ý: タイトル mặc định — kho TC-FORM-309 ghi = 管理名, spec field #2 ghi = フォーム名 (docs L392 theo spec) | `line_display_name` có lỗi rỗng / > 20 (L953). 2 param còn lại chỉ ghi max (L956–957). Ví dụ get (L199) có 説明 = 「こちらから回答してください。」 nhưng docs không nói đó là mặc định khi tạo | MCP chặn chuỗi rỗng / chỉ khoảng trắng ở `line_talk_title` / `line_talk_description` (400 / 422)? Form tạo qua MCP có 説明 mặc định như web? | `[MAJOR]` | |
| DOC-MISS-3 | `(c) MCP-RULE-01` | ID con của form: `page_id` (HEADER_IMAGE · ADD_FIELD · UPDATE_BUTTON · **RENAME_PAGE** · **SET_START_PAGE** · REMOVE_PAGE · SET_NEXT_PAGE) · `field_id` (UPDATE_FIELD · REMOVE_FIELD · SET_NEXT_PAGE) · `reminders[].field_id` · `steps[].id` · `point_ranges[].id` | `mcp-rules.md` 2.1 | Chỉ `next_page_id` ghi "フォームに存在するページで、このページ自身は不可" (L710). 2 thao tác mới thêm `page_id` cũng im lặng | ID thuộc form khác (cùng bot / bot B) hoặc không tồn tại → 403 / 404 hay 400 / 422? Không sửa nhầm page / field / step của form khác? | `[BLOCKER]` | |
| DOC-MISS-4 | `(c) MCP-RULE-01` (sửa 1 phần) | ID tham chiếu tài nguyên khác **còn im lặng**: `reply_action_id` · `open_action_id` · `steps[].action_id` · `steps[].filter_manager_id` · `point_ranges[].action_id` · `point_field_id` · `friend_info_id` của TEXT / DATE / FILE_UPLOAD / DIAGNOSTIC | `mcp-rules.md` 2.1 | Đã có: `folder_id` lúc tạo (L393) + lúc sửa (L955) · `tag_id` (L1133) · `friend_info_id` của SELECT / GENDER (L1134, L1187). Còn im lặng: L855, L857, L876–877, L920, L930, L1117, L1126, L1148, L1157 | ID của bot B / không tồn tại / sai loại (vd ID tag truyền vào `action_id`) → chặn, không tạo nửa chừng — áp cho mọi param ID còn lại? | `[BLOCKER]` | |
| DOC-MISS-5 | `(c) MCP-RULE-02` | Mọi tool form, nhất là 3 tool đọc | Kho **MT-19**; chỉ đạo Leader 2026-10-13: staff không quyền フォーム không được gọi mọi tool form | Tool ghi kiểm lại quyền mỗi lần, mất quyền → 403 (L396–397). Tool đọc: chỉ nói cache quyền 3 phút (L397). Docs 2026-11-27 chưa sửa | Staff **chưa từng** có quyền フォーム gọi `list_forms` / `get_form_detail` / `get_form_responses` → 403? | `[BLOCKER]` | |
| DOC-MISS-6 | `(c) MCP-RULE-03` | `create_form_survey` — gói Free | Kho **MT-24** · `mcp-rules.md` MCP-RULE-03 | Có message `LME_REJECTED: …` (L399–400, L1485), không mã HTTP, không nói cách đếm | Vượt limit trả 400 / 422? Đếm gộp form web + MCP? Form trong 削除済みフォーム có tính không? Khôi phục form trên web khi đã đủ 3 (có form tạo từ MCP) bị chặn? | `[MAJOR]` | |
| DOC-MISS-7 | `(c) MCP-RULE-04` | `create_form_survey.name` | Kho **MT-23** + **TC-FORM-44**: 管理名 **không được trùng** trong bot | `system_name` đã ghi không trùng + bỏ khoảng trắng đầu/cuối (L954); L1483 có câu "ページ名 … 重複不可（管理名と同じルール）". Nhưng `create_form_survey.name` (L391) và dòng 管理名 ở 制限一覧 (L1464) im lặng | Tạo form trùng 管理名 (MCP vs MCP · MCP vs web · khác hoa/thường · khoảng trắng đầu/cuối) → 400 / 422? Bot khác → cho phép? | `[MAJOR]` | |
| DOC-MISS-8 | (docs mới đã sửa — L1471–1479) `(b) validate` | Limit theo kho MT-03 | Kho **MT-03** / **TC-FORM-466** | ✅ Đã ghi đủ 20.000 HTML / CSS / JS / trang sau trả lời / text hết hạn · 50 step · 1.000 dải điểm · 500 câu/page | — | — | |
| DOC-MISS-9 | `(b) validate` | `countdown.timer_label` · `countdown.text_color` / `bg_color` | Spec field **42c** (Leader chốt 2026-11-13): タイマーテキスト **bắt buộc, ≤ 50**; sheet Msg validate r266–r269: màu chữ / nền bắt buộc + đúng `#RRGGBB` | `timer_label` (L1014) không ghi bắt buộc / limit; `show_duration.display_text` dùng chung cột `title_timer` thì ghi "必須、50文字以内" (L1024). Màu (L1017–1018) chỉ ghi `#RRGGBB`, không nói bắt buộc | `show_timer=true` mà thiếu `timer_label`, quá 50 ký tự, hoặc màu sai định dạng → 400 / 422? | `[MAJOR]` | |
| DOC-MISS-10 | `(b) validate` | `countdown` kiểu DURATION | Spec field **42b** (2026-11-13): "không được rỗng, không < 0" | Không ghi min của `duration_days` (L1006); không nói tổng 0 ngày 0 giờ 0 phút | `duration_days` âm / tổng thời lượng = 0 → chặn? `duration_mode=CLOCK` thiếu `duration_end_time` → chặn? | `[MAJOR]` | |
| DOC-MISS-11 | (docs mới đã sửa — L453–457) `(b) validate` | `update_form_survey.items[]` — 1 item lỗi | `01-bug-task.md`: pre-validate toàn bộ items | ✅ Đã ghi: kiểm cả batch trước, lỗi giữa chừng thì item trước đã áp (không rollback), báo item lỗi. Mã HTTP → DOC-MISS-22 | — | — | |
| DOC-MISS-12 | (docs mới đã sửa — L639) `(b) validate` | `ADD_PAGE.page_name` trùng | Kho **TC-FORM-213** | ✅ Đã ghi 重複不可 + message (áp cả `RENAME_PAGE`, L660) | — | — | |
| DOC-MISS-13 | `(b) validate` | `ADD_PAGE` · `REMOVE_PAGE` · `SET_NEXT_PAGE` · `RENAME_PAGE` trên form シンプル | Web: form シンプル không có nút thêm page / 次のページ | `SET_START_PAGE` đã ghi rõ シンプル ⇒ lỗi (L669). Còn `ADD_PAGE` chỉ ghi "シンプルタイプは1ページのため使用しない" (L633–634), `SET_NEXT_PAGE` "常に 回答完了ページ" (L702–703), `REMOVE_PAGE` / `RENAME_PAGE` im lặng | Gọi 4 thao tác này trên `form_type=1` → 400 / 422 như `SET_START_PAGE`, hay tạo page "ẩn"? | `[MAJOR]` | |
| DOC-MISS-14 | `(b) validate` | `ADD_FIELD` DIAGNOSTIC khi chưa bật 診断 | Chỉ đạo Leader 2026-10-13: phải bật 診断 trước · `ui-spec.md` SCR-FA11-06 | Chỉ ghi chiều ngược "DIAGNOSTIC 項目が残っている間は無効化できない" (L919) | Thêm item DIAGNOSTIC khi chưa bật → 400 / 422? Bật + thêm trong cùng 1 `items[]` (bật trước) → được? | `[MAJOR]` | |
| DOC-MISS-15 | `(b) validate` | `SELECT` liên kết friend info **có sẵn** kiểu 選択肢 — thêm option qua `UPDATE_FIELD` | QA xác nhận 2026-10-13 theo web: không cho thêm option (TC Studio NEW-41) | GENDER đã ghi "各選択肢がその項目の選択肢であること" (L1187); SELECT chỉ ghi "種別一致が必須" (L1134) | MCP chặn thêm option không có trong friend info vào câu SELECT liên kết friend info 選択肢 có sẵn? | `[MAJOR]` | |
| DOC-MISS-16 | `(a) setting web` | SELECT ghi friend info kiểu **text**: 2 cột 選択肢 + 登録する友だち情報 | Kho **TC-FORM-209**: cột 2 khác cột 1 được; bỏ trống thì ăn theo cột 1 | `options[]` chỉ có `{label}` (L1132) | MCP có cần set giá trị ghi vào friend info khác label hiển thị không? | `[MINOR]` | |
| DOC-MISS-17 | `(a) setting web` | 入力制限 `input_restriction` | Kho **TC-FORM-126 / MT-17**: 6 lựa chọn, tách 整数 (không thập phân) và 数値 (có thập phân) | 5 giá trị, chỉ có `numeric` (L1115) | `numeric` ứng với 整数 hay 数値? MCP có cần lựa chọn còn lại? | `[MINOR]` | |
| DOC-MISS-18 | `(a) setting web` | Item 住所: chế độ tìm theo mã bưu điện + từng ô con ON/OFF + 必須/任意 | Kho **TC-FORM-185 / 186 / 187** | Chỉ `address_placeholders`; `required` chung 4 ô (L1186) | MCP có cần bật / tắt ô con + chế độ tìm mã bưu điện? | `[MINOR]` | |
| DOC-MISS-19 | `(a) setting web` | Trang xác nhận: text nút (≤ 30, mặc định 回答を送信する) + design | Kho **TC-FORM-323 / 324** | `confirm_page` chỉ Boolean (L961); chỉ `UPDATE_DESIGN button.apply_to_existing` có nhắc nút trang xác nhận (L814) | MCP có cần đổi text / design nút trang xác nhận? | `[MINOR]` | |
| DOC-MISS-20 | `(a) setting web` | Font chữ form (7 loại) | Kho **TC-FORM-266** | `UPDATE_DESIGN` (L754–840) không có font | MCP có cần đổi font? | `[MINOR]` | |
| DOC-MISS-21 | `(a) setting web` | Filter (絞り込み) cho action trả lời / action mở form / action dải chẩn đoán | Kho **TC-FORM-279 / 306** | Chỉ step nhắc có `filter_manager_id` / `update_filter` (L877, L883–887) | MCP có cần đặt filter cho 3 loại action này? | `[MINOR]` | |
| DOC-MISS-22 | `(b) validate` — MCP-RULE-07 | Mã HTTP của mọi lỗi | `mcp-rules.md` MCP-RULE-01 (403 / 404) + MCP-RULE-07 (400 / 422) | Chỉ ghi 403 (L397). Các lỗi khác chỉ có message, không mã HTTP: kiểu param (L402–406), key lạ (L459–462), batch (L453–457), `folder_id` (L393, L955), `tag_id` (L1133), `branches` (L712), `SET_START_PAGE` (L669), "Form not found" (L549) | Lỗi validate trả 400 / 422? "Form not found" / `folder_not_found` trả 403 / 404? | `[MAJOR]` | |
| DOC-MISS-23 | `(b) validate` | `create_form_survey.name` / `title` chỉ toàn khoảng trắng | Kho **TC-FORM-40 / 41** + **MT-01**: web báo lỗi, không tạo form | Chỉ ghi bắt buộc + max (L391–392) | `name` / `title` = chuỗi rỗng hoặc toàn khoảng trắng (cả khoảng trắng toàn giác) → 400 / 422? | `[MAJOR]` | |
| DOC-MISS-24 | `(b) validate` | `UPDATE_DIAGNOSTIC.enabled=true` không có `point_field_id` | Kho **TC-FORM-299 / 300**: bật 作成する mà không chọn friend info point → 「友だち情報を選択してください。」 | `point_field_id` tuỳ chọn (L920), không nói bắt buộc khi bật | Bật 診断 không có `point_field_id`, hoặc `point_field_id` không phải kiểu POINT → 400 / 422? | `[MAJOR]` | |
| DOC-MISS-25 | `(a) setting web` | REMINDER: sửa ngày giờ option đã lưu · xoá option / item REMINDER | Kho **TC-FORM-170**: sau khi lưu, ngày giờ bị khoá<br>Kho **TC-FORM-173 / 174 / 175**: xoá option / item → web hỏi 配信を継続する / 停止する (giữ hay huỷ lịch chưa gửi của bạn bè) | Chỉ ghi "保存後の日時変更はできません" (L1164); không nói khi `UPDATE_FIELD` gửi ngày khác hay xoá option / `REMOVE_FIELD` | `UPDATE_FIELD` đổi `end_date` / `end_time` option đã lưu → chặn hay bỏ qua? Xoá option / item REMINDER qua MCP thì lịch chưa gửi của bạn bè giữ hay huỷ, có param chọn không? | `[MAJOR]` (ảnh hưởng lịch gửi bạn bè) | |
| DOC-MISS-26 | `(a) setting web` (sửa 1 phần) | Sắp xếp / di chuyển item · copy item · di chuyển / copy page | Kho **TC-FORM-99 / 100 / 103 / 218 / 219** | Đã có `SET_START_PAGE` (đổi page bắt đầu, L666–679 — xem DOC-SPEC-17). Vẫn không có đổi thứ tự / chèn giữa / copy item, di chuyển / copy page; "新規追加項目はページ末尾に追加" (L447–448) | MCP có cần chèn câu vào giữa, đổi thứ tự, copy item / page không? | `[MINOR]` | |
| DOC-MISS-27 | (docs mới đã sửa — L738–750 + L125) `(a) setting web` | 公開状態 (bật / tắt công khai form) | Spec SCR-FA11-01 bước 4 + field #5 `form_answer.is_public`; kho **TC-FORM-80** | ✅ Đã có thao tác `SET_PUBLIC` (`is_public`); get trả `settings.is_public` | — | — | |

---

## 5. Tổng hợp

Chỉ đếm dòng còn mở (không tính dòng `docs mới đã sửa`). Dòng Leader đã chốt nhưng docs chưa sửa hết vẫn đếm — còn **31 / 33** chờ chốt, **2** đã chốt chờ Dev sửa nốt (DOC-SPEC-4 · DOC-SPEC-11). Bản 2026-11-26: 40 dòng mở.

| Severity | DOC-INT | DOC-SPEC | DOC-MISS | Tổng |
|---|---|---|---|---|
| `[BLOCKER]` | 0 | 1 | 4 | 5 |
| `[MAJOR]` | 0 | 3 | 12 | 15 |
| `[MINOR]` / `[NIT]` | 5 | 1 | 7 | 13 |

5 dòng `[BLOCKER]` (docs 2026-11-27 chưa sửa dòng nào):
- DOC-SPEC-5 — gửi thiếu step nhắc là xoá luôn step tạo từ web + lịch của bạn bè.
- DOC-MISS-1 / 3 / 4 — bot A ↔ B theo từng loại ID.
- DOC-MISS-5 — staff chưa có quyền フォーム gọi tool đọc.

Chờ Leader chạy lại MCP (docs đã sửa theo quyết định, chưa biết code đã sửa chưa): DOC-SPEC-1 (性別 rẽ nhánh) · DOC-SPEC-9 (FILE_UPLOAD luôn `false`). Chạy lại đúng → bỏ khỏi report.

Dòng mới lần này: DOC-INT-14 → 17 (`[MINOR]` / `[NIT]`) · DOC-SPEC-16 (`[MINOR]` — đổi tên スタートページ) · DOC-SPEC-17 (`[MAJOR]` — `SET_START_PAGE` trái kho TC-FORM-217 / 218).

Đã có chỉ đạo Leader từ lần review 2026-10-13 / 14 (chỉ cần xác nhận lại): DOC-MISS-5 · DOC-MISS-6 · DOC-MISS-7. Quyết định Leader 2026-11-13 / 11-20 ghi trong spec dùng làm đối chiếu ở: DOC-MISS-9 · DOC-MISS-10.

**Bước tiếp theo**: Leader đọc report, yêu cầu cập nhật docs ở `spec-features/mcp/docs/` nếu cần → Studio đã có TC (task #361): `/review-tc-mcp MCP/2026-10-14_39446_mcp-tinh-nang-tao-formanswer/` (không cần file này).
