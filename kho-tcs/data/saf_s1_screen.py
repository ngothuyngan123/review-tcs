# -*- coding: utf-8 -*-
"""FA-007 あいさつメッセージ — Nhóm 1-3: điều hướng 3 trang, khối thông tin đầu
trang, khối 友だち追加URL & QR.

Nguồn chính: 05. TCsLine_Setting kết bạn → tab「Improve setting add fr 2.0」
(05/2025 → 03/2026, tab master còn sống). Số dòng `r<n>` ở cột Ghi chú là dòng của
tab master, trừ khi ghi rõ file/tab khác.
"""
from _common import tc

NEW = ("- Đăng nhập Admin của 1 bot đã liên kết LINE OA (role 主管理者)\n"
       "- Vào Sidebar →「友だち追加設定」→「あいさつメッセージ」→ trang 新規友だち用\n"
       "  (/basic/setting-add-friend)")
OLD = ("- Đăng nhập Admin của 1 bot đã liên kết LINE OA\n"
       "- Mở trang 既存友だち用 (/basic/setting-add-friend-old)")
UNB = ("- Đăng nhập Admin của 1 bot đã liên kết LINE OA\n"
       "- Mở trang ブロック解除時用 (/basic/setting-add-friend-unblock)")

S1 = [
    # ═══════════ 1. Điều hướng & khung 3 trang ═══════════
    tc("Điều hướng & khung 3 trang", "FUNC-001", "Normal",
       "Mở đủ 3 trang あいさつメッセージ từ menu — đúng URL, đúng sub-title",
       NEW,
       "1. Đăng nhập Admin, chọn 1 bot\n"
       "2. Mở lần lượt 3 mục con của「あいさつメッセージ」trên sidebar\n"
       "3. Với mỗi trang: đọc thanh URL + sub-title phía trên tiêu đề",
       "3 trang: 新規友だち用 · 既存友だち用 · ブロック解除時用",
       "- Trang 1: URL /basic/setting-add-friend · sub-title「新規友だち用」\n"
       "- Trang 2: URL /basic/setting-add-friend-old · sub-title「既存友だち用」\n"
       "- Trang 3: URL /basic/setting-add-friend-unblock · sub-title「ブロック解除時用」\n"
       "- Cả 3 trang đều có title chính「あいさつメッセージ設定」\n"
       "- Không trang nào lỗi 404/500, console không có lỗi JavaScript",
       note="Nguồn: r4 (Check điều hướng), r118, r256 + feature-spec.md §2.1-2.3. "
            "TC gốc chỉ có tiêu đề『Check điều hướng』, không có kết quả mong đợi — expected do AI "
            "viết bám ui-spec.md:39/92/131, cần Leader xác nhận."),

    tc("Điều hướng & khung 3 trang", "UI-001", "Normal",
       "Cả 3 trang hiển thị đủ 2 tab メッセージ・アクション設定 và テスト方法, tab 1 active mặc định",
       NEW,
       "1. Mở lần lượt 3 trang あいさつメッセージ\n"
       "2. Quan sát dải tab ngay dưới khối thông tin đầu trang\n"
       "3. Click tab「テスト方法」rồi quan sát thanh URL và nút cuối trang",
       "3 trang: add_new / add_old / unblock",
       "- Mỗi trang có đúng 2 tab:「メッセージ・アクション設定」và「テスト方法」\n"
       "- Tab「メッセージ・アクション設定」đang active khi vừa vào trang\n"
       "- Click tab「テスト方法」→ đổi nội dung ngay, KHÔNG reload trang (URL không đổi)\n"
       "- Nút「保存」vẫn hiển thị cuối trang kể cả khi đang ở tab テスト方法",
       note="Nguồn: r5 (Check UI) + ui-spec.md:60-62, :205. Gộp 3 trang vì cùng 1 kết quả."),

    tc("Điều hướng & khung 3 trang", "UI-001", "Normal",
       "Title chính「あいさつメッセージ設定」hiển thị đúng trên cả 3 trang",
       NEW,
       "1. Mở lần lượt 3 trang\n"
       "2. Đọc dòng tiêu đề chính",
       "3 trang: add_new / add_old / unblock",
       "- Cả 3 trang hiển thị nguyên văn「あいさつメッセージ設定」\n"
       "- Không trang nào còn tên cũ「友だち追加時設定」ở tiêu đề",
       note="Nguồn: r6, r120, r258. Gộp 3 trang vì cùng 1 kết quả."),

    tc("Điều hướng & khung 3 trang", "UI-001", "Normal",
       "Trang tải xong tự lấy cấu hình — hiển thị lại đúng tin nhắn và action đã lưu",
       NEW + "\n- Trang 新規友だち用 đã lưu sẵn 1 tin nhắn và 2 action",
       "1. Mở trang 新規友だち用\n"
       "2. Chờ trang tải xong\n"
       "3. Quan sát ô nhập tin nhắn và danh sách action dưới nút アクション追加・編集\n"
       "4. F5 tải lại trang, quan sát lại",
       "Tin nhắn:「{name}さん、友だち追加ありがとうございます！」(có ký tự xuống dòng) · "
       "2 action type テキスト",
       "- Ô nhập hiển thị đúng nội dung tin nhắn đã lưu, giữ nguyên ký tự xuống dòng\n"
       "- Danh sách action hiển thị đủ 2 action, đúng thứ tự đã lưu\n"
       "- Sau F5 nội dung không đổi, không bị rỗng",
       note="Nguồn: r51 + feature-spec.md §2.1. Đối chứng live MCP dev 2026-08-26: API lấy cấu hình "
            "trả về {actionId, message, detailAction[], urlAddFriend, qrCode}."),

    tc("Điều hướng & khung 3 trang", "FUNC-001", "Normal",
       "Bot chưa từng lưu cấu hình — vào trang vẫn hiển thị bình thường, không báo lỗi",
       "- Có 1 bot MỚI liên kết LOA, chưa từng mở/lưu màn あいさつメッセージ",
       "1. Đăng nhập Admin, chọn bot mới\n"
       "2. Mở lần lượt 3 trang あいさつメッセージ\n"
       "3. Quan sát nội dung trang\n"
       "4. Bấm 保存 khi chưa nhập gì, rồi mở lại trang",
       "Bot mới, chưa có cấu hình chào mừng",
       "- Cả 3 trang mở được, KHÔNG hiện lỗi『không tìm thấy cấu hình』\n"
       "- Ô nhập tin nhắn rỗng, bộ đếm hiển thị 0/5,000\n"
       "- Khối action hiển thị「エルメアクションは登録されていません」\n"
       "- Bấm 保存 thành công, mở lại trang vẫn rỗng và không lỗi",
       note="Nguồn: feature-spec.md §5 BR-01 (tự tạo cấu hình khi bot chưa có). Corpus TCs KHÔNG có "
            "case này — TC do AI bổ sung từ spec, cần Leader xác nhận.",
       spec="Đã hỏi leader"),

    tc("Điều hướng & khung 3 trang", "UI-003", "Abnormal",
       "Mất mạng lúc trang đang tải cấu hình — không hiện màn rỗng như thể chưa cấu hình",
       NEW + "\n- Trang 新規友だち用 đã lưu sẵn tin nhắn + action\n"
             "- Mở DevTools → tab Network",
       "1. Ở DevTools chọn chế độ Offline\n"
       "2. Mở trang 新規友だち用\n"
       "3. Quan sát ô nhập tin nhắn, danh sách action, thông báo trên màn\n"
       "4. Bật mạng lại, F5 và quan sát",
       "Ngắt mạng đúng thời điểm trang gọi API lấy cấu hình",
       "- KHÔNG hiển thị ô tin nhắn rỗng như thể chưa từng cấu hình (false success)\n"
       "- Có dấu hiệu lỗi hoặc trạng thái loading rõ ràng để admin biết chưa tải được dữ liệu\n"
       "- Sau khi bật mạng và F5, dữ liệu cũ hiện lại nguyên vẹn, không bị mất",
       note="TC do AI bổ sung (UI-003 — rủi ro false success: admin tưởng chưa cấu hình rồi bấm 保存 "
            "sẽ XÓA cấu hình cũ). Corpus không có. Cần Leader xác nhận.",
       spec="Spec không ghi"),

    # ═══════════ 2. Khối thông tin đầu trang ═══════════
    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Info box trang 新規友だち用 — đúng 3 mảnh text và marker 新規友だち",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Đọc nguyên văn nội dung trong info box (khối có icon)",
       "Trang add_new",
       "- Info box ghép đủ 3 mảnh:「このページで設定したメッセージ・アクションは」+ marker "
       "「新規友だち」+「のみ稼働します。」\n"
       "- Marker「新規友だち」được tô nổi bật khác phần text còn lại\n"
       "- Icon minh họa hiển thị đủ, không vỡ ảnh",
       note="Nguồn: r25-r30 + ui-spec.md:44-46."),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Info box trang 既存友だち用 — có thêm dòng lưu ý về friend tự động import",
       OLD,
       "1. Mở trang 既存友だち用\n"
       "2. Đọc nguyên văn info box",
       "Trang add_old",
       "- Dòng 1:「このページで設定したメッセージ・アクションは」+ marker「既存友だち」+"
       "「のみ稼働します。」\n"
       "- Dòng 2 (chỉ trang này mới có):「認証済みアカウントを接続した時に、自動で取得される"
       "既存の友だちにはアクションは稼働しません。」",
       note="Nguồn: r123-r127 + ui-spec.md:99-102. Đây là điểm KHÁC trang 新規 → tách TC riêng."),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Info box trang ブロック解除時用 — marker ブロックを解除した友だち",
       UNB,
       "1. Mở trang ブロック解除時用\n"
       "2. Đọc nguyên văn info box",
       "Trang unblock",
       "- Info box có marker「ブロックを解除した友だち」(KHÔNG phải 新規友だち / 既存友だち)\n"
       "- Kết câu「のみ稼働します」",
       note="Nguồn: r261-r265 + feature-spec.md §2.3."),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Link phụ đầu trang — 2 trang kết bạn dùng 流入経路, trang unblock dùng ブロック解除経路",
       NEW,
       "1. Mở trang 新規友だち用, đọc link phụ cạnh tiêu đề\n"
       "2. Làm tương tự với trang 既存友だち用 và ブロック解除時用",
       "3 trang",
       "- Trang 新規友だち用 và 既存友だち用:「友だちの流入経路を分析したい場合はこちら」\n"
       "- Trang ブロック解除時用:「友だちのブロック解除経路を分析したい場合はこちら」\n"
       "- Cả 3 link đều đổi con trỏ thành hình bàn tay khi hover",
       note="Nguồn: r349, r355, r375 + ui-spec.md:43, :98, :137. Giữ chung 1 TC vì cùng 1 phép so "
            "sánh, giá trị mong đợi của từng trang đã liệt kê đủ."),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Click link 友だちの流入経路を分析したい場合はこちら — hiện khối giải thích QRコードアクション",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Click link「友だちの流入経路を分析したい場合はこちら」\n"
       "3. Đọc nội dung hiện ra",
       "Trang add_new",
       "- Hiện khối nội dung tiêu đề「流入経路（友だち追加経路）を分析したい場合」\n"
       "- Nội dung nêu: dùng QRコードアクション để phân tích nguồn và cài tin nhắn/action riêng "
       "cho từng nguồn\n"
       "- Trong nội dung có hyperlink「QRコードアクション」",
       note="Nguồn: r349. Trang unblock (r375) nội dung nói về ブロック解除経路 — xem TC kế."),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Click link phân tích trên trang ブロック解除時用 — nội dung nói về ブロック解除経路",
       UNB,
       "1. Mở trang ブロック解除時用\n"
       "2. Click link「友だちのブロック解除経路を分析したい場合はこちら」\n"
       "3. Đọc nội dung hiện ra",
       "Trang unblock",
       "- Nội dung nêu phân tích「ブロック解除経路」(KHÔNG phải 友だち追加経路)\n"
       "- Có hyperlink「QRコードアクション」",
       note="Nguồn: r375 (nội dung đối chiếu r355 khối trang old). Kết quả KHÁC trang 新規 → "
            "tách TC riêng."),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Đóng khối giải thích 流入経路 — click ra ngoài hoặc click lại chính link đều tắt",
       NEW,
       "1. Mở trang 新規友だち用, click link 流入経路 để hiện khối giải thích\n"
       "2. Click ra vùng trống bên ngoài → quan sát\n"
       "3. Click lại link 流入経路 để mở, rồi click chính link đó lần nữa → quan sát",
       "Trang add_new",
       "- Bước 2: khối giải thích tắt\n"
       "- Bước 3: khối giải thích tắt (click lại link đang mở = đóng)",
       note="Nguồn: r350, r351."),

    tc("Khối thông tin đầu trang", "REG-URL-001", "Normal",
       "Click hyperlink QRコードアクション — mở TAB MỚI sang màn QR landing của đúng bot",
       NEW,
       "1. Mở trang 新規友だち用, nhập 1 tin nhắn nhưng CHƯA bấm 保存\n"
       "2. Click link 流入経路 → click hyperlink「QRコードアクション」\n"
       "3. Quan sát tab trình duyệt\n"
       "4. Quay lại tab あいさつメッセージ, kiểm tra ô nhập tin nhắn",
       "Tin nhắn nháp: test chua luu",
       "- Mở TAB MỚI, tab あいさつメッセージ vẫn còn nguyên\n"
       "- Tab mới là màn QRコードアクション của ĐÚNG bot đang chọn\n"
       "- Nội dung nháp ở tab cũ không bị mất",
       note="Nguồn: r352, r356, r376. Lặp ở cả 3 trang, cùng kết quả → gộp 1 TC. "
            "Bước 4 (giữ nội dung nháp) do AI bổ sung theo FUNC-DRAFT-001."),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Click chữ 新規友だち trong info box — hiện tooltip 「…新規友だち のみ稼働します。」",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Thử click marker/tiêu đề「新規友だち用」ở đầu trang → quan sát\n"
       "3. Click vào chữ「新規友だち」trong info box → đọc nội dung hiện ra",
       "Trang add_new",
       "- Marker/tiêu đề「新規友だち用」ở đầu trang KHÔNG click được\n"
       "- Click chữ「新規友だち」trong info box → hiện tooltip:"
       "「このページで設定したメッセージ・アクションは 新規友だち のみ稼働します。」\n"
       "- KHÔNG hiện popup định nghĩa「新規友だちとは？」",
       note="✅ Leader chốt MT-05 (2026-10-23): marker ở đầu trang không click được; click chữ "
            "新規友だち / 既存友だち chỉ hiện tooltip「…のみ稼働します。」, KHÔNG có popup 〜とは？. "
            "Khối r353 (mô tả popup 新規友だちとは？) bị loại. Việc sửa spec: bổ sung tooltip vào "
            "ui-spec.md §SCR-SAF-01/02.",
       spec="Đã hỏi leader"),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Click chữ 既存友だち trong info box — hiện tooltip 「…既存友だち のみ稼働します。」",
       OLD,
       "1. Mở trang 既存友だち用\n"
       "2. Thử click marker/tiêu đề「既存友だち用」ở đầu trang → quan sát\n"
       "3. Click vào chữ「既存友だち」trong info box → đọc nội dung hiện ra",
       "Trang add_old",
       "- Marker/tiêu đề「既存友だち用」ở đầu trang KHÔNG click được\n"
       "- Click chữ「既存友だち」trong info box → hiện tooltip:"
       "「このページで設定したメッセージ・アクションは 既存友だち のみ稼働します。」\n"
       "- KHÔNG hiện popup định nghĩa「既存友だちとは？」",
       note="✅ Leader chốt MT-05 (2026-10-23): xem TC trên. Khối r357 (mô tả popup 既存友だちとは？) "
            "bị loại; thay bằng tooltip「…既存友だち のみ稼働します。」.",
       spec="Đã hỏi leader"),

    tc("Khối thông tin đầu trang", "UI-001", "Normal",
       "Hover và click ảnh minh họa trong info box — không có tác dụng gì",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Rê chuột qua ảnh minh họa trong info box → quan sát\n"
       "3. Click vào ảnh minh họa → quan sát",
       "Trang add_new",
       "- Hover ảnh: không hiện tooltip, không đổi trạng thái\n"
       "- Click ảnh: không mở link, không mở modal, trang không đổi",
       note="Nguồn: r25, r26, r123."),

    # ═══════════ 3. 友だち追加URL & QR ═══════════
    tc("友だち追加URL & QR", "UI-001", "Normal",
       "2 khối URL thêm bạn (通常の友だち追加URL / 広告API連携用友だち追加URL) hiển thị đủ thành phần, "
       "không còn link giải thích",
       NEW + "\n- Bot đã kết nối 広告API連携 (Google hoặc Meta), đã chọn đích, 送信の有効 = ON",
       "1. Mở trang 新規友だち用\n"
       "2. Quan sát thứ tự và thành phần của các khối URL thêm bạn\n"
       "3. Đối chiếu URL khối trên với URL kết bạn LINE của bot; URL khối dưới với URL ở modal "
       "link quảng cáo của màn「広告API連携設定」(cùng bot)",
       "Bot đã liên kết LOA, đã kết nối quảng cáo",
       "- Có 2 khối theo thứ tự: trên「通常の友だち追加URL」, dưới「広告API連携用友だち追加URL」\n"
       "- Khối「通常の友だち追加URL」: URL dạng https://line.me/R/ti/p/%40<line_id của bot>, nút copy, "
       "ảnh QR hiển thị được (không vỡ ảnh, không 404), nút download QR\n"
       "- Khối「広告API連携用友だち追加URL」: URL đo lường của LME, trùng URL ở modal link quảng cáo "
       "của cùng bot; có nút copy, ảnh QR, nút download QR\n"
       "- KHÔNG còn link「LINE公式アカウントの友だち追加URLとの違い」",
       note="✅ Leader chốt 2026-12-01 (review #40451 C1): cập nhật theo design 広告API連携 ngày "
            "13/10 — label cũ「友だち追加URL」đổi thành「通常の友だち追加URL」, thêm khối"
            "「広告API連携用友だち追加URL」, bỏ link「LINE公式アカウントの友だち追加URLとの違い」"
            "(nội dung chuyển vào ghi chú khối thường — TC-SAF-28). Đối chứng Studio task #364 NEW-117. "
            "Bot CHƯA kết nối quảng cáo: khối quảng cáo / ghi chú ẩn hay hiện chưa chốt (U-88) — chưa "
            "chấm. Nguồn bản cũ: r9, r21, r22 + ui-spec.md:50-56."),

    tc("友だち追加URL & QR", "UI-001", "Normal",
       "Khối 友だち追加URL trên trang 既存友だち用 và ブロック解除時用 — nằm ở TAB テスト方法",
       OLD,
       "1. Mở trang 既存友だち用 → click tab「テスト方法」→ tìm khối「友だち追加URL」\n"
       "2. Mở trang ブロック解除時用 → click tab「テスト方法」→ tìm khối「友だち追加URL」\n"
       "3. Ở mỗi trang kiểm tra: URL, nút copy, ảnh QR, nút tải, link giải thích\n"
       "4. So URL/QR với trang 新規友だち用\n"
       "5. Quay lại tab「メッセージ・アクション設定」của 2 trang này → xác nhận KHÔNG có khối URL/QR",
       "Trang add_old và unblock, cùng 1 bot",
       "- CẢ HAI trang đều có khối 友だち追加URL (đủ URL, nút copy, QR, nút tải, link giải thích), "
       "nhưng hiển thị ở TAB「テスト方法」— KHÔNG ở tab「メッセージ・アクション設定」\n"
       "- URL và QR trùng khớp với trang 新規友だち用 (cùng bot → cùng URL kết bạn)",
       note="✅ Leader chốt MT-03 (2026-10-23): trang 既存友だち用 và ブロック解除時用 CÓ khối "
            "友だち追加URL nhưng đặt ở tab テスト方法. Nguồn r355-r374 / r375-r393. Đối chứng live MCP "
            "dev 2026-08-26 khớp (API type=add_old trả urlAddFriend + qrCode). Việc sửa spec: "
            "ui-spec.md:104/:342 + feature-spec.md §2.2 (đang ghi『không hiển thị URL/QR』) + đóng "
            "Open Question #3 ở §9."),

    tc("友だち追加URL & QR", "UI-001", "Normal",
       "Ô URL không sửa được — click 1 lần và double click đều không vào chế độ nhập",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Click 1 lần vào ô hiển thị URL → thử gõ ký tự\n"
       "3. Double click vào ô URL → thử gõ ký tự\n"
       "4. F5 và đọc lại URL",
       "URL kết bạn của bot",
       "- Không vào được chế độ nhập, không gõ được ký tự nào\n"
       "- Sau F5, URL giữ nguyên giá trị ban đầu",
       note="Nguồn: r10, r11, r359-r360, r378-r379. Lặp ở cả 3 trang, cùng kết quả → gộp 1 TC."),

    tc("友だち追加URL & QR", "UI-001", "Normal",
       "Hover nút Copy URL — đậm nút và hiện tooltip URLをコピー",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Rê chuột lên nút copy cạnh URL\n"
       "3. Quan sát nút và tooltip",
       "Dùng chuột trên PC (không phải touch)",
       "- Nút đậm lên (đổi trạng thái hover)\n"
       "- Hiện tooltip「URLをコピー」",
       note="Nguồn: r12. Dòng r361/r380 (trang old/unblock) chỉ ghi『Đậm button và hiển thị text "
            "Copy』— đã lấy mô tả chi tiết nhất."),

    tc("友だち追加URL & QR", "FUNC-001", "Normal",
       "Click nút Copy 1 lần — copy đúng URL vào clipboard và hiện コピーしました",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Click nút copy cạnh URL\n"
       "3. Quan sát thông báo trên màn\n"
       "4. Dán (Ctrl+V) vào ô nhập tin nhắn để đối chiếu, sau đó xóa đi (không bấm 保存)",
       "URL kết bạn của bot đang chọn",
       "- Hiện thông báo「コピーしました」\n"
       "- Nội dung dán ra TRÙNG KHỚP từng ký tự với URL hiển thị trên màn",
       note="Nguồn: r13, r362, r381."),

    tc("友だち追加URL & QR", "FUNC-SEQ-001", "Normal",
       "Click nút Copy nhiều lần liên tiếp — lần nào cũng copy đúng, không sinh lỗi",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Click nút copy 2 lần liên tiếp thật nhanh\n"
       "3. Dán ra ô nhập để đối chiếu\n"
       "4. Click tiếp 5 lần nữa, dán lại đối chiếu\n"
       "5. Mở console trình duyệt kiểm tra lỗi",
       "Click 2 lần, rồi 5 lần liên tiếp",
       "- Mỗi lần click đều copy đúng URL (nội dung dán không bị nhân đôi, không rỗng)\n"
       "- Console không có lỗi JavaScript\n"
       "- Thông báo「コピーしました」không chồng nhiều lớp che nội dung trang",
       note="Nguồn: r14, r363, r382 (『Click 2 lần → Copy URL』)."),

    tc("友だち追加URL & QR", "UI-001", "Normal",
       "Ảnh QR không click được — click 1 lần và double click đều không có tác dụng",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Click 1 lần vào ảnh QR → quan sát\n"
       "3. Double click vào ảnh QR → quan sát",
       "Ảnh QR của bot",
       "- Không mở lightbox, không mở tab mới, không tải file\n"
       "- Trang không đổi trạng thái",
       note="Nguồn: r15, r16, r364-r365, r383-r384."),

    tc("友だち追加URL & QR", "UI-001", "Normal",
       "Hover nút Download QR — đậm nút và hiện tooltip ダウンロード",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Rê chuột lên nút download dưới ảnh QR",
       "Dùng chuột trên PC",
       "- Nút đậm lên\n"
       "- Hiện tooltip「ダウンロード」",
       note="Nguồn: r17."),

    tc("友だち追加URL & QR", "MEDIA-IMG-001", "Normal",
       "Tải QR về — file ảnh mở được và quét ra đúng URL kết bạn của bot",
       NEW,
       "1. Mở trang 新規友だち用\n"
       "2. Click nút download QR\n"
       "3. Mở file vừa tải trong thư mục Downloads\n"
       "4. Dùng app LINE quét ảnh vừa tải",
       "Bot có line_id @<id>",
       "- Tải về đúng 1 file ảnh PNG, mở xem được, không lỗi file hỏng\n"
       "- Quét QR ra đúng URL https://line.me/R/ti/p/%40<line_id của bot>\n"
       "- Quét bằng app LINE dẫn tới đúng LINE OA của bot đang chọn",
       env="PRODUCTION",
       note="Nguồn: r18 (『Click 1 lần → Download 1 QR』). RULE-06: TC gốc dừng ở『tải được file』, "
            "đã kéo tới output cuối là ảnh mở được + quét ra đúng OA. RULE-08: ảnh nằm trên media "
            "server → bắt buộc chạy PRODUCTION."),

    tc("友だち追加URL & QR", "FUNC-SEQ-001", "Normal",
       "Click Download QR N lần — tải đúng N file, không thiếu không lẫn",
       NEW,
       "1. Xóa sạch thư mục Downloads (hoặc ghi lại số file hiện có)\n"
       "2. Mở trang 新規友だち用\n"
       "3. Click nút download QR 2 lần liên tiếp → đếm file\n"
       "4. Click tiếp 3 lần → đếm file\n"
       "5. Mở lần lượt các file để kiểm tra",
       "Click 2 lần, rồi 3 lần (tổng 5)",
       "- Sau bước 3: có đúng 2 file QR trong Downloads\n"
       "- Sau bước 4: có đúng 5 file QR\n"
       "- Mọi file đều mở được và quét ra cùng 1 URL kết bạn",
       env="PRODUCTION",
       note="Nguồn: r19, r20, r367-r369, r386-r388."),

    tc("友だち追加URL & QR", "UI-001", "Normal",
       "Ghi chú dưới 2 khối URL thêm bạn — đúng nguyên văn, không còn câu cũ",
       NEW + "\n- Bot đã kết nối 広告API連携 (Google hoặc Meta), đã chọn đích, 送信の有効 = ON",
       "1. Mở trang 新規友だち用\n"
       "2. Đọc ghi chú dưới khối「通常の友だち追加URL」\n"
       "3. Đọc ghi chú dưới khối「広告API連携用友だち追加URL」",
       "Trang add_new",
       "- Dưới khối「通常の友だち追加URL」, nguyên văn:「LINE公式アカウント管理画面で取得できる"
       "友だち追加URLと違いはありません。エルメ接続後も、それぞれの友だち追加URLは引き続き利用が可能です。」\n"
       "- Dưới khối「広告API連携用友だち追加URL」, nguyên văn:「広告API連携を稼働させるには、上記の"
       "友だち追加URLを広告に設定してください。通常の友だち追加URLから追加された友だちには、"
       "広告API連携のコンバージョンが発火しません。」\n"
       "- Mỗi ghi chú nằm đúng dưới khối của nó\n"
       "- Không còn câu cũ「システムの仕様でURLは異なりますが、それぞれに違いはありません。…」",
       note="✅ Leader chốt 2026-12-01 (review #40451 C1): cập nhật theo design 広告API連携 ngày "
            "13/10, câu ghi chú lấy theo Studio task #364 NEW-117. Bot CHƯA kết nối quảng cáo: ghi chú "
            "khối quảng cáo ẩn hay hiện chưa chốt (U-88) — chưa chấm. Nguồn bản cũ: r21."),

    tc("友だち追加URL & QR", "REG-SPEC-001", "Normal",
       "Không còn link「LINE公式アカウントの友だち追加URLとの違い」ở trang 新規友だち用",
       NEW,
       "1. Mở trang 新規友だち用 (tab「メッセージ・アクション設定」)\n"
       "2. Tìm link「LINE公式アカウントの友だち追加URLとの違い」quanh 2 khối URL thêm bạn\n"
       "3. Tìm khối giải thích「LINE公式アカウント管理画面で取得できる友だち追加URLとの違い」",
       "Trang add_new",
       "- Không có link「LINE公式アカウントの友だち追加URLとの違い」\n"
       "- Không có khối giải thích bật ra như bản cũ\n"
       "- Ý \"URL khác nhau nhưng không khác chức năng\" nằm ở ghi chú dưới khối「通常の友だち追加URL」"
       "(「LINE公式アカウント管理画面で取得できる友だち追加URLと違いはありません。…」)",
       note="✅ Leader chốt 2026-12-01 (review #40451 C1): design 広告API連携 ngày 13/10 bỏ link "
            "này ở trang 新規友だち用 — TC cũ (hiện link, hover gạch chân, click hiện giải thích) không "
            "còn đúng. Đối chứng Studio task #364 NEW-117. Phạm vi: chỉ trang 新規友だち用; link ở tab "
            "テスト方法 của 3 trang (TC-SAF-19, nhóm Tab テスト方法) chưa chốt. Nguồn bản cũ: r22, r23, "
            "r24, r354, r370-r372, r389-r391."),

    tc("友だち追加URL & QR", "DATA-CACHE-001", "Normal",
       "Đổi sang bot khác — URL kết bạn và ảnh QR đổi theo đúng bot mới",
       "- Tài khoản Admin có ≥2 bot đã liên kết LOA (bot A và bot B, line_id khác nhau)",
       "1. Chọn bot A, mở trang 新規友だち用, ghi lại URL và tải QR\n"
       "2. Đổi sang bot B bằng bộ chọn bot, mở lại trang 新規友だち用\n"
       "3. Ghi lại URL và tải QR của bot B\n"
       "4. So sánh 2 cặp URL/QR, quét cả 2 ảnh bằng app LINE",
       "2 bot có line_id khác nhau",
       "- URL của bot B khác bot A và khớp line_id của bot B\n"
       "- Ảnh QR của bot B khác ảnh của bot A, quét ra đúng OA của bot B\n"
       "- Không hiện lại QR cũ do cache trình duyệt",
       env="PRODUCTION",
       note="TC do AI bổ sung theo DATA-CACHE-001 + BR-06 (URL ảnh QR có tham số ?v=<timestamp> "
            "chống cache — feature-spec.md §5 BR-06). Corpus không có case đổi bot ở màn này. "
            "Cần Leader xác nhận.",
       spec="Spec không ghi"),
]
