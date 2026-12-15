# フォーム／アンケートツール

## 1. list_forms

**説明:** フォーム/アンケートの一覧と基本統計情報を返すツール。オプションの `names` フィルタ（`name` または `title`
のいずれかに完全一致、大文字小文字区別なし、前後空白トリム）でフォームを直接検索可能。`names` を指定した場合、
どのフォームにも一致しなかった名前は `not_found_names` として返されます。

> `name` = **管理名**、`title` = LINEトーク画面表示の **タイトル**（`line_talk_title`）— **フォーム名ではない**
> （`line_display_name`、`get_form_detail.settings` 参照）。作成時は `create_form_survey.title` がフォーム名とタイトルの
> 両方に保存され、その後は別々の値になる。`names` は 管理名 または タイトル で検索するため、フォーム名だけを変更した後
> （`UPDATE_SETTINGS line_display_name`）に新しい名前で検索しても**見つからない**（#46834）。

**ツール名:** `list_forms`

**入力:**
| 名前 | 型 | 必須 | 説明 |
|--------|-----------------|----------|------|
| bot_id | String | はい | ボットIDハッシュ文字列（list_botsから取得） |
| names | Array of String | いいえ | フォーム名の配列（`name` または `title` のいずれかに完全一致 — どちらかに一致するフォームが返される、大文字小文字区別なし、前後空白トリム）。複数値はOR結合。部分一致では一致しない。 |
| page | Integer | いいえ | ページ番号 (デフォルト: 1) |
| limit | Integer | いいえ | 1ページあたりの件数 (デフォルト: 100、最大100) |

**出力:**
| 名前 | 型 | 説明 |
|-----------------|-----------------|------|
| forms | Json Array | フォーム概要オブジェクトの配列 |
| pagination | Json Object | ページネーション情報（`currentPage`, `limit`, `total`） |
| not_found_names | Array of String | （`names` 指定時のみ）どのフォームにも完全一致しなかった名前 |

**フォーム概要オブジェクト:**
| 名前 | 型 | 説明 |
|-----------------|--------|------|
| id | Long | フォーム/アンケートのID |
| name | String | フォーム/アンケートの**管理名** |
| title | String | LINEトーク画面表示の**タイトル**（`line_talk_title`）— フォーム名ではない |
| form_type | String | フォーム種類 (`basic`: 基本、`division`: 分岐、それ以外の値は `unknown`) |
| unique_key | String | フォームのユニークキー |
| count_user_reply| Int | 回答したユーザー数 |
| created_at | String | 作成日 (フォーマット: yyyy-MM-dd HH:mm:ss) |

**出力例:**

```json
{
  "forms": [
    {
      "id": 2001,
      "name": "お客様アンケート",
      "title": "お客様満足度アンケート",
      "form_type": "basic",
      "unique_key": "FEEDBACK2026",
      "count_user_reply": 1800,
      "created_at": "2026-01-10 09:00:00"
    },
    {
      "id": 2002,
      "name": "会員登録フォーム",
      "title": "会員登録",
      "form_type": "basic",
      "unique_key": "REGISTER2025",
      "count_user_reply": 6200,
      "created_at": "2025-08-15 10:00:00"
    }
  ],
  "pagination": {
    "currentPage": 1,
    "limit": 100,
    "total": 2
  }
}
```

**出力例（`names: ["会員登録", "存在しない名前"]` 指定時）:**

```json
{
  "forms": [
    {
      "id": 2002,
      "name": "会員登録フォーム",
      "title": "会員登録",
      "form_type": "basic",
      "unique_key": "REGISTER2025",
      "count_user_reply": 6200,
      "created_at": "2025-08-15 10:00:00"
    }
  ],
  "pagination": { "currentPage": 1, "limit": 100, "total": 1 },
  "not_found_names": ["存在しない名前"]
}
```

---

## 2. get_form_detail

**説明:** 複数フォーム/アンケートの詳細を返すツール。ページごとのフィールド設定、アクション、統計情報を含みます

**ツール名:** `get_form_detail`

**入力:**
| 名前 | 型 | 必須 | 説明 |
|---------|------|----------|------|
| form_ids | String | はい | フォーム/アンケートIDのカンマ区切りリスト、最大100件。重複は無視されます。例: "1,2,3" |
| bot_id | String | はい | ボットIDハッシュ文字列（list_botsから取得） |

**出力**（配列 — 各要素がフォーム詳細）:
| 名前 | 型 | 説明 |
|--------------------|------------|------|
| id | Long | フォーム/アンケートのID |
| name | String | **管理名** |
| title | String | LINEトーク画面表示の**タイトル**（`line_talk_title`）— フォーム名ではない; フォーム名は `settings.line_display_name`（#46834） |
| description | String | LINEトーク画面表示の**説明**（`line_talk_description`） |
| form_type | String | フォーム種類 (`basic`: 基本、`division`: 分岐、それ以外の値は `unknown`) |
| folder_id | Long | フォームが属するフォルダ（= `create_form_survey.folder_id`; 0 = フォルダ外）。null の場合は省略 |
| unique_key | String | フォームのユニークキー |
| form_url | String | フォームの公開URL（ウェブの「コピー」ボタンと同じ形）: `https://liff.line.me/{liff_app_id_booking、空なら liff_app_id}?unique_key={unique_key}&ts={エポック秒}` — ボットに LIFF が未設定なら `null`（#46498） |
| count_user_reply | Int | 回答したユーザー数 |
| actions_on_open | Json Array | フォーム開封時のアクション一覧 — アクションオブジェクトの配列（なければ []） |
| actions_on_reply | Json Array | フォーム送信時のアクション一覧 — アクションオブジェクトの配列。回答完了メッセージが設定されている場合、配列末尾に `type: "text"`、`content` = メッセージ本文の要素が追加される（`id`/`action_id` = null） |
| message_action | Json Object | **`UPDATE_MESSAGE_ACTION` 形への逆マッピング**（検証用）。キー（NON_NULL）: `reply_message`（空でなければ送信される。`use_reply_message` は返さなくなった — #46563）, `send_qa_copy`, `reply_frequency`(ONCE/EVERY_TIME), `reply_action_id`, `open_frequency`, `open_action_id`, `reminders[]`。リマインダはフォーム単位で保存されるため field_id でグループ化せずフラットなステップ配列で返す: 各ステップ `{id, timing_type(DAYS_BEFORE/HOURS_BEFORE), days_before, send_time, hours_before, minutes_before, message, action_id, use_filter}` |
| diagnostic | Json Object | **`UPDATE_DIAGNOSTIC` 形への逆マッピング**（検証用）。キー: `enabled`, `point_field_id`, `point_ranges[]`（`id`, `from_point`, `to_point`, `message`, `action_id`） |
| design | Json Object | **`UPDATE_DESIGN` 形への逆マッピング**（検証用）。`form_answer_setting_common` + カスタム css/js より。サブセクション: `header`, `heading`, `divider`, `question`, `button`, `css`（書き込み専用の `*_overwrite`/`apply_to_existing` は返さない） |
| settings | Json Object | **`UPDATE_SETTINGS` 形への逆マッピング**（検証用）。12ブロック（NON_NULL）: `line_display_name`（フォーム名）, `system_name`（管理名）, `line_talk_title`, `line_talk_description`, `reply_limit`, `total_limit`, `not_public`, `confirm_page`, `is_public`（公開/非公開 — `SET_PUBLIC` で変更）, `after_submit`, `countdown`, `show_duration`（#46834） |
| created_at | String | 作成日 (フォーマット: yyyy-MM-dd HH:mm:ss) |
| pages | Json Array | フォームページオブジェクトの配列（ページごとにフィールドをグループ化） |

**アクションオブジェクト:**
| 名前 | 型 | 説明 |
|-----------|-------------|------|
| id | Long | アクション明細のID（回答完了メッセージ由来のtext要素はnull） |
| action_id | Long | このアクション明細が属するアクショングループID（回答完了メッセージ由来のtext要素はnull） |
| type | String | アクション種類: `template` / `text` / `richmenu` / `scenario` / `tag` / `bookmark` / `friend_info` / `handling_status` / `block` / `remind` / ...（その他の値はそのまま返される） |
| content | String | アクション内容の説明文（日本語）。例: `タグ「VIP」をつける`、`テンプレート「Welcome」を送信` |
| data | Json Object | アクションの生データJSON（パースできた場合のみ返される — 省略されることあり。構造はアクション種類に依存） |

**フォームページオブジェクト (form_answer_pageより):**
| 名前 | 型 | 説明 |
|--------------------|------------|------|
| page_id | Long | ページのID |
| page_name | String | ページ名（ADD_PAGE より）— null の場合は省略 |
| page_number | Int | ページの表示順 — null の場合は省略 |
| button_submit_name | String | 送信ボタンのテキスト |
| image_header | String | ページに**実際に表示される**ヘッダー画像URL: ページ固有の画像、無ければ共通ヘッダー画像 — 公開フォームと同じ（ページ画像を外した後も同様、#46372） |
| button | Json Object | 送信ボタンのデザイン（UPDATE_BUTTON と同じ形）— 未設定の場合は省略。キー: `button_name`, `pattern`, `text_color`, `bg_color`, `font_weight`, `shadow` |
| next_page | Json Object | 次ページ遷移（SET_NEXT_PAGE と同じ形）— 無い場合は省略。`mode`: `END`\|`PAGE`\|`BRANCH`; `PAGE` は `next_page_id`（保存済みの遷移先 `next_page_setting.pageId`、#46372）; `BRANCH` は `field_id` + `branches[]`（`option_label`, `next_page_id`） |
| fields | Json Array | フォームフィールドオブジェクトの配列 |

**フォームフィールドオブジェクト (form_answer_detailsより):**
| 名前 | 型 | 説明 |
|-------------|---------|------|
| id | Long | フィールドのID |
| type | String | フィールド種類 (text/email/phone/select/radio/checkbox/date) |
| name | String | フィールド名（システム用） |
| label | String | ウェブ固定の項目種類ラベル（例: 名前、メールアドレス）— 表示される質問文**ではない** |
| title | String | **質問文** — 回答者に表示される質問（update_form_survey では `field.label` が保存される）。未設定の場合は省略 |
| help | String | ヘルプテキスト（未設定の場合は省略） |
| rules | String | バリデーションルール |
| settings | String | フィールド設定 (JSON文字列) |
| position | Int | ページ内の表示順 |
| placeholder | String | プレースホルダーテキスト（未設定の場合は省略） |
| field | Json Object | **create/update_form_survey の `FormSurveyField` 形に逆マッピングした typed オブジェクト**（書き込み内容の検証用）。`field_type` に該当するキーのみ出力（NON_NULL）: `field_type`, `label`, `help`, `placeholder`, `required`, `input_restriction`, `options[]`(+`point`/`end_date`/`end_time`; SELECT/CHECKBOX の `record_mode=tags` は連携中のタグの `tag_id` も返す — `value` に保存されたタグ名で検索、同名は最小の id、タグが存在しない場合は `tag_id` を省略、#46830), `display`, `record_mode`, `selection_limit`, `auto_add_other`, `file_type`, `link_friend_info`, `friend_info_id`, `default_date(_type)`, `record_time`, `prefill_friend_info`（CHECKBOX/REMINDER/POLICY/FILE_UPLOAD は返さない）, `terms`, `checkbox_text`, 装飾系(`content`/`image_url`/`video_url`/`html`/`sub_text`/`pattern`/`color`/`bg_color`/`text_color`/`font_*`/`text_align`/`width`), css クラス。 |

**出力例:**

```json
[
  {
  "id": 2001,
  "name": "顧客満足度アンケート管理",
  "title": "顧客満足度アンケート",
  "description": "こちらから回答してください。",
  "form_type": "basic",
  "folder_id": 0,
  "unique_key": "FEEDBACK2026",
  "form_url": "https://liff.line.me/1234567890-AbCdEfGh?unique_key=FEEDBACK2026&ts=1767600000",
  "count_user_reply": 1800,
  "actions_on_open": [
    {
      "id": 101,
      "action_id": 55,
      "type": "tag",
      "content": "タグ「Opened Survey」をつける"
    }
  ],
  "actions_on_reply": [
    {
      "id": null,
      "action_id": null,
      "type": "text",
      "content": "{name}様 \n\n回答を受け付けました。"
    }
  ],
  "settings": {
    "line_display_name": "顧客満足度アンケート",
    "system_name": "顧客満足度アンケート管理",
    "line_talk_title": "顧客満足度アンケート",
    "line_talk_description": "こちらから回答してください。",
    "reply_limit": { "enabled": false },
    "total_limit": { "enabled": false },
    "not_public": { "display": "TEXT", "message": "このフォームは回答を受け付けていません。" },
    "confirm_page": false,
    "is_public": true,
    "after_submit": { "mode": "RETURN_TO_TALK" },
    "countdown": { "enabled": false },
    "show_duration": { "enabled": false }
  },
  "created_at": "2026-01-10 09:00:00",
  "pages": [
    {
      "page_id": 301,
      "page_name": "スタートページ",
      "page_number": 1,
      "button_submit_name": "回答する",
      "image_header": "https://cdn.example.com/form/header.jpg",
      "fields": [
        {
          "id": 5001,
          "type": "select",
          "name": "select2_5",
          "label": "複数選択肢（タグ用）",
          "title": "サービスに満足していますか？",
          "rules": "{\"required\":true}",
          "settings": "{\"type\":\"select\",\"items\":[{\"label\":\"満足\",\"value\":\"満足\",\"disabled\":0},{\"label\":\"不満\",\"value\":\"不満\",\"disabled\":0}]}",
          "position": 1,
          "field": {
            "field_type": "SELECT",
            "label": "サービスに満足していますか？",
            "required": true,
            "display": "radio",
            "options": [ { "label": "満足", "value": "満足" }, { "label": "不満", "value": "不満" } ],
            "auto_add_other": false,
            "record_mode": "none",
            "prefill_friend_info": true
          }
        },
        {
          "id": 5002,
          "type": "text_new",
          "name": "text_new",
          "label": "メールアドレス",
          "title": "メールアドレスを入力してください",
          "rules": "{\"required\":true,\"email\":true}",
          "settings": "{\"type\":\"email\"}",
          "position": 2,
          "placeholder": "example@email.com",
          "field": {
            "field_type": "EMAIL",
            "label": "メールアドレスを入力してください",
            "placeholder": "example@email.com",
            "required": true,
            "prefill_friend_info": true,
            "friend_info_id": -3
          }
        }
      ]
    }
  ]
  }
]
```

> `label` = ウェブの固定の項目種類名（例: 複数選択肢（タグ用）、メールアドレス）、`title` = 回答者に表示される**質問文**
> （= `field.label`）。`UPDATE_FIELD` で送り返すときは `field` を使う（#46834）。

---

## 3. get_form_responses

**説明:** フォームへのユーザー回答一覧を返すツール。ページネーション対応

**ツール名:** `get_form_responses`

**入力:**
| 名前 | 型 | 必須 | 説明 |
|-----------|--------|----------|------|
| form_id | Long | はい | フォーム/アンケートのID |
| bot_id | String | はい | ボットIDハッシュ文字列（list_botsから取得） |
| page | Int | いいえ | ページ番号 (デフォルト: 1) |
| limit | Int | いいえ | 1ページあたりのレコード数 (デフォルト: 100、最大100) |

**出力:**
| 名前 | 型 | 説明 |
|-------------|------------|------|
| form_id | Long | フォーム/アンケートのID |
| form_name | String | フォーム/アンケート名 |
| pagination | Json Object | ページネーション情報。注意: `total` は現在のページ内のレコード数であり、フォーム全体の総回答数ではない |
| responses | Json Array | フォーム回答オブジェクトの配列 |

**フォーム回答オブジェクト:**
| 名前 | 型 | 説明 |
|----------------|------------|------|
| id | Long | 回答のID |
| lmessage_friend_id | Long | 友だちの内部DB ID（`line_user.id`） |
| line_friend_id | String | 実 LINE UID（`"Uxxx"`） |
| line_name | String | LINE上の表示名（解決できない場合は ""） |
| answers | Json Array | 回答一覧 |
| duration | String | 回答所要時間（秒、文字列形式） |
| answered_at | String | 回答日時 (フォーマット: yyyy-MM-dd HH:mm:ss) |

**回答オブジェクト:**
| 名前 | 型 | 説明 |
|----------|--------|-----|
| name | String | フィールド名（システム名） |
| type | String | フィールド種類 (text/email/phone/select/radio/checkbox/date) |
| value | Object | 回答の値 |
| note | String | **その他**（自由入力）欄に入力されたテキスト — 空でない場合のみ出力（#46372） |

**出力例:**

```json
{
  "form_id": 2001,
  "form_name": "お客様アンケート",
  "pagination": {
    "currentPage": 1,
    "limit": 100,
    "total": 2
  },
  "responses": [
    {
      "id": 90001,
      "lmessage_friend_id": 50001,
      "line_friend_id": "U1a2b3c4d5e6f7081920a1b2c3d4e5f60",
      "line_name": "田中太郎",
      "answers": [
        {
          "name": "satisfaction",
          "type": "radio",
          "value": "とても満足"
        },
        {
          "name": "feedback",
          "type": "text",
          "value": "サービスがとても良く、スタッフの対応が素晴らしかったです"
        },
        {
          "name": "email",
          "type": "email",
          "value": "tanaka@email.com"
        }
      ],
      "duration": "125",
      "answered_at": "2026-02-10 15:30:00"
    },
    {
      "id": 90002,
      "lmessage_friend_id": 50002,
      "line_friend_id": "U2b3c4d5e6f708192a03b1c2d3e4f5061",
      "line_name": "鈴木花子",
      "answers": [
        {
          "name": "satisfaction",
          "type": "radio",
          "value": "満足"
        },
        {
          "name": "feedback",
          "type": "text",
          "value": "配送時間の改善が必要です"
        },
        {
          "name": "email",
          "type": "email",
          "value": "suzuki@email.com"
        }
      ],
      "duration": "89",
      "answered_at": "2026-02-10 14:20:00"
    }
  ]
}
```

---

## 4. create_form_survey

**説明:** 新しい回答フォーム（アンケート — 友だちが公開URLから回答するフォーム）を作成するツール。ウェブの
**「回答フォーム 新規作成」** 画面に相当します。ウェブと同じデフォルトでフォームの「枠」のみを作成し、質問・
ページは後から update ツールで追加/編集します。メッセージテンプレートではありません — カード/カルーセルの
メッセージは `create_form_template` を使用してください。

**ツール名:** `create_form_survey`

**入力:**
| 名前 | 型 | 必須 | 説明 |
|-----------|---------|------|------|
| bot_id | String | はい | ボットIDハッシュ文字列（list_botsから取得） |
| name | String | はい | **管理名**（50文字以内）— 管理画面の一覧に表示され、**回答者には表示されない**（入力内容はお客様に表示されません） |
| title | String | はい | **フォーム名**（20文字以内）— 公開フォームで**回答者に表示される**（入力内容がお客様に表示されます）。作成時は **フォーム名**（`line_display_name`）と LINEトーク画面表示の **タイトル**（`line_talk_title`）の両方に保存。作成後は**別々の値** — 一方を変更（`UPDATE_SETTINGS line_display_name` / `line_talk_title`）しても他方は変わらない（#46834） |
| folder_id | Long | いいえ | **フォルダ** — フォームを格納するフォルダID。省略または 0 = 未分類（デフォルト）。フォーム用フォルダは `create_folder`/`update_folder`（folder_type form）で作成/編集 — 1回の呼び出しでレート制限を**1回分**のみ消費（#46372）。フォルダはボットのものに限る: 他ボットのフォルダ・存在しないフォルダ ⇒ エラー `folder_not_found: <id>`、フォームは作成されない（#46372） |
| form_type | Integer | いいえ | **タイプ選択** — フォームタイプ、**作成後は変更不可**（あとから変更はできません）: `1` = シンプルタイプ（1枚のページで回答できるフォーム、デフォルト）、`2` = 分岐タイプ（回答内容によって回答ページが分岐するフォーム）。整数 `1` または `2` のみ — それ以外（例 `1.5`）はエラー "form_type must be 1 or 2"（#46372） |

> 権限: 書き込み系ツール（`create_*` / `update_*`…）は**呼び出しごとにスタッフの機能権限を再チェック** — フォーム
> 権限を外されたスタッフは次の create/update 呼び出しで 403（読み取り系ツールは権限を3分間キャッシュ）（#46372）。

> フリープランでフォームが既に3件 ⇒ 「現在のプランは利用できない機能です。アップグレードが必要になります。」、バックアップ中のボット ⇒
> バックアップロックのメッセージ — どちらも "Internal server error" ではなくメッセージそのまま（`LME_REJECTED: …`）を返す（#46372）。

> **パラメータの型エラー**（MCP の全ツール共通、#46372）: 文字列パラメータに object/array ⇒ `<param> must be a string.`
> （`"{}"` として保存されなくなった）。宣言された型に変換できない値 ⇒ パラメータ名とパスを示すエラー。例:
> `form_id must be an integer.`、`form_type must be a number.`、`items must be an array.`、
> `items[0].field.required must be a boolean.`、`items[0].type must be one of [...]`、
> `items[0].field.options[0].label is required.` — ツールは実行されず、何も書き込まれない。

**出力:**
| 名前 | 型 | 説明 |
|--------|------------|------|
| status | String/Int | バックエンドの処理ステータス |
| id | Long | 作成されたフォームのID（各 update ツールで使用） |
| code | String | フォームの公開URLスラッグ — `form-render-v3/{code}` でアクセス |

**入力例:**

```json
{
  "tool_name": "create_form_survey",
  "params": {
    "bot_id": "mj3Kzx",
    "name": "顧客アンケート管理",
    "title": "顧客満足度アンケート",
    "folder_id": 0,
    "form_type": 1
  }
}
```

**出力例:**

```json
{
  "status": 1,
  "id": 3050,
  "code": "aB3xY9"
}
```

---

## 5. update_form_survey

**説明:** 作成済みフォーム/アンケートを更新するツール（ウェブのエディタ画面: フォーム編集 と各設定タブに相当）。
ペイロードは **`type` を持つ操作オブジェクトの配列 `items`** で、**配列順に逐次実行**されます。各要素は1つの操作
（ヘッダー画像設定、項目の追加/編集/削除、ボタン編集、ページ管理、デザイン、各設定…）で、`type` フィールドで
区別します。新規追加項目はページ末尾に追加されます。

> 現在の `type`（15種類）: `HEADER_IMAGE`、`ADD_FIELD`、`UPDATE_FIELD`、`REMOVE_FIELD`、`UPDATE_BUTTON`、`ADD_PAGE`、
> `RENAME_PAGE`、`SET_START_PAGE`、`REMOVE_PAGE`、`SET_NEXT_PAGE`、`UPDATE_DESIGN`、`UPDATE_MESSAGE_ACTION`、
> `UPDATE_DIAGNOSTIC`、`UPDATE_SETTINGS`、`SET_PUBLIC`。

> **バッチ全体を事前チェック**（不正なアイテムがあれば何も書き込まない、#46372）: アイテム単位の検証に加え、
> 1フォーム最大50ページ（バッチ内の `ADD_PAGE`/`REMOVE_PAGE` も計算）、`SET_NEXT_PAGE`（PAGE の遷移先、BRANCH の
> 基準質問が必須）、`UPDATE_DIAGNOSTIC enabled=false` もチェック。実行中にアイテムが失敗した場合、エラーには失敗した
> アイテム、LME からの理由、`items[0..i-1]` は**適用済み（ロールバックなし）**、以降のアイテムは**未実行**であることが
> 含まれる（先頭アイテムで失敗 ⇒ "no item was applied"）。

> **スキーマにないキーはエラー**（#46451、#46378）: `items[]` と入れ子オブジェクト（field、options、reminders/steps、
> design、settings…）の誤記・未対応キー ⇒ エラー、何も書き込まない。例:
> `items[0].field.max_selections is not a parameter of update_form_survey. Use selection_limit {from, to} instead.`、
> `items[0].reminders[0].steps[0].filter_id is not a parameter of update_form_survey. Use reminders[].steps[].filter_manager_id (a saved filter id) instead.`
> get_form_detail の出力にだけあるキーは、読み出した field/step をそのまま送り返せるよう受け付けて無視する: field の
> `id`、`position`、option の `value`、step の `use_filter`、`filters`。

**ツール名:** `update_form_survey`

**入力:**
| 名前 | 型 | 必須 | 説明 |
|---------|----------------|------|------|
| bot_id | String | はい | ボットIDハッシュ文字列（list_botsから取得） |
| form_id | Long | はい | フォーム/アンケートID（list_forms または create_form_survey のレスポンス id） |
| items | Array of Item | はい | フォームのアイテム一覧（表示順）（**アイテムオブジェクト**参照） |

**アイテムオブジェクト:** 各アイテムは共通フィールド `type` で種類を示し、種類ごとの固有フィールドを持ちます。

| 名前 | 型 | 必須 | 説明 |
|------|---------------|------|------|
| type | String (enum) | はい | アイテム種類: `HEADER_IMAGE`（ヘッダー画像）/ `ADD_FIELD`（項目を追加）/ `UPDATE_FIELD`（項目を編集）/ `REMOVE_FIELD`（項目を削除）/ `UPDATE_BUTTON`（ボタン編集）/ `ADD_PAGE`（ページ追加）/ `RENAME_PAGE`（ページ名を編集）/ `SET_START_PAGE`（スタートページに設定）/ `REMOVE_PAGE`（ページ削除）/ `SET_NEXT_PAGE`（次のページ設定）/ `UPDATE_DESIGN`（共通デザイン設定）/ `UPDATE_MESSAGE_ACTION`（メッセージ・アクション設定）/ `UPDATE_DIAGNOSTIC`（診断コンテンツ）/ `UPDATE_SETTINGS`（各種設定）/ `SET_PUBLIC`（公開/非公開） |

---

### アイテム種類: `HEADER_IMAGE`（ヘッダー画像）

ページ上部に表示される画像（エディタの **「ヘッダー画像」** 枠に相当、デフォルトは 設定なし）。画像は
**ページごと**に設定 — `form_answer_page.page_image` に保存され、`get_form_detail` では `image_header`
フィールドで取得できます。

| 名前 | 型 | 必須 | 説明 |
|-----------|--------|------|------|
| type | String | はい | 固定値 `"HEADER_IMAGE"` |
| page_id | Long | いいえ | 画像を設定するページID（get_form_detail pages[].page_id より）。省略 = 先頭ページ |
| image_url | String | いいえ* | ヘッダー画像のURL — `get_file_params` ツールが返す `download_url`（MCPクライアントで画像をアップロード後）を使用。設定/差し替え時は必須; `remove_image=true` のときは省略。形式は **制限一覧 — 画像** を参照（#46372） |
| remove_image | Boolean | いいえ* | `true` = ページ独自のヘッダー画像を削除（`image_url: ""` でも削除）。削除後のページは**共通ヘッダー画像**（`UPDATE_DESIGN header.image_url`）を表示 — ウェブと同じ（#46381）。値ありの `image_url` と排他。差し替え/削除しても**旧ファイルは削除しない**（ウェブと同じ） |

**入力例:**

```json
{
  "tool_name": "update_form_survey",
  "params": {
    "bot_id": "mj3Kzx",
    "form_id": 3050,
    "items": [
      {
        "type": "HEADER_IMAGE",
        "image_url": "https://media.example.com/upload/form/header_abc.png"
      }
    ]
  }
}
```

---

### アイテム種類: `ADD_FIELD`（項目を追加）

フォームに項目（質問または装飾）を1つ追加 — ウェブの **「項目を追加」** モーダルに相当。項目は指定ページの
**末尾** に追加されます。

| 名前 | 型 | 必須 | 説明 |
|---------|--------|------|------|
| type | String | はい | 固定値 `"ADD_FIELD"` |
| page_id | Long | いいえ | 対象ページID（`get_form_detail` pages[].page_id より）。省略 = 先頭ページ（スタートページ）。分岐フォームで複数ページがある場合は対象ページを明示する |
| field | Object | はい | 項目の内容（**フィールドオブジェクト**参照）— `field_id` は持たない |

### アイテム種類: `UPDATE_FIELD`（既存項目を編集）

フォーム上の既存項目を1つ編集。項目の**新しい状態全体**を送信します（選択肢リストなどのサブ設定はペイロードの
内容で**全置換** — 差分ではありません）。

| 名前 | 型 | 必須 | 説明 |
|----------|--------|------|------|
| type | String | はい | 固定値 `"UPDATE_FIELD"` |
| field_id | Long | はい | 編集する項目のID（`get_form_detail` pages[].fields[].id より） |
| field | Object | はい | 項目の新しい状態（**フィールドオブジェクト**参照）。`field_type` は現在の種類と一致すること — 種類の変更は不可 |

> **UPDATE_FIELD での友だち情報連携**（#46372）: `get_form_detail` で読んだ項目をそのまま送り返しても受け付ける — 現在連携中の
> 項目と同じ `friend_info_id` は**変更なし**で、保存済みの連携種別を維持: プリセット NAME/EMAIL/PHONE/BIRTHDAY は連携を
> 自動維持、質問から**自動生成**された友だち情報は自動生成の連携のまま、ユーザーが選んだ**既存**の友だち情報はその id を維持。
> **ADDRESS**（#46831）: 記録する の質問は `link_friend_info=true` + `friend_info_id=-11` として読み出される。UPDATE_FIELD で
> 連携を**送らない**（例: 質問文だけ変更）、読み出した項目をそのまま送り返す、`link_friend_info=true` と/または `friend_info_id=-11`
> を送る ⇒ **記録する を維持**; `link_friend_info=false` を明示したときだけ **記録しない** になる。記録しない の質問
> （`link_friend_info=false` として読み出し）は連携を送らなければ 記録しない のまま; ADD_FIELD のデフォルトは 記録しない。
> 自動生成の友だち情報を持つ GENDER / DIAGNOSTIC / SELECT で `link_friend_info=true`（または読んだ id）を送ると、ウェブと同じく
> **その友だち情報自体を更新**（タイトル・選択肢）し、新しい友だち情報は作成しない。選択肢は旧 id を維持（ラベルで照合、ラベル変更分は
> 順番で照合）するので、記録済みの友だちの値は残る。連携中と異なる `friend_info_id` は従来どおり（プリセットはエラー、GENDER を含むその他は
> 種別一致が必要）。GENDER は SELECT と同じく DB の連携種別どおり（既存の友だち情報 ⇒ `friend_info_id`、自動生成 ⇒
> `link_friend_info=true` も返す）（#46500）。ボットに属さない form_id ⇒ 常に "Form not found"（#46372）。

### アイテム種類: `REMOVE_FIELD`（項目を削除）

フォームから項目を1つ削除（ソフトデリート — 収集済みの回答データは失われません）。

| 名前 | 型 | 必須 | 説明 |
|----------|--------|------|------|
| type | String | はい | 固定値 `"REMOVE_FIELD"` |
| field_id | Long | はい | 削除する項目のID（`get_form_detail` pages[].fields[].id より） |

> ⚠️ 分岐フォームの場合: ページの**分岐の基準となる質問**は**削除できません**（ウェブと同じ
> 「この項目は分岐が設定されていますので、変更できません。」、#43472）。先に `SET_NEXT_PAGE`（mode PAGE/END）で分岐を変更してください。

**入力例（項目2つ追加 + 1つ編集 + 1つ削除）:**

```json
{
  "tool_name": "update_form_survey",
  "params": {
    "bot_id": "mj3Kzx",
    "form_id": 3050,
    "items": [
      {
        "type": "ADD_FIELD",
        "field": {
          "field_type": "NAME",
          "label": "お名前を入力してください",
          "required": true
        }
      },
      {
        "type": "ADD_FIELD",
        "field": {
          "field_type": "SELECT",
          "label": "ご興味のある商品は？",
          "required": true,
          "display": "radio",
          "record_mode": "tags",
          "options": [ { "label": "新商品", "tag_id": 1201 }, { "label": "キャンペーン", "tag_id": 1202 } ]
        }
      },
      {
        "type": "UPDATE_FIELD",
        "field_id": 5002,
        "field": {
          "field_type": "TEXT",
          "label": "ご意見をお聞かせください",
          "help": "任意でご記入ください",
          "required": false
        }
      },
      { "type": "REMOVE_FIELD", "field_id": 5003 }
    ]
  }
}
```

---

### アイテム種類: `UPDATE_BUTTON`（ページのボタン編集）

ページ末尾の送信/次へボタンを編集 — エディタの **「ボタン」** ブロックに相当（デフォルト 回答する）。
ボタンはページごとに1つ。

| 名前 | 型 | 必須 | 説明 |
|-------------|---------|------|------|
| type | String | はい | 固定値 `"UPDATE_BUTTON"` |
| page_id | Long | いいえ | ページID（get_form_detail pages[].page_id より）。省略 = 先頭ページ |
| button_name | String | はい | **ボタンテキスト** — ボタンに表示される文字、**30文字以内**、必須。ウェブのデフォルト: 回答する |
| pattern | Integer | いいえ | **デザイン**: `1`（パターン① — 塗りつぶし、デフォルト）/ `2`（パターン②） |
| text_color | String | いいえ | **文字色** `#RRGGBB`（デフォルト #5799DB） |
| bg_color | String | いいえ | **背景色** `#RRGGBB`（デフォルト #EDF4FB） |
| font_weight | Integer | いいえ | **文字の太さ**: `600`（太い、デフォルト）/ `300`（細い） |
| shadow | Boolean | いいえ | **シャドウ** — ボタンの影。デフォルト true |

```json
{ "type": "UPDATE_BUTTON", "button_name": "送信する", "pattern": 1, "text_color": "#FFFFFF", "bg_color": "#08BF5A" }
```

---

### アイテム種類: `ADD_PAGE`（ページ追加 — 複数ページフォーム）

フォーム末尾に新しいページを追加 — **「＋ページ追加」** ボタンに相当。**分岐タイプ（form_type=2）** 用;
シンプルタイプは1ページのため使用しない。

| 名前 | 型 | 必須 | 説明 |
|-----------|--------|------|------|
| type | String | はい | 固定値 `"ADD_PAGE"` |
| page_name | String | はい | **ページ名** — **10文字以内**、フォーム内の他ページと**重複不可**（前後の空白（全角スペース含む）を無視、大文字小文字を区別しない; **全角と半角は別扱い** — 英数字（`ｐ２` と `p2` は共存可）もカナ（`ﾀｸﾞ` と `タグ`）も同様、「ページ名[…]はすでに登録済みです。重複するページ名は登録できません。」、#43476、#46372。`RENAME_PAGE` も同様） |

動作（ウェブと同じ）:
- 新ページは**末尾**に追加（page_number = 末尾 + 1）、次のページ のデフォルトは **回答完了ページ**（フォーム終了）。
- 直前の最終ページが「回答完了ページ」を指していた場合、自動的に新ページを指すように変更（順次遷移の連結）。
- フォームに共通ヘッダー画像がある場合、新ページはそれをページ画像として持つ — ウェブで「保存」した後と同じ（#46372）。
- 1フォーム最大 **50ページ** — バッチ全体で事前チェック、バッチ内の `ADD_PAGE`/`REMOVE_PAGE` も計算（#46372）。
- レスポンスには新ページの `page_id` を含め、後続の `ADD_FIELD` / `SET_NEXT_PAGE` で使用する。

```json
{ "type": "ADD_PAGE", "page_name": "ページ2" }
```

### アイテム種類: `RENAME_PAGE`（ページ名を編集）

ページの名前を変更する（#46834）。

| 名前 | 型 | 必須 | 説明 |
|-----------|--------|------|------|
| type | String | はい | 固定値 `"RENAME_PAGE"` |
| page_id | Long | いいえ | 名前を変更するページID（get_form_detail pages[].page_id より）。省略 = 先頭ページ |
| page_name | String | はい | 新しいページ名、**10文字以内**、フォーム内の他ページと重複不可（`ADD_PAGE` と同じルール; 自ページとの比較は除外） |

```json
{ "type": "RENAME_PAGE", "page_id": 302, "page_name": "会場案内" }
```

### アイテム種類: `SET_START_PAGE`（このページをスタートページにする）

既存のページをスタートページにする — そのページと現在のスタートページを入れ替える（ウェブと同じ）。**分岐タイプ
（form_type=2）のみ**; シンプルタイプ ⇒ 書き込み前にエラー。すでにスタートページのページ ⇒ エラー
`page <id> is already the start page.`（#46834）。

| 名前 | 型 | 必須 | 説明 |
|-----------|--------|------|------|
| type | String | はい | 固定値 `"SET_START_PAGE"` |
| page_id | Long | はい | スタートページにするページID（get_form_detail pages[].page_id より） |

```json
{ "type": "SET_START_PAGE", "page_id": 302 }
```

### アイテム種類: `REMOVE_PAGE`（ページ削除 — 複数ページフォーム）

ページを**ページ内の全項目ごと**削除。

| 名前 | 型 | 必須 | 説明 |
|---------|--------|------|------|
| type | String | はい | 固定値 `"REMOVE_PAGE"` |
| page_id | Long | はい | 削除するページID（get_form_detail pages[].page_id より） |

制約（ウェブと同じ）:
- **先頭ページ（スタートページ）は削除不可。**
- 削除ページを遷移先にしていた他ページは自動修復: 回答による分岐先 → 回答完了ページ; 固定遷移先 → 回答完了ページ。

```json
{ "type": "REMOVE_PAGE", "page_id": 302 }
```

---

### アイテム種類: `SET_NEXT_PAGE`（次のページ設定）

各ページ末尾の **「次のページ」** ブロックを設定: このページのボタンを押した後の遷移先。**分岐タイプ** 用;
シンプルタイプは常に 回答完了ページ。

| 名前 | 型 | 必須 | 説明 |
|--------------|---------------|------|------|
| type | String | はい | 固定値 `"SET_NEXT_PAGE"` |
| page_id | Long | いいえ | 設定対象のページID。省略 = 先頭ページ |
| mode | String (enum) | はい | `END` = 回答完了ページ（フォーム終了、新規ページのデフォルト）/ `PAGE` = 固定ページへ遷移 / `BRANCH` = 回答内容で分岐 |
| next_page_id | Long | いいえ | **mode=PAGE のとき必須** — 遷移先ページID。フォームに存在するページで、**このページ自身は不可**（#46372） |
| field_id | Long | いいえ | **mode=BRANCH のとき必須** — このページ上の分岐の基準となる質問のID。**必須の SELECT（単一選択）** または **必須の GENDER（性別）** — radio/dropdown — または **必須の DIAGNOSTIC（radio 表示）** を指定可（同じバッチ内で先に `UPDATE_FIELD` で必須にした場合も有効、#46372） |
| branches | Array | いいえ | **mode=BRANCH のとき必須** — `{option_label, next_page_id}` の配列: 質問の各選択肢を遷移先ページにマッピング。`next_page_id = 0`（または null）= 回答完了ページ。**質問の各選択肢（auto_add_other オンなら その他 も含む）にちょうど1要素ずつ必須** — 不足する選択肢がある ⇒ エラー `items[i]: branches must set a destination for every option of field <id> — missing: [...]`（#46752; ウェブの 分岐先 画面と同じく各選択肢にページ欄が1つ） |

制約（ウェブと同じ）:
- `BRANCH` にはページ上に必須の SELECT / GENDER（radio/dropdown）または radio 表示の DIAGNOSTIC 質問が最低1つ必要; CHECKBOX では分岐できない。
- `option_label` は質問の現在の選択肢 label と一致すること（保存時にサーバーが label で再照合）; `その他`
  （auto_add_other）も遷移先が必要な選択肢。同じ呼び出しでその質問の `UPDATE_FIELD` が前にある場合はその item の
  新しい選択肢で照合（#46752）。
- BRANCH 設定後、`field_id` の質問はロックされる: 必須設定の変更不可 / checkbox への変更不可 /
  `REMOVE_FIELD` は拒否される（「この項目は分岐が設定されていますので、変更できません。」）— 先に `SET_NEXT_PAGE` の
  mode `PAGE`/`END` で分岐を変更する。

```json
{
  "type": "SET_NEXT_PAGE",
  "page_id": 301,
  "mode": "BRANCH",
  "field_id": 5001,
  "branches": [
    { "option_label": "はい", "next_page_id": 302 },
    { "option_label": "いいえ", "next_page_id": 0 }
  ]
}
```

---

### アイテム種類: `SET_PUBLIC`（公開/非公開）

フォームの公開/非公開を切り替える（`form_answer.is_public`）— ウェブの 公開/非公開 スイッチと同じ（#46834）。
`get_form_detail.settings.is_public` で確認できる。

| 名前 | 型 | 必須 | 説明 |
|-----------|---------|------|------|
| type | String | はい | 固定値 `"SET_PUBLIC"` |
| is_public | Boolean | はい | `true` = 公開（回答受付中）; `false` = 非公開 — フォームを開いた人には **非公開時の表示**（`UPDATE_SETTINGS not_public` で設定）が表示され、回答を受け付けなくなる |

```json
{ "type": "SET_PUBLIC", "is_public": false }
```

---

### アイテム種類: `UPDATE_DESIGN`（共通デザイン設定）

フォーム全体の共通デザインを更新 — **共通デザイン設定** タブの6つの設定項目に相当。**セクション単位の PATCH**
セマンティクス: 渡したセクションのみ更新され、セクション内の省略フィールドは現在値を維持。フォーム全体に適用
（ページ区別なし）。

| 名前 | 型 | 必須 | 説明 |
|----------|--------|------|------|
| type | String | はい | 固定値 `"UPDATE_DESIGN"` |
| header | Object | いいえ | **ヘッダー・背景** セクション（下表参照） |
| heading | Object | いいえ | **見出し** セクション — HEADING アイテムのデフォルトデザイン |
| divider | Object | いいえ | **区切り線** セクション — DIVIDER アイテムのデフォルトデザイン |
| question | Object | いいえ | **質問項目** セクション — 質問文 + 補足の文字スタイル |
| button | Object | いいえ | **ボタン** セクション — 各ページのボタンのデフォルトデザイン |
| css | Object | いいえ | **CSS・JS設定** セクション — CSSクラス + カスタムCSS/JS |

**`header` オブジェクト（ヘッダー・背景）:**
| 名前 | 型 | 必須 | 説明 |
|--------------|---------|------|------|
| image_url | String | いいえ | **共通ヘッダー画像** — 共通ヘッダー画像のURL（get_file_params の download_url; ウェブは ≤10MB; **制限一覧 — 画像** を参照、#46372）。>10MB ⇒ 「10MB以下のをアップしてください。」。画像は**保存前に**チェック — 画像が拒否された場合はどのセクションも保存されない。新規作成ページはこの画像がデフォルトになり、各ページは `HEADER_IMAGE` アイテムで上書き可能 |
| remove_image | Boolean | いいえ | true = 現在の共通ヘッダー画像を削除（差し替え/削除しても旧ファイルは削除しない — ウェブと同じ） |
| bg_color | String | いいえ | **フォーム背景** — フォーム背景色 `#RRGGBB`（デフォルト #FFFFFF） |

**`heading` オブジェクト（見出し）:**
| 名前 | 型 | 必須 | 説明 |
|-------------------|---------|------|------|
| pattern | Integer | いいえ | **デザイン選択** `1`/`2`/`3`（デフォルト 1）。注意: ウェブではパターン選択時に対応するデフォルト色へ自動変更される — MCP では色を明示的に指定すること |
| text_color | String | いいえ | 文字色 `#RRGGBB`（デフォルト #FFFFFF） |
| bg_color | String | いいえ | 背景色（pattern 1）/ 線色（pattern 2,3）`#RRGGBB`（デフォルト #5799DB） |
| font_weight | Integer | いいえ | `600`（太い、デフォルト）/ `300`（細い） |
| font_size | Integer | いいえ | `24`（大、新規フォームのデフォルト）/ `20`（中）/ `16`（小） |
| text_align | String | いいえ | `left` / `center`（デフォルト）/ `right` |
| apply_to_existing | Boolean | いいえ | **現在登録されているすべての見出しに、このデザインを適用（上書き）する** — true = フォーム上の既存 HEADING アイテム全部にこのデザインを上書き。デフォルト false |

**`divider` オブジェクト（区切り線）:**
| 名前 | 型 | 必須 | 説明 |
|-------------------|---------|------|------|
| pattern | Integer | いいえ | **デザイン選択** `1`（実線）/ `2`（点線）/ `3`（二重線）（デフォルト 1） |
| color | String | いいえ | **カラー設定** `#RRGGBB`（デフォルト #5799DB） |
| width | Integer | いいえ | **線の長さ**: `350`（長い、デフォルト）/ `250`（普通）/ `150`（短い） |
| apply_to_existing | Boolean | いいえ | true = 既存の DIVIDER アイテム全部にこのデザインを上書き。デフォルト false |

**`question` オブジェクト（質問項目）:** *(全質問に共通適用 — 上書きトグルなし)*
| 名前 | 型 | 必須 | 説明 |
|-------------------|---------|------|------|
| text_color | String | いいえ | 質問文の文字色 `#RRGGBB`（デフォルト #222222） |
| font_weight | Integer | いいえ | `600`（デフォルト）/ `300` |
| font_size | Integer | いいえ | `18` / `16`（デフォルト）/ `14` |
| help_color | String | いいえ | 補足の文字色 `#RRGGBB`（デフォルト #222222） |
| help_font_weight | Integer | いいえ | `600` / `300`（デフォルト） |
| help_font_size | Integer | いいえ | `16` / `14`（デフォルト）/ `12` |

**`button` オブジェクト（ボタン）:**
| 名前 | 型 | 必須 | 説明 |
|-------------------|---------|------|------|
| pattern | Integer | いいえ | `1`（パターン①、デフォルト）/ `2`（パターン②） |
| text_color | String | いいえ | 文字色 `#RRGGBB`（デフォルト #5799DB） |
| bg_color | String | いいえ | 背景色 `#RRGGBB`（デフォルト #EDF4FB） |
| font_weight | Integer | いいえ | `600`（デフォルト）/ `300` |
| shadow | Boolean | いいえ | シャドウ。デフォルト true |
| apply_to_existing | Boolean | いいえ | true = **既存の全ページ**のボタン（確認ページのボタン含む）にこのデザインを上書き。デフォルト false |

**`css` オブジェクト（CSS・JS設定）:**
| 名前 | 型 | 必須 | 説明 |
|-------------------|---------|------|------|
| heading_class | String | いいえ | 見出しの CSSクラス（title_class） |
| heading_sub_class | String | いいえ | 見出しサブタイトルの CSSクラス（subtitle_class） |
| question_class | String | いいえ | 質問文の CSSクラス（question_class） |
| help_class | String | いいえ | 補足の CSSクラス（subquestion_class） |
| dropdown_class | String | いいえ | ドロップダウンの CSSクラス |
| radio_class | String | いいえ | ラジオボタンの CSSクラス |
| checkbox_class | String | いいえ | チェックボックスの CSSクラス |
| divider_class | String | いいえ | 区切り線の CSSクラス（line_class） |
| button_class | String | いいえ | ボタンの CSSクラス（button_class） |
| apply_to_existing | Boolean | いいえ | true = 更新後の共通クラスで**全アイテムと全ページのボタン**のクラスを上書き（未指定のクラスは保存済みの値）— ウェブと同じ、元に戻せない（class_overwrite、#46372）。デフォルト false |
| custom_css | String | いいえ | フォームのカスタムCSS — 公開フォームに適用、**20000文字以内** |
| custom_js | String | いいえ | フォームのカスタムJS — 公開フォームに適用、**20000文字以内**。CSS・JS設定画面と同様に、公開フォーム/プレビューで実行される `custom_js_bak` にも保存（#46372） |

```json
{
  "type": "UPDATE_DESIGN",
  "header": { "bg_color": "#F5F7FA", "image_url": "https://media.example.com/upload/form/common_header.png" },
  "divider": { "pattern": 2, "color": "#5799DB", "width": 350, "apply_to_existing": true },
  "question": { "text_color": "#222222", "font_size": 16 },
  "button": { "pattern": 1, "text_color": "#FFFFFF", "bg_color": "#08BF5A", "apply_to_existing": true }
}
```

---

### アイテム種類: `UPDATE_MESSAGE_ACTION`（メッセージ・アクション設定）

**メッセージ・アクション設定** タブを更新 — 回答完了時のメッセージ/アクション、フォーム表示時アクション、
リマインドメッセージ。**PATCH** セマンティクス: 渡したフィールドのみ更新。

| 名前 | 型 | 必須 | 説明 |
|-------------------|---------|------|------|
| type | String | はい | 固定値 `"UPDATE_MESSAGE_ACTION"` |
| reply_message | String | いいえ | **回答完了時に送信するメッセージ** — 送信直後に友だちへ送るメッセージ、**5000文字以内**。トークン `{name}`（友だちの表示名）対応。空でなければ送信され、**送信しない = `reply_message: ""`**。旧フォームの設定 `use_reply_message`（ウェブ v3 エディタにはない）は廃止 — 送るとヒント付きの不明キーエラー（#46563） |
| send_qa_copy | Boolean | いいえ | **質問と回答のコピーメッセージを送る** — 上記メッセージの後に質問文と回答のコピーを送信。デフォルト false |
| reply_frequency | String | いいえ | **アクションの稼働回数**（回答完了時）: `ONCE`（1度のみ — 初回送信時のみ）/ `EVERY_TIME`（何度でも） |
| reply_action_id | Long | いいえ | **回答完了時アクション** — 送信時に実行するアクションチェーンID（create_action より）。`0` = アクション解除 |
| open_frequency | String | いいえ | **アクションの稼働回数**（フォーム表示時）: `ONCE` / `EVERY_TIME` |
| open_action_id | Long | いいえ | **フォーム表示時アクション** — フォームを開いたとき実行するアクションチェーンID。`0` = 解除 |
| reminders | Array | いいえ | **リマインドメッセージ** — リマインド設定（下表参照）。ステップは**フォーム単位**で保存（1フォームに1セット、項目単位ではない）→ 各要素はフォームのステップリストを丸ごと REPLACE。**1要素のみ** — 複数送ると拒否される（後の要素が前の要素のステップを上書きしてしまうため） |

**リマインドオブジェクト**（1要素 = 1つの REMINDER 項目の設定）:
| 名前 | 型 | 必須 | 説明 |
|----------|--------|------|------|
| field_id | Long | はい | フォーム上の REMINDER 項目のID — フォームに有効な REMINDER 項目があることの**検証用**（ステップはフォーム単位で保存され、この項目に紐づくわけではない） |
| steps | Array | はい | リマインドステップの配列 — **フォーム**の既存ステップを**全置換**（送らないステップは削除される） |

**リマインドステップオブジェクト:**
| 名前 | 型 | 必須 | 説明 |
|----------------|---------|------|------|
| id | Long | いいえ | 編集時のステップID（省略 = 新規作成） |
| timing_type | String | はい | `DAYS_BEFORE` = 配信終了日の N日前 HH:mm に配信 / `HOURS_BEFORE` = 配信終了日の H時間M分前に配信 |
| days_before | Integer | いいえ | 期限の何日前か（timing_type=DAYS_BEFORE） |
| send_time | String | いいえ | 配信時刻 `HH:mm`（timing_type=DAYS_BEFORE） |
| hours_before | Integer | いいえ | 期限の何時間前か、0〜23（timing_type=HOURS_BEFORE） |
| minutes_before | Integer | いいえ | 期限の何分前か、0〜59（timing_type=HOURS_BEFORE）。合計は最大 23時間59分 |
| message | String | いいえ | リマインド本文、**5000文字以内** |
| action_id | Long | いいえ | 配信時に実行するアクションチェーン。**message または action_id のどちらかは必須** |
| filter_manager_id | Long | いいえ | 絞り込み — 保存済みフィルタ（`create_filter` が返すID）を紐付け: 条件をステップにコピー。`0` = フィルタ解除、省略 = 現状維持（#46378） |

> 注意（ウェブのDB構造準拠）: リマインドステップは**フォーム単位**で保存される（1フォームに1セット）—
> `field_id` は REMINDER 項目の検証用。`reminders` は**1要素のみ**（2要素目は1要素目のステップを削除してしまうため拒否）。
>
> **各ステップの絞り込み（送信条件フィルタ）**: レスポンスの `results[].steps[]` に保存済みステップのIDが返る。
> `update_filter` ツールを `target='form_reminder'`、`target_id=<ステップID>` で呼び出してフィルタを設定/置換する
> （`filter_and=[]` + `filter_or=[]` = 全条件削除 → 全友だちに送信）。条件は `filter_and`/`filter_or` に**インライン**で
> 指定。**保存済みフィルターの紐付け**（`create_filter` / ウェブの絞り込み保存）: `UPDATE_MESSAGE_ACTION` の
> `steps[].filter_manager_id` を指定 — 条件がステップに**コピー**される（ウェブの「保存した条件を読み込む」と同じ。後で保存済み
> フィルターを編集してもステップには反映されない）。`0` = ステップのフィルタ解除、省略 = 現状維持（#46378）。
> `update_filter(target='form_reminder')` は `filter_manager_id` を受け付けない。

```json
{
  "type": "UPDATE_MESSAGE_ACTION",
  "reply_message": "{name}様 \n\n回答を受け付けました。",
  "send_qa_copy": true,
  "reply_frequency": "ONCE",
  "reply_action_id": 810,
  "reminders": [
    {
      "field_id": 5010,
      "steps": [
        { "timing_type": "DAYS_BEFORE", "days_before": 1, "send_time": "10:00",
          "message": "明日が回答期限です。お忘れなく!" },
        { "timing_type": "HOURS_BEFORE", "hours_before": 3, "minutes_before": 0, "action_id": 811 }
      ]
    }
  ]
}
```

---

### アイテム種類: `UPDATE_DIAGNOSTIC`（診断コンテンツ）

**診断コンテンツ** タブを更新 — DIAGNOSTIC 質問のスコアリングとポイント範囲ごとの結果送信。

| 名前 | 型 | 必須 | 説明 |
|----------------|---------|------|------|
| type | String | はい | 固定値 `"UPDATE_DIAGNOSTIC"` |
| enabled | Boolean | いいえ | 診断機能の有効/無効。**フォームに DIAGNOSTIC 項目が残っている間は無効化できない**（ウェブでガード）— `enabled=false` はバッチ事前チェックで拒否: 「診断コンテンツがあるため、変更できません」（#46372） |
| point_field_id | Long | いいえ | 友だちの合計ポイントを保存する **POINTタイプ**の友だち情報項目（list_friend_info_fields より） |
| point_ranges | Array | いいえ | ポイント範囲 → 応答。**全置換** — 送らない範囲は削除される |

**ポイント範囲オブジェクト:**
| 名前 | 型 | 必須 | 説明 |
|------------|---------|------|------|
| id | Long | いいえ | 編集時の範囲ID（省略 = 新規作成） |
| from_point | Integer | はい | 開始ポイント（含む）。制約 `from_point <= to_point`、**範囲同士の重複不可** |
| to_point | Integer | はい | 終了ポイント（含む） |
| message | String | いいえ | 合計スコアが範囲内のとき送信するメッセージ、**5000文字以内** |
| action_id | Long | いいえ | 範囲内のとき実行するアクションチェーン。**message または action_id のどちらかは必須** |

```json
{
  "type": "UPDATE_DIAGNOSTIC",
  "enabled": true,
  "point_field_id": 210,
  "point_ranges": [
    { "from_point": 0,  "to_point": 10, "message": "生活習慣の改善をおすすめします。" },
    { "from_point": 11, "to_point": 20, "message": "おおむね良好です!", "action_id": 812 }
  ]
}
```

---

### アイテム種類: `UPDATE_SETTINGS`（各種設定）

**各種設定** タブを更新。**ブロック単位の PATCH**: 渡したブロックのみ更新。

| 名前 | 型 | 必須 | 説明 |
|-------------------|---------|------|------|
| type | String | はい | 固定値 `"UPDATE_SETTINGS"` |
| line_display_name | String | いいえ | **お客様に表示されるフォーム名 / フォーム名** — LINEトーク画面で回答者に表示されるフォーム名、**20文字以内**。エラー: 空 ⇒ `items[i].line_display_name: フォーム名が空です。フォーム名を指定して、再度お試しください。`; 20文字超 ⇒ `items[i].line_display_name: フォーム名が20文字を超えています。20文字以内の名前を指定して、再度お試しください。`（#46402） |
| system_name | String | いいえ | **管理名** — フォームの管理用内部名、**50文字以内**。前後の空白（全角含む）を除去し、ボット内の他フォームと**重複不可**（#43467） |
| folder_id | Long | いいえ | **フォルダ** — フォームをボットのフォームフォルダ（`list_folders type=form`）へ移動、`0` = 未分類; 省略 = 変更なし（#46753、ウェブのフォーム編集画面の フォルダ 欄と同じ）。負の値 ⇒ エラー; ボットに属さない／存在しない／削除済みのフォルダ ⇒ `items[i].folder_id=<id> is not a form folder of this bot (list_folders type=form; 0 = 未分類).` となり、同じ呼び出しのどの item も書き込まれない。`folder_id` のみでも有効な UPDATE_SETTINGS item |
| line_talk_title | String | いいえ | **LINEトーク画面表示 → タイトル** — フォームURLをLINEトークに送った際のリンクプレビュータイトル、**20文字以内** |
| line_talk_description | String | いいえ | **LINEトーク画面表示 → 説明** — リンクプレビューの説明、**50文字以内** |
| reply_limit | Object | いいえ | **回答制限** — 友だち1人あたりの回答回数制限 |
| total_limit | Object | いいえ | **回答数の上限** — フォーム全体の合計回答数制限 |
| not_public | Object | いいえ | **非公開時の表示** — フォーム非公開時の表示 |
| confirm_page | Boolean | いいえ | **回答確認ページ** — true = 送信前に確認ページを表示 |
| after_submit | Object | いいえ | **回答後ページ遷移設定** — 送信後のページ |
| countdown | Object | いいえ | **カウントダウンタイマー** — `show_timer=true` + `timer_label` でフォーム上にカウントダウン/表示時間を表示 |
| show_duration | Object | いいえ | **回答時間表示** — フォーム上のカウントダウンタイマー表示のON/OFF（`countdown.show_timer` の別指定、#43461） |

**`reply_limit` オブジェクト:**
| 名前 | 型 | 必須 | 説明 |
|----------------|---------|------|------|
| enabled | Boolean | はい | false = 何度でも（無制限）; true = 回数制限 |
| max_per_friend | Integer | いいえ | 友だち1人あたりの最大回答回数（≥1）— enabled=true のとき必須 |
| over_display | String | いいえ | 上限到達時: `TEXT`（メッセージ表示、デフォルト）/ `URL`（指定ページへ遷移） |
| message | String | いいえ | 上限到達時のメッセージ — 指定する場合は**空不可・50文字以内**（ウェブ同様、#43473）。デフォルト: あなたがこのフォームに回答できる上限に達しました。 |
| redirect_url | String | いいえ | over_display=URL のときの遷移先URL — 有効な `http://`/`https://` URL、255文字以内（#43474） |

**`total_limit` オブジェクト:**
| 名前 | 型 | 必須 | 説明 |
|----------------|---------|------|------|
| enabled | Boolean | はい | true = フォーム全体の合計回答数を制限 |
| max_total | Integer | いいえ | 最大合計回答数（≥1）— enabled=true のとき必須 |
| over_display | String | いいえ | `TEXT`（デフォルト）/ `URL` |
| message | String | いいえ | 上限到達時のメッセージ — 指定する場合は**空不可・50文字以内**（#43473） |
| redirect_url | String | いいえ | over_display=URL のときの遷移先URL — 有効な `http://`/`https://` URL、255文字以内（#43474） |

**`not_public` オブジェクト:**
| 名前 | 型 | 必須 | 説明 |
|--------------|--------|------|------|
| display | String | いいえ | `TEXT`（メッセージ表示、デフォルト）/ `URL`（指定ページへ遷移） |
| message | String | いいえ | 非公開時のメッセージ — 指定する場合は**空不可・50文字以内**（#43473）。デフォルト: このフォームは回答を受け付けていません。 |
| redirect_url | String | いいえ | display=URL のときの遷移先URL — 有効な `http://`/`https://` URL、255文字以内（#43474） |

**`after_submit` オブジェクト:**
| 名前 | 型 | 必須 | 説明 |
|--------------|--------|------|------|
| mode | String | はい | `RETURN_TO_TALK` = 回答後ページを表示せずにトーク画面に戻る（ウェブのデフォルト）/ `SHOW_PAGE` = サンクスページを表示（message 併用）/ `REDIRECT_URL` = 指定URLへ遷移 |
| message | String | いいえ | サンクスページの内容 — mode=SHOW_PAGE のとき使用、**20000文字以内** |
| redirect_url | String | いいえ | 遷移先URL — mode=REDIRECT_URL のとき必須。有効な `http://`/`https://` URL、255文字以内（#43474） |

**`countdown` オブジェクト:** (表示期限・カウントダウンタイマー — 3段: 利用設定 → 期限設定 → タイマー設定)
| 名前 | 型 | 必須 | 説明 |
|-----------------|---------|------|------|
| enabled | Boolean | はい | `false` = 利用しない; `true` = 表示期限を有効化。**注意: タイマー設定の変更で友だちはフォームの再確認が必要になる** |
| show_timer | Boolean | いいえ | `false`（デフォルト）= 表示期限のみ（期限後フォームをロック、**タイマー非表示**）; `true` = カウントダウンタイマーを表示。下のタイマー装飾フィールドは `show_timer=true` が必要 |
| deadline_type | String | いいえ | 期限種別: `DATE`（デフォルト — 終了日時指定）/ `DURATION`（フォーム表示からの経過時間）/ `ONE_TIME`（1度のみ表示、タイマーなし） |
| date | String | いいえ | **[DATE]** 目標日 `YYYY-MM-DD` — enabled=true かつ deadline_type=DATE のとき必須 |
| time | String | いいえ | **[DATE]** 目標時刻 `HH:mm` |
| duration_days | Integer | いいえ | **[DURATION]** フォーム表示からの日数 — deadline_type=DURATION のとき必須 |
| duration_mode | String | いいえ | **[DURATION]** `OFFSET`（N日 + H時間 M分後に終了 — duration_hours/minutes）/ `CLOCK`（最終日の時刻で終了 — duration_end_time）。デフォルト OFFSET |
| duration_hours | Integer | いいえ | **[DURATION/OFFSET]** 追加の時間 0–23 |
| duration_minutes | Integer | いいえ | **[DURATION/OFFSET]** 追加の分 0–59 |
| duration_end_time | String | いいえ | **[DURATION/CLOCK]** 最終日の終了時刻 `HH:mm` |
| expired_message | String | いいえ | 期限切れ時のメッセージ — 指定する場合は**空不可**、**20000文字以内**（#43473） |
| expired_display | String | いいえ | `TEXT`（デフォルト）/ `URL` |
| expired_url | String | いいえ | 期限切れ時の遷移先URL（expired_display=URL）— 有効な `http://`/`https://` URL、255文字以内（#43474） |
| timer_label | String | いいえ | **[show_timer=true]** タイマー文言（例: 終了まであと） |
| pin_top | Boolean | いいえ | **[show_timer=true]** `true`（デフォルト）= タイマーをページ上部に固定 |
| precision | String | いいえ | **[show_timer=true]** 精度: `CENTISECOND`（0.01秒）/ `SECOND` / `MINUTE`。デフォルト CENTISECOND |
| text_color | String | いいえ | **[show_timer=true]** タイマー文字色 `#RRGGBB` |
| bg_color | String | いいえ | **[show_timer=true]** タイマー背景色 `#RRGGBB` |

**`show_duration` オブジェクト:**（回答時間表示 — #43461 で再追加。ウェブ: `show_duration=1` ⇔ `option_show_timer=2`）
| 名前 | 型 | 必須 | 説明 |
|--------------|---------|------|------|
| enabled | Boolean | はい | `true` = フォーム上にカウントダウンタイマーを表示（`option_show_timer=2`）— カウントダウンが**有効**（DB または同じ item）かつ deadline_type が `ONE_TIME` **以外**であること; `false` = タイマー非表示（`option_show_timer` 2 → 1）、表示期限は維持 |
| display_text | String | いいえ | タイマー文言（例: 終了まであと）— **enabled=true のとき必須、50文字以内**。`countdown.timer_label` と同じ `title_timer` カラム — 両方指定して値が異なるとエラー |

> 同じ item の `countdown.show_timer` と `show_duration.enabled` が矛盾するとエラー。`get_form_detail` は `show_duration.enabled` = (`option_show_timer == 2`) を返す。

```json
{
  "type": "UPDATE_SETTINGS",
  "line_display_name": "満足度アンケート",
  "reply_limit": { "enabled": true, "max_per_friend": 1, "over_display": "TEXT",
                   "message": "既にご回答いただいています。" },
  "not_public": { "display": "URL", "redirect_url": "https://example.com/closed" },
  "confirm_page": true,
  "after_submit": { "mode": "SHOW_PAGE", "message": "ご回答ありがとうございました。" },
  "countdown": { "enabled": true, "show_timer": true, "deadline_type": "DATE",
                 "date": "2026-10-31", "time": "23:59", "expired_message": "受付は終了しました。",
                 "timer_label": "終了まであと", "pin_top": true, "precision": "SECOND",
                 "text_color": "#FFFFFF", "bg_color": "#08BF5A" }
}
```

フォームを別のフォルダへ移動（#46753）— `folder_id` は `list_folders type=form` から取得、`0` = 未分類へ戻す:

```json
{ "type": "UPDATE_SETTINGS", "folder_id": 12 }
```

---

### フィールドオブジェクト

各フィールドは共通フィールド `field_type` で種類を示し、種類ごとの固有フィールドを持ちます。ウェブの
項目を追加モーダルと同じ3グループ:

**グループ1 — 基本項目:**
| field_type | ウェブ | DB (type/name/typeoption) |
|---|---|---|
| `TEXT` | 短文回答 | text / text_8 / text |
| `TEXTAREA` | 長文回答 | text / text_8 / textarea |
| `DATE` | 日付・時刻 | date_time / date_time / '' |
| `SELECT` | 単一選択 | select / select2_5 / radio\|select |
| `CHECKBOX` | 複数選択 | select / select2_5 / checkbox |
| `FILE_UPLOAD` | ファイルアップロード | friend_info_file / friend_info_file |
| `DIAGNOSTIC` | 診断コンテンツ | diagnostic_content / diagnostic_content / radio\|checkbox |
| `REMINDER` | リマインド | reminder / reminder |
| `POLICY` | 規約の同意 | policy / policy |

**グループ2 — よく使われる項目（プリセット、友だち情報システム項目に自動連携）:**
| field_type | ウェブ（項目種類） | ウェブのデフォルト質問文（`label` の目安） | DB | 固定 friend_info_id |
|---|---|---|---|---|
| `NAME` | 名前 | お名前を入力してください | text_new / text_new / name | -1（表示名） |
| `EMAIL` | メールアドレス | メールアドレスを入力してください | text_new / text_new / email | -3（メール） |
| `ADDRESS` | 国内住所 | 住所を入力して下さい | address / address | 固定なし: デフォルト **記録しない**; `link_friend_info=true` = 記録する → -11（国内住所）（#46569） |
| `BIRTHDAY` | 生年月日 | 生年月日をご入力ください | date_time / date_time / birthday | -4（生年月日） |
| `PHONE` | 電話番号 | 電話番号を入力してください | text_new / text_new / phone_number | -2（電話番号） |
| `GENDER` | 性別 | 性別を選択してください | select / gender / radio\|select | 固定なし: デフォルトは 記録しない; `record_mode=friend_info` + 既存または自動生成の友だち情報（SELECT と同じ）（#46500） |

> プリセットの `label` は回答者に**表示される質問文**であり、項目種類名ではない: `label="名前"` を送るとフォームには「名前」とそのまま表示される。ウェブはプリセット追加時に「デフォルト質問文」列の文を入れる — MCP は自動で入れない（label は必須）ので、その文か任意の質問文を送ること（#46499）。

**グループ3 — 装飾（質問ではない）:**
| field_type | ウェブ | DB |
|---|---|---|
| `HEADING` | 見出し | description_1 / description_1 / description |
| `TEXT_BLOCK` | テキスト | text_new / text_new / text |
| `IMAGE` | 画像 | upload_file / upload_file |
| `VIDEO` | 動画埋め込み | video / video |
| `DIVIDER` | 区切り線 | line / line |
| `CUSTOM_HTML` | カスタムHTML | custom_html / custom_html |

#### 共通フィールド（グループ1・2の質問に適用; `css_*` パラメータは 見出し（HEADING）と 区切り線（DIVIDER）にも適用）

| 名前 | 型 | 必須 | 説明 |
|-------------|---------|------|------|
| field_type | String | はい | 種類（上記 enum） |
| label | String | はい | **質問文** — 回答者に表示される質問（項目種類名ではない。プリセットはグループ2の表「ウェブのデフォルト質問文」参照）、**50文字以内**、グループ1・2の全質問で必須（装飾グループは種類ごとの規定を参照） |
| help | String | いいえ | **補足** — 質問の下の補足テキスト、**200文字以内** |
| placeholder | String | いいえ | プレースホルダー、**50文字以内** — TEXT/TEXTAREA/NAME/EMAIL/PHONE のみ |
| required | Boolean | いいえ | **必須/任意** — 回答必須かどうか。デフォルト `true`（ウェブの新規追加時と同じ）。装飾項目（HEADING/TEXT_BLOCK/IMAGE/VIDEO/DIVIDER/CUSTOM_HTML）に `required=true` ⇒ **エラー**（無視されなくなった、#46372）。未指定 ⇒ `true`。**JSON の `true`/`false` のみ受け付ける**: `null`、数値（`1`、`123456`）、文字列（`"true"`）⇒ **エラー** `items[i].field.required must be true or false …`（#46479）。update_form_survey の他の Boolean パラメータも true/false のみ（null = 未指定） |
| css_question_class | String | いいえ | **CSSクラス指定・質問文** — この項目の質問文に適用する CSS クラス（質問 + HEADING） |
| css_help_class | String | いいえ | **CSSクラス指定・質問文補足** — この項目の補足に適用する CSS クラス（質問 + HEADING） |
| css_options_class | String | いいえ | **CSSクラス指定** 第3スロット（種類別）: 選択肢（SELECT/CHECKBOX/GENDER/DIAGNOSTIC）、住所入力欄（ADDRESS）、区切り線（DIVIDER） |
| prefill_friend_info | Boolean | いいえ | **すでに情報が登録されている場合、初めから入力された状態にする** — デフォルト true。CHECKBOX/REMINDER/POLICY はウェブにこの設定が無い: 常に false で保存、get_form_detail は返さない、`true` を指定 ⇒ エラー（#46372）。**FILE_UPLOAD（ファイル）は常に false で保存**（ON の旧項目も UPDATE_FIELD で false になる）、get_form_detail は返さない、`true` を指定 ⇒ エラー `... is always off for FILE_UPLOAD`（#46832） |

> ADD_FIELD: 未指定の CSSクラスは、ウェブでアイテム追加時と同じくフォームの **CSS・JS設定** から取得 — 短文/長文回答、日付・時刻、単一/複数選択、
> 診断、国内住所（質問文/補足 + 表示方法 radio/dropdown/checkbox に応じた選択肢クラス）、見出し（タイトル/サブタイトル）、区切り線。
> プリセット 名前/メール/電話/生年月日/性別、ファイル、リマインド、規約、テキスト/画像/動画/HTML は対象外（ウェブと同じ）（#46372）。

#### 種類別詳細 — 基本項目

**`TEXT`（短文回答）/ `TEXTAREA`（長文回答）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| input_restriction | String | いいえ | **入力制限** — `TEXT` のみ（TEXTAREA は不可）: `email` / `tel` / `kana` / `numeric` / `date_format`。省略 = 制限なし。`tel` → 0 から始まる 10〜11桁の数字（公開フォームと同じ、#46372） |
| link_friend_info | Boolean | いいえ | **友だち情報に回答を記録（自動生成）** — true = この質問から友だち情報項目を自動作成。デフォルト false |
| friend_info_id | Long | いいえ | **既存**の友だち情報項目に記録: -1（表示名）/ -2（電話）/ -3（メール）または記述タイプの正のID（list_friend_info_fields より）。link_friend_info と排他 |

**`DATE`（日付・時刻）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| default_date_type | Integer | いいえ | **デフォルト日付**: `1` = 当日（デフォルト）、`2` = 指定日（default_date と併用）、`0` = 未入力 |
| default_date | String | いいえ | 指定日 `YYYY-MM-DD` — default_date_type=2 のとき使用 |
| record_time | Boolean | いいえ | **時間の記録** — true = 日付に加えて時刻（HH:mm）も記録。デフォルト false。**true にすると下記の友だち情報への記録は利用不可**（ウェブでは 友だち情報に回答を記録 ブロックが非表示 — 日付+時刻の値は日付タイプの友だち情報項目に保存できないため） |
| link_friend_info | Boolean | いいえ | **友だち情報に回答を記録（自動生成）** — true = この質問から日時タイプの友だち情報項目を新規自動作成し、回答をそこに保存。record_time=false のときのみ。デフォルト false。friend_info_id と排他 |
| friend_info_id | Long | いいえ | **既存**の友だち情報項目に回答を保存。record_time=false のときのみ。有効な値（ウェブのドロップダウン準拠）: `-5` = システム項目**生年月日** — 注意: コードは -5（BIRTHDAY プリセットの -4 とは別）; または、ユーザー作成の**日時タイプ**友だち情報項目の**正のID**（list_friend_info_fields から取得 — 他タイプの項目は選択不可）。link_friend_info と排他 |

**`SELECT`（単一選択）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| display | String | いいえ | **表示方法**: `radio`（ラジオボタン、デフォルト）/ `dropdown`（ドロップダウン） |
| options | Array | はい | 選択肢の配列、**最大100個**、各要素 `{label}` — label 必須、**重複不可**。`record_mode=tags` のときは各要素 `{label, tag_id}` |
| record_mode | String | いいえ | **回答情報の連携**: `none`（デフォルト）/ `tags`（各選択肢にボットの**既存タグ**を連携 — ウェブの 連携するタグ: `label` = 表示する選択肢、`tag_id` **必須** = `list_tags` で取得したタグID（無ければ先に `create_tag` で作成）。**タグは自動作成しない。** `tag_id` なし ⇒ エラー `options[j].tag_id is required with record_mode=tags (タグを選択してください。)`; 他ボットのタグ・削除済み・存在しない ⇒ エラー `options tag_id(s) [...] are not tags of this bot`、何も書き込まない。サーバーはウェブと同じくタグ名を `value` に保存; get_form_detail は各選択肢の `tag_id` を返す — そのまま送り返しても変更なし。#46830）/ `friend_info`（友だち情報に記録）。tags 以外のモード（または他の種類）で `tag_id` を送る ⇒ エラー |
| link_friend_info / friend_info_id | | いいえ | record_mode=friend_info のとき: 自動生成または既存項目を選択 — **friend_info_id は種別一致が必須**（SELECT → **select または 記述(text) 種別**; 種別不一致・未存在・他ボットはエラー）。ウェブで保存した後も、`in_tag_and_friend=1` + friend_info_id なら get_form_detail は連携済みとして返す（回答処理が友だち情報に記録する条件と同じ — #46372） |
| auto_add_other | Boolean | いいえ | **その他自動追加** — 自由入力の「その他」選択肢を自動追加。record_mode=none のときのみ。ウェブのデフォルト true |

**`CHECKBOX`（複数選択）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| options | Array | はい | 最大**100**個の `{label}`、label 必須・重複不可 |
| selection_limit | Object | いいえ | **選択数の制限** `{from, to}` — 最小/最大選択数、制約 `0 <= from < to`; `from`/`to` は**整数**（`2.0` は可; `1.5` ⇒ エラー "items[i].field.selection_limit.from must be an integer (got 1.5)."、#46372） |
| record_mode | String | いいえ | `none` / `tags` のみ（`tags`: 各要素 `{label, tag_id}`、`tag_id` は SELECT と同じくボットの既存タグが必須 — タグは自動作成しない、#46830）。**friend_info 非対応**（複数選択は1つの項目にマッピング不可）。auto_add_other なし |

**`FILE_UPLOAD`（ファイルアップロード）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| file_type | Integer | いいえ | **ファイルの指定**: `1` = 画像（≤10MB、デフォルト）、`2` = 動画（≤200MB、.mov）、`3` = 音声、`4` = PDF（≤50MB）、`5` = 指定無し |
| link_friend_info / friend_info_id | | いいえ | **file_type = 1（画像）または 4（PDF）のときのみ** |

> ファイル には「初めから入力された状態にする」が無い: 常に `is_display_info_friend=0` で保存、`prefill_friend_info=true` は受け付けない（#46832）。

**`DIAGNOSTIC`（診断コンテンツ）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| display | String | いいえ | `radio`（単一選択、デフォルト）/ `checkbox`（複数選択） |
| options | Array | はい | 最大**100**個の `{label, point}` — `point`（整数、負も可）は選択時の加算ポイント、各選択肢に必須 |
| link_friend_info / friend_info_id | | いいえ | **display=radio のときのみ**（選択タイプ項目）、ウェブと同じく **radio では必須** — friend_info_id も link_friend_info=true も無い radio ⇒ エラー「友だち情報を選択してください。」（ADD・UPDATE とも、#46372）。UPDATE で現在の連携を維持するには get_form_detail の `friend_info_id` を送るか、`link_friend_info=true`（質問の自動生成の友だち情報を更新、新規作成なし、選択肢 id 維持）を送る（#46372）。checkbox は連携不可。分岐を設定している質問は checkbox に変更不可（「この項目は分岐が設定されていますので、変更できません。」、#46372） |

> 診断結果のポイント範囲設定（from_point〜to_point → メッセージ/アクション）はアイテム種類 `UPDATE_DIAGNOSTIC` で行う。

**`REMINDER`（リマインド）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| options | Array | はい | 最大**100**個の `{label, end_date, end_time}` — 各要素が1つのリマインド枠: label 必須; `end_date`（YYYY-MM-DD、当日以降）+ `end_time`（HH:mm）= 締切日時。**保存後の日時変更はできません** |

> リマインドメッセージの内容はアイテム種類 `UPDATE_MESSAGE_ACTION`（`reminders`）で設定する。

**`POLICY`（規約の同意）:** *(必須/任意トグルなし — 同意しないと送信不可)*
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| label | String | はい | **案内文**（表示タイトル）、**50文字以内**。ウェブのデフォルト: ご利用規約 |
| terms | String | はい | **規約** — 規約本文、**20,000文字以内** |
| checkbox_text | String | はい | **チェックボックスの案内文**、**50文字以内**。ウェブのデフォルト: 規約に同意します |

#### 種類別詳細 — よく使われる項目（プリセット）

NAME / EMAIL / PHONE / BIRTHDAY は友だち情報システム項目に自動連携（グループ2の表参照）—
**link_friend_info=true / friend_info_id は指定しない**。ADDRESS はデフォルト 記録しない、`link_friend_info=true` = 記録する → 国内住所（-11）（ADDRESS の行を参照）。GENDER は SELECT と同じ連携（GENDER の行を参照）。共通フィールド: label（≤50）、help（≤200）、required。

| field_type | 固有フィールド | 備考 |
|---|---|---|
| `NAME` | placeholder（≤50）、input_restriction | 常にシステム表示名（-1）に記録 |
| `EMAIL` | placeholder（≤50） | メール形式を検証; -3 に記録 |
| `PHONE` | placeholder（≤50） | 0 から始まる 10〜11桁の数字を検証（公開フォームと同じ、#46372）; -2 に記録 |
| `BIRTHDAY` | default_date_type / default_date | DATE と同様だが日付のみ（時刻なし）; -4 に記録 |
| `ADDRESS` | address_placeholders（object、任意） | 5つのサブ欄: zip_code / province / district / township / building — 各欄の placeholder のみ編集可; building は常に任意、他4欄はフィールドの `required` に従う。`link_friend_info` 省略または `false` = **記録しない**（友だち情報に記録しない: is_link_friend_info=0、friend_info_id=0）— ウェブとは異なる（ウェブは新しい 住所 の質問を 記録する で作成）; `link_friend_info=true` = **記録する** → 国内住所 に記録（is_link_friend_info=1、friend_info_id=-11）。`friend_info_id` は ADDRESS の連携を決めない（現在の連携と異なる負の id ⇒ エラー、ADD_FIELD で `link_friend_info=true` と同時指定 ⇒ 排他エラー）。記録する の質問の UPDATE_FIELD: 連携を送らない、または `true` / `-11` を送り返す ⇒ 記録する を維持、`false` ⇒ 記録しない（UPDATE_FIELD の連携の注記を参照）（#46569、#46831） |
| `GENDER` | display（radio\|dropdown）、options（デフォルト 男性/女性; `options: []` を送る ⇒ SELECT と同じくエラー、#46751）、record_mode（`none`\|`friend_info`）、friend_info_id / link_friend_info、auto_add_other | ウェブと同じく友だち情報への**連携は必須ではない**（#46500、#46568）: デフォルト `record_mode=none` = 記録しない。`record_mode=friend_info` には `friend_info_id`（ボットの**既存**の友だち情報、記述 または 選択肢 タイプ — SELECT と同じウェブのドロップダウン; 選択肢 タイプは選択肢がその項目に固定: **`options` 省略 ⇒ ウェブと同じくその友だち情報の選択肢をそのまま使用**、`options` を送る場合は各選択肢がその項目の選択肢であること、選択肢のない 選択肢 タイプ ⇒ エラー; 記述 タイプで `options` 省略 ⇒ 男性/女性; 種別違い・他ボット・負の id ⇒ エラー）または `link_friend_info=true`（性別 の友だち情報を自動生成）が必要、どちらもない ⇒ 「友だち情報を選択してください。」。`auto_add_other` は none のときのみ。`tags` ⇒ エラー。UPDATE で get_form_detail の連携を送り返すと保存済みの種別を維持 |

#### 種類別詳細 — 装飾（質問ではない）

このグループには required/help/placeholder は基本なし（個別記載を除く）、友だち情報連携なし。`required=true` ⇒ エラー（#46372）。

**`HEADING`（見出し）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| label | String | はい | 見出しテキスト、**50文字以内** |
| sub_text | String | いいえ | 見出しの下の補足テキスト、**200文字以内** |
| pattern | Integer | いいえ | デザイン `1`/`2`/`3`（デフォルト 1） |
| text_color | String | いいえ | 文字色 `#RRGGBB`（デフォルト #FFFFFF） |
| bg_color | String | いいえ | 背景色（pattern 1）/ 線色（pattern 2,3）`#RRGGBB`（デフォルトは共通デザイン設定に従う — 新規フォーム: #5799DB） |
| font_weight | Integer | いいえ | `600`（太い、デフォルト）/ `300`（細い） |
| font_size | Integer | いいえ | `24`（大、デフォルト）/ `20`（中）/ `16`（小） |
| text_align | String | いいえ | `left` / `center`（デフォルト）/ `right` |

**`TEXT_BLOCK`（テキスト）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| content | String | はい | 自由テキスト/HTML（ウェブはリッチテキストエディタ）— 文字数制限なし |

**`IMAGE`（画像）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| image_url | String | はい | 画像URL — `get_file_params` の `download_url` を使用。ウェブの制限: png/jpg ≤ **10MB**、≤10000px（サーバー側で最大2048pxにリサイズ）。ヘッダー画像と同じチェック（**制限一覧 — 画像** を参照、#46372） |
| is_full_width | Boolean | いいえ | 画面の横幅いっぱいに表示。デフォルト false |

**`VIDEO`（動画埋め込み）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| video_url | String | はい | **YouTube・Vimeo の URL のみ対応**（埋め込み用 iframe コードは非対応） |
| is_full_width | Boolean | いいえ | 画面の横幅いっぱいに表示。デフォルト false |

**`DIVIDER`（区切り線）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| pattern | Integer | いいえ | 線のデザイン `1`/`2`/`3`（デフォルト 1） |
| color | String | いいえ | カラー `#RRGGBB`（デフォルトは共通デザイン設定に従う — 新規フォーム: #5799DB） |
| width | Integer | いいえ | 線の長さ: `350`（長い、デフォルト）/ `250`（普通）/ `150`（短い） |

**`CUSTOM_HTML`（カスタムHTML）:**
| 名前 | 型 | 必須 | 説明 |
|---|---|---|---|
| label | String | はい | タイトル、**50文字以内** |
| html | String | はい | 自由な HTML/CSS コード — **20,000文字以内**（#46834）、公開フォームにそのまま出力 |

---

### field_type ごとの完全サンプル

各サンプルは `items` 配列内の `ADD_FIELD` 要素（`UPDATE_FIELD` の場合は `field` の横に `field_id` を追加するだけ）。

**基本項目:**

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "TEXT", "label": "会社名を入力してください", "help": "正式名称でご記入ください",
    "placeholder": "株式会社〇〇", "required": true,
    "link_friend_info": true } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "TEXT", "label": "フリガナ", "required": true,
    "input_restriction": "kana",
    "friend_info_id": 120 } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "TEXTAREA", "label": "ご意見・ご要望", "help": "自由にご記入ください",
    "placeholder": "こちらに入力", "required": false } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "DATE", "label": "ご来店希望日時", "required": true,
    "default_date_type": 0, "record_time": true } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "DATE", "label": "お申し込み日", "required": false,
    "default_date_type": 1,
    "friend_info_id": 130 } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "SELECT", "label": "ご興味のある商品は？", "required": true,
    "display": "radio", "record_mode": "tags",
    "options": [ { "label": "新商品", "tag_id": 1201 }, { "label": "キャンペーン", "tag_id": 1202 } ] } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "SELECT", "label": "どこで知りましたか？", "required": false,
    "display": "dropdown", "record_mode": "none", "auto_add_other": true,
    "options": [ { "label": "SNS" }, { "label": "友人の紹介" }, { "label": "検索" } ] } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "CHECKBOX", "label": "興味のあるジャンルを選んでください（2〜3個）", "required": true,
    "selection_limit": { "from": 2, "to": 3 }, "record_mode": "none",
    "options": [ { "label": "美容" }, { "label": "健康" }, { "label": "グルメ" }, { "label": "旅行" } ] } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "FILE_UPLOAD", "label": "身分証明書をアップロードしてください", "required": true,
    "file_type": 1, "link_friend_info": true } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "DIAGNOSTIC", "label": "朝食は毎日食べますか？", "required": true, "display": "radio",
    "options": [
      { "label": "毎日食べる", "point": 10 },
      { "label": "時々食べる", "point": 5 },
      { "label": "食べない", "point": 0 } ] } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "REMINDER", "label": "説明会の回をお選びください", "required": true,
    "options": [
      { "label": "第1回（10/15 14:00）", "end_date": "2026-10-14", "end_time": "18:00" },
      { "label": "第2回（10/22 14:00）", "end_date": "2026-10-21", "end_time": "18:00" } ] } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "POLICY", "label": "ご利用規約",
    "terms": "第1条（目的）本規約は…",
    "checkbox_text": "規約に同意します" } }
```

**よく使われる項目（プリセット）:**

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "NAME", "label": "お名前を入力してください", "required": true, "placeholder": "山田 太郎" } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "EMAIL", "label": "メールアドレスを入力してください", "required": true,
    "placeholder": "example@mail.com" } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "PHONE", "label": "電話番号を入力してください", "required": true, "placeholder": "09012345678" } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "BIRTHDAY", "label": "生年月日をご入力ください", "required": true, "default_date_type": 0 } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "ADDRESS", "label": "住所を入力して下さい", "required": true,
    "link_friend_info": true,
    "address_placeholders": {
      "zip_code": "1000001", "province": "東京都", "district": "千代田区",
      "township": "千代田1-1", "building": "〇〇ビル101" } } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "GENDER", "label": "性別を選択してください", "required": true,
    "display": "radio" } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "GENDER", "label": "性別を選択してください", "required": true,
    "record_mode": "friend_info", "friend_info_id": 140 } }
```
> 140 はボットの既存の 選択肢 タイプの友だち情報（例: 選択肢 男 / 女）: `options` を省略すると、ウェブと同じくその選択肢 男 / 女 をそのまま使用。記述 タイプ ⇒ デフォルト 男性/女性。

**装飾:**

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "HEADING", "label": "お客様情報", "sub_text": "以下の項目をご入力ください",
    "pattern": 1, "text_color": "#FFFFFF", "bg_color": "#5799DB",
    "font_weight": 600, "font_size": 24, "text_align": "center" } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "TEXT_BLOCK",
    "content": "<p>キャンペーン期間: <b>10月1日〜10月31日</b></p>" } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "IMAGE",
    "image_url": "https://media.example.com/upload/form/banner.png", "is_full_width": true } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "VIDEO",
    "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "is_full_width": false } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "DIVIDER", "pattern": 1, "color": "#08BF5A", "width": 350 } }
```

```json
{ "type": "ADD_FIELD", "field": {
    "field_type": "CUSTOM_HTML", "label": "アクセスマップ",
    "html": "<div class=\"map\"><iframe src=\"https://maps.example.com/embed\"></iframe></div>" } }
```

### 完全なフロー例 — 分岐フォームの構築（2回の呼び出し）

`ADD_PAGE` は新しい `page_id` をレスポンスで返すため、新ページを分岐先に指定するには **2回目の呼び出し** が必要
（または `get_form_detail` で page_id を取得）。

**呼び出し1** — ページ1の構築 + ページ2の作成:

```json
{
  "tool_name": "update_form_survey",
  "params": {
    "bot_id": "mj3Kzx",
    "form_id": 3050,
    "items": [
      { "type": "HEADER_IMAGE", "image_url": "https://media.example.com/upload/form/header.png" },
      { "type": "ADD_FIELD", "field": {
          "field_type": "SELECT", "label": "当日の参加方法をお選びください", "required": true,
          "display": "radio", "record_mode": "none", "auto_add_other": false,
          "options": [ { "label": "会場参加" }, { "label": "オンライン参加" } ] } },
      { "type": "UPDATE_BUTTON", "button_name": "次へ" },
      { "type": "ADD_PAGE", "page_name": "会場案内" }
    ]
  }
}
```

**呼び出し2** — （ページ1 = 301、新ページ = 302、SELECT質問 = 5001 と仮定）ページ2に項目追加 + 分岐設定:

```json
{
  "tool_name": "update_form_survey",
  "params": {
    "bot_id": "mj3Kzx",
    "form_id": 3050,
    "items": [
      { "type": "ADD_FIELD", "page_id": 302, "field": {
          "field_type": "TEXT", "label": "同伴者のお名前", "required": false } },
      { "type": "UPDATE_BUTTON", "page_id": 302, "button_name": "回答する" },
      { "type": "SET_NEXT_PAGE", "page_id": 301, "mode": "BRANCH", "field_id": 5001,
        "branches": [
          { "option_label": "会場参加", "next_page_id": 302 },
          { "option_label": "オンライン参加", "next_page_id": 0 } ] },
      { "type": "SET_NEXT_PAGE", "page_id": 302, "mode": "END" }
    ]
  }
}
```

---

### 制限一覧（ウェブ準拠）

| 項目 | 制限 |
|---|---|
| 管理名（name）/ フォーム名（title、`line_display_name`） | ≤ 50 / ≤ 20文字 |
| LINEトーク画面表示 タイトル（`line_talk_title`）/ 説明（`line_talk_description`） | ≤ 20 / ≤ 50文字 |
| 質問文 / label / 案内文 | ≤ 50文字、必須 |
| 補足（help） | ≤ 200文字 |
| プレースホルダー | ≤ 50文字 |
| 選択式質問の選択肢数 | ≤ 100個、label 重複不可 |
| チェックボックス 選択数制限 | 0 ≤ from < to、整数 |
| 規約（POLICY terms）/ カスタムHTML（html） | ≤ 20,000文字 |
| 回答時メッセージ（`reply_message`）/ リマインドステップの内容 / 診断のポイント範囲メッセージ | ≤ 5,000文字 |
| 回答後ページのメッセージ（`after_submit.message`）/ カウントダウン期限切れ時のテキスト（`expired_message`） | ≤ 20,000文字 |
| 回答制限 / 回答数の上限 / 非公開時の表示 のメッセージ | ≤ 50文字、空は不可 |
| カスタム CSS / JS（`UPDATE_DESIGN css.custom_css` / `custom_js`） | ≤ 20,000文字 |
| 遷移先 URL（`redirect_url` / `expired_url`、http/https） | ≤ 255文字 |
| フォームあたりのリマインドステップ | ≤ 50（リマインドステップはフォーム全体で共通 — `reminders` は1ブロックのみ受け付ける; REMINDER 質問ごとではない） |
| ポイント範囲（UPDATE_DIAGNOSTIC） | ≤ 1000 |
| ページあたりのフィールド数 | ≤ 500 |
| 画像（IMAGE / HEADER_IMAGE / 共通ヘッダー） | URL のパスに拡張子がある場合は png/jpg/jpeg のみ（大文字小文字不問）— それ以外（gif, svg, webp…）は MCP が「ファイルの形式が正しくありません。」で拒否; 拡張子なしの URL ⇒ サーバーがファイル内容をチェック。サーバーはウェブと同じ順でチェック: 形式（内容で PNG/JPEG のみ）→ >10MB → 破損画像 → >10000px; IMAGE もヘッダー画像と同じチェック（#46372）。差し替え/削除しても旧ファイルは削除しない（ウェブと同じ） |
| 回答者のファイルアップロード | 画像 10MB / 動画 200MB（.mov）/ PDF 50MB |
| フォームあたりのページ数 | ≤ 50 |
| ページ名 | ≤ 10文字、重複不可（管理名と同じルール、#46372） |
| ボタンテキスト（button_name） | ≤ 30文字、必須 |
| フォーム数（フリープラン） | ≤ 3（サーバーが拒否:「現在のプランは利用できない機能です。アップグレードが必要になります。」、#46372） |

### 分岐タイプへの適用

本ドキュメントは両フォームタイプに共通で適用されます:

- **シンプルタイプ（form_type=1）**: 1ページのフォーム — すべてのアイテムは先頭ページを対象とし、`page_id` 不要。
- **分岐タイプ（form_type=2）**: 複数ページのフォーム — `page_id`（`get_form_detail` pages[].page_id より）で
  対象ページを指定。固有の制約:
  - 先頭ページ（スタートページ）は**削除不可**; 1フォーム最大**50ページ**。
  - ページの分岐の基準にできる質問は**必須の SELECT（単一選択）または GENDER（性別）、radio/dropdown 表示** または
    **必須の DIAGNOSTIC（radio 表示）**。
    CHECKBOX（および checkbox 表示の DIAGNOSTIC）は分岐の基準にできない。
  - 分岐の基準になっている項目は**必須設定を変更できず**、display を checkbox に変更できない;
    その項目は `REMOVE_FIELD` できない（#43472）— 先に `SET_NEXT_PAGE` で分岐を変更する。
  - ページ管理は `ADD_PAGE` / `RENAME_PAGE` / `SET_START_PAGE` / `REMOVE_PAGE`、分岐フロー（各ページ後の遷移先）の設定は
    `SET_NEXT_PAGE`（mode END / PAGE / BRANCH）で行う。
