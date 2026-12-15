# Tool inventory — docs MCP task #39446

> Sinh bởi `/review-docs-mcp` 2026-11-27 từ `spec-features/mcp/docs/04-form-survey.md` (bản tiếng Nhật, cập nhật đến #46834 — Dev cập nhật 2026-11-27). Ghi đè mỗi lần chạy.
> Cột Enum / Default / Min-Max trích từ cột 説明 của docs bằng script (heuristic); cột `Ràng buộc / phụ thuộc` = nguyên văn 説明. Ô trống = docs không ghi (nguyên liệu cho `DOC-MISS`, KHÔNG suy đoán).
> `items[X].` = param của thao tác `type=X`; `field[T].` = param riêng của `field_type=T`; `field.` = param chung mọi câu hỏi nhóm 1 + 2. `— *` = docs ghi `いいえ*` (bắt buộc có điều kiện). `L<n>` = số dòng trong file docs.

## `list_forms` — Danh sách form (đọc) · nguồn: spec-features/mcp/docs/04-form-survey.md §1 (L3)
Tính năng LME: FA-011 フォーム作成 (spec-features/admin/form-answer/) · Thao tác: đọc (list) · Lỗi docs ghi: không ghi mã lỗi / mã HTTP

| Param | Kiểu | Bắt buộc | Enum / format | Default | Min / Max | Ràng buộc / phụ thuộc | Nguồn docs |
|---|---|---|---|---|---|---|---|
| `bot_id` | String · ID | ✔ |  |  |  | ボットIDハッシュ文字列（list_botsから取得） | §1 (L19) |
| `names` | Array of String | — |  |  |  | フォーム名の配列（`name` または `title` のいずれかに完全一致 — どちらかに一致するフォームが返される、大文字小文字区別なし、前後空白トリム）。複数値はOR結合。部分一致では一致しない。 | §1 (L20) |
| `page` | Integer | — |  | 1 |  | ページ番号 (デフォルト: 1) | §1 (L21) |
| `limit` | Integer | — |  | 100 | 最大100 | 1ページあたりの件数 (デフォルト: 100、最大100) | §1 (L22) |

_4 param · 1 bắt buộc · 1 param ID_

## `get_form_detail` — Chi tiết form (đọc) · nguồn: spec-features/mcp/docs/04-form-survey.md §2 (L96)
Tính năng LME: FA-011 フォーム作成 (spec-features/admin/form-answer/) · Thao tác: đọc (get) · Lỗi docs ghi: không ghi mã lỗi / mã HTTP

| Param | Kiểu | Bắt buộc | Enum / format | Default | Min / Max | Ràng buộc / phụ thuộc | Nguồn docs |
|---|---|---|---|---|---|---|---|
| `form_ids` | String · ID | ✔ |  |  | 最大100件 | フォーム/アンケートIDのカンマ区切りリスト、最大100件。重複は無視されます。例: "1,2,3" | §2 (L105) |
| `bot_id` | String · ID | ✔ |  |  |  | ボットIDハッシュ文字列（list_botsから取得） | §2 (L106) |

_2 param · 2 bắt buộc · 2 param ID_

## `get_form_responses` — Câu trả lời của form (đọc) · nguồn: spec-features/mcp/docs/04-form-survey.md §3 (L269)
Tính năng LME: FA-011 フォーム作成 (spec-features/admin/form-answer/) · Thao tác: đọc (get) · Lỗi docs ghi: không ghi mã lỗi / mã HTTP

| Param | Kiểu | Bắt buộc | Enum / format | Default | Min / Max | Ràng buộc / phụ thuộc | Nguồn docs |
|---|---|---|---|---|---|---|---|
| `form_id` | Long · ID | ✔ |  |  |  | フォーム/アンケートのID | §3 (L278) |
| `bot_id` | String · ID | ✔ |  |  |  | ボットIDハッシュ文字列（list_botsから取得） | §3 (L279) |
| `page` | Int | — |  | 1 |  | ページ番号 (デフォルト: 1) | §3 (L280) |
| `limit` | Int | — |  | 100 | 最大100 | 1ページあたりのレコード数 (デフォルト: 100、最大100) | §3 (L281) |

_4 param · 2 bắt buộc · 2 param ID_

## `create_form_survey` — Tạo vỏ form · nguồn: spec-features/mcp/docs/04-form-survey.md §4 (L378)
Tính năng LME: FA-011 フォーム作成 (spec-features/admin/form-answer/) · Thao tác: tạo · Lỗi docs ghi: `folder_not_found: <id>` · "form_type must be 1 or 2" · Free 3 件 ⇒ `LME_REJECTED: 現在のプランは…` · staff hết quyền ⇒ 403 (create/update) · lỗi kiểu param `<param> must be …` (chung mọi tool) — không ghi mã HTTP cho validate

| Param | Kiểu | Bắt buộc | Enum / format | Default | Min / Max | Ràng buộc / phụ thuộc | Nguồn docs |
|---|---|---|---|---|---|---|---|
| `bot_id` | String · ID | ✔ |  |  |  | ボットIDハッシュ文字列（list_botsから取得） | §4 (L390) |
| `name` | String | ✔ |  |  | 50文字以内 | 管理名（50文字以内）— 管理画面の一覧に表示され、回答者には表示されない（入力内容はお客様に表示されません） | §4 (L391) |
| `title` | String | ✔ | `line_display_name` / `line_talk_title` |  | 20文字以内 | フォーム名（20文字以内）— 公開フォームで回答者に表示される（入力内容がお客様に表示されます）。作成時は フォーム名（`line_display_name`）と LINEトーク画面表示の タイトル（`line_talk_title`）の両方に保存。作成後は別々の値 — 一方を変更（`UPDATE_SETTINGS line_display_name` / `line_talk_title`）しても他方は変わらない（#46834） | §4 (L392) |
| `folder_id` | Long · ID | — | `create_folder` / `update_folder` |  |  | フォルダ — フォームを格納するフォルダID。省略または 0 = 未分類（デフォルト）。フォーム用フォルダは `create_folder`/`update_folder`（folder_type form）で作成/編集 — 1回の呼び出しでレート制限を1回分のみ消費（#46372）。フォルダはボットのものに限る: 他ボットのフォルダ・存在しないフォルダ ⇒ エラー `folder_not_found: <id>`、フォームは作成されない（#46372） | §4 (L393) |
| `form_type` | Integer | — | `1` / `2` / `1.5` |  |  | タイプ選択 — フォームタイプ、作成後は変更不可（あとから変更はできません）: `1` = シンプルタイプ（1枚のページで回答できるフォーム、デフォルト）、`2` = 分岐タイプ（回答内容によって回答ページが分岐するフォーム）。整数 `1` または `2` のみ — それ以外（例 `1.5`）はエラー "form_type must be 1 or 2"（#46372） | §4 (L394) |

_5 param · 3 bắt buộc · 2 param ID_

## `update_form_survey` — Sửa form theo mảng items[] (15 thao tác) · nguồn: spec-features/mcp/docs/04-form-survey.md §5 (L442)
Tính năng LME: FA-011 フォーム作成 (spec-features/admin/form-answer/) · Thao tác: sửa · xoá field / page · Lỗi docs ghi: pre-check cả batch (lỗi ⇒ không ghi gì) · lỗi giữa chừng ⇒ items[0..i-1] đã áp, không rollback · key lạ ⇒ lỗi `… is not a parameter of update_form_survey` · form bot khác ⇒ "Form not found" · `folder_id` không phải folder form của bot ⇒ `items[i].folder_id=<id> is not a form folder of this bot` (không ghi item nào) · `SET_START_PAGE` trên シンプル ⇒ lỗi trước khi ghi, page đã là start ⇒ `page <id> is already the start page.` · `branches` thiếu đáp án ⇒ lỗi · `prefill_friend_info=true` cho FILE_UPLOAD ⇒ `... is always off for FILE_UPLOAD` · message web nguyên văn cho các lỗi nghiệp vụ — không ghi mã HTTP

| Param | Kiểu | Bắt buộc | Enum / format | Default | Min / Max | Ràng buộc / phụ thuộc | Nguồn docs |
|---|---|---|---|---|---|---|---|
| `bot_id` | String · ID | ✔ |  |  |  | ボットIDハッシュ文字列（list_botsから取得） | §5 (L471) |
| `form_id` | Long · ID | ✔ |  |  |  | フォーム/アンケートID（list_forms または create_form_survey のレスポンス id） | §5 (L472) |
| `items` | Array of Item | ✔ |  |  |  | フォームのアイテム一覧（表示順）（アイテムオブジェクト参照） | §5 (L473) |
| `items[].type` | String (enum) | ✔ | `HEADER_IMAGE` / `ADD_FIELD` / `UPDATE_FIELD` / `REMOVE_FIELD` / `UPDATE_BUTTON` / `ADD_PAGE` / `RENAME_PAGE` / `SET_START_PAGE` / `REMOVE_PAGE` / `SET_NEXT_PAGE` / `UPDATE_DESIGN` / `UPDATE_MESSAGE_ACTION` / `UPDATE_DIAGNOSTIC` / `UPDATE_SETTINGS` / `SET_PUBLIC` |  |  | アイテム種類: `HEADER_IMAGE`（ヘッダー画像）/ `ADD_FIELD`（項目を追加）/ `UPDATE_FIELD`（項目を編集）/ `REMOVE_FIELD`（項目を削除）/ `UPDATE_BUTTON`（ボタン編集）/ `ADD_PAGE`（ページ追加）/ `RENAME_PAGE`（ページ名を編集）/ `SET_START_PAGE`（スタートページに設定）/ `REMOVE_PAGE`（ページ削除）/ `SET_NEXT_PAGE`（次のページ設定）/ `UPDATE_DESIGN`（共通デザイン設定）/ `UPDATE_MESSAGE_ACTION`（メッセージ・アクション設定）/ `UPDATE_DIAGNOSTIC`（診断コンテンツ）/ `UPDATE_SETTINGS`（各種設定）/ `SET_PUBLIC`（公開/非公開） | §5 (L479) |
| `items[HEADER_IMAGE].type` | String | ✔ |  |  |  | 固定値 `"HEADER_IMAGE"` | §5 HEADER_IMAGE (L491) |
| `items[HEADER_IMAGE].page_id` | Long · ID | — |  | 省略 = 先頭ページ |  | 画像を設定するページID（get_form_detail pages[].page_id より）。省略 = 先頭ページ | §5 HEADER_IMAGE (L492) |
| `items[HEADER_IMAGE].image_url` | String | — * |  |  |  | ヘッダー画像のURL — `get_file_params` ツールが返す `download_url`（MCPクライアントで画像をアップロード後）を使用。設定/差し替え時は必須; `remove_image=true` のときは省略。形式は 制限一覧 — 画像 を参照（#46372） | §5 HEADER_IMAGE (L493) |
| `items[HEADER_IMAGE].remove_image` | Boolean | — * |  |  |  | `true` = ページ独自のヘッダー画像を削除（`image_url: ""` でも削除）。削除後のページは共通ヘッダー画像（`UPDATE_DESIGN header.image_url`）を表示 — ウェブと同じ（#46381）。値ありの `image_url` と排他。差し替え/削除しても旧ファイルは削除しない（ウェブと同じ） | §5 HEADER_IMAGE (L494) |
| `items[ADD_FIELD].type` | String | ✔ |  |  |  | 固定値 `"ADD_FIELD"` | §5 ADD_FIELD (L523) |
| `items[ADD_FIELD].page_id` | Long · ID | — |  | 省略 = 先頭ページ（スタートページ） |  | 対象ページID（`get_form_detail` pages[].page_id より）。省略 = 先頭ページ（スタートページ）。分岐フォームで複数ページがある場合は対象ページを明示する | §5 ADD_FIELD (L524) |
| `items[ADD_FIELD].field` | Object | ✔ |  |  |  | 項目の内容（フィールドオブジェクト参照）— `field_id` は持たない | §5 ADD_FIELD (L525) |
| `items[UPDATE_FIELD].type` | String | ✔ |  |  |  | 固定値 `"UPDATE_FIELD"` | §5 UPDATE_FIELD (L534) |
| `items[UPDATE_FIELD].field_id` | Long · ID | ✔ |  |  |  | 編集する項目のID（`get_form_detail` pages[].fields[].id より） | §5 UPDATE_FIELD (L535) |
| `items[UPDATE_FIELD].field` | Object | ✔ |  |  |  | 項目の新しい状態（フィールドオブジェクト参照）。`field_type` は現在の種類と一致すること — 種類の変更は不可 | §5 UPDATE_FIELD (L536) |
| `items[REMOVE_FIELD].type` | String | ✔ |  |  |  | 固定値 `"REMOVE_FIELD"` | §5 REMOVE_FIELD (L557) |
| `items[REMOVE_FIELD].field_id` | Long · ID | ✔ |  |  |  | 削除する項目のID（`get_form_detail` pages[].fields[].id より） | §5 REMOVE_FIELD (L558) |
| `items[UPDATE_BUTTON].type` | String | ✔ |  |  |  | 固定値 `"UPDATE_BUTTON"` | §5 UPDATE_BUTTON (L616) |
| `items[UPDATE_BUTTON].page_id` | Long · ID | — |  | 省略 = 先頭ページ |  | ページID（get_form_detail pages[].page_id より）。省略 = 先頭ページ | §5 UPDATE_BUTTON (L617) |
| `items[UPDATE_BUTTON].button_name` | String | ✔ |  | 回答する | 30文字以内 | ボタンテキスト — ボタンに表示される文字、30文字以内、必須。ウェブのデフォルト: 回答する | §5 UPDATE_BUTTON (L618) |
| `items[UPDATE_BUTTON].pattern` | Integer | — | `1` / `2` |  |  | デザイン: `1`（パターン① — 塗りつぶし、デフォルト）/ `2`（パターン②） | §5 UPDATE_BUTTON (L619) |
| `items[UPDATE_BUTTON].text_color` | String | — | #RRGGBB | #5799DB |  | 文字色 `#RRGGBB`（デフォルト #5799DB） | §5 UPDATE_BUTTON (L620) |
| `items[UPDATE_BUTTON].bg_color` | String | — | #RRGGBB | #EDF4FB |  | 背景色 `#RRGGBB`（デフォルト #EDF4FB） | §5 UPDATE_BUTTON (L621) |
| `items[UPDATE_BUTTON].font_weight` | Integer | — | `600` / `300` |  |  | 文字の太さ: `600`（太い、デフォルト）/ `300`（細い） | §5 UPDATE_BUTTON (L622) |
| `items[UPDATE_BUTTON].shadow` | Boolean | — |  | true |  | シャドウ — ボタンの影。デフォルト true | §5 UPDATE_BUTTON (L623) |
| `items[ADD_PAGE].type` | String | ✔ |  |  |  | 固定値 `"ADD_PAGE"` | §5 ADD_PAGE (L638) |
| `items[ADD_PAGE].page_name` | String | ✔ |  |  | 10文字以内 | ページ名 — 10文字以内、フォーム内の他ページと重複不可（前後の空白（全角スペース含む）を無視、大文字小文字を区別しない; 全角と半角は別扱い — 英数字（`ｐ２` と `p2` は共存可）もカナ（`ﾀｸﾞ` と `タグ`）も同様、「ページ名[…]はすでに登録済みです。重複するページ名は登録できません。」、#43476、#46372。`RENAME_PAGE` も同様） | §5 ADD_PAGE (L639) |
| `items[RENAME_PAGE].type` | String | ✔ |  |  |  | 固定値 `"RENAME_PAGE"` | §5 RENAME_PAGE (L658) |
| `items[RENAME_PAGE].page_id` | Long · ID | — |  | 省略 = 先頭ページ |  | 名前を変更するページID（get_form_detail pages[].page_id より）。省略 = 先頭ページ | §5 RENAME_PAGE (L659) |
| `items[RENAME_PAGE].page_name` | String | ✔ |  |  | 10文字以内 | 新しいページ名、10文字以内、フォーム内の他ページと重複不可（`ADD_PAGE` と同じルール; 自ページとの比較は除外） | §5 RENAME_PAGE (L660) |
| `items[SET_START_PAGE].type` | String | ✔ |  |  |  | 固定値 `"SET_START_PAGE"` | §5 SET_START_PAGE (L674) |
| `items[SET_START_PAGE].page_id` | Long · ID | ✔ |  |  |  | スタートページにするページID（get_form_detail pages[].page_id より） | §5 SET_START_PAGE (L675) |
| `items[REMOVE_PAGE].type` | String | ✔ |  |  |  | 固定値 `"REMOVE_PAGE"` | §5 REMOVE_PAGE (L687) |
| `items[REMOVE_PAGE].page_id` | Long · ID | ✔ |  |  |  | 削除するページID（get_form_detail pages[].page_id より） | §5 REMOVE_PAGE (L688) |
| `items[SET_NEXT_PAGE].type` | String | ✔ |  |  |  | 固定値 `"SET_NEXT_PAGE"` | §5 SET_NEXT_PAGE (L707) |
| `items[SET_NEXT_PAGE].page_id` | Long · ID | — |  | 省略 = 先頭ページ |  | 設定対象のページID。省略 = 先頭ページ | §5 SET_NEXT_PAGE (L708) |
| `items[SET_NEXT_PAGE].mode` | String (enum) | ✔ | `END` / `PAGE` / `BRANCH` |  |  | `END` = 回答完了ページ（フォーム終了、新規ページのデフォルト）/ `PAGE` = 固定ページへ遷移 / `BRANCH` = 回答内容で分岐 | §5 SET_NEXT_PAGE (L709) |
| `items[SET_NEXT_PAGE].next_page_id` | Long · ID | — |  |  |  | mode=PAGE のとき必須 — 遷移先ページID。フォームに存在するページで、このページ自身は不可（#46372） | §5 SET_NEXT_PAGE (L710) |
| `items[SET_NEXT_PAGE].field_id` | Long · ID | — |  |  |  | mode=BRANCH のとき必須 — このページ上の分岐の基準となる質問のID。必須の SELECT（単一選択） または 必須の GENDER（性別） — radio/dropdown — または 必須の DIAGNOSTIC（radio 表示） を指定可（同じバッチ内で先に `UPDATE_FIELD` で必須にした場合も有効、#46372） | §5 SET_NEXT_PAGE (L711) |
| `items[SET_NEXT_PAGE].branches` | Array | — |  |  |  | mode=BRANCH のとき必須 — `{option_label, next_page_id}` の配列: 質問の各選択肢を遷移先ページにマッピング。`next_page_id = 0`（または null）= 回答完了ページ。質問の各選択肢（auto_add_other オンなら その他 も含む）にちょうど1要素ずつ必須 — 不足する選択肢がある ⇒ エラー `items[i]: branches must set a destination for every option of field <id> — missing: [...]`（#46752; ウェブの 分岐先 画面と同じく各選択肢にページ欄が1つ） | §5 SET_NEXT_PAGE (L712) |
| `items[SET_PUBLIC].type` | String | ✔ |  |  |  | 固定値 `"SET_PUBLIC"` | §5 SET_PUBLIC (L745) |
| `items[SET_PUBLIC].is_public` | Boolean | ✔ | `true` / `false` |  |  | `true` = 公開（回答受付中）; `false` = 非公開 — フォームを開いた人には 非公開時の表示（`UPDATE_SETTINGS not_public` で設定）が表示され、回答を受け付けなくなる | §5 SET_PUBLIC (L746) |
| `items[UPDATE_DESIGN].type` | String | ✔ |  |  |  | 固定値 `"UPDATE_DESIGN"` | §5 UPDATE_DESIGN (L762) |
| `items[UPDATE_DESIGN].header` | Object | — |  |  |  | ヘッダー・背景 セクション（下表参照） | §5 UPDATE_DESIGN (L763) |
| `items[UPDATE_DESIGN].heading` | Object | — |  | デザイン |  | 見出し セクション — HEADING アイテムのデフォルトデザイン | §5 UPDATE_DESIGN (L764) |
| `items[UPDATE_DESIGN].divider` | Object | — |  | デザイン |  | 区切り線 セクション — DIVIDER アイテムのデフォルトデザイン | §5 UPDATE_DESIGN (L765) |
| `items[UPDATE_DESIGN].question` | Object | — |  |  |  | 質問項目 セクション — 質問文 + 補足の文字スタイル | §5 UPDATE_DESIGN (L766) |
| `items[UPDATE_DESIGN].button` | Object | — |  | デザイン |  | ボタン セクション — 各ページのボタンのデフォルトデザイン | §5 UPDATE_DESIGN (L767) |
| `items[UPDATE_DESIGN].css` | Object | — |  |  |  | CSS・JS設定 セクション — CSSクラス + カスタムCSS/JS | §5 UPDATE_DESIGN (L768) |
| `items[UPDATE_DESIGN].header.image_url` | String | — |  | になり | ≤10MB | 共通ヘッダー画像 — 共通ヘッダー画像のURL（get_file_params の download_url; ウェブは ≤10MB; 制限一覧 — 画像 を参照、#46372）。>10MB ⇒ 「10MB以下のをアップしてください。」。画像は保存前にチェック — 画像が拒否された場合はどのセクションも保存されない。新規作成ページはこの画像がデフォルトになり、各ページは `HEADER_IMAGE` アイテムで上書き可能 | §5 UPDATE_DESIGN (L773) |
| `items[UPDATE_DESIGN].header.remove_image` | Boolean | — |  |  |  | true = 現在の共通ヘッダー画像を削除（差し替え/削除しても旧ファイルは削除しない — ウェブと同じ） | §5 UPDATE_DESIGN (L774) |
| `items[UPDATE_DESIGN].header.bg_color` | String | — | #RRGGBB | #FFFFFF |  | フォーム背景 — フォーム背景色 `#RRGGBB`（デフォルト #FFFFFF） | §5 UPDATE_DESIGN (L775) |
| `items[UPDATE_DESIGN].heading.pattern` | Integer | — | `1` / `2` / `3` | 1 |  | デザイン選択 `1`/`2`/`3`（デフォルト 1）。注意: ウェブではパターン選択時に対応するデフォルト色へ自動変更される — MCP では色を明示的に指定すること | §5 UPDATE_DESIGN (L780) |
| `items[UPDATE_DESIGN].heading.text_color` | String | — | #RRGGBB | #FFFFFF |  | 文字色 `#RRGGBB`（デフォルト #FFFFFF） | §5 UPDATE_DESIGN (L781) |
| `items[UPDATE_DESIGN].heading.bg_color` | String | — | #RRGGBB | #5799DB |  | 背景色（pattern 1）/ 線色（pattern 2,3）`#RRGGBB`（デフォルト #5799DB） | §5 UPDATE_DESIGN (L782) |
| `items[UPDATE_DESIGN].heading.font_weight` | Integer | — | `600` / `300` |  |  | `600`（太い、デフォルト）/ `300`（細い） | §5 UPDATE_DESIGN (L783) |
| `items[UPDATE_DESIGN].heading.font_size` | Integer | — | `24` / `20` / `16` |  |  | `24`（大、新規フォームのデフォルト）/ `20`（中）/ `16`（小） | §5 UPDATE_DESIGN (L784) |
| `items[UPDATE_DESIGN].heading.text_align` | String | — | `left` / `center` / `right` |  |  | `left` / `center`（デフォルト）/ `right` | §5 UPDATE_DESIGN (L785) |
| `items[UPDATE_DESIGN].heading.apply_to_existing` | Boolean | — |  | false |  | 現在登録されているすべての見出しに、このデザインを適用（上書き）する — true = フォーム上の既存 HEADING アイテム全部にこのデザインを上書き。デフォルト false | §5 UPDATE_DESIGN (L786) |
| `items[UPDATE_DESIGN].divider.pattern` | Integer | — | `1` / `2` / `3` | 1 |  | デザイン選択 `1`（実線）/ `2`（点線）/ `3`（二重線）（デフォルト 1） | §5 UPDATE_DESIGN (L791) |
| `items[UPDATE_DESIGN].divider.color` | String | — | #RRGGBB | #5799DB |  | カラー設定 `#RRGGBB`（デフォルト #5799DB） | §5 UPDATE_DESIGN (L792) |
| `items[UPDATE_DESIGN].divider.width` | Integer | — | `350` / `250` / `150` |  |  | 線の長さ: `350`（長い、デフォルト）/ `250`（普通）/ `150`（短い） | §5 UPDATE_DESIGN (L793) |
| `items[UPDATE_DESIGN].divider.apply_to_existing` | Boolean | — |  | false |  | true = 既存の DIVIDER アイテム全部にこのデザインを上書き。デフォルト false | §5 UPDATE_DESIGN (L794) |
| `items[UPDATE_DESIGN].question.text_color` | String | — | #RRGGBB | #222222 |  | 質問文の文字色 `#RRGGBB`（デフォルト #222222） | §5 UPDATE_DESIGN (L799) |
| `items[UPDATE_DESIGN].question.font_weight` | Integer | — | `600` / `300` |  |  | `600`（デフォルト）/ `300` | §5 UPDATE_DESIGN (L800) |
| `items[UPDATE_DESIGN].question.font_size` | Integer | — | `18` / `16` / `14` |  |  | `18` / `16`（デフォルト）/ `14` | §5 UPDATE_DESIGN (L801) |
| `items[UPDATE_DESIGN].question.help_color` | String | — | #RRGGBB | #222222 |  | 補足の文字色 `#RRGGBB`（デフォルト #222222） | §5 UPDATE_DESIGN (L802) |
| `items[UPDATE_DESIGN].question.help_font_weight` | Integer | — | `600` / `300` |  |  | `600` / `300`（デフォルト） | §5 UPDATE_DESIGN (L803) |
| `items[UPDATE_DESIGN].question.help_font_size` | Integer | — | `16` / `14` / `12` |  |  | `16` / `14`（デフォルト）/ `12` | §5 UPDATE_DESIGN (L804) |
| `items[UPDATE_DESIGN].button.pattern` | Integer | — | `1` / `2` |  |  | `1`（パターン①、デフォルト）/ `2`（パターン②） | §5 UPDATE_DESIGN (L809) |
| `items[UPDATE_DESIGN].button.text_color` | String | — | #RRGGBB | #5799DB |  | 文字色 `#RRGGBB`（デフォルト #5799DB） | §5 UPDATE_DESIGN (L810) |
| `items[UPDATE_DESIGN].button.bg_color` | String | — | #RRGGBB | #EDF4FB |  | 背景色 `#RRGGBB`（デフォルト #EDF4FB） | §5 UPDATE_DESIGN (L811) |
| `items[UPDATE_DESIGN].button.font_weight` | Integer | — | `600` / `300` |  |  | `600`（デフォルト）/ `300` | §5 UPDATE_DESIGN (L812) |
| `items[UPDATE_DESIGN].button.shadow` | Boolean | — |  | true |  | シャドウ。デフォルト true | §5 UPDATE_DESIGN (L813) |
| `items[UPDATE_DESIGN].button.apply_to_existing` | Boolean | — |  | false |  | true = 既存の全ページのボタン（確認ページのボタン含む）にこのデザインを上書き。デフォルト false | §5 UPDATE_DESIGN (L814) |
| `items[UPDATE_DESIGN].css.heading_class` | String | — |  |  |  | 見出しの CSSクラス（title_class） | §5 UPDATE_DESIGN (L819) |
| `items[UPDATE_DESIGN].css.heading_sub_class` | String | — |  |  |  | 見出しサブタイトルの CSSクラス（subtitle_class） | §5 UPDATE_DESIGN (L820) |
| `items[UPDATE_DESIGN].css.question_class` | String | — |  |  |  | 質問文の CSSクラス（question_class） | §5 UPDATE_DESIGN (L821) |
| `items[UPDATE_DESIGN].css.help_class` | String | — |  |  |  | 補足の CSSクラス（subquestion_class） | §5 UPDATE_DESIGN (L822) |
| `items[UPDATE_DESIGN].css.dropdown_class` | String | — |  |  |  | ドロップダウンの CSSクラス | §5 UPDATE_DESIGN (L823) |
| `items[UPDATE_DESIGN].css.radio_class` | String | — |  |  |  | ラジオボタンの CSSクラス | §5 UPDATE_DESIGN (L824) |
| `items[UPDATE_DESIGN].css.checkbox_class` | String | — |  |  |  | チェックボックスの CSSクラス | §5 UPDATE_DESIGN (L825) |
| `items[UPDATE_DESIGN].css.divider_class` | String | — |  |  |  | 区切り線の CSSクラス（line_class） | §5 UPDATE_DESIGN (L826) |
| `items[UPDATE_DESIGN].css.button_class` | String | — |  |  |  | ボタンの CSSクラス（button_class） | §5 UPDATE_DESIGN (L827) |
| `items[UPDATE_DESIGN].css.apply_to_existing` | Boolean | — |  | false |  | true = 更新後の共通クラスで全アイテムと全ページのボタンのクラスを上書き（未指定のクラスは保存済みの値）— ウェブと同じ、元に戻せない（class_overwrite、#46372）。デフォルト false | §5 UPDATE_DESIGN (L828) |
| `items[UPDATE_DESIGN].css.custom_css` | String | — |  |  | 20000文字以内 | フォームのカスタムCSS — 公開フォームに適用、20000文字以内 | §5 UPDATE_DESIGN (L829) |
| `items[UPDATE_DESIGN].css.custom_js` | String | — |  |  | 20000文字以内 | フォームのカスタムJS — 公開フォームに適用、20000文字以内。CSS・JS設定画面と同様に、公開フォーム/プレビューで実行される `custom_js_bak` にも保存（#46372） | §5 UPDATE_DESIGN (L830) |
| `items[UPDATE_MESSAGE_ACTION].type` | String | ✔ |  |  |  | 固定値 `"UPDATE_MESSAGE_ACTION"` | §5 UPDATE_MESSAGE_ACTION (L851) |
| `items[UPDATE_MESSAGE_ACTION].reply_message` | String | — | `{name}` / `use_reply_message` |  | 5000文字以内 | 回答完了時に送信するメッセージ — 送信直後に友だちへ送るメッセージ、5000文字以内。トークン `{name}`（友だちの表示名）対応。空でなければ送信され、送信しない = `reply_message: ""`。旧フォームの設定 `use_reply_message`（ウェブ v3 エディタにはない）は廃止 — 送るとヒント付きの不明キーエラー（#46563） | §5 UPDATE_MESSAGE_ACTION (L852) |
| `items[UPDATE_MESSAGE_ACTION].send_qa_copy` | Boolean | — |  | false |  | 質問と回答のコピーメッセージを送る — 上記メッセージの後に質問文と回答のコピーを送信。デフォルト false | §5 UPDATE_MESSAGE_ACTION (L853) |
| `items[UPDATE_MESSAGE_ACTION].reply_frequency` | String | — | `ONCE` / `EVERY_TIME` |  |  | アクションの稼働回数（回答完了時）: `ONCE`（1度のみ — 初回送信時のみ）/ `EVERY_TIME`（何度でも） | §5 UPDATE_MESSAGE_ACTION (L854) |
| `items[UPDATE_MESSAGE_ACTION].reply_action_id` | Long · ID | — |  |  |  | 回答完了時アクション — 送信時に実行するアクションチェーンID（create_action より）。`0` = アクション解除 | §5 UPDATE_MESSAGE_ACTION (L855) |
| `items[UPDATE_MESSAGE_ACTION].open_frequency` | String | — | `ONCE` / `EVERY_TIME` |  |  | アクションの稼働回数（フォーム表示時）: `ONCE` / `EVERY_TIME` | §5 UPDATE_MESSAGE_ACTION (L856) |
| `items[UPDATE_MESSAGE_ACTION].open_action_id` | Long · ID | — |  |  |  | フォーム表示時アクション — フォームを開いたとき実行するアクションチェーンID。`0` = 解除 | §5 UPDATE_MESSAGE_ACTION (L857) |
| `items[UPDATE_MESSAGE_ACTION].reminders` | Array | — |  |  |  | リマインドメッセージ — リマインド設定（下表参照）。ステップはフォーム単位で保存（1フォームに1セット、項目単位ではない）→ 各要素はフォームのステップリストを丸ごと REPLACE。1要素のみ — 複数送ると拒否される（後の要素が前の要素のステップを上書きしてしまうため） | §5 UPDATE_MESSAGE_ACTION (L858) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].field_id` | Long · ID | ✔ |  |  |  | フォーム上の REMINDER 項目のID — フォームに有効な REMINDER 項目があることの検証用（ステップはフォーム単位で保存され、この項目に紐づくわけではない） | §5 UPDATE_MESSAGE_ACTION (L863) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps` | Array | ✔ |  |  |  | リマインドステップの配列 — フォームの既存ステップを全置換（送らないステップは削除される） | §5 UPDATE_MESSAGE_ACTION (L864) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].id` | Long · ID | — |  | 省略 = 新規作成） |  | 編集時のステップID（省略 = 新規作成） | §5 UPDATE_MESSAGE_ACTION (L869) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].timing_type` | String | ✔ | `DAYS_BEFORE` / `HOURS_BEFORE` · HH:mm |  |  | `DAYS_BEFORE` = 配信終了日の N日前 HH:mm に配信 / `HOURS_BEFORE` = 配信終了日の H時間M分前に配信 | §5 UPDATE_MESSAGE_ACTION (L870) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].days_before` | Integer | — |  |  |  | 期限の何日前か（timing_type=DAYS_BEFORE） | §5 UPDATE_MESSAGE_ACTION (L871) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].send_time` | String | — | HH:mm |  |  | 配信時刻 `HH:mm`（timing_type=DAYS_BEFORE） | §5 UPDATE_MESSAGE_ACTION (L872) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].hours_before` | Integer | — |  |  | 0〜23 | 期限の何時間前か、0〜23（timing_type=HOURS_BEFORE） | §5 UPDATE_MESSAGE_ACTION (L873) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].minutes_before` | Integer | — |  |  | 最大 23 · 0〜59 | 期限の何分前か、0〜59（timing_type=HOURS_BEFORE）。合計は最大 23時間59分 | §5 UPDATE_MESSAGE_ACTION (L874) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].message` | String | — |  |  | 5000文字以内 | リマインド本文、5000文字以内 | §5 UPDATE_MESSAGE_ACTION (L875) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].action_id` | Long · ID | — |  |  |  | 配信時に実行するアクションチェーン。message または action_id のどちらかは必須 | §5 UPDATE_MESSAGE_ACTION (L876) |
| `items[UPDATE_MESSAGE_ACTION].reminders[].steps[].filter_manager_id` | Long · ID | — |  | 省略 = 現状維持（#46378） |  | 絞り込み — 保存済みフィルタ（`create_filter` が返すID）を紐付け: 条件をステップにコピー。`0` = フィルタ解除、省略 = 現状維持（#46378） | §5 UPDATE_MESSAGE_ACTION (L877) |
| `items[UPDATE_DIAGNOSTIC].type` | String | ✔ |  |  |  | 固定値 `"UPDATE_DIAGNOSTIC"` | §5 UPDATE_DIAGNOSTIC (L918) |
| `items[UPDATE_DIAGNOSTIC].enabled` | Boolean | — |  |  |  | 診断機能の有効/無効。フォームに DIAGNOSTIC 項目が残っている間は無効化できない（ウェブでガード）— `enabled=false` はバッチ事前チェックで拒否: 「診断コンテンツがあるため、変更できません」（#46372） | §5 UPDATE_DIAGNOSTIC (L919) |
| `items[UPDATE_DIAGNOSTIC].point_field_id` | Long · ID | — |  |  |  | 友だちの合計ポイントを保存する POINTタイプの友だち情報項目（list_friend_info_fields より） | §5 UPDATE_DIAGNOSTIC (L920) |
| `items[UPDATE_DIAGNOSTIC].point_ranges` | Array | — |  |  |  | ポイント範囲 → 応答。全置換 — 送らない範囲は削除される | §5 UPDATE_DIAGNOSTIC (L921) |
| `items[UPDATE_DIAGNOSTIC].point_ranges[].id` | Long · ID | — |  | 省略 = 新規作成） |  | 編集時の範囲ID（省略 = 新規作成） | §5 UPDATE_DIAGNOSTIC (L926) |
| `items[UPDATE_DIAGNOSTIC].point_ranges[].from_point` | Integer | ✔ |  |  |  | 開始ポイント（含む）。制約 `from_point <= to_point`、範囲同士の重複不可 | §5 UPDATE_DIAGNOSTIC (L927) |
| `items[UPDATE_DIAGNOSTIC].point_ranges[].to_point` | Integer | ✔ |  |  |  | 終了ポイント（含む） | §5 UPDATE_DIAGNOSTIC (L928) |
| `items[UPDATE_DIAGNOSTIC].point_ranges[].message` | String | — |  |  | 5000文字以内 | 合計スコアが範囲内のとき送信するメッセージ、5000文字以内 | §5 UPDATE_DIAGNOSTIC (L929) |
| `items[UPDATE_DIAGNOSTIC].point_ranges[].action_id` | Long · ID | — |  |  |  | 範囲内のとき実行するアクションチェーン。message または action_id のどちらかは必須 | §5 UPDATE_DIAGNOSTIC (L930) |
| `items[UPDATE_SETTINGS].type` | String | ✔ |  |  |  | 固定値 `"UPDATE_SETTINGS"` | §5 UPDATE_SETTINGS (L952) |
| `items[UPDATE_SETTINGS].line_display_name` | String | — |  |  | 20文字以内 | お客様に表示されるフォーム名 / フォーム名 — LINEトーク画面で回答者に表示されるフォーム名、20文字以内。エラー: 空 ⇒ `items[i].line_display_name: フォーム名が空です。フォーム名を指定して、再度お試しください。`; 20文字超 ⇒ `items[i].line_display_name: フォーム名が20文字を超えています。20文字以内の名前を指定して、再度お試しください。`（#46402） | §5 UPDATE_SETTINGS (L953) |
| `items[UPDATE_SETTINGS].system_name` | String | — |  |  | 50文字以内 | 管理名 — フォームの管理用内部名、50文字以内。前後の空白（全角含む）を除去し、ボット内の他フォームと重複不可（#43467） | §5 UPDATE_SETTINGS (L954) |
| `items[UPDATE_SETTINGS].folder_id` | Long · ID | — | `list_folders type=form` / `0` | 省略 = 変更なし |  | フォルダ — フォームをボットのフォームフォルダ（`list_folders type=form`）へ移動、`0` = 未分類; 省略 = 変更なし（#46753、ウェブのフォーム編集画面の フォルダ 欄と同じ）。負の値 ⇒ エラー; ボットに属さない／存在しない／削除済みのフォルダ ⇒ `items[i].folder_id=<id> is not a form folder of this bot (list_folders type=form; 0 = 未分類).` となり、同じ呼び出しのどの item も書き込まれない。`folder_id` のみでも有効な UPDATE_SETTINGS item | §5 UPDATE_SETTINGS (L955) |
| `items[UPDATE_SETTINGS].line_talk_title` | String | — |  |  | 20文字以内 | LINEトーク画面表示 → タイトル — フォームURLをLINEトークに送った際のリンクプレビュータイトル、20文字以内 | §5 UPDATE_SETTINGS (L956) |
| `items[UPDATE_SETTINGS].line_talk_description` | String | — |  |  | 50文字以内 | LINEトーク画面表示 → 説明 — リンクプレビューの説明、50文字以内 | §5 UPDATE_SETTINGS (L957) |
| `items[UPDATE_SETTINGS].reply_limit` | Object | — |  |  |  | 回答制限 — 友だち1人あたりの回答回数制限 | §5 UPDATE_SETTINGS (L958) |
| `items[UPDATE_SETTINGS].total_limit` | Object | — |  |  |  | 回答数の上限 — フォーム全体の合計回答数制限 | §5 UPDATE_SETTINGS (L959) |
| `items[UPDATE_SETTINGS].not_public` | Object | — |  |  |  | 非公開時の表示 — フォーム非公開時の表示 | §5 UPDATE_SETTINGS (L960) |
| `items[UPDATE_SETTINGS].confirm_page` | Boolean | — |  |  |  | 回答確認ページ — true = 送信前に確認ページを表示 | §5 UPDATE_SETTINGS (L961) |
| `items[UPDATE_SETTINGS].after_submit` | Object | — |  |  |  | 回答後ページ遷移設定 — 送信後のページ | §5 UPDATE_SETTINGS (L962) |
| `items[UPDATE_SETTINGS].countdown` | Object | — |  |  |  | カウントダウンタイマー — `show_timer=true` + `timer_label` でフォーム上にカウントダウン/表示時間を表示 | §5 UPDATE_SETTINGS (L963) |
| `items[UPDATE_SETTINGS].show_duration` | Object | — |  |  |  | 回答時間表示 — フォーム上のカウントダウンタイマー表示のON/OFF（`countdown.show_timer` の別指定、#43461） | §5 UPDATE_SETTINGS (L964) |
| `items[UPDATE_SETTINGS].reply_limit.enabled` | Boolean | ✔ |  |  |  | false = 何度でも（無制限）; true = 回数制限 | §5 UPDATE_SETTINGS (L969) |
| `items[UPDATE_SETTINGS].reply_limit.max_per_friend` | Integer | — |  |  | （≥1） | 友だち1人あたりの最大回答回数（≥1）— enabled=true のとき必須 | §5 UPDATE_SETTINGS (L970) |
| `items[UPDATE_SETTINGS].reply_limit.over_display` | String | — | `TEXT` / `URL` |  |  | 上限到達時: `TEXT`（メッセージ表示、デフォルト）/ `URL`（指定ページへ遷移） | §5 UPDATE_SETTINGS (L971) |
| `items[UPDATE_SETTINGS].reply_limit.message` | String | — |  | あなたがこのフォームに回答できる上限に達しました | 50文字以内 | 上限到達時のメッセージ — 指定する場合は空不可・50文字以内（ウェブ同様、#43473）。デフォルト: あなたがこのフォームに回答できる上限に達しました。 | §5 UPDATE_SETTINGS (L972) |
| `items[UPDATE_SETTINGS].reply_limit.redirect_url` | String | — | URL http(s) |  | 255文字以内 | over_display=URL のときの遷移先URL — 有効な `http://`/`https://` URL、255文字以内（#43474） | §5 UPDATE_SETTINGS (L973) |
| `items[UPDATE_SETTINGS].total_limit.enabled` | Boolean | ✔ |  |  |  | true = フォーム全体の合計回答数を制限 | §5 UPDATE_SETTINGS (L978) |
| `items[UPDATE_SETTINGS].total_limit.max_total` | Integer | — |  |  | （≥1） | 最大合計回答数（≥1）— enabled=true のとき必須 | §5 UPDATE_SETTINGS (L979) |
| `items[UPDATE_SETTINGS].total_limit.over_display` | String | — | `TEXT` / `URL` |  |  | `TEXT`（デフォルト）/ `URL` | §5 UPDATE_SETTINGS (L980) |
| `items[UPDATE_SETTINGS].total_limit.message` | String | — |  |  | 50文字以内 | 上限到達時のメッセージ — 指定する場合は空不可・50文字以内（#43473） | §5 UPDATE_SETTINGS (L981) |
| `items[UPDATE_SETTINGS].total_limit.redirect_url` | String | — | URL http(s) |  | 255文字以内 | over_display=URL のときの遷移先URL — 有効な `http://`/`https://` URL、255文字以内（#43474） | §5 UPDATE_SETTINGS (L982) |
| `items[UPDATE_SETTINGS].not_public.display` | String | — | `TEXT` / `URL` |  |  | `TEXT`（メッセージ表示、デフォルト）/ `URL`（指定ページへ遷移） | §5 UPDATE_SETTINGS (L987) |
| `items[UPDATE_SETTINGS].not_public.message` | String | — |  | このフォームは回答を受け付けていません | 50文字以内 | 非公開時のメッセージ — 指定する場合は空不可・50文字以内（#43473）。デフォルト: このフォームは回答を受け付けていません。 | §5 UPDATE_SETTINGS (L988) |
| `items[UPDATE_SETTINGS].not_public.redirect_url` | String | — | URL http(s) |  | 255文字以内 | display=URL のときの遷移先URL — 有効な `http://`/`https://` URL、255文字以内（#43474） | §5 UPDATE_SETTINGS (L989) |
| `items[UPDATE_SETTINGS].after_submit.mode` | String | ✔ | `RETURN_TO_TALK` / `SHOW_PAGE` / `REDIRECT_URL` |  |  | `RETURN_TO_TALK` = 回答後ページを表示せずにトーク画面に戻る（ウェブのデフォルト）/ `SHOW_PAGE` = サンクスページを表示（message 併用）/ `REDIRECT_URL` = 指定URLへ遷移 | §5 UPDATE_SETTINGS (L994) |
| `items[UPDATE_SETTINGS].after_submit.message` | String | — |  |  | 20000文字以内 | サンクスページの内容 — mode=SHOW_PAGE のとき使用、20000文字以内 | §5 UPDATE_SETTINGS (L995) |
| `items[UPDATE_SETTINGS].after_submit.redirect_url` | String | — | URL http(s) |  | 255文字以内 | 遷移先URL — mode=REDIRECT_URL のとき必須。有効な `http://`/`https://` URL、255文字以内（#43474） | §5 UPDATE_SETTINGS (L996) |
| `items[UPDATE_SETTINGS].countdown.enabled` | Boolean | ✔ | `false` / `true` |  |  | `false` = 利用しない; `true` = 表示期限を有効化。注意: タイマー設定の変更で友だちはフォームの再確認が必要になる | §5 UPDATE_SETTINGS (L1001) |
| `items[UPDATE_SETTINGS].countdown.show_timer` | Boolean | — | `false` / `true` |  |  | `false`（デフォルト）= 表示期限のみ（期限後フォームをロック、タイマー非表示）; `true` = カウントダウンタイマーを表示。下のタイマー装飾フィールドは `show_timer=true` が必要 | §5 UPDATE_SETTINGS (L1002) |
| `items[UPDATE_SETTINGS].countdown.deadline_type` | String | — | `DATE` / `DURATION` / `ONE_TIME` | — 終了日時指定 |  | 期限種別: `DATE`（デフォルト — 終了日時指定）/ `DURATION`（フォーム表示からの経過時間）/ `ONE_TIME`（1度のみ表示、タイマーなし） | §5 UPDATE_SETTINGS (L1003) |
| `items[UPDATE_SETTINGS].countdown.date` | String | — | YYYY-MM-DD |  |  | [DATE] 目標日 `YYYY-MM-DD` — enabled=true かつ deadline_type=DATE のとき必須 | §5 UPDATE_SETTINGS (L1004) |
| `items[UPDATE_SETTINGS].countdown.time` | String | — | HH:mm |  |  | [DATE] 目標時刻 `HH:mm` | §5 UPDATE_SETTINGS (L1005) |
| `items[UPDATE_SETTINGS].countdown.duration_days` | Integer | — |  |  |  | [DURATION] フォーム表示からの日数 — deadline_type=DURATION のとき必須 | §5 UPDATE_SETTINGS (L1006) |
| `items[UPDATE_SETTINGS].countdown.duration_mode` | String | — | `OFFSET` / `CLOCK` | OFFSET |  | [DURATION] `OFFSET`（N日 + H時間 M分後に終了 — duration_hours/minutes）/ `CLOCK`（最終日の時刻で終了 — duration_end_time）。デフォルト OFFSET | §5 UPDATE_SETTINGS (L1007) |
| `items[UPDATE_SETTINGS].countdown.duration_hours` | Integer | — |  |  | 0–23 | [DURATION/OFFSET] 追加の時間 0–23 | §5 UPDATE_SETTINGS (L1008) |
| `items[UPDATE_SETTINGS].countdown.duration_minutes` | Integer | — |  |  | 0–59 | [DURATION/OFFSET] 追加の分 0–59 | §5 UPDATE_SETTINGS (L1009) |
| `items[UPDATE_SETTINGS].countdown.duration_end_time` | String | — | HH:mm |  |  | [DURATION/CLOCK] 最終日の終了時刻 `HH:mm` | §5 UPDATE_SETTINGS (L1010) |
| `items[UPDATE_SETTINGS].countdown.expired_message` | String | — |  |  | 20000文字以内 | 期限切れ時のメッセージ — 指定する場合は空不可、20000文字以内（#43473） | §5 UPDATE_SETTINGS (L1011) |
| `items[UPDATE_SETTINGS].countdown.expired_display` | String | — | `TEXT` / `URL` |  |  | `TEXT`（デフォルト）/ `URL` | §5 UPDATE_SETTINGS (L1012) |
| `items[UPDATE_SETTINGS].countdown.expired_url` | String | — | URL http(s) |  | 255文字以内 | 期限切れ時の遷移先URL（expired_display=URL）— 有効な `http://`/`https://` URL、255文字以内（#43474） | §5 UPDATE_SETTINGS (L1013) |
| `items[UPDATE_SETTINGS].countdown.timer_label` | String | — |  |  |  | [show_timer=true] タイマー文言（例: 終了まであと） | §5 UPDATE_SETTINGS (L1014) |
| `items[UPDATE_SETTINGS].countdown.pin_top` | Boolean | — |  |  |  | [show_timer=true] `true`（デフォルト）= タイマーをページ上部に固定 | §5 UPDATE_SETTINGS (L1015) |
| `items[UPDATE_SETTINGS].countdown.precision` | String | — | `CENTISECOND` / `SECOND` / `MINUTE` | CENTISECOND |  | [show_timer=true] 精度: `CENTISECOND`（0.01秒）/ `SECOND` / `MINUTE`。デフォルト CENTISECOND | §5 UPDATE_SETTINGS (L1016) |
| `items[UPDATE_SETTINGS].countdown.text_color` | String | — | #RRGGBB |  |  | [show_timer=true] タイマー文字色 `#RRGGBB` | §5 UPDATE_SETTINGS (L1017) |
| `items[UPDATE_SETTINGS].countdown.bg_color` | String | — | #RRGGBB |  |  | [show_timer=true] タイマー背景色 `#RRGGBB` | §5 UPDATE_SETTINGS (L1018) |
| `items[UPDATE_SETTINGS].show_duration.enabled` | Boolean | ✔ | `true` / `option_show_timer=2` / `false` |  |  | `true` = フォーム上にカウントダウンタイマーを表示（`option_show_timer=2`）— カウントダウンが有効（DB または同じ item）かつ deadline_type が `ONE_TIME` 以外であること; `false` = タイマー非表示（`option_show_timer` 2 → 1）、表示期限は維持 | §5 UPDATE_SETTINGS (L1023) |
| `items[UPDATE_SETTINGS].show_duration.display_text` | String | — |  |  | 50文字以内 | タイマー文言（例: 終了まであと）— enabled=true のとき必須、50文字以内。`countdown.timer_label` と同じ `title_timer` カラム — 両方指定して値が異なるとエラー | §5 UPDATE_SETTINGS (L1024) |
| `field.field_type` | String | ✔ |  |  |  | 種類（上記 enum） | §5 フィールド (L1096) |
| `field.label` | String | ✔ |  | 質問文」参照 | 50文字以内 | 質問文 — 回答者に表示される質問（項目種類名ではない。プリセットはグループ2の表「ウェブのデフォルト質問文」参照）、50文字以内、グループ1・2の全質問で必須（装飾グループは種類ごとの規定を参照） | §5 フィールド (L1097) |
| `field.help` | String | — |  |  | 200文字以内 | 補足 — 質問の下の補足テキスト、200文字以内 | §5 フィールド (L1098) |
| `field.placeholder` | String | — |  |  | 50文字以内 | プレースホルダー、50文字以内 — TEXT/TEXTAREA/NAME/EMAIL/PHONE のみ | §5 フィールド (L1099) |
| `field.required` | Boolean | — | `true` / `null` / `1` / `123456` / `"true"` | `true` |  | 必須/任意 — 回答必須かどうか。デフォルト `true`（ウェブの新規追加時と同じ）。装飾項目（HEADING/TEXT_BLOCK/IMAGE/VIDEO/DIVIDER/CUSTOM_HTML）に `required=true` ⇒ エラー（無視されなくなった、#46372）。未指定 ⇒ `true`。JSON の `true`/`false` のみ受け付ける: `null`、数値（`1`、`123456`）、文字列（`"true"`）⇒ エラー `items[i].field.required must be true or false …`（#46479）。update_form_survey の他の Boolean パラメータも true/false のみ（null = 未指定） | §5 フィールド (L1100) |
| `field.css_question_class` | String | — |  |  |  | CSSクラス指定・質問文 — この項目の質問文に適用する CSS クラス（質問 + HEADING） | §5 フィールド (L1101) |
| `field.css_help_class` | String | — |  |  |  | CSSクラス指定・質問文補足 — この項目の補足に適用する CSS クラス（質問 + HEADING） | §5 フィールド (L1102) |
| `field.css_options_class` | String | — |  |  |  | CSSクラス指定 第3スロット（種類別）: 選択肢（SELECT/CHECKBOX/GENDER/DIAGNOSTIC）、住所入力欄（ADDRESS）、区切り線（DIVIDER） | §5 フィールド (L1103) |
| `field.prefill_friend_info` | Boolean | — |  | true |  | すでに情報が登録されている場合、初めから入力された状態にする — デフォルト true。CHECKBOX/REMINDER/POLICY はウェブにこの設定が無い: 常に false で保存、get_form_detail は返さない、`true` を指定 ⇒ エラー（#46372）。FILE_UPLOAD（ファイル）は常に false で保存（ON の旧項目も UPDATE_FIELD で false になる）、get_form_detail は返さない、`true` を指定 ⇒ エラー `... is always off for FILE_UPLOAD`（#46832） | §5 フィールド (L1104) |
| `field[TEXT/TEXTAREA].input_restriction` | String | — | `email` / `tel` / `kana` / `numeric` / `date_format` | 省略 = 制限なし | 10〜11 | 入力制限 — `TEXT` のみ（TEXTAREA は不可）: `email` / `tel` / `kana` / `numeric` / `date_format`。省略 = 制限なし。`tel` → 0 から始まる 10〜11桁の数字（公開フォームと同じ、#46372） | §5 フィールド (L1115) |
| `field[TEXT/TEXTAREA].link_friend_info` | Boolean | — |  | false |  | 友だち情報に回答を記録（自動生成） — true = この質問から友だち情報項目を自動作成。デフォルト false | §5 フィールド (L1116) |
| `field[TEXT/TEXTAREA].friend_info_id` | Long · ID | — |  |  |  | 既存の友だち情報項目に記録: -1（表示名）/ -2（電話）/ -3（メール）または記述タイプの正のID（list_friend_info_fields より）。link_friend_info と排他 | §5 フィールド (L1117) |
| `field[DATE].default_date_type` | Integer | — | `1` / `2` / `0` | 日付**: `1` = 当日 |  | デフォルト日付: `1` = 当日（デフォルト）、`2` = 指定日（default_date と併用）、`0` = 未入力 | §5 フィールド (L1122) |
| `field[DATE].default_date` | String | — | YYYY-MM-DD |  |  | 指定日 `YYYY-MM-DD` — default_date_type=2 のとき使用 | §5 フィールド (L1123) |
| `field[DATE].record_time` | Boolean | — | HH:mm | false |  | 時間の記録 — true = 日付に加えて時刻（HH:mm）も記録。デフォルト false。true にすると下記の友だち情報への記録は利用不可（ウェブでは 友だち情報に回答を記録 ブロックが非表示 — 日付+時刻の値は日付タイプの友だち情報項目に保存できないため） | §5 フィールド (L1124) |
| `field[DATE].link_friend_info` | Boolean | — |  | false |  | 友だち情報に回答を記録（自動生成） — true = この質問から日時タイプの友だち情報項目を新規自動作成し、回答をそこに保存。record_time=false のときのみ。デフォルト false。friend_info_id と排他 | §5 フィールド (L1125) |
| `field[DATE].friend_info_id` | Long · ID | — |  |  |  | 既存の友だち情報項目に回答を保存。record_time=false のときのみ。有効な値（ウェブのドロップダウン準拠）: `-5` = システム項目生年月日 — 注意: コードは -5（BIRTHDAY プリセットの -4 とは別）; または、ユーザー作成の日時タイプ友だち情報項目の正のID（list_friend_info_fields から取得 — 他タイプの項目は選択不可）。link_friend_info と排他 | §5 フィールド (L1126) |
| `field[SELECT].display` | String | — | `radio` / `dropdown` |  |  | 表示方法: `radio`（ラジオボタン、デフォルト）/ `dropdown`（ドロップダウン） | §5 フィールド (L1131) |
| `field[SELECT].options` | Array | ✔ |  |  | 最大100個 | 選択肢の配列、最大100個、各要素 `{label}` — label 必須、重複不可。`record_mode=tags` のときは各要素 `{label, tag_id}` | §5 フィールド (L1132) |
| `field[SELECT].record_mode` | String | — | `none` / `tags` / `friend_info` |  |  | 回答情報の連携: `none`（デフォルト）/ `tags`（各選択肢にボットの既存タグを連携 — ウェブの 連携するタグ: `label` = 表示する選択肢、`tag_id` 必須 = `list_tags` で取得したタグID（無ければ先に `create_tag` で作成）。タグは自動作成しない。 `tag_id` なし ⇒ エラー `options[j].tag_id is required with record_mode=tags (タグを選択してください。)`; 他ボットのタグ・削除済み・存在しない ⇒ エラー `options tag_id(s) [...] are not tags of this bot`、何も書き込まない。サーバーはウェブと同じくタグ名を `value` に保存; get_form_detail は各選択肢の `tag_id` を返す — そのまま送り返しても変更なし。#46830）/ `friend_info`（友だち情報に記録）。tags 以外のモード（または他の種類）で `tag_id` を送る ⇒ エラー | §5 フィールド (L1133) |
| `field[SELECT].link_friend_info` | (theo field_type) | — |  |  |  | record_mode=friend_info のとき: 自動生成または既存項目を選択 — friend_info_id は種別一致が必須（SELECT → select または 記述(text) 種別; 種別不一致・未存在・他ボットはエラー）。ウェブで保存した後も、`in_tag_and_friend=1` + friend_info_id なら get_form_detail は連携済みとして返す（回答処理が友だち情報に記録する条件と同じ — #46372） | §5 フィールド (L1134) |
| `field[SELECT].friend_info_id` | (theo field_type) · ID | — |  |  |  | record_mode=friend_info のとき: 自動生成または既存項目を選択 — friend_info_id は種別一致が必須（SELECT → select または 記述(text) 種別; 種別不一致・未存在・他ボットはエラー）。ウェブで保存した後も、`in_tag_and_friend=1` + friend_info_id なら get_form_detail は連携済みとして返す（回答処理が友だち情報に記録する条件と同じ — #46372） | §5 フィールド (L1134) |
| `field[SELECT].auto_add_other` | Boolean | — |  | true |  | その他自動追加 — 自由入力の「その他」選択肢を自動追加。record_mode=none のときのみ。ウェブのデフォルト true | §5 フィールド (L1135) |
| `field[CHECKBOX].options` | Array | ✔ |  |  |  | 最大100個の `{label}`、label 必須・重複不可 | §5 フィールド (L1140) |
| `field[CHECKBOX].selection_limit` | Object | — |  |  |  | 選択数の制限 `{from, to}` — 最小/最大選択数、制約 `0 <= from < to`; `from`/`to` は整数（`2.0` は可; `1.5` ⇒ エラー "items[i].field.selection_limit.from must be an integer (got 1.5)."、#46372） | §5 フィールド (L1141) |
| `field[CHECKBOX].record_mode` | String | — | `none` / `tags` |  |  | `none` / `tags` のみ（`tags`: 各要素 `{label, tag_id}`、`tag_id` は SELECT と同じくボットの既存タグが必須 — タグは自動作成しない、#46830）。friend_info 非対応（複数選択は1つの項目にマッピング不可）。auto_add_other なし | §5 フィールド (L1142) |
| `field[FILE_UPLOAD].file_type` | Integer | — | `1` / `2` / `3` / `4` / `5` |  | ≤10MB · ≤200MB · ≤50MB | ファイルの指定: `1` = 画像（≤10MB、デフォルト）、`2` = 動画（≤200MB、.mov）、`3` = 音声、`4` = PDF（≤50MB）、`5` = 指定無し | §5 フィールド (L1147) |
| `field[FILE_UPLOAD].link_friend_info` | (theo field_type) | — |  |  |  | file_type = 1（画像）または 4（PDF）のときのみ | §5 フィールド (L1148) |
| `field[FILE_UPLOAD].friend_info_id` | (theo field_type) · ID | — |  |  |  | file_type = 1（画像）または 4（PDF）のときのみ | §5 フィールド (L1148) |
| `field[DIAGNOSTIC].display` | String | — | `radio` / `checkbox` |  |  | `radio`（単一選択、デフォルト）/ `checkbox`（複数選択） | §5 フィールド (L1155) |
| `field[DIAGNOSTIC].options` | Array | ✔ |  |  |  | 最大100個の `{label, point}` — `point`（整数、負も可）は選択時の加算ポイント、各選択肢に必須 | §5 フィールド (L1156) |
| `field[DIAGNOSTIC].link_friend_info` | (theo field_type) | — |  |  |  | display=radio のときのみ（選択タイプ項目）、ウェブと同じく radio では必須 — friend_info_id も link_friend_info=true も無い radio ⇒ エラー「友だち情報を選択してください。」（ADD・UPDATE とも、#46372）。UPDATE で現在の連携を維持するには get_form_detail の `friend_info_id` を送るか、`link_friend_info=true`（質問の自動生成の友だち情報を更新、新規作成なし、選択肢 id 維持）を送る（#46372）。checkbox は連携不可。分岐を設定している質問は checkbox に変更不可（「この項目は分岐が設定されていますので、変更できません。」、#46372） | §5 フィールド (L1157) |
| `field[DIAGNOSTIC].friend_info_id` | (theo field_type) · ID | — |  |  |  | display=radio のときのみ（選択タイプ項目）、ウェブと同じく radio では必須 — friend_info_id も link_friend_info=true も無い radio ⇒ エラー「友だち情報を選択してください。」（ADD・UPDATE とも、#46372）。UPDATE で現在の連携を維持するには get_form_detail の `friend_info_id` を送るか、`link_friend_info=true`（質問の自動生成の友だち情報を更新、新規作成なし、選択肢 id 維持）を送る（#46372）。checkbox は連携不可。分岐を設定している質問は checkbox に変更不可（「この項目は分岐が設定されていますので、変更できません。」、#46372） | §5 フィールド (L1157) |
| `field[REMINDER].options` | Array | ✔ | `end_date` / `end_time` · YYYY-MM-DD · HH:mm |  |  | 最大100個の `{label, end_date, end_time}` — 各要素が1つのリマインド枠: label 必須; `end_date`（YYYY-MM-DD、当日以降）+ `end_time`（HH:mm）= 締切日時。保存後の日時変更はできません | §5 フィールド (L1164) |
| `field[POLICY].label` | String | ✔ |  | ご利用規約 | 50文字以内 | 案内文（表示タイトル）、50文字以内。ウェブのデフォルト: ご利用規約 | §5 フィールド (L1171) |
| `field[POLICY].terms` | String | ✔ |  |  | 20,000文字以内 | 規約 — 規約本文、20,000文字以内 | §5 フィールド (L1172) |
| `field[POLICY].checkbox_text` | String | ✔ |  | 規約に同意します | 50文字以内 | チェックボックスの案内文、50文字以内。ウェブのデフォルト: 規約に同意します | §5 フィールド (L1173) |
| `field[HEADING].label` | String | ✔ |  |  | 50文字以内 | 見出しテキスト、50文字以内 | §5 フィールド (L1196) |
| `field[HEADING].sub_text` | String | — |  |  | 200文字以内 | 見出しの下の補足テキスト、200文字以内 | §5 フィールド (L1197) |
| `field[HEADING].pattern` | Integer | — | `1` / `2` / `3` | 1 |  | デザイン `1`/`2`/`3`（デフォルト 1） | §5 フィールド (L1198) |
| `field[HEADING].text_color` | String | — | #RRGGBB | #FFFFFF |  | 文字色 `#RRGGBB`（デフォルト #FFFFFF） | §5 フィールド (L1199) |
| `field[HEADING].bg_color` | String | — | #RRGGBB | は共通デザイン設定に従う — 新規フォーム: #5799DB |  | 背景色（pattern 1）/ 線色（pattern 2,3）`#RRGGBB`（デフォルトは共通デザイン設定に従う — 新規フォーム: #5799DB） | §5 フィールド (L1200) |
| `field[HEADING].font_weight` | Integer | — | `600` / `300` |  |  | `600`（太い、デフォルト）/ `300`（細い） | §5 フィールド (L1201) |
| `field[HEADING].font_size` | Integer | — | `24` / `20` / `16` |  |  | `24`（大、デフォルト）/ `20`（中）/ `16`（小） | §5 フィールド (L1202) |
| `field[HEADING].text_align` | String | — | `left` / `center` / `right` |  |  | `left` / `center`（デフォルト）/ `right` | §5 フィールド (L1203) |
| `field[TEXT_BLOCK].content` | String | ✔ |  |  |  | 自由テキスト/HTML（ウェブはリッチテキストエディタ）— 文字数制限なし | §5 フィールド (L1208) |
| `field[IMAGE].image_url` | String | ✔ |  |  | 最大2048 · ≤10000px | 画像URL — `get_file_params` の `download_url` を使用。ウェブの制限: png/jpg ≤ 10MB、≤10000px（サーバー側で最大2048pxにリサイズ）。ヘッダー画像と同じチェック（制限一覧 — 画像 を参照、#46372） | §5 フィールド (L1213) |
| `field[IMAGE].is_full_width` | Boolean | — |  | false |  | 画面の横幅いっぱいに表示。デフォルト false | §5 フィールド (L1214) |
| `field[VIDEO].video_url` | String | ✔ |  |  |  | YouTube・Vimeo の URL のみ対応（埋め込み用 iframe コードは非対応） | §5 フィールド (L1219) |
| `field[VIDEO].is_full_width` | Boolean | — |  | false |  | 画面の横幅いっぱいに表示。デフォルト false | §5 フィールド (L1220) |
| `field[DIVIDER].pattern` | Integer | — | `1` / `2` / `3` | 1 |  | 線のデザイン `1`/`2`/`3`（デフォルト 1） | §5 フィールド (L1225) |
| `field[DIVIDER].color` | String | — | #RRGGBB | は共通デザイン設定に従う — 新規フォーム: #5799DB |  | カラー `#RRGGBB`（デフォルトは共通デザイン設定に従う — 新規フォーム: #5799DB） | §5 フィールド (L1226) |
| `field[DIVIDER].width` | Integer | — | `350` / `250` / `150` |  |  | 線の長さ: `350`（長い、デフォルト）/ `250`（普通）/ `150`（短い） | §5 フィールド (L1227) |
| `field[CUSTOM_HTML].label` | String | ✔ |  |  | 50文字以内 | タイトル、50文字以内 | §5 フィールド (L1232) |
| `field[CUSTOM_HTML].html` | String | ✔ |  |  | 20,000文字以内 | 自由な HTML/CSS コード — 20,000文字以内（#46834）、公開フォームにそのまま出力 | §5 フィールド (L1233) |
| `field[NAME].placeholder` | String | — |  |  | ≤50 | プリセット NAME 固有; 常にシステム表示名（-1）に記録 | §5 プリセット (L1182) |
| `field[NAME].input_restriction` | String | — |  |  |  | プリセット NAME 固有（値の一覧は TEXT の input_restriction 参照 — docs は NAME 用の値を明記しない） | §5 プリセット (L1182) |
| `field[EMAIL].placeholder` | String | — |  |  | ≤50 | メール形式を検証; -3 に記録 | §5 プリセット (L1182) |
| `field[PHONE].placeholder` | String | — |  |  | ≤50 | 0 から始まる 10〜11桁の数字を検証; -2 に記録 | §5 プリセット (L1182) |
| `field[BIRTHDAY].default_date_type` | Integer | — | （DATE と同様） |  |  | DATE と同様だが日付のみ（時刻なし）; -4 に記録 | §5 プリセット (L1182) |
| `field[BIRTHDAY].default_date` | String | — | YYYY-MM-DD |  |  | DATE と同様 | §5 プリセット (L1182) |
| `field[ADDRESS].address_placeholders.zip_code` | String | — |  |  |  | 各欄の placeholder のみ編集可; building は常に任意、他4欄はフィールドの required に従う | §5 プリセット (L1182) |
| `field[ADDRESS].address_placeholders.province` | String | — |  |  |  | 各欄の placeholder のみ編集可; building は常に任意、他4欄はフィールドの required に従う | §5 プリセット (L1182) |
| `field[ADDRESS].address_placeholders.district` | String | — |  |  |  | 各欄の placeholder のみ編集可; building は常に任意、他4欄はフィールドの required に従う | §5 プリセット (L1182) |
| `field[ADDRESS].address_placeholders.township` | String | — |  |  |  | 各欄の placeholder のみ編集可; building は常に任意、他4欄はフィールドの required に従う | §5 プリセット (L1182) |
| `field[ADDRESS].address_placeholders.building` | String | — |  |  |  | 各欄の placeholder のみ編集可; building は常に任意、他4欄はフィールドの required に従う | §5 プリセット (L1182) |
| `field[ADDRESS].link_friend_info` | Boolean | — | true / false | 記録しない（省略 / false） |  | ADD_FIELD: true = 記録する → 国内住所（-11）、省略/false = 記録しない — ウェブとは異なる（ウェブは 記録する で作成）; UPDATE_FIELD: 送らない / true / -11 ⇒ 記録する を維持、false 明示時のみ 記録しない（#46831） | §5 プリセット (L1182) |
| `field[ADDRESS].friend_info_id` | Long · ID | — |  |  |  | ADDRESS では使わない: 無視（現在と異なる負の id ⇒ エラー、link_friend_info=true と同時 ⇒ 排他エラー） | §5 プリセット (L1182) |
| `field[GENDER].display` | String | — | `radio` / `dropdown` |  |  |  | §5 プリセット (L1182) |
| `field[GENDER].options` | Array | — |  | 男性/女性 |  | 選択肢タイプの friend_info_id + options 省略 ⇒ その友だち情報の選択肢を使用; `options: []` ⇒ エラー（#46751） | §5 プリセット (L1182) |
| `field[GENDER].record_mode` | String | — | `none` / `friend_info` | none |  | `tags` ⇒ エラー | §5 プリセット (L1182) |
| `field[GENDER].friend_info_id` | Long · ID | — |  |  |  | 既存の友だち情報（記述 / 選択肢タイプ）; 種別違い・他ボット・負の id ⇒ エラー | §5 プリセット (L1182) |
| `field[GENDER].link_friend_info` | Boolean | — |  |  |  | true = 性別 の友だち情報を自動生成; record_mode=friend_info で id も link も無い ⇒ 「友だち情報を選択してください。」 | §5 プリセット (L1182) |
| `field[GENDER].auto_add_other` | Boolean | — |  |  |  | record_mode=none のときのみ | §5 プリセット (L1182) |
| `items[SET_NEXT_PAGE].branches[].option_label` | String | ✔ (BRANCH) |  |  |  | 質問の現在の選択肢 label と一致すること（保存時にサーバーが label で再照合） | §5 プリセット (L1182) |
| `items[SET_NEXT_PAGE].branches[].next_page_id` | Long · ID | ✔ (BRANCH) |  |  |  | 遷移先ページ; 0（または null）= 回答完了ページ; 各選択肢（その他 含む）にちょうど1要素ずつ必須 — 不足 ⇒ エラー `branches must set a destination for every option`（#46752） | §5 プリセット (L1182) |
| `field[SELECT].options[].label` | String | ✔ |  |  |  | 重複不可（record_mode=tags でも） | §5 プリセット (L1182) |
| `field[SELECT].options[].tag_id` | Long · ID | ✔ (tags) |  |  |  | record_mode=tags のとき必須 — ボットの既存タグ（list_tags）; タグは自動作成しない; なし ⇒ 「タグを選択してください。」; 他ボット・削除済み・存在しない ⇒ エラー、何も書き込まない; tags 以外で送る ⇒ エラー（#46830） | §5 プリセット (L1182) |
| `field[CHECKBOX].options[].tag_id` | Long · ID | ✔ (tags) |  |  |  | SELECT と同じ — 既存タグ必須、自動作成しない（#46830） | §5 プリセット (L1182) |
| `field[CHECKBOX].selection_limit.from` | Integer | — |  |  | 0 ≤ from < to | 整数（2.0 可、1.5 ⇒ エラー） | §5 プリセット (L1182) |
| `field[CHECKBOX].selection_limit.to` | Integer | — |  |  | from < to | 整数 | §5 プリセット (L1182) |
| `field[DIAGNOSTIC].options[].point` | Integer | ✔ |  |  |  | 選択時の加算ポイント、負も可 | §5 プリセット (L1182) |
| `field[REMINDER].options[].end_date` | String | — | YYYY-MM-DD |  | 当日以降 | 締切日; 保存後の日時変更はできません | §5 プリセット (L1182) |
| `field[REMINDER].options[].end_time` | String | — | HH:mm |  |  | 締切時刻 | §5 プリセット (L1182) |

_247 param · 57 bắt buộc · 33 param ID_

Tổng: 5 tool · 262 param · 40 param ID
