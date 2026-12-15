# 02 — Docs JP (追記案 2026/11/23) ↔ spec-features/admin: mâu thuẫn

> Report cho Leader đọc. Không gửi đi đâu.
> **Docs JP** = `spec-features/api-public/docs/L_Message（エルメ）API_Webhook_リファレンス_株式会社ミショナ.html` — 「L Message（エルメ）API/Webhook リファレンス」, bản **現行仕様への追記案・変更点表示版（2026/11/23）**. Chỉ xét **nội dung sau khi sửa**. `L<n>` = số dòng trong file HTML JP.
> **Nguồn đối chiếu: chỉ `spec-features/admin/**`** — spec web từng tính năng (reverse-engineer từ code, **không phải oracle**: rule chỉ có ở spec ghi "cần kiểm chéo"). **Không** dùng hợp đồng `api-public/public-api-spec.md` (1.2.0), `webhook/forward-contract-spec.md` / HTML 1.0.0, catalog, kho TC, quy tắc Leader làm căn cứ mâu thuẫn. Rule admin không nói → "Spec admin không nói". Rule API thuần (rate limit, phân trang, header, mã lỗi chung, idempotency) không có ở admin → gộp 1 dòng ở Phụ lục A.
> Không tự chọn bên: mỗi điểm có 2 cột (A) / (B). Bằng chứng chạy thật: cột `Live prd 22/11` (chạy theo docs VN — [../v1.3.0_2026-11-22/03-live-verify-prd.md](../v1.3.0_2026-11-22/03-live-verify-prd.md)) và `Live 24/11` (chạy theo docs JP — [03-live-verify-prd.md](03-live-verify-prd.md)).
> **Bản 24/11 (làm lại)**: bản trước so phần API với `public-api-spec.md` 1.2.0 và một số dòng dựa catalog / kho / quy tắc Leader / forward-contract. Đã đối chiếu lại toàn bộ với `spec-features/admin`, đánh lại ID — bảng ID cũ → mới ở §3.
> Cột `Quyết định Leader` để trống cho Leader ghi.

## 0. Tóm tắt

| Phần | Số điểm | `[BLOCKER]` | `[MAJOR]` | `[MINOR]` | `[NIT]` |
|---|---|---|---|---|---|
| API (§1–§6, §8) — §1 | 25 | 1 | 6 | 15 | 3 |
| Webhook転送 (§7 + ý Webhook ở §1, §8) — §2 | 25 | 2 | 8 | 12 | 3 |
| **Tổng** | **50** | **3** | **14** | **27** | **6** |

| Điểm nặng nhất | Nội dung |
|---|---|
| **JW-1** `[BLOCKER]` | JP 追記案 nói kênh **LINE公式アカウントデータ転送** có gửi `X-Lme-Signature` (L2130 · L2183 · L2344). Spec admin `webhook-relay/feature-spec.md` §1.2 L50 / BR-44: kênh LINE **không ký**. Bên nhận làm theo L2344 sẽ từ chối 100% request kênh LINE → mất toàn bộ event. Chạy thật 24/11 chưa kiểm được header kênh LINE (Apps Script không đọc header) |
| **JW-2** `[BLOCKER]` | JP L2210 và spec admin (`webhook-relay` §2.8.2 L377, job-spec R-23 L698) đều nói thao tác tag / friend_info qua Public API `/do_action` được forward. **Chạy thật 24/11: 0 / 10 bước được forward** (tag do 「タグ追加時アクション」 gắn thì có forward) → sai ở cả docs JP lẫn spec admin |
| **JS-1** `[BLOCKER]` | L1959 `value` TEXT 「任意の文字列」. Spec admin: `friend_information_value.value` `varchar(500)` (`friend-information/db/db-mapping.md` L93), システム表示名 `max:20`, `email varchar(100)`, `phone_number varchar(15)`. Chạy thật: > 500 ký tự → 200 nhưng không lưu (con số max:20 / varchar(100) của spec lệch thực tế 128 / 255 → cần kiểm chéo) |
| JW-3 · JW-4 · JW-5 · JW-6 | Mỗi kênh 1 secret riêng (admin: 1 secret / bot) · chữ ký LME không chứng minh event đến từ LINE (LME không kiểm `X-Line-Signature`) · `X-Lme-Delivery-Id` có thể đổi khi job khởi động lại · `X-Lme-Timestamp` là giờ gửi, không dùng sắp thứ tự được |
| JS-2 · JS-3 · JS-4 · JS-5 | `/conversations` có hội thoại nhóm (`chat-11`) · giới hạn 10 lần start / giờ: spec job chỉ cảnh báo · `unblock` friend đang chặn OA: web giữ `is_blocked=1` · tag 1度のみ gỡ rồi gắn lại qua API thì action chạy lại (khác web) |

## 1. Phần API (§1–§6, §8)

| ID | Mức | Mục | Chỗ A — JP | Chỗ B — spec | Mâu thuẫn là gì | Live prd 22/11 | (A) JP đúng → spec cần update | (B) spec đúng → sửa JP | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| JS-1 | `[BLOCKER]` | §6.1 friend_info `value` TEXT | **L1959** 6.1 Input `value`: 「TEXT は任意の文字列」 (cũng L2104) | `friend-information/db/db-mapping.md` **L93** `value` varchar(500) · **L250 – L252** `view_name` varchar(128), `phone_number` varchar(15), `email` varchar(100) · `friend-list/feature-spec.md` **L537** + `detail-friend/feature-spec.md` **L523**: システム表示名 `max:20` | Docs cho ghi chuỗi dài tuỳ ý; DB / web giới hạn độ dài từng field (cần kiểm chéo: `max:20` và email 100 lệch live) | F-04: vượt cột → 200 nhưng không ghi; thực tế TEXT 500, -1 128, -3 255 | Mở rộng cột / bỏ giới hạn → spec `friend-information/db` và `friend-list` cập nhật | JP ghi giới hạn từng field + server trả 422 khi vượt |  |
| JS-2 | `[MAJOR]` | §5.3 `/conversations` | **L1591**: 「LOAの1対1チャットにおけるカンバセーション一覧」 · **L1621**: `lmessage_friend_id` 「/friends/detail、/do_action で使用します」 | `chat-11/feature-spec.md` **L119 – L120**: danh sách chat có hội thoại nhóm (`conversation_kind=1`, bộ lọc groupChat); lọc all chỉ `is_hide=0` | Docs coi mọi hội thoại là friend 1:1; spec có hội thoại nhóm không phải friend (cần kiểm chéo) | F-10: hội thoại nhóm 61903630 có ở `/conversations`; `/friends/detail`, `/do_action` → 404 | API chỉ trả 1:1 → server lọc bỏ hội thoại nhóm (live vẫn trả); spec ghi API khác web | JP ghi `/conversations` có hội thoại nhóm, cách nhận biết, ID nhóm không dùng được cho `/friends/detail`, `/do_action` |  |
| JS-3 | `[MAJOR]` | §6.1 副作用 ステップ配信 | **L1947**: 「同じ友だち・同じステップ配信を1時間に10回を超えて開始した場合、超過分は無視されます」 | `scenario/job/job-spec.md` **L259 – L265** `MonitorScenarioManager`: > 10 lần / giờ chỉ cảnh báo Chatwork · `feature-spec.md` **L601** | Docs nói lần thứ 11 bị bỏ qua; spec chỉ cảnh báo, không chặn | F-08: 15 lần start trong 21 phút, cả 15 lần chạy và gửi step0 | Server phải chặn (hiện không) + spec job ghi "chặn" | JP bỏ câu 「無視」; ghi API không giới hạn số lần start |  |
| JS-4 | `[MAJOR]` | §6.1 block `unblock` | **L1947**: 「block_status = "blocked" に unblock を実行しないでください。状態が normal に戻りますが、メッセージは引き続き届きません」 | `friend-list/feature-spec.md` **L472** BR-01 (friend tự chặn: admin chỉ xoá, không bỏ chặn) · **L473** BR-02 · `web/logic-spec.md` **L168 – L176** (không còn follow → giữ `is_blocked=1`) | API ghi `normal` cho friend vẫn chặn OA; web giữ trạng thái chặn | Không verify | Giữ hành vi → spec ghi API khác web; JP thêm hậu quả (`/messages/push` 200 nhưng không tới) và cách khôi phục | API kiểm như web (`getProfile()`) → không đổi trạng thái, trả lỗi |  |
| JS-5 | `[MAJOR]` | §6.1 副作用 tag.add 1度のみ | **L1947**: 「一度外したタグをAPIで再付与するとアクションが再実行されます（管理画面では再実行されません）」 | `tag-management/feature-spec.md` **L633** BR-07: `is_2th_apply=0` — action chỉ chạy lần gắn đầu | Friend từng có tag 1度のみ, gỡ rồi gắn lại qua API: API gửi tin lần 2; web không | Khớp JP: gỡ rồi gắn lại thì chạy lại | Chấp nhận API khác web → `tag-management` ghi API là ngoại lệ | API chỉ chạy ở lần gắn đầu → sửa server + JP |  |
| JS-6 | `[MAJOR]` | §5.1 送信対象と複数の友だちへの送信 | **L1364**: 「同じ内容を複数の友だちに送る場合：…ステップ配信を作成し、/do_action の scenario（start）で開始してください」 | `detail-friend/web/logic-spec.md` **L244 – L250** `changeScenario`: scenario cũ `is_following=0` — mỗi friend chỉ 1 scenario | Docs giới thiệu là cách gửi hàng loạt; theo spec làm vậy dừng scenario friend đang chạy và xoá step chờ | Khớp spec: start dừng scenario khác | API có cách start không dừng scenario đang chạy → spec ghi API khác web | JP thêm cảnh báo tại L1364: friend đang ở scenario khác bị dừng, mất step chờ |  |
| JS-7 | `[MAJOR]` | §1.3 利用権限 | **L515**: 「主管理者が当該運用者にAPI連携・Webhook転送の権限を付与する必要があります」 | `api-integration/web/logic-spec.md` **L379** BR-26 + **L441** R-15: mục 「API連携」 thiếu `menu_id` → không hiện ở màn phân quyền | Docs nói chủ bot cấp quyền được; spec nói hiện không cấp được — chỉ chủ bot dùng màn API連携 (cần kiểm chéo) | Không verify (màn web) | Sửa R-15 (thêm `menu_id`) → BR-26 cập nhật | JP ghi: hiện chỉ 主管理者 dùng được màn API連携 |  |
| JS-8 | `[MINOR]` | §5.1 制限 audio | **L1379**: 「音声 M4A／MP3、最大200 MB」 (cũng L1395, L2396) | `message-template/ui/ui-spec.md` **L352** + `feature-spec.md` **L443**: audio chỉ `.m4a` · `chat-11/web/api-spec.md` **L305**: chat 1:1 chuyển audio sang M4A | API nhận và gửi MP3; web chỉ nhận .m4a (template) hoặc đổi sang M4A trước khi gửi (chat 1:1) | Không verify | Spec ghi API nhận MP3 (khác web) | API chỉ nhận M4A (hoặc tự chuyển) → sửa server + JP |  |
| JS-9 | `[MINOR]` | §1.3 利用権限 | **L515**: 「運用者アカウントで…当該運用者に…権限を付与」 | `staff-management/feature-spec.md` **L293 – L307**, **L717 – L719**: quyền tick theo cột vai trò 「副管理者」「運用者」「サポート」 | Docs nói cấp cho từng 運用者; web cấp theo vai trò, áp cho mọi staff cùng vai trò | — | Có cấp riêng từng staff → `staff-management` cập nhật | JP sửa: cấp ở 「操作権限」 theo vai trò 副管理人 / 運用者 / サポート |  |
| JS-10 | `[MINOR]` | §6.2 block `block` | **L2105**: 「対応ステータスは外れません」 | `detail-friend/feature-spec.md` **L205** + `web/api-spec.md` **L362**: chặn → `conversation.id_status = null` | Chặn friend đang 「対応中」: API giữ trạng thái; web gỡ (cần kiểm chéo) | Khớp JP: block giữ trạng thái xử lý | API cố ý giữ → `detail-friend` ghi API khác web | API gỡ như web → sửa server + JP |  |
| JS-11 | `[MINOR]` | §4.4 `/templates` thứ tự | **L1243**: 「フォルダ内は並び順の降順、同順位はIDの大きい順」 | `message-template/feature-spec.md` **L99** `ORDER BY template.position` (tăng) · `web/logic-spec.md` **L520 – L529** §7.14 (tạo mới `max + 1`) | Template mới tạo: API để đầu thư mục; màn テンプレート để cuối (cần kiểm chéo) | Không so màn web | API cố ý giảm dần → JP ghi rõ khác màn テンプレート (như `/tags` L1020) | JP sửa 「昇順」 như màn hình |  |
| JS-12 | `[MINOR]` | §1.3 · §2.8 · §5.1 quota L Message | **L1415**: 「L Messageの契約プランの月間配信通数の上限に到達（無料プランは月1,000通）」 (cũng L514, L721) | `chat-11/feature-spec.md` **L469** BR-07: trần 1.000 tin / tháng chỉ cho Free (`plan_type=2`) · `error-message/job/job-spec.md` **L438**: lỗi 004 chỉ gói Free | Docs gợi ý gói trả phí của LME cũng có trần tháng; spec chỉ Free có | Không verify | Gói trả phí có trần riêng → spec bổ sung | JP ghi gói trả phí không có trần phía L Message |  |
| JS-13 | `[MINOR]` | §5.1 エラー hạn mức LINE OA | **L1415**: 403 「LINEプランの配信上限に達しました。」 khi gọi API (cũng L721) | `error-message/job/job-spec.md` **L439**, **L442**: chỉ chặn trước sau khi LINE trả "monthly limit" lần đầu (cờ `isReachLineApiLimit`) · **L545 – L547**: câu theo gói | Docs: hết hạn mức LINE OA bị chặn ngay lúc nhận request; spec: request đầu vẫn gửi rồi lỗi phía LINE (cần kiểm chéo) | Không verify | Tầng `/v1` kiểm quota LINE trước → spec ghi khác job | JP thêm: request đầu có thể 200 rồi lỗi; câu theo gói chỉ ở エラー一覧 |  |
| JS-14 | `[MINOR]` | §6.1 副作用 friend_info ポイント | **L1947**: 「ポイントのアクションは、更新後の値が設定値と一致したときに実行されます（しきい値を超えたときではありません）」 | `friend-information/feature-spec.md` **L426** BR-02: ポイント 「Trigger khi đạt ngưỡng」 | Điểm nhảy 8 → 12, ngưỡng 10: docs không chạy; spec "đạt ngưỡng" có thể chạy (cần kiểm chéo) | Không verify | BR-02 ghi rõ "bằng đúng" | JP sửa: chạy khi ≥ ngưỡng |  |
| JS-15 | `[MINOR]` | §5.4 システムログの行 | **L1779**: 「data は null、または次の固定文字列のいずれか：ブロックしました…、ブロックを解除しました、非表示しました、メッセージ受信により追加」 | `chat-11/ui/ui-spec.md` **L88 – L89**: log 「ブロックされました」 (friend chặn OA) và 「ブロックを解除しました」 + 流入経路 (friend bỏ chặn) | Danh sách docs thiếu 「ブロックされました」 mà màn chat có | F-18: `unblock` qua API không tạo log | API trả `null` cho log ngoài danh sách → JP ghi rõ | JP thêm 「ブロックされました」, ghi 「ブロックを解除しました」 là friend bỏ chặn OA |  |
| JS-16 | `[MINOR]` | §5.3 状態と更新日時 | **L1589**: 「display_status=all で非表示やブロックの友だちも取得対象に含められます」 | `chat-11/feature-spec.md` **L119**: lọc all = `is_hide=0`, không lọc `is_blocked` | Docs ngụ ý friend bị chặn chỉ ra khi `all`; web mặc định vẫn có friend bị chặn | Không verify riêng | API loại friend bị chặn khỏi `display` → spec ghi khác web | JP sửa: friend bị chặn có trong `display`; chỉ friend ẩn cần `hidden` / `all` |  |
| JS-17 | `[MINOR]` | §3.2 `friend_info.value` IMAGE / FILE | **L903**: 「IMAGE／FILE：URL（string）」 | `detail-friend/feature-spec.md` **L363**: `value` = path file, EP-28 trả signed URL · `web/api-spec.md` **L108**, **L800 – L808** `getFileUrl` | Docs hứa URL dùng được; DB chỉ lưu path, web phải xin signed URL lúc đọc (cần kiểm chéo) | F-11: 7 giá trị là đường dẫn tương đối `/ext-media-bak/…` | Server ghép host / ký URL trước khi trả (live chưa làm) | JP ghi có thể là đường dẫn tương đối + cách ghép host + URL có hết hạn không |  |
| JS-18 | `[MINOR]` | §6.1 `value` -2 携帯電話 / -3 メールアドレス | **L1959**: 「TEXT は任意の文字列」 (áp cả -2, -3 — L2367 – L2368) | `friend-list/feature-spec.md` **L211 – L213** + `detail-friend/web/logic-spec.md` **L291**: email `email`, phone regex `^\+?[0-9]{9,15}$` · `friend-list/feature-spec.md` **L478** BR-07: 0 → +81 | API ghi được "abc" vào email, "090-1234-5678" vào SĐT; web chặn định dạng đó và chuẩn hoá +81 (cần kiểm chéo) | Chỉ kiểm độ dài (F-04) | API cố ý không kiểm định dạng → spec ghi khác web | JP ghi định dạng -2 / -3 + lỗi 422 |  |
| JS-19 | `[MINOR]` | §2.2 キー再表示 | **L601**: 「キーは管理画面の「API連携」で再表示できます（表示のたびに操作履歴に記録されます）」 | `api-integration/web/logic-spec.md` **L365** BR-12 + `ui/ui-spec.md` **L195**, **L418**: log xem key ở 「アクティビティログ」 màn 「接続設定」, không ở drawer 「操作履歴」 màn API連携 | Khách tìm log xem key ở drawer 「操作履歴」 của API連携 sẽ không thấy | Không verify | Drawer API連携 hiện log xem → BR-12 / BR-19 cập nhật | JP ghi: log nằm ở 「接続設定」 → アクティビティログ |  |
| JS-20 | `[MINOR]` | §6.1 タグとステップ配信の組み合わせ | **L1947**: 「タグの設定でステップ配信を直接選択している場合…優先されます」 · cùng đoạn: 「タグのアクションがステップ配信を開始する場合は…事前に確定できません」 | `tag-management/feature-spec.md` **L605** (action card ステップ配信) · **L742** (アクション設定 gồm テンプレート, タグ, 友だち情報, ステップ配信, その他) — không có ô chọn scenario riêng | Tag chỉ gắn scenario qua action ステップ配信 → 2 câu nói cùng 1 cấu hình nhưng cho 2 kết quả | Không verify | Có cấu hình thứ 2 thật → `tag-management` mô tả | JP gộp thành 1 câu, chọn 1 kết quả |  |
| JS-21 | `[MINOR]` | §4.3 `/scenarios` thứ tự **(mới)** | **L1174**: 「並び順は作成の新しい順（ID降順）です」 | `scenario/web/logic-spec.md` **L35** (tạo mới vào đầu / cuối theo `flag_position`) · **L88** (kéo-thả `sortItem` đổi `position`) · `feature-spec.md` **L61 – L62** (theo thư mục) | Màn ステップ配信 sắp theo thư mục + `position` kéo-thả; API theo ID giảm dần mà không nói khác màn hình (khác `/tags` L1020 có nói) | Không so màn web | API cố ý ID giảm dần → JP ghi rõ khác màn ステップ配信 | API trả theo thư mục + `position` như màn hình |  |
| JS-22 | `[MINOR]` | §4.2 `/friend-info-fields` phạm vi **(mới)** | **L1082** `data.fields[]` 「フィールドの一覧」 + ví dụ **L1123 – L1124** có field IMAGE / FILE | `friend-information/web/logic-spec.md` **L62**: danh sách theo folder chỉ `whereIn('type_data', [1, 2, 3, 6])` — loại 画像 / PDF · `feature-spec.md` **L390**, **L424 – L425** | API trả field 画像 / PDF mà màn 友だち情報管理 không hiện → admin không thấy field client đang dùng (spec tự ghi chưa rõ là thiết kế hay bug — L741) | Không so màn web | Màn web nên hiện 画像 / PDF → `friend-information` cập nhật | API loại 画像 / PDF như màn hình, hoặc JP ghi rõ khác màn hình |  |
| JS-23 | `[NIT]` | §2.2 認証 | **L601**: 「APIキーは X-LME-API-KEY ヘッダーでのみ受け付けます」 | `api-integration/web/logic-spec.md` **L450** §15 (+ **L232**): xác thực `/v1` 「theo X-LME-Channel-Id + chữ ký」 (từ comment, middleware không tồn tại) | Spec FA-046 mô tả cơ chế xác thực khác docs | 17 / 17 test xác thực khớp `X-LME-API-KEY` | `api-integration` §15 cập nhật theo docs | — |  |
| JS-24 | `[NIT]` | §2.8 全エンドポイント共通のエラー | **L741**: 403 「API key is no longer active」 — 「データ不整合時のみ。通常の期限切れは401 API key expired」 | `api-integration/web/logic-spec.md` **L301 – L310** §9: `status=2` 「無効」 là kết quả bình thường của job hết hạn (chưa có trong source) | Khi job hết hạn chạy, key hết hạn có `status=2` → có thể nhận 403 thay vì 401 (cần kiểm chéo) | Không verify | Server xét `expires_at` trước `status` → spec ghi thứ tự kiểm | JP ghi: key bị job chuyển 無効 trả 403 |  |
| JS-25 | `[NIT]` | §3.2 `scenarios[].status` sau khi chặn **(mới)** | **L2105** block: 「配信中のステップ配信を停止」 · **L907**: status 「completed（完了）または stopped（停止）」 | `friend-list/feature-spec.md` **L479** BR-08: chặn → `is_following = 0` · `scenario/db/db-mapping.md` **L126**: `0` = kết thúc / đọc xong, `2` = dừng giữa chừng | Docs nói chặn là "停止"; spec ghi trạng thái "đọc xong" → `/friends/detail` có thể trả `completed` (cần kiểm chéo) | Không verify riêng | Map `is_following=0` sau khi chặn → `stopped`; spec ghi rõ | JP ghi: sau khi chặn status là `completed` |  |

## 2. Phần Webhook転送 (§7)

> ⚠️ Job chuyển tiếp chạy theo flag `ENABLE_FORWARD_WEBHOOK_CALLBACK` / `ENABLE_FORWARD_WEBHOOK_LME`. Trên bot 45545 ngày 24/11 cả 2 kênh đều đang forward thật.
> Ghi chú JW-13: request kênh LME nhận được lúc 02:38:44 ngày 24/11 gồm 4 thao tác **đều là `tag/add`** — chưa có mẫu trộn tag với friend_info, nên chưa có bằng chứng chạy thật cho JW-13.

| ID | Mức | Mục | Chỗ A — JP | Chỗ B — spec (admin) | Mâu thuẫn là gì | Live 24/11 | (A) JP đúng → spec cần update | (B) spec đúng → sửa JP | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| JW-1 | **[BLOCKER]** Bên nhận làm theo L2344 sẽ từ chối 100% request kênh LINE (thiếu header) → 401, không retry → mất toàn bộ event kênh 1 | 7.1 / 7.3 / 7.5 / 7.8 | L2130 7.1: 「X-Lme-Signature ヘッダーあり」 (kênh LINE) · L2183 7.3: 「X-Lme-Signature、X-Lme-Delivery-Id、X-Lme-Timestamp を付与します」 · L2344 7.8: 「両機能とも…文字列比較して検証」 | webhook-relay feature-spec §1.2 L50: "Header xác thực: **Không** (quyết định BA)" · BR-20 L932: "Kênh 1 không ký, không secret" · BR-44 L956: "**không** ký" | JP nói kênh LINE có gửi `X-Lme-Signature`; spec admin nói kênh LINE không gửi | Kênh LINE: header chưa kiểm được · kênh LME có `X-Lme-Signature` | Đây là yêu cầu mới (追記案): job kênh 1 phải thêm header; sửa FA-047 §1.2, BR-20, BR-44, §7.6. **Chỉ phát hành docs sau khi code xong** | Trả L2130 / L2135 / L2183 / L2274 / L2279 / L2286 / L2344 về 「署名なし」「L Messageデータ転送機能のみ」 |  |
| JW-2 | **[BLOCKER]** Đã xảy ra thật: hệ thống ngoài (CRM / EC ở §1.2) gắn tag qua API sẽ không bao giờ nhận được webhook | 7.4 | L2210 7.4: 「tag の付与・解除、または friend_info の登録・更新・削除が行われた際に…転送します」 | webhook-relay §2.8.2 L377: nguồn sự kiện kênh 2 gồm "UI, **API `/do_action`**, scenario / action Java, import CSV…" · job-spec L303 · R-23 L698 (D-08: "hệ thống ngoài gọi `/do_action` sẽ nhận lại notify của chính mình") | JP và spec admin đều nói thao tác qua Public API `/do_action` được báo; chạy thật thì không có request nào | `/do_action` tag + friend_info: **0/10** được forward · tag do 「タグ追加時アクション」 gắn: có forward sau 1–2 s | Bug code: Public API `/do_action` phải ghi `tag_history` / `friend_info_history`; giữ §2.8.2, R-23 | Nếu không forward là thiết kế (tránh vòng lặp D-08): sửa L2210, ghi 「API経由の操作は転送されません」; **đồng thời sửa admin** §2.8.2 L377, job-spec L303, R-23 L698 |  |
| JW-3 | **[MAJOR]** Bên nhận không tìm thấy secret kênh LINE để cấu hình | 7.1 / 7.6 | L2135 7.1: 「シークレットは転送機能ごとに異なり、…画面で確認できます」 · L2300 7.6: 「転送機能ごとに発行…どちらも「Webhook転送」画面に表示」 | §1.2 L51: "「署名シークレット」 kênh 1: Không có · kênh 2: Có (**1 secret / bot**)" · §2.3 L227: "Không có trường secret ở tab này" · BR-20 L932 | JP nói mỗi kênh có 1 secret riêng, cả 2 đều hiện trên màn; spec admin chỉ có 1 secret / bot, chỉ hiện ở tab L Message | Kênh LME: 1 giá trị `whsec_…` cố định ở mọi request | Web thêm secret riêng cho kênh 1 (cột + ô hiện / sao chép / 「再生成」 ở tab 1), tách BR-17 → BR-23 theo kênh; 「再生成」 1 kênh không được đổi secret kênh kia (giữ đúng L2125) | Sửa L2135 / L2300: 1 secret / LOA, chỉ hiện ở tab 「L Messageデータ転送」 |  |
| JW-4 | **[MAJOR]** Bên nhận tin nhầm event giả là event thật (xác thực sai) | 7.3 | L2171 7.3: 「送信元の確認には、エルメが付与する X-Lme-Signature を使用してください」 | §1.1 #3 L32 + §9.2 #4 L1214: webhook LINE **không kiểm `X-Line-Signature`** → event giả được lưu và kênh 1 chuyển tiếp nguyên văn | JP ngầm hiểu chữ ký LME = event thật từ LINE; LME nhận cả event giả và chuyển đi như event thật | Chưa kiểm | LME kiểm `X-Line-Signature` thật ở `callbackWebHook` trước khi bật flag (V-04); spec cập nhật sau khi fix | JP thêm cảnh báo: chữ ký chỉ chứng minh request do LME gửi, **không** chứng minh nội dung đến từ LINE |  |
| JW-5 | **[MAJOR]** Bên nhận dedupe đúng docs vẫn xử lý trùng (xác suất thấp: crash, deploy chồng) | 7.2 / 7.5 / 7.8 | L2163 7.2: 「再送時は初回と同一の X-Lme-Delivery-Id…重複を判別し、破棄」 · L2280 7.5: 「同一内容の送信であれば3回の送信すべてで同じ値」 | §9.2 #17 L1227 + job-spec R-08 L683: job bị kill / UPDATE lỗi → khởi động lại gửi **UUID mới** · §9.2 #20 L1230 + R-11 L686: >1 instance → gửi trùng | JP nói cùng nội dung thì luôn cùng Delivery-Id; spec admin có đường gửi lại cùng nội dung với Delivery-Id khác | UUID ✓; trường hợp trùng chưa kiểm | Job sinh `delivery_id` xác định từ id bảng nguồn (đề xuất ở §9.2 #17); spec cập nhật R-08 | JP nói rõ Delivery-Id chỉ chống trùng do retry. Kênh LINE gợi ý thêm `webhookEventId` trong body; kênh LME nêu rõ không có khoá dự phòng |  |
| JW-6 | **[MAJOR]** Bên nhận sắp thứ tự theo docs sẽ để giá trị cũ ghi đè giá trị mới (vd friend_info set A được retry đè set B) | 7.8 / 7.5 | L2343 7.8: 「受信順序に依存しない実装…必要に応じて X-Lme-Timestamp をご利用ください」 (chính L2281 ghi 「再送のたびに新しい値」) | §7.6 L1098: `X-Lme-Timestamp` = "epoch ms **lúc gửi** (không phải lúc phát sinh), lấy mới mỗi lần thử" · BR-45 L957: payload kênh 2 không có thời điểm phát sinh | JP khuyên dùng Timestamp để xử lý thứ tự, nhưng giá trị này là giờ gửi nên event cũ được retry mang giờ mới hơn | `X-Lme-Timestamp` ≈ lúc gửi (khớp spec admin) | Job thêm thời điểm phát sinh (vd `occurred_at` cho từng phần tử, hoặc Timestamp = giờ phát sinh); sửa BR-45, §7.6 | JP bỏ gợi ý dùng `X-Lme-Timestamp` để xử lý thứ tự; ghi rõ kênh LME không có trường thời điểm phát sinh (kênh LINE dùng `events[].timestamp` của LINE) |  |
| JW-7 | **[MAJOR]** Bên nhận kiểm `== ""` hoặc schema `string` bắt buộc → parse lỗi trả 4xx → cả lô ≤500 event bị ghi 1 lỗi, không retry | 7.4 | L2219 7.4: `line_friend_id` string, 必須 — 「本項目が空文字列となることがあります」 | job-spec L326: "`string \| null` — `null` nếu line_user đã xoá" · BR-45 L957 | JP nói giá trị rỗng là chuỗi `""`; spec admin nói là `null` | String `U…` (bạn bè còn tồn tại); trường hợp bị xoá chưa kiểm | Job đổi `null` → `""`; sửa BR-45 + job-spec | Sửa type thành `string \| null`, câu thành 「null となることがあります」 |  |
| JW-8 | **[MAJOR]** Event mất không có dòng lỗi + secret bị mang sang host khác | 7.7 / 7.8 | L2330 7.7: 「上記以外のステータスコード → 実際のコード」 (3xx được ghi lỗi kèm mã thật) | §7.6 L1103: OkHttp **tự đi theo** 301/302/303 (POST → GET, bỏ body), giữ header gồm `X-Lme-Signature`; không đi theo 307/308 · §3.8.5 L822 | JP ngầm hiểu mọi mã ngoài bảng (gồm 3xx) đều ghi lỗi; spec admin nói 301/302/303 bị đi theo bằng GET không body, đích cuối trả 2xx thì tính là thành công | `User-Agent: okhttp/3.14.4` → đã biết phiên bản (G-04); hành vi 3xx chưa chạy | Job tắt `followRedirects` / `followSslRedirects` (V-04) để 3xx ghi lỗi đúng như L2330 | JP thêm vào 7.8: không được redirect; 301/302/303 sẽ bị đi theo bằng GET và mất body |  |
| JW-9 | **[MAJOR]** Bên nhận nhận dữ liệu lịch sử / sai định dạng, không thu hồi được | 7.1 | L2138 7.1: 「有効化した時点以降に発生したイベントのみを転送…過去データが遡って送信されることはありません」 | §1.1 #6 L35 + §9.2 #9 L1219: job không có mốc bắt đầu; bật flag lần đầu thì mọi dòng cũ `status_sync = NULL` có thể bị gửi nếu chưa chạy script recover | JP cam kết không gửi dữ liệu quá khứ; spec admin nói cam kết này chỉ đúng khi đã chạy recover trước lúc bật flag | Chưa kiểm | Job thêm mốc `created_at ≥ thời điểm bật kênh` (G-03), hoặc đưa recover vào checklist release bắt buộc | Không phát hành L2138 trước khi recover xong, hoặc JP nêu ngoại lệ |  |
| JW-10 | **[MAJOR]** (cần kiểm chéo) Event mất không có dòng lỗi nếu còn đường khác không ghi lịch sử | 7.4 | L2210 7.4: 「…が行われた際に…転送します」 (mọi đường thao tác) | §2.8.2 L377: "Thay đổi **không** ghi lịch sử ⇒ không bao giờ được chuyển tiếp" · G-09 L1287: chưa rà hết đường ghi `tag_history` / `friend_info_history` | JP hứa báo mọi thao tác; spec admin chỉ báo thao tác có ghi lịch sử, mà chưa xác minh mọi đường (app LME, LIFF form, CSV, scenario…) đều ghi | Đã chứng minh `/do_action` không ghi (JW-2); các đường khác chưa kiểm | Dev rà và bổ sung ghi lịch sử ở mọi đường; đóng G-09 | JP liệt kê đường được báo / không được báo |  |
| JW-11 | [MINOR] | 7.6 | L2300 7.6: cùng 1 ô vừa ghi 「当該LINE公式アカウントの「署名シークレット」です」 (1 secret / tài khoản) vừa ghi 「転送機能ごとに発行」 | §1.2 L51: 1 secret / bot | Cùng 1 ô JP vừa nói secret thuộc tài khoản (1 cái), vừa nói mỗi kênh 1 cái | — | Sửa câu đầu L2300 thành secret theo từng kênh (đi cùng JW-3 (A)) | Bỏ câu 「転送機能ごとに発行」 |  |
| JW-12 | [MINOR] (cần kiểm chéo) | 7.4 / 8.1 | L2223 7.4: 「標準項目は負のID…カスタム項目は正のID」 · L2361 8.1 | job-spec R-13 L688: `field_id` gửi thẳng `friend_information_setting_id`, **QA-015 âm/dương chưa chốt** · csv-management L353: history chỉ ghi trường chuẩn −1…−6 · L352 + friend-information db-mapping L461: −7…−10 lưu ở `friend_information_value` | JP khẳng định trường chuẩn (−1…−10) gửi ID âm; spec admin chỉ xác nhận history ghi −1…−6, còn −7…−10 chưa rõ | Chưa kiểm | Đóng QA-015; xác nhận −7…−10 có ghi history với ID âm | JP chỉ liệt kê `field_id` thực sự xuất hiện trong webhook |  |
| JW-13 | [MINOR] Bên nhận có thể dựa vào thứ tự trong 1 request mà thực tế không có | 7.4 | L2241–L2267 SAMPLE INPUT: tag `add` + friend_info `set` + `clear` trong cùng 1 `events[]` | BR-45 L957 + §2.8.2 bước 3: "tag và friend info **không bao giờ** chung 1 request" | Ví dụ JP trộn tag với friend_info trong 1 request; spec admin nói không bao giờ trộn | 4 thao tác web gom 1 request — **chưa rõ có trộn loại**. Nếu có trộn thì BR-45 sai, JP đúng | Job gom chung 2 bảng nguồn; sửa BR-45 (hoặc chỉ sửa BR-45 nếu Live chứng minh đã trộn) | Sửa ví dụ thành 2 request riêng; thêm câu 「tag と friend_info は別リクエストで送信」 |  |
| JW-14 | [MINOR] | 7.2 / 8.2 | L2160 7.2: 「タイムアウト 10秒 — 接続および応答待ちの合計時間」 · L2402 8.2 | BR-48 L960: "10 giây cho **mỗi pha** connect / write / read, không có `callTimeout` ⇒ tổng có thể > 10s" | JP nói 10s là tổng; spec admin tính 10s cho từng pha, tổng có thể tới ~30s | Chưa kiểm | Job đặt `callTimeout(10s)`; sửa BR-48 | Sửa L2160: 「接続・送信・応答待ちの各段階で10秒」 |  |
| JW-15 | [MINOR] | §1.3 | L520 1.3: 「すべてのイベントを転送…イベント種別による絞り込みは行わず」 | §2.8.1 L363: request chỉ có `delivery` → không lưu; `events` rỗng (verify) → không lưu · BR-43 L955: `status ∈ {11,111}` (LINE gửi lại, trùng) → IGNORE | JP nói chuyển tiếp tất cả; spec admin bỏ 3 loại: request chỉ có `delivery`, request verify rỗng, webhook LINE gửi lại bị đánh trùng | Body nguyên văn ✓; 3 loại bị lọc chưa kiểm | Job forward cả 3 loại; sửa BR-34 / BR-43 | JP ghi ngoại lệ: 「delivery のみのリクエスト・検証リクエスト・LINE の再送（重複）は転送しません」 |  |
| JW-16 | [MINOR] (hiếm, nhưng bên nhận parse lỗi → 4xx → mất event) | 7.3 | L2173 7.3: 「加工や変換を行わずにそのまま転送」 · L2180 | §9.2 #21 L1231 + job-spec R-12 L687: body >65.535 byte bị **cắt cụt** → gửi JSON hỏng | JP nói gửi nguyên văn; spec admin nói body lớn bị cắt cụt | Chưa kiểm body lớn | Đổi kiểu cột `callback_event.request` / kiểm JSON trước khi gửi; cập nhật BUG-07 | JP ghi giới hạn kích thước body |  |
| JW-17 | [MINOR] (cần kiểm chéo: event treo ở trạng thái chưa xử lý thì không bao giờ được gửi) | 7.1 | L2130 7.1: 「エルメ側が当該イベントを受信した直後（通常は数秒以内）」 | BR-43 L955: chỉ quét `status NOT IN (0,1,100,101)` — gửi **sau khi** `HandlePostbackTask` xử lý xong | JP nói gửi ngay lúc LME nhận; spec admin nói chờ LME xử lý nghiệp vụ xong mới gửi | Trễ 2–4 s — khớp 「数秒以内」, chưa phân biệt được 2 cách | Job forward ngay khi lưu `callback_event`, không chờ xử lý; sửa BR-43 | Sửa L2130 thành 「エルメ側での処理完了後」 |  |
| JW-18 | [MINOR] | 7.3 | L2182 7.3 (chỉ ở bảng kênh LINE): 「削除済み…または有効期限切れから7日を超えたアカウントは、転送の対象外」 | BR-42 L954: gate còn có hợp đồng đã huỷ (`bot_contracts.status = 3`), bot tạm `is_deleted = 2`; áp cho **cả 2 kênh** · BR-50 L962: event bị bỏ qua thì không gửi bù | JP thiếu điều kiện "hợp đồng đã huỷ" và chỉ ghi cho kênh LINE; spec admin áp cho cả 2 kênh | — | Job bỏ điều kiện hợp đồng huỷ (nếu BA không cần); spec cập nhật | JP thêm 「解約済み」, chuyển câu sang 7.2 共通仕様 + ghi 「停止期間中のイベントは後から送信されません」 |  |
| JW-19 | [MINOR] | 7.1 | L2144 7.1: vừa tắt / đổi URL chỉ ghi 「変更前の送信先にもリクエストが届く可能性」 | §2.3 L252 + §7.8 L1125: tắt kênh → event đang chờ retry bị IGNORE, **không** vào danh sách lỗi · §7.8 L1126: đổi URL → lần retry của event cũ đi tới **URL mới** | JP không nói event đang chờ retry bị bỏ (khi tắt) hoặc được gửi tới URL mới (khi đổi URL) | — | Giữ hành vi (spec đã có) | JP bổ sung 2 hành vi này vào L2144 |  |
| JW-20 | [MINOR] Người dùng đánh giá thấp số event đã mất | 7.2 / 7.7 | L2161 7.2: 「1件の障害につきエラー1行」 · L2316 7.7: 「エラー記録を1件登録」 | BR-31 L943 + §9.2 #15 L1225: kênh 2 ghi **1 dòng lỗi cho cả lô ≤500 event**, chỉ lưu event đầu lô | JP không nói 1 dòng lỗi kênh LME có thể đại diện tới 500 thao tác | Đã thấy lô 4 thao tác / 1 request ⇒ lỗi sẽ gộp theo lô | Job ghi 1 dòng / event, hoặc lưu số event của lô; sửa BR-31 | JP ghi rõ: 「L Messageデータ転送ではリクエスト単位で1行」 |  |
| JW-21 | [MINOR] Người dùng đọc màn hình hiểu khác docs | 7.2 / 7.7 | L2161 7.2: 「初回を含めて最大3回（再送は最大2回）」 · L2314: lỗi không-retry ghi ngay | §2.7 L341: chuỗi trên màn 「自動で**最大3回まで再送**を試みます。**3回とも失敗したものだけ**をここに記録」 · §9.2 #14 L1224 · V-11 L1303 | JP: gửi lại tối đa 2 lần, lỗi không-retry ghi ngay; chữ trên màn: gửi lại tối đa 3 lần, chỉ ghi khi cả 3 lần hỏng | — | Sửa chuỗi UI (ui-spec + §2.7) cho khớp JP — job (BR-31, BR-47) đã khớp JP | (Chỉ hợp lệ nếu đổi job theo chữ trên UI) |  |
| JW-22 | [MINOR] | 7.5 | L2279 7.5: 「文字列の比較のみで検証できます」 | §2.4 L272: chú thích UI 「X-Lme-Signature に**署名を付与**して送信します…この値を検証すると」 (V-02) · BR-46 L958: secret thô | JP nói giá trị là secret, chỉ cần so chuỗi; chú thích trên màn nói "đính kèm chữ ký", dễ hiểu thành HMAC | Cùng 1 giá trị ở mọi request ⇒ là secret thô, không phải HMAC theo body (khớp JP + BR-46) | Sửa chú thích UI thành "gửi kèm secret, so sánh chuỗi" (V-02 phương án a) | Nếu chọn HMAC (V-02 phương án b) thì JP sửa L2279 / L2344 |  |
| JW-23 | [NIT] Không trái logic (500 ≤ 1.000), chỉ ảnh hưởng boundary test | 7.4 / 8.2 | L2234 7.4: 「1,000要素まで」 · L2404 8.2 | BR-45 L957: "≤1000 (thực tế ≤500)" · §1.6 L118: `MAX_EVENTS_PER_REQUEST = 1000` · job-spec L242 (scanner `LIMIT 500`) | JP ghi trần 1.000; spec admin nói thực tế không bao giờ vượt 500 | — | Giữ ghi chú "thực tế ≤500"; TC boundary dùng 500 / 501 | JP ghi 500 nếu muốn khớp thực tế |  |
| JW-24 | [NIT] | 7.2 | L2161 7.2: 「1イベントの処理は最長で約2分」 · L2403 8.2 | §2.8.3 L396: "≈ 2 phút + thời gian timeout của 3 lần gọi + ≤5s trễ quét" | Khi lỗi là timeout, tổng thời gian thực tế dài hơn 2 phút | — | — | Sửa thành 「約2分＋各回の待機時間」 |  |
| JW-25 | [NIT] | §1.3 | L515 1.3: 「API連携・Webhook転送の権限を付与」 | webhook-relay §1.3 L67: mục quyền 「Webhook転送」 **riêng**, thuộc nhóm 「システム設定」 · §1.4 L74: Staff `is_admin = 1` có thể bị middleware chặn · staff-management L1045: danh sách `access_feature` chưa đủ (không xác nhận được) | JP viết như 1 quyền chung; spec admin có 2 mục quyền riêng | — | — | Tách thành 2 quyền 「API連携」 / 「Webhook転送」. ⚠ Phần API (chuyển cho review API): api-integration db-mapping DB-02 — 「API連携」 hiện **không cấp được** cho staff |  |

## 3. Đã loại / đổi ID so với bản trước

### 3.1 Phần API

| ID cũ | Nội dung | Lý do loại |
|---|---|---|
| JS-2 | IMAGE / FILE không ghi qua `/do_action` | Khớp admin: `action-settings/db/db-mapping.md` L858 – L868 (type 4 / 5 không có trong action). Hợp đồng 1.2.0 + live F-01 là lệch docs ↔ server, không phải docs ↔ spec |
| JS-5 | Friend chặn OA: action của tag vẫn chạy | Admin không nói (`tag-management`, `action-settings` không có rule). Căn cứ cũ chỉ ở catalog `MAP-SEND-20` |
| JS-22 | Thứ tự thực thi `/do_action` | Chỉ ở hợp đồng 1.2.0 (`public-api-spec.md` L318) |
| JS-23 | Thiếu Base URL staging | Chỉ ở hợp đồng 1.2.0 (`public-api-spec.md` L41) |
| JS-8 (phần) | Audio 25 MB ở chat 1:1 | Chỉ ở catalog `MED-L03` / kho MT-10; admin `chat-11` không ghi dung lượng. Giữ phần MP3 ↔ .m4a (JS-8 mới) |
| JS-25 (phần) | `public-api-spec` đã đúng về header | Bỏ phần dẫn hợp đồng; giữ phần `api-integration` (JS-23 mới) |
**Đổi ID cũ → mới:** JS-1 → JS-1 · JS-3 → JS-2 · JS-4 → JS-3 · JS-6 → JS-4 · JS-7 → JS-5 · JS-9 → JS-6 · JS-10 → JS-7 · JS-8 → JS-8 (hạ `[MAJOR]` → `[MINOR]`) · JS-11 → JS-9 · JS-12 → JS-10 · JS-13 → JS-11 · JS-14 → JS-12 · JS-15 → JS-13 · JS-16 → JS-14 · JS-17 → JS-15 · JS-18 → JS-16 · JS-19 → JS-17 · JS-20 → JS-18 · JS-21 → JS-19 · JS-24 → JS-20 · JS-25 → JS-23 · JS-26 → JS-24. Mới: JS-21 · JS-22 · JS-25.

### 3.2 Phần Webhook

| ID cũ | → ID mới | Xử lý | Lý do |
|---|---|---|---|
| JW-1 | JW-1 | Giữ, bỏ nguồn forward-contract | Đủ nguồn admin: §1.2 L50, BR-20, BR-44 |
| JW-2 | JW-3 | Giữ | Nguồn đã là admin |
| JW-3 | JW-4 | Giữ | Nguồn admin §1.1 #3, §9.2 #4 |
| JW-4 | JW-5 | Giữ | Nguồn admin §9.2 #17, #20 + job-spec R-08, R-11 |
| JW-5 | JW-6 | Giữ, thêm Live | Live xác nhận Timestamp ≈ lúc gửi |
| JW-6 | JW-7 | Giữ, thêm Live | Live: `U…` (chưa thử trường hợp bị xoá) |
| JW-7 | JW-8 | Giữ, thêm Live | Live: `okhttp/3.14.4` |
| JW-8 | JW-9 | Giữ | Nguồn admin §1.1 #6, §9.2 #9 |
| JW-9 | **JW-2** + JW-10 | Tách 2, nâng phần `/do_action` lên **BLOCKER** | Live 24/11: `/do_action` không forward 10/10 — trái cả JP L2210 lẫn admin §2.8.2 L377 / R-23. Phần còn lại (đường khác chưa kiểm) giữ MAJOR |
| JW-10 | JW-11 | Giữ | Nguồn admin §1.2 L51 |
| **JW-11** | — | **Loại** | IP nguồn: admin webhook-relay không có rule; chỉ forward-contract §3 khuyến nghị → "Spec admin không nói" (bảng phạm vi #17) |
| JW-12 | JW-12 | Giữ, đổi nguồn | Bỏ forward-contract; dùng job-spec R-13 + csv-management L352–L353 + friend-information db-mapping L461 |
| JW-13 | JW-13 | Giữ, thêm Live | Live gom 4 thao tác / 1 request — cần xác nhận có trộn loại không |
| JW-14 → JW-22 | JW-14 → JW-22 | Giữ | Nguồn đã là admin |
| **JW-23** | — | **Loại** | Số bản 「版数1.0.0」 chỉ đối chiếu được với hợp đồng 1.0.0, admin không có rule |
| JW-24 | JW-23 | Giữ, bỏ nguồn forward-contract | Nguồn admin: BR-45, §1.6 L118, job-spec L242 |
| JW-25 | JW-24 | Giữ | — |
| JW-26 | JW-25 | Giữ | Thêm staff-management L1045 |
| Bảng phạm vi | — | Đổi nguồn / đổi kết quả | #17 IP → Spec admin không nói · #32 media → Khớp gián tiếp qua BR-44 / admin không nói riêng · #35 sample LINE → BR-44, BR-48 · #45 + #71 bỏ forward-contract · #37 thêm Live `/do_action` (Trái thực tế) · thêm cột Live 24/11 |
**Mâu thuẫn mới so với bản trước**: JW-2 — spec admin (§2.8.2 L377, job-spec L303, R-23 L698) và JP L2210 đều nói thao tác qua Public API `/do_action` được forward. Chạy thật 24/11 thì 0/10 bước được forward. Đây vừa là lỗi docs JP, vừa là spec admin sai so với hành vi thực tế.

---

## Phụ lục A — Bảng phạm vi đối chiếu phần API (nguồn: spec-features/admin)

> Kết quả: `Khớp` · `Trái → JS-n` · `Docs im lặng` (admin có rule, JP không nói) · `Spec admin không nói` · `Khác web — docs ghi rõ` (JP tự nói khác web, không tính finding).

| Mục JP | Rule | Nguồn spec admin (file + dòng) | Kết quả |
|---|---|---|---|
| §1.5 · §2.1 · §2.3 – §2.8 · §8.2 (phần API chung) | Base URL, định dạng request / ngày giờ, phân trang, rate limit + header, response chung, mã lỗi chung, retry | — | Spec admin không nói — chỉ có ở hợp đồng API |
| §1.3 利用プラン L514 | API連携 dùng được mọi gói kể cả Free, không thu phí | `api-integration/web/logic-spec.md` L335 – L346 §11 (không kiểm gói) | Khớp |
| §1.3 利用プラン L514 | Bot hết hạn hợp đồng có vào màn API連携 được không | `api-integration/web/logic-spec.md` L344 (`IsExpire` → redirect) | Docs im lặng |
| §1.3 利用プラン L514 · §2.8 L721 · §5.1 L1415 | Gửi tin chịu 「契約プランの月間配信通数の上限」 | `chat-11/feature-spec.md` L469 BR-07 · `error-message/job/job-spec.md` L438 | Trái → JS-12 |
| §1.3 利用権限 L515 | 主管理者 cấp quyền API連携 cho 運用者 | `api-integration/web/logic-spec.md` L379 BR-26 · L441 R-15 | Trái → JS-7 |
| §1.3 利用権限 L515 | Cấp quyền theo từng 運用者 | `staff-management/feature-spec.md` L293 – L307, L717 – L719 | Trái → JS-9 |
| §1.3 利用権限 L515 | Không có quyền → không phát hành key | `api-integration/web/logic-spec.md` L342 | Khớp |
| §1.3 利用権限 L515 | Bot Free không thêm được staff | `staff-management/feature-spec.md` L189, L714 | Docs im lặng |
| §1.3 利用権限 L515 | Staff có quyền thấy full key của mọi key (kể cả key 主管理者 phát hành) | `api-integration/web/logic-spec.md` L428 R-02 | Docs im lặng |
| §2.2 L601 | Quyền full / read; hạn 1日 / 1週間 / 30日 (mặc định) / 無期限 | `api-integration/web/logic-spec.md` L359 BR-06 · L360 BR-07 | Khớp (UI gọi 「全権限」 / 「読み取り専用」) |
| §2.2 L601 | Hết hạn 23:59:59 JST ngày phát hành + N; ví dụ 20/11 + 30 → 20/12 | `api-integration/web/logic-spec.md` L361 BR-08 · L189 | Khớp |
| §2.2 L601 | Không gia hạn / không đổi sang 無期限 | `api-integration/web/logic-spec.md` L46 – L70 (không có EP sửa key) | Khớp |
| §2.2 L601 | Tối đa 10 key / LOA, tính cả key hết hạn chưa xoá | `api-integration/web/logic-spec.md` L357 BR-04 | Khớp |
| §2.2 L601 | Tên key ≤ 50 ký tự, không trùng | `api-integration/web/logic-spec.md` L355 – L356 BR-02, BR-03 | Docs im lặng |
| §2.2 L601 | Xem lại key; mỗi lần xem ghi 操作履歴 | `api-integration/web/logic-spec.md` L365 BR-12 | Trái → JS-19 |
| §2.2 L601 | Chỉ nhận key ở header `X-LME-API-KEY` | `api-integration/web/logic-spec.md` L450 §15 · L232 | Trái → JS-23 |
| §2.2 L601 | Key mới dùng ngay; key cũ dùng tới hạn | `api-integration/web/logic-spec.md` L450 §15 (tầng `/v1` ngoài source) | Spec admin không nói |
| §2.2 L602 | `lme_live_sk_<32hex>`, cấp theo LOA | `api-integration/web/logic-spec.md` L362 BR-09 | Khớp |
| §2.2 L606 · §2.8 L741 | 403 `no longer active` chỉ khi dữ liệu không nhất quán | `api-integration/web/logic-spec.md` L301 – L310 §9 | Trái → JS-24 |
| §2.2 L608 | Key read gọi API ghi → 403 | `api-integration/web/logic-spec.md` L359 BR-06 ("áp quyền do Public API ngoài") | Spec admin không nói |
| §2.6 L680 – L684 | Idempotency theo API key; trạng thái đang xử lý; lưu response | `api-integration/web/logic-spec.md` L403 (`api_idempotency_keys`: UNIQUE `api_key_id` + key, `status` 0 / 1, `response_body`) | Khớp |
| §2.6 L680 | Lưu ≥ 24 giờ rồi dọn định kỳ | `api-integration/web/logic-spec.md` L452 (job dọn chưa có trong source) | Spec admin không nói |
| §2.5 L649 | 429 không hiện ở 送信エラー一覧 | `error-message/feature-spec.md` L580 – L591 (enum nguồn không có API) | Spec admin không nói |
| §3.1 L778 | `line_names` gần đúng theo LINE名 / システム表示名 | `friend-list/web/logic-spec.md` L404 (`friend_name`: `name` / `view_name` LIKE) | Khớp |
| §3.1 L779 | `tag_ids` chỉ OR; không có `tag_names` | `friend-filter` (web có AND / OR) | Khớp (API hẹp hơn web) |
| §3.1 L780 | `emails` khớp chính xác | `friend-list/web/logic-spec.md` L395 (keyword web tìm LIKE trên email) | Spec admin không nói (khác tính năng; live F-16: không phân biệt hoa thường + trim) |
| §3.1 L781 – L782 | Lọc theo ngày kết bạn JST | `friend-list/feature-spec.md` L186 (`followed_at`) | Khớp |
| §3.1 L798 | Thứ tự ngày kết bạn mới nhất trước | `friend-list/web/logic-spec.md` L76 (`followed_at DESC`) | Khớp |
| §3.1 L798 | Gồm friend chặn OA / bị LME chặn / ẩn | `friend-list/web/logic-spec.md` L44, L61 (`is_blocked = 0`) · `friend-list/feature-spec.md` L474 BR-03 | Khác web — Leader đã quyết không flag |
| §3.1 L799 – L800 | `added_time`; `friendtype` new / old | `friend-list/feature-spec.md` L451 (`followed_at` + `is_old_friend`) | Khớp |
| §3.2 L895 – L897 | `system_name` = -1 · `email` = -3 · `phone` = -2 | `friend-information/web/logic-spec.md` L418 – L430 BR-10 | Khớp |
| §3.2 L899 | `friend_info[]` chỉ gồm field có giá trị | `friend-information/db/db-mapping.md` L93 (`friend_information_value` theo friend) | Khớp |
| §3.2 L903 | POINT đọc ra là number, có thể thập phân | `friend-list/feature-spec.md` L203 (Number input) | Spec admin không nói về thập phân |
| §3.2 L903 | DATE dạng cũ (`2026/1/5`) được chuẩn hoá | `detail-friend/web/logic-spec.md` L293 (web nhận `Y-m-d` hoặc `Y/m/d`) | Khớp |
| §3.2 L903 | SELECT trả label; -6 trả tên tỉnh | `friend-information/db/db-mapping.md` L93 (lưu option text) · L455 (`province`) | Khớp (live F-12: có giá trị -6 ngoài 47 tỉnh) |
| §3.2 L903 | IMAGE / FILE trả URL | `detail-friend/feature-spec.md` L363 · `web/api-spec.md` L108, L800 – L808 | Trái → JS-17 |
| §3.2 L907 | `scenarios[].status` following / completed / stopped | `scenario/db/db-mapping.md` L126, L139 – L143 | Khớp (spec không nói map 1–1) |
| §3.2 L907 · §6.2 L2105 | Trạng thái scenario sau khi LME chặn friend | `friend-list/feature-spec.md` L479 BR-08 · `scenario/db/db-mapping.md` L126 | Trái → JS-25 |
| §4.1 L1003 | Màn quản trị không hiện tag ID | `tag-management/ui/ui-spec.md` (không có cột ID) | Khớp |
| §4.1 L1020 | Không gồm tag đã xoá | `tag-management/feature-spec.md` L634 BR-08 | Khớp |
| §4.1 L1020 | ID giảm dần, khác thứ tự kéo-thả | `tag-management/feature-spec.md` L580, L641 BR-15 | Khác web — docs ghi rõ |
| §4.1 L1023 | `friend_count` | `tag-management/feature-spec.md` L578 (`count_user_tag`) | Khớp |
| §4.2 L1082 | Trả cả field 画像 / PDF | `friend-information/web/logic-spec.md` L62 · `feature-spec.md` L390, L424 – L425 | Trái → JS-22 |
| §4.2 L1082 | Thứ tự field custom | `friend-information` (field theo folder) | Docs im lặng |
| §4.2 L1085 · §6.1 L1958 · §6.2 L2104 | IMAGE / FILE không cập nhật qua `/do_action` | `action-settings/db/db-mapping.md` L858 – L868 §6.3 (type 4 / 5 "Không hiển thị trong action") | Khớp action web (màn 友だち詳細 upload được — `detail-friend/feature-spec.md` L363; docs không nói) |
| §4.2 L1086 · §8.1 L2378 | `options` chỉ SELECT; -6 cố định 47 | `bill-item/feature-spec.md` L377 · `friend-information/web/logic-spec.md` L433 | Khớp |
| §4.3 L1174 | Không gồm scenario đã xoá | `scenario/feature-spec.md` L469 (xoá cascade) | Khớp |
| §4.3 L1174 | Thứ tự ID giảm dần | `scenario/web/logic-spec.md` L35, L88 · `feature-spec.md` L61 – L62 | Trái → JS-21 |
| §4.3 L1177 – L1179 | 3 số đếm = 購読中 / 読了済 / 途中で終了 | `scenario/feature-spec.md` L72 – L74, L384 – L386 | Khớp nhãn |
| §4.3 L1177 – L1179 | Số đếm là counter cache, không realtime | `scenario/feature-spec.md` L384 – L386 | Docs im lặng |
| §4.4 L1243 | Loại template con / template nội bộ | `message-template/feature-spec.md` L98 (`in_park = 0`) | Khớp |
| §4.4 L1243 | Không gồm template trong thư mục đã xoá | `message-template/feature-spec.md` L301 (xoá thư mục = xoá cứng template bên trong) | Khớp |
| §4.4 L1243 | Thư mục 未分類 đứng đầu | `message-template/feature-spec.md` L299 | Khớp |
| §4.4 L1243 | Trong thư mục: `position` giảm dần | `message-template/feature-spec.md` L99 · `web/logic-spec.md` L520 – L529 §7.14 | Trái → JS-11 |
| §4.5 L1304 | Danh sách 対応ステータス, không phân trang | `chat-setting/feature-spec.md` L56 | Khớp |
| §4.5 L1304 | Thứ tự trả về | `chat-setting/feature-spec.md` L56 (`position ASC, id DESC`) | Docs im lặng |
| §5.1 L1362 | Không gắn 送信者プロフィール | `chat-11/feature-spec.md` L476 BR-14 | Khác web — docs ghi rõ |
| §5.1 L1364 | Cùng nội dung nhiều friend → `scenario.start` | `detail-friend/web/logic-spec.md` L244 – L250 | Trái → JS-6 |
| §5.1 L1364 | Tin API hiện ở chat 1:1, đếm 配信通数 như gửi từ màn quản trị | `chat-11/feature-spec.md` L469 BR-07 | Khớp |
| §5.1 L1373 – L1378 · §8.2 L2393 – L2396 | Text 5.000 · ảnh JPEG/PNG 10 MB · video MP4 200 MB · audio 200 MB | `message-template/feature-spec.md` L443, L620 · `ui/ui-spec.md` L351 – L352 | Khớp |
| §5.1 L1379 · L1395 · §8.2 L2396 | Audio nhận MP3 | `message-template/ui/ui-spec.md` L352 · `feature-spec.md` L443 · `chat-11/web/api-spec.md` L305 | Trái → JS-8 |
| §5.1 L1396 | `preview_url` bỏ trống → dùng `url` | `chat-11/web/api-spec.md` L303 (web resize 1040px + thumbnail 240px) | Khác web — docs nói hành vi API (không nói khác web) |
| §5.1 L1384 | `[FRIEND_INFO_*]` built-in + custom (lưu dạng ID mã hoá) | `message-template/web/logic-spec.md` L501 – L518 §7.13 | Khớp |
| §5.1 L1384 | `{name}` / `[date…]` / `[remain]` | — | Spec admin không nói |
| §5.1 L1384 | URL trong text rút gọn theo cài đặt bot | `chat-11/feature-spec.md` L477 BR-15 | Khớp |
| §5.1 L1398 · §5.2 L1518 | `mark_confirmed`; không áp 「返信時の自動確認済み変更」 | `chat-11/feature-spec.md` L470 BR-08 | Khác web — docs ghi rõ |
| §5.1 L1415 | 403 trần 1.000 tin Free | `chat-11/feature-spec.md` L469 BR-07 | Khớp rule (câu chữ khác web 「配信数上限に達しています」 — Leader đã OK câu API, tham khảo) |
| §5.1 L1415 · §2.8 L721 | 403 hết hạn mức LINE OA lúc nhận request | `error-message/job/job-spec.md` L439, L442, L545 – L547 | Trái → JS-13 |
| §5.1 L1415 | 422 bot hết hạn > 7 ngày | `scenario/feature-spec.md` L598 | Khớp |
| §5.1 L1415 | 422 friend bị chặn | `chat-11/feature-spec.md` L471 BR-09 | Khớp rule (câu chữ khác web, tham khảo) |
| §5.1 L1409 · §5.4 L1723 | Tin gửi lỗi không có trong `/conversations/detail` | `chat-11` (không mô tả hiển thị tin lỗi) | Spec admin không nói |
| §5.x (không có mục) | Tin gửi qua API có tính vào 配信数アラート không | `notify-setting/feature-spec.md` L560 – L571 | Docs im lặng |
| §5.2 L1503 | Gửi được mọi loại template; nhóm → nhiều tin | `message-template/feature-spec.md` L39 | Khớp |
| §5.2 L1503 | Template nhóm có cài đặt gửi trễ 2 – 5 giây | `message-template/feature-spec.md` L233 – L235, L794 (`is_delay_message`) | Docs im lặng |
| §5.2 L1517 | `edited_content` ≤ 5.000 | `message-template/feature-spec.md` L620 | Khớp |
| §5.2 L1535 | Template đơn rỗng: 200 rồi lỗi gửi | `error-message/job/job-spec.md` L437 (lỗi `006`) | Khớp |
| §5.3 L1591 · L1620 | Favorite trước, rồi tin mới nhất | `chat-11/feature-spec.md` L464 BR-02 | Khớp |
| §5.3 L1591 · L1621 | Danh sách = chat 1:1; ID dùng được cho `/friends/detail`, `/do_action` | `chat-11/feature-spec.md` L119 – L120 | Trái → JS-2 |
| §5.3 L1589 | Friend bị chặn chỉ ra khi `display_status=all` | `chat-11/feature-spec.md` L119 | Trái → JS-16 |
| §5.3 L1589 · L1626 | `last_message_date` đổi khi staff trả lời | `chat-11/feature-spec.md` L57 | Khớp |
| §5.3 L1600 · L1627 | `confirm_status` 0 = 確認済み / 1 = 未確認 | `chat-11/db/db-mapping.md` L486 – L487 | Khớp |
| §5.3 L1601 – L1602 | Lọc theo 対応ステータス ID / tên | `chat-setting/feature-spec.md` L56 | Khớp |
| §5.3 L1601 | Xoá 対応ステータス → hội thoại về null, ID cũ mất | `chat-setting/feature-spec.md` L86, L312 BR-02 | Docs im lặng |
| §5.3 L1603 – L1606 | `line_names` theo LINE名 / システム表示名; tag AND / OR | `chat-11/feature-spec.md` L121 – L122, L466 BR-04 | Khớp |
| §5.3 L1607 | `display_status` display / hidden / all | `chat-11/feature-spec.md` L119 – L120 | Khớp |
| §5.4 L1700 | Free 180 ngày / trả phí 365 ngày | — | Spec admin không nói |
| §5.4 L1729 – L1731 | `display_status` / `block_status` / `favorite` | `chat-11/db/db-mapping.md` (`is_hide`, `is_blocked`, `is_bookmark`) · `friend-list/feature-spec.md` L472 BR-01 (`blocked_by`) | Khớp |
| §5.4 L1779 | Log hệ thống: null hoặc 4 chuỗi cố định | `chat-11/ui/ui-spec.md` L88 – L89 | Trái → JS-15 |
| §6.2 L2105 unblock | Bỏ chặn có tạo log không | `friend-list/web/logic-spec.md` L173 (web tạo message unblock) | Docs im lặng (live F-18: API không tạo log) |
| §6.1 L1945 | Validate trước, all-or-nothing; thứ tự thực thi; friend LOA khác bị bỏ qua | — | Spec admin không nói — chỉ có ở hợp đồng API |
| §6.1 L1947 tag.add | Action của tag: テンプレート / タグ / 友だち情報 / ステップ配信 / その他 | `tag-management/feature-spec.md` L742 | Khớp |
| §6.1 L1947 tag.add | 1度のみ: gắn lại sau khi gỡ thì chạy lại | `tag-management/feature-spec.md` L633 BR-07 | Trái → JS-5 |
| §6.1 L1947 人数上限 | Không gắn, không lỗi; action đạt giới hạn 1 lần / friend hoặc mỗi lần | `tag-management/feature-spec.md` L631 – L632 BR-05, BR-06 · `db/db-mapping.md` L461 – L462 | Khớp |
| §6.1 L1947 friend_info | Action ở 選択肢 / 年月日 / ポイント; 記述 không có; chế độ 1 lần không chạy lại | `friend-information/feature-spec.md` L417 – L426 BR-02 · L463 – L466 BR-04 · `action-settings/db/db-mapping.md` L858 – L868 | Khớp |
| §6.1 L1947 friend_info | ポイント chạy khi "bằng đúng" giá trị | `friend-information/feature-spec.md` L426 BR-02 | Trái → JS-14 |
| §6.1 L1947 scenario | 1 friend 1 scenario; start dừng scenario cũ, xoá step chờ | `detail-friend/web/logic-spec.md` L244 – L250 | Khớp |
| §6.1 L1947 scenario | > 10 lần / giờ → bỏ qua | `scenario/job/job-spec.md` L259 – L265 · `feature-spec.md` L601 | Trái → JS-3 |
| §6.1 L1947 tag + scenario | Scenario chọn trực tiếp trong tag thắng; action scenario của tag không xác định | `tag-management/feature-spec.md` L605, L742 | Trái → JS-20 |
| §6.1 L1947 blocked OA | Tag / friend info / trạng thái vẫn áp; action của tag vẫn chạy; `scenario.start` bị bỏ qua | `tag-management` · `action-settings` (không có rule friend chặn OA) | Spec admin không nói |
| §6.1 L1947 · §6.2 L2105 block | Dừng scenario, xoá step chờ, log 「ブロックしました」 | `detail-friend/feature-spec.md` L200 – L210 | Khớp |
| §6.2 L2105 block | Giữ 対応ステータス | `detail-friend/feature-spec.md` L205 · `web/api-spec.md` L362 | Trái → JS-10 |
| §6.1 L1947 unblock | Friend đang chặn OA → trạng thái về normal | `friend-list/feature-spec.md` L472 – L473 BR-01, BR-02 · `web/logic-spec.md` L168 – L176 | Trái → JS-4 |
| §6.2 L2098 · L2105 | block / unblock / show / hide | `action-settings/shared-spec.md` L398 (1=ブロック, 2=解除, 3=表示, 4=非表示) | Khớp |
| §6.2 L2105 hide | Ẩn + 確認済み + log 「非表示しました」 | `chat-11/feature-spec.md` L467 BR-05 | Khớp |
| §6.2 L2105 favorite | Lên đầu `/conversations` | `chat-11/feature-spec.md` L464 BR-02 | Khớp |
| §6.1 L1963 · §6.2 L2097 | `attach` thay trạng thái hiện tại / `detach` gỡ | `action-settings/ui/ui-spec.md` L535 (「{name}をつける」 / 「ステータスを外す」) | Khớp |
| §6.1 L1961 | `stop` dừng scenario đang chạy, không xét `scenario_id` | `action-settings/web/logic-spec.md` L184 (停止 → `id=0`) | Khớp |
| §6.1 L1962 | `resume` + `start_from` = 途中から | `action-settings/web/logic-spec.md` L179, L181 | Khớp |
| §6.1 L1962 | `start_from` ≥ 1 bỏ step gửi ngay; `start_from` lớn hơn step cuối | — | Spec admin không nói (JP cũng im lặng phần vượt step cuối; live: completed + chạy 終了後シナリオ) |
| §6.1 L1947 配信上限 | Không kiểm trước; lỗi ghi vào lịch sử lỗi gửi | `error-message/feature-spec.md` L580 – L591 | Spec admin không nói |
| §6.1 L1947 操作の記録 | Ghi như chủ key thao tác | — | Spec admin không nói |
| §6.1 (không có mục) | `/do_action` trên friend bị LME chặn (`block`) | — | Spec admin không nói |
| §6.1 (không có mục) | Bot đang backup → chặn mọi thao tác ghi | `tag-management/feature-spec.md` L628 BR-02 · `friend-information/feature-spec.md` L481 BR-07 | Docs im lặng |
| §6.1 L1953 – L1954 | Tối đa 100 friend / 10 action | — | Spec admin không nói — chỉ có ở hợp đồng API |
| §6.1 L1959 · §6.2 L2104 | TEXT nhận chuỗi dài tuỳ ý | `friend-information/db/db-mapping.md` L93, L250 – L252 · `friend-list/feature-spec.md` L537 | Trái → JS-1 |
| §6.1 L1959 | -2 携帯電話 / -3 メールアドレス nhận chuỗi bất kỳ | `friend-list/feature-spec.md` L211 – L213, L478 BR-07 · `detail-friend/web/logic-spec.md` L291 | Trái → JS-18 |
| §6.1 L1959 | POINT số nguyên, cho âm | `friend-list/feature-spec.md` L203 (Number input) | Spec admin không nói (live F-05: `point_plus` / `point_minus` tràn 32-bit) |
| §6.1 L1959 | DATE chỉ nhận `YYYY-MM-DD` | `detail-friend/web/logic-spec.md` L293 (web nhận cả `Y/m/d`) | Khớp (API chặt hơn) |
| §6.1 L1960 | `option_id`; -6 = 1 … 47 | `bill-item/feature-spec.md` L377 | Khớp |
| §8.1 L2366 – L2378 | 9 built-in, không có -5 | `friend-information/web/logic-spec.md` L418 – L440 BR-10 (`d_5` 年齢 bị comment) | Khớp |

## Phụ lục B — Bảng phạm vi đối chiếu phần Webhook (nguồn: spec-features/admin)

Trạng thái: **Khớp** · **Trái** · **Docs im lặng** (admin có rule, JP không nói) · **Spec admin không nói** (JP có, admin không có cơ sở đối chiếu).

| # | Mục JP | Rule | Nguồn spec (admin) | Trạng thái | Live 24/11 |
|---|---|---|---|---|---|
| 1 | §1.1 L485, L491 | Có 2 cơ chế độc lập: API vào và Webhook転送 ra | webhook-relay feature-spec §1.2 | Khớp | — |
| 2 | §1.3 L514 | Webhook転送 dùng được ở mọi gói, kể cả Free | billing-plan: không có rule · webhook-relay BR-42 L954 (gate không xét gói) | Khớp (gián tiếp) — billing-plan không nói, cần kiểm chéo bằng bot Free | — |
| 3 | §1.3 L515 | Staff phải được chủ bot cấp quyền thì mới cấu hình được | webhook-relay §1.3 L67, §1.4 L74, BR-02 L913, BR-03 L914 · staff-management L1045 (danh sách `access_feature` chưa đủ) | Khớp một phần → JW-25 | — |
| 4 | §1.3 L520 | Kênh LINE chuyển tiếp mọi event, kể cả event LME không xử lý | BR-43 L955 · §2.8.1 L363 · rule Leader đã chốt (accountLink status 9 được forward) | Khớp với status 9. Trái ở phần lọc delivery / trùng / verify → JW-15. Status 3/5–8/10/30/31/33/50 **chưa chốt** | Body nguyên văn LINE |
| 5 | §1.3 L521, L526 | Kênh LME chỉ có tag + friend_info; form / scenario ngoài phạm vi | BR-45 L957 · §2.8.2 | Khớp | — |
| 6 | §1.5 L567–L568 | 2 dòng POST tới URL đã cấu hình | §1.2 | Khớp | — |
| 7 | 7.1 L2125 | 2 kênh có URL và công tắc riêng; đổi kênh này không ảnh hưởng kênh kia | BR-05 L916 · BR-13 L925 | Khớp | — |
| 8 | 7.1 L2130 | Kênh LINE gửi 「受信した直後（通常は数秒以内）」 | BR-43 L955 (gửi sau khi `HandlePostbackTask` xử lý xong) | Trái nhẹ → JW-17 | Trễ 2–4 s |
| 9 | 7.1 L2130, L2131 | Cột 認証: cả 2 kênh 「X-Lme-Signature ヘッダーあり」 | §1.2 L50 · BR-20 L932 · BR-44 L956 | **Trái** → JW-1 | Kênh LME có header · kênh LINE chưa kiểm |
| 10 | 7.1 L2131 | Kênh LME gửi ngay khi thao tác xong | §7.8 L1119+ (~1–3 s) | Khớp | 1–2 s (tag do タグ追加時アクション) |
| 11 | 7.1 L2135 | Secret khác nhau theo từng kênh, xem được trên màn | §1.2 L51 · §2.3 L227 · BR-20 L932 | **Trái** → JW-3 | Kênh LME: 1 giá trị cố định |
| 12 | 7.1 L2138 | Không gửi dữ liệu có trước lúc bật | §1.1 #6 L35 · §9.2 #9 L1219 | **Trái** (tuỳ vận hành) → JW-9 | — |
| 13 | 7.1 L2141 | Job đọc cấu hình theo chu kỳ 1 phút | BR-50 L962 · §7.2 | Khớp | — |
| 14 | 7.1 L2143 | Vừa bật: event có thể không gửi, không vào danh sách lỗi | §2.3 Luồng 2 bước 5 · §9.2 #7 L1217 | Khớp | — |
| 15 | 7.1 L2144 | Vừa tắt / đổi URL: đích cũ còn có thể nhận request ≤1 phút | §7.8 L1125–L1126 | Khớp. Hành vi event đang chờ retry thì JP không nói → JW-19 | — |
| 16 | 7.1 L2145 | Vừa tái tạo secret: xem 7.6 | §2.5 Luồng 7 · BR-23 L935 | Khớp (với kênh 2) | — |
| 17 | 7.2 L2151 | IP nguồn không cố định; không được lọc theo IP | — (admin không có rule về IP nguồn của job) | **Spec admin không nói** | — |
| 18 | 7.2 L2157 | Method POST | BR-44 L956 · BR-45 L957 | Khớp | — |
| 19 | 7.2 L2158 | `Content-Type: application/json; charset=utf-8` | §2.8.1 bước 4 L366 | Khớp. Header phụ (`Accept`, `User-Agent`) JP không nêu (NIT) | Content-Type khớp; có `User-Agent: okhttp/3.14.4` |
| 20 | 7.2 L2159 | Thành công = 2xx; LME không đọc body | BR-48 L960 | Khớp | — |
| 21 | 7.2 L2160 | Timeout 10s là **tổng** kết nối + chờ phản hồi | BR-48 L960 (10s **mỗi pha**, không có `callTimeout`) | **Trái** → JW-14 | — |
| 22 | 7.2 L2161 | Tối đa 3 lần (gồm lần đầu), cách 1 phút; chỉ retry khi timeout / 408 / 504 / 5xx | BR-31 L943 · BR-47 L959 · §3.8.5 · §1.6 L118 | Khớp | — |
| 23 | 7.2 L2161 | 1 event xử lý xong trong 「最長で約2分」 | §2.8.3 L396 | Trái nhẹ → JW-24 | — |
| 24 | 7.2 L2161 | Lỗi không-retry ghi ngay; lỗi retry ghi khi 3 lần đều hỏng; 1 sự cố = 1 dòng | BR-31 L943 · job-spec L161 | Khớp. Kênh 2: 1 dòng = cả lô → JW-20 | — |
| 25 | 7.2 L2162 | Không đảm bảo thứ tự | BR-50 L962 · §9.2 #42 L1252 | Khớp | — |
| 26 | 7.2 L2163 | Gửi trùng thì luôn mang cùng `X-Lme-Delivery-Id` | BR-47 L959 · §9.2 #17 L1227 · job-spec R-08 L683, R-11 L686 | Khớp (retry) / **Trái** (restart) → JW-5 | UUID ✓; trùng chưa kiểm |
| 27 | 7.3 L2171 | Không chuyển `X-Line-Signature` gốc | BR-44 L956 | Khớp | Kênh LME không có `X-Line-Signature`; kênh LINE chưa kiểm |
| 28 | 7.3 L2171 | Dùng `X-Lme-Signature` để xác nhận nguồn | §1.2 L50 · §1.1 #3 L32 · §9.2 #4 L1214 | **Trái** → JW-1, JW-4 | — |
| 29 | 7.3 L2171 | replyToken chỉ dùng 1 lần; LME dùng trước thì bên nhận không dùng lại được | BR-43 L955 (forward sau khi LME xử lý) | Khớp (gián tiếp) | — |
| 30 | 7.3 L2171 | Giữ Webhook URL ở LME thì link kết bạn / QR / nút 日程調整 vẫn chạy | — | **Spec admin không nói** | — |
| 31 | 7.3 L2173, L2180 | Gửi nguyên văn, không biến đổi | BR-34 L946 · BR-44 L956 · §9.2 #21 L1231 (cắt cụt >65.535 byte) | Khớp, trừ body lớn → JW-16 | Body nguyên văn LINE |
| 32 | 7.3 L2181 | Event media chỉ có content ID, không có file | BR-44 (body thô LINE) — admin không nói riêng về media | Khớp (gián tiếp) / Spec admin không nói | — |
| 33 | 7.3 L2182 | Bot xoá / hết hạn >7 ngày thì ngừng; cấu hình giữ nguyên | BR-42 L954 · BR-50 L962 | Khớp một phần → JW-18 | — |
| 34 | 7.3 L2183 | Kênh LINE có `X-Lme-Signature` + `Delivery-Id` + `Timestamp` | BR-44 L956 · §2.8.1 L366 | **Trái** (Signature) → JW-1 · Khớp (2 header còn lại) | Chưa kiểm header kênh LINE |
| 35 | 7.3 L2188–L2203 | SAMPLE body LINE + response 200 | BR-44 L956 (body thô) · BR-48 L960 (2xx) | Khớp | Body nguyên văn LINE |
| 36 | 7.4 L2208 | Gắn lại tag đã có thì không báo; gỡ rồi gắn lại thì báo | G-09 L1287 (không nói `tag_history` có ghi khi gắn lại tag đã có) | **Spec admin không nói** — cần kiểm chéo | — |
| 37 | 7.4 L2210 | Báo mọi lần gắn/gỡ tag, đăng ký/sửa/xoá friend_info | §2.8.2 L377 (liệt kê cả API `/do_action`) · job-spec L303 · R-23 L698 · G-09 L1287 | Khớp trên giấy / **Trái thực tế** → JW-2, JW-10 | `/do_action` không forward 10/10 |
| 38 | 7.4 L2210 | (không nói) gán lại friend_info cùng giá trị | §2.8.2 L377 (`friend_info_history` chỉ ghi khi giá trị đổi) | Docs im lặng | — |
| 39 | 7.4 L2218 | `lmessage_friend_id` integer, bắt buộc | BR-45 L957 | Khớp | — |
| 40 | 7.4 L2219 | `line_friend_id` rỗng thì là chuỗi `""` | job-spec L326 (`null`) · BR-45 L957 | **Trái** → JW-7 | String `U…` (bạn bè còn tồn tại; chưa thử trường hợp bị xoá) |
| 41 | 7.4 L2220–L2221 | `type` = tag/friend_info; `action` = add·remove / set·clear | §3.8.6 | Khớp. `tag_history.action` giá trị lạ → `add` (NIT, Docs im lặng) | — |
| 42 | 7.4 L2222 | `tag_id` integer, 1 tag mỗi phần tử | BR-45 L957 | Khớp | — |
| 43 | 7.4 L2223 | Trường chuẩn mang `field_id` âm, trường tuỳ biến mang ID dương | job-spec R-13 L688 (QA-015 chưa chốt) · csv-management L352–L353 · friend-information db-mapping L461 | Spec admin không nói chắc → JW-12 | Chưa kiểm |
| 44 | 7.4 L2224 | `value` = giá trị sau thao tác; `clear` thì không có `value` | §3.8.6 | Khớp. Định dạng `value` cho SELECT / DATE / POINT — Docs im lặng + Spec admin không nói | — |
| 45 | 7.4 L2234 | Tối đa 1.000 phần tử / request | BR-45 L957 (thực tế ≤500) · §1.6 L118 (`MAX_EVENTS_PER_REQUEST = 1000`) · job-spec L242 | Khớp giới hạn trên → JW-23 | — |
| 46 | 7.4 L2235 | 1 request chỉ chứa dữ liệu của 1 LOA | §2.8.2 bước 3 | Khớp | — |
| 47 | 7.4 L2229, L2236 | Gom nhiều thao tác vào 1 request; có thể chỉ có 1 phần tử | §2.8.2 | Khớp | 4 thao tác web gom 1 request |
| 48 | 7.4 L2241–L2267 | SAMPLE: tag và friend_info chung 1 request | BR-45 L957 (không bao giờ chung) | **Trái** → JW-13 | 4 thao tác web gom 1 request — chưa rõ có trộn loại |
| 49 | 7.4 (không có) | Payload kênh LME không có định danh bot, không có thời điểm phát sinh | BR-45 L957 | Docs im lặng (NIT; liên quan JW-6) | — |
| 50 | 7.5 L2274, L2279 | `X-Lme-Signature` có ở cả 2 kênh, giá trị khác nhau | §1.2 L50–L51 · BR-20 L932 | **Trái** → JW-1, JW-3 | Kênh LINE chưa kiểm |
| 51 | 7.5 L2279 | Giá trị = secret `whsec_…`, chỉ cần so sánh chuỗi | BR-46 L958 | Khớp (kênh 2). Chữ trên UI lệch → JW-22 | `whsec_…` 38 ký tự, cùng giá trị mọi request |
| 52 | 7.5 L2280 | `Delivery-Id` UUID, giữ nguyên qua 3 lần gửi | BR-47 L959 | Khớp (trừ JW-5) | UUID ✓ |
| 53 | 7.5 L2281 | `Timestamp` epoch ms = giờ gửi, mỗi lần retry có giá trị mới | §7.6 L1098 | Khớp | Epoch ms ≈ lúc gửi |
| 54 | 7.6 L2300 | Nguồn secret: 「当該LINE公式アカウントの署名シークレット」 + 「転送機能ごとに発行」 | §1.2 L51 (1 secret / bot) | **Trái** → JW-3, JW-11 | Kênh LME: 1 giá trị |
| 55 | 7.6 L2301 | Tiền tố `whsec_` | BR-17 L929 (`whsec_` + 32 ký tự = 38) | Khớp | 38 ký tự ✓ |
| 56 | 7.6 L2302 | Web huỷ secret cũ ngay; job còn gửi secret cũ ≤1 phút | BR-23 L935 · §2.5 | Khớp | — |
| 57 | 7.6 L2306–L2307 | Bên nhận chấp nhận cả secret cũ + mới ~2 phút | §2.5 (401 → `UNAUTHORIZED`, không retry, mất lô) | Khớp | — |
| 58 | 7.6 (không có) | Thiếu `LARAVEL_APP_KEY` thì job vẫn gửi nhưng không có header | §1.6 · BR-46 L958 | Docs im lặng (rủi ro vận hành) | — |
| 59 | 7.7 L2312 | Danh sách lỗi tách theo kênh | BR-25 L937 | Khớp. Chỉ 100 dòng, không lưu lần thành công — Docs im lặng | — |
| 60 | 7.7 L2314–L2316 | Luồng 3 lần gửi | BR-47 L959 · §7.5 | Khớp. Lỗi không-retry ở lần 2/3 ghi ngay — Docs im lặng | — |
| 61 | 7.7 L2324 | Không kết nối được / DNS lỗi → 「接続できませんでした」 | §3.8.5 `CONNECT_FAILED` (gồm cả lỗi SSL) | Khớp | — |
| 62 | 7.7 L2325, L2335 | 「—」/408/504 → 「タイムアウト（10秒）」 | §3.8.5 `TIMEOUT` | Khớp | — |
| 63 | 7.7 L2326–L2329 | 401/403 · 404 · 503 · 5xx khác | §3.8.5 | Khớp | — |
| 64 | 7.7 L2330 | Mã khác → cột mã hiện mã thật | §3.8.5 L822 `HTTP_ERROR` · §7.6 L1103 | Khớp cột mã. 「エラー内容」 = 「その他のエラー」 — Docs im lặng. 3xx → JW-8 | `okhttp/3.14.4` (đã biết phiên bản, 3xx chưa chạy) |
| 65 | 7.8 L2341 | Trả 2xx trong 10s | BR-48 L960 | Khớp (xem JW-14) | — |
| 66 | 7.8 L2342 | Dedupe theo `X-Lme-Delivery-Id` | BR-47 L959 · R-08 L683 | → JW-5 | — |
| 67 | 7.8 L2343 | Dùng `X-Lme-Timestamp` để xử lý thứ tự | §7.6 L1098 | **Trái** → JW-6 | ≈ lúc gửi |
| 68 | 7.8 L2344 | Cả 2 kênh: so chuỗi `X-Lme-Signature` với secret | BR-20 L932 · BR-44 L956 | **Trái** → JW-1 | — |
| 69 | 7.8 (không có) | URL đích: https, chỉ cổng 443, host public phân giải được, ≤1.024 ký tự, không trỏ `/line/callback/add` | BR-06 → BR-14, BR-11b | Docs im lặng | — |
| 70 | 7.8 (không có) | Endpoint không được redirect | §7.6 L1103 | Docs im lặng → JW-8 | — |
| 71 | 8.1 L2361, L2366–L2374 | ID trường chuẩn −1…−4, −6…−10 (không có −5) | csv-management L352–L353 · event-booking BR-20 L732 · friend-information db-mapping L461 | Khớp ID (đủ −1…−4, −6…−10 ở admin). History cho −7…−10 chưa rõ → JW-12 | — |
| 72 | 8.2 L2402–L2405 | Timeout 10s · retry 3 lần / 1 phút · 1.000 phần tử · cache 1 phút | BR-47 · BR-48 · BR-50 · §1.6 L118 | Khớp retry + cache. Timeout → JW-14; 1.000 → JW-23. Cache trạng thái bot ≤2 phút — Docs im lặng (NIT) | — |
| 73 | (vận hành) | Flag job `ENABLE_FORWARD_WEBHOOK_*` mặc định = 0: UI vẫn 「転送中」 nhưng không gửi gì | §1.6 · §9.2 #12 L1222 | Docs im lặng — điều kiện bắt buộc trước khi phát hành docs | Môi trường test 24/11 forward được ⇒ flag đang bật ở môi trường đó |
