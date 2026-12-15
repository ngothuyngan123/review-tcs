#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
live_jp.py — Verify tài liệu JP 「L Message（エルメ）API/Webhook リファレンス」
(bản 現行仕様への追記案・変更点表示版 2026/11/23) bằng request thật trên production.

  ref  = L<n> = số dòng trong HTML gốc
         spec-features/api-public/docs/L_Message（エルメ）API_Webhook_リファレンス_株式会社ミショナ.html
  conflict = mã điểm mâu thuẫn ở API-DOCS/jp-apireference_2026-11-23/01-jp-vs-vi-docs.md (JV-/JI-/JJ-)
             và 02-jp-vs-spec-features.md (JS-); F-xx = lệch đã thấy ở lần chạy 22/11 (03-live-verify-prd.md).
  Phạm vi: API §2–§6, §8 (KHÔNG làm §7 Webhook転送).

Cách chạy (chỉ dùng stdlib, chạy bằng python -I):
  python -I live_jp.py --dry-run                    # liệt kê test — KHÔNG gọi mạng, KHÔNG đọc .env
  python -I live_jp.py --write-plan TEST-PLAN.md    # sinh bảng test (không gọi mạng)
  python -I live_jp.py --run                        # chạy thật trên prd
  python -I live_jp.py --run --only SC-,DW-HS       # chỉ chạy các test có id bắt đầu bằng tiền tố (phân tách dấu phẩy)
  python -I live_jp.py --run --no-write             # chỉ chạy test không ghi dữ liệu (GET + lỗi xác thực)
  Tuỳ chọn: --env <đường dẫn .env> · --out <thư mục ghi kết quả> · --allow-builtin-negative

Key đọc từ .env (KEY=VALUE): LME_API_KEY_FULL (bắt buộc) · LME_API_KEY_READ · LME_API_KEY_EXPIRED ·
LME_API_KEY_OTHERBOT (tuỳ chọn; thiếu → test cần key đó = SKIP). Key không bao giờ được in / ghi ra file;
mọi chuỗi ghi ra đều qua scrub() → dạng …<4 ký tự đầu sau prefix>…<4 ký tự cuối>.

Ràng buộc an toàn do code tự áp (không tắt được bằng tham số):
  * Mọi POST đi qua Client.guard(): friend đích chỉ được là 59907930 (theo lmessage_friend_id hoặc LINE ID của
    chính friend này) hoặc ID giả >= 1999990000 / U000…; tag / scenario / template chỉ được là fixture, ID giả
    hoặc ID của bot khác (đọc bằng key bot khác); friend_info chỉ được ghi vào 4 field fixture
    (ngoại lệ: field không tồn tại -5/-11/ID giả; -6 chỉ khi bật --allow-builtin-negative và có action chặn).
  * Không gửi set / clear tới field IMAGE / FILE hay field built-in.
  * Trần 30 tin gửi tới friend 59907930 (đếm theo request 2xx + đối chiếu lịch sử /conversations/detail);
    scenario.start tối đa 3 lần. Kiểm trần TRƯỚC khi gửi, theo số tin tối đa request có thể sinh.
  * Rate limit: client tự giới hạn 150 GET / 40 POST mỗi 61 giây; chỉ 1 lần cố ý vượt 60 POST/phút bằng
    POST /do_action không hợp lệ (422), tối đa 70 request.
  * Snapshot friend 59907930 trước test ghi; try/finally khôi phục + so lại, ghi _restore.json.
  * Evidence (_live-evidence.jsonl): che thông tin cá nhân của friend khác 59907930.
"""
import argparse
import collections
import concurrent.futures as cf
import copy
import datetime as dt
import email.utils
import http.client
import json
import math
import os
import re
import ssl
import sys
import threading
import time
import traceback
import urllib.parse

# ============================================================================
# Hằng số
# ============================================================================
HOST = "api.lmes.jp"
API = "/v1"
JST = dt.timezone(dt.timedelta(hours=9))
DEFAULT_REPO = "d:/O E/Watermelon Projects/09. Line@Solution/LME-AI-2026/lme-review-TCs"
DEFAULT_ENV = DEFAULT_REPO + "/.env"
HERE = os.path.dirname(os.path.abspath(__file__))
KEY_NAMES = {"full": "LME_API_KEY_FULL", "read": "LME_API_KEY_READ",
             "expired": "LME_API_KEY_EXPIRED", "otherbot": "LME_API_KEY_OTHERBOT"}

FR = 59907930                      # friend duy nhất được gửi tin / ghi dữ liệu
BOT_ID = 45545
FIX_TAGS = {"A": 2740461, "B": 2740463, "C": 2740465, "D": 2740467, "LIM": 2740469, "ACT": 2740471}
FIX_TAG_IDS = set(FIX_TAGS.values())
FIX_FIELDS = {"TXT": 375319, "DATE": 375321, "PT": 375323, "SEL": 375325}
FIX_FIELD_IDS = set(FIX_FIELDS.values())
FIX_FIELD_TYPES = {375319: "TEXT", 375321: "DATE", 375323: "POINT", 375325: "SELECT"}
SC, SC2 = 346191, 346189            # APIV1122_SC (step0 gửi ngay, có step ngày >= 3; 終了後 → SC2) · APIV1122_SC2 (1 step gửi ngay)
TPL_GRP, TPL_EMPTY = 16976065, 16976067
TPL_GRP_CHILDREN = (16976069, 16976073)
TPL_TEXT = 16322977                 # template text (22/11: gửi được + edited_content OK)
TPL_IMAGE = 16323723                # template ảnh (22/11: edited_content → 422 has type: image)
FIX_TPL_IDS = {TPL_GRP, TPL_EMPTY, TPL_TEXT, TPL_IMAGE} | set(TPL_GRP_CHILDREN)
FAKE = 1999990000                   # ID giả (ID thật hiện ~7×10^7) — không thuộc bot nào
FAKE_LINE_ID = "U" + "0" * 32
NONEXIST_FIELD_IDS = {-5, -11}
MSG_CAP = 30
SC_START_CAP = 3
GET_CAP_PER_WIN = 150
POST_CAP_PER_WIN = 40
WIN_SEC = 61.0
RL_BURST_MAX = 70
SENTINEL_HOST = "apiv-sentinel.invalid"
SENTINEL_MSG = {"type": "image", "url": "https://%s/x.jpg" % SENTINEL_HOST}
SENTINEL_TPL = {"template_id": FAKE + 9999}
SENTINEL_ACT = {"type": "tag", "action": "add", "tag_ids": []}
FAV_ADD = {"type": "favorite", "action": "add"}

MEDIA = {
    "image": "https://p.lmes.jp/ext-media-step/media/images/29/45545/1792650756Vv0B9s.png",
    "video": "https://p.lmes.jp/ext-media-step/media/videos/29/45545/1794214566KK73lL.mp4",
    "audio": "https://p.lmes.jp/cb-media/line-user/media-step/45545/audio/audio_10588648_628680411018429013_1787554030900.m4a",
    "preview": "https://www.w3schools.com/w3images/lights.jpg",
    "http_image": "http://www.w3schools.com/w3images/lights.jpg",
    "mp3": "https://www.w3schools.com/html/horse.mp3",
    "gif": "https://samplelib.com/gif/sample-animated-400x300.gif",
    "webp": "https://httpbin.org/image/webp",
    "jpeg_small": "https://httpbin.org/image/jpeg",
    "big_jpeg": "https://cdn.esawebb.org/archives/images/large/weic2205a.jpg",
    "big_preview": "https://images-assets.nasa.gov/image/as11-40-5903/as11-40-5903~orig.jpg",
    "s404": "https://httpbin.org/status/404",
    "s405": "https://httpbin.org/post",
    "delay": "https://httpbin.org/delay/10",
}
MEDIA["redirect_cross"] = "https://httpbin.org/redirect-to?url=" + urllib.parse.quote(MEDIA["image"], safe="")
MEDIA["redirect_same"] = "https://httpbin.org/redirect-to?url=" + urllib.parse.quote(MEDIA["jpeg_small"], safe="")

PREFS = ["北海道", "青森県", "岩手県", "宮城県", "秋田県", "山形県", "福島県", "茨城県", "栃木県", "群馬県", "埼玉県",
         "千葉県", "東京都", "神奈川県", "新潟県", "富山県", "石川県", "福井県", "山梨県", "長野県", "岐阜県", "静岡県",
         "愛知県", "三重県", "滋賀県", "京都府", "大阪府", "兵庫県", "奈良県", "和歌山県", "鳥取県", "島根県", "岡山県",
         "広島県", "山口県", "徳島県", "香川県", "愛媛県", "高知県", "福岡県", "佐賀県", "長崎県", "熊本県", "大分県",
         "宮崎県", "鹿児島県", "沖縄県"]
BUILTIN_TABLE = {-1: ("システム表示名", "TEXT"), -2: ("携帯電話", "TEXT"), -3: ("メールアドレス", "TEXT"),
                 -4: ("生年月日", "DATE"), -6: ("都道府県名", "SELECT"), -7: ("郵便番号", "TEXT"),
                 -8: ("市区町村名", "TEXT"), -9: ("町名/番地", "TEXT"), -10: ("建物名・部屋番号", "TEXT")}
MSG_TYPES = ["text", "image", "video", "audio", "file", "pdf", "sticker", "location", "template", "broadcast",
             "scenario", "stop_scenario", "scenario_empty_step", "event", "start_remind", "stop_remind", "action",
             "action_from_booking", "action_from_booking_salon", "action_from_booking_lesson", "unknown"]
SYSLOG_FIXED = {"ブロックしました", "ブロックを解除しました", "非表示しました", "メッセージ受信により追加"}
SYSLOG_CANDIDATES = {"ブロックされました", "ブロック解除されました", "友だち追加", "友だち追加しました",
                     "表示しました", "再表示しました", "メッセージを削除しました"}
RE_RID = re.compile(r"^req_(\d{8})_[0-9a-f]{8}$")
RE_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RE_DT09 = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+09:00$")
RE_KEYLIKE = re.compile(r"lme_live_sk_[0-9A-Za-z]{6,}")
_NOBODY = object()
JSON_CT = "application/json"


class Skip(Exception):
    pass


class SafetyAbort(Exception):
    pass


# ============================================================================
# Tiện ích chung
# ============================================================================
def now_jst():
    return dt.datetime.now(JST)


def iso(d):
    return d.isoformat(timespec="seconds") if d else None


def parse_dt(s):
    if not isinstance(s, str):
        return None
    try:
        d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=JST)
    except Exception:
        return None


def jdump(o, n=400):
    try:
        s = json.dumps(o, ensure_ascii=False)
    except Exception:
        s = repr(o)
    return s if len(s) <= n else s[:n] + "…(%d ký tự)" % len(s)


def mask_key(k):
    if not k:
        return "<none>"
    p = "lme_live_sk_"
    body = k[len(p):] if k.startswith(p) else k
    if len(body) < 10:
        return "…<key>…"
    return "…%s…%s" % (body[:4], body[-4:])


def pii(v):
    """Che bớt giá trị cá nhân của friend 59907930 khi in vào cột actual (evidence vẫn giữ nguyên)."""
    if v is None:
        return None
    s = str(v)
    return (s[:2] + "***(%d)" % len(s)) if len(s) > 2 else "***"


def url_prefix(u):
    if not isinstance(u, str):
        return repr(type(u))
    if u.startswith("/"):
        return "/" + "/".join(u.strip("/").split("/")[:2]) + "/…"
    m = re.match(r"^(https?://[^/]+)(/[^/]+)?", u)
    return (m.group(1) + (m.group(2) or "") + "/…") if m else u[:30]


def chunks(lst, n):
    for i in range(0, len(lst), n):
        yield lst[i:i + n]


def load_env(path):
    """Chỉ giữ 4 biến key cần dùng; mọi biến khác bị bỏ ngay khi đọc."""
    wanted = set(KEY_NAMES.values())
    vals = {}
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            if k.startswith("export "):
                k = k[7:].strip()
            if k not in wanted:
                continue
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            vals[k] = v
    return {alias: vals.get(name, "") for alias, name in KEY_NAMES.items()}


# ============================================================================
# Response
# ============================================================================
class Resp:
    def __init__(self, status, headers, raw, elapsed, err=None):
        self.status = status
        self.headers = headers or {}
        self.raw = raw or ""
        self.elapsed = elapsed
        self.err = err
        self.js = None
        if self.raw:
            try:
                self.js = json.loads(self.raw)
            except Exception:
                self.js = None

    def h(self, name):
        return self.headers.get(name.lower())

    @property
    def ok(self):
        return self.status is not None and 200 <= self.status < 300

    @property
    def is_json(self):
        return self.js is not None

    @property
    def error(self):
        if isinstance(self.js, dict) and isinstance(self.js.get("error"), dict):
            return self.js["error"]
        return {}

    @property
    def code(self):
        return self.error.get("code")

    @property
    def msg(self):
        return self.error.get("message")

    @property
    def data(self):
        return self.js.get("data") if isinstance(self.js, dict) else None

    @property
    def rid(self):
        return self.js.get("request_id") if isinstance(self.js, dict) else None

    @property
    def replayed(self):
        return (self.h("Idempotency-Replayed") or "").lower() == "true"

    def intv(self, name):
        v = self.h(name)
        try:
            return int(v)
        except Exception:
            return None

    @property
    def remaining(self):
        return self.intv("X-RateLimit-Remaining")

    @property
    def limit(self):
        return self.intv("X-RateLimit-Limit")

    @property
    def reset(self):
        return self.intv("X-RateLimit-Reset")

    def short(self):
        if self.status is None:
            return "NO-RESPONSE (%s)" % self.err
        if not self.is_json:
            ct = self.h("Content-Type") or ""
            return "%s non-JSON (%s) %s" % (self.status, ct, re.sub(r"\s+", " ", self.raw[:80]))
        if self.ok:
            s = "%s success=%s" % (self.status, self.js.get("success") if isinstance(self.js, dict) else "?")
            return s + (" [Idempotency-Replayed]" if self.replayed else "")
        return "%s %s '%s'" % (self.status, self.code, self.msg)


# ============================================================================
# Redact dữ liệu cá nhân của friend khác 59907930 (evidence)
# ============================================================================
PERSONAL_FIELDS = ("line_name", "system_name", "email", "phone", "line_friend_id")
RED = "<redacted>"


def _red_friend(obj):
    if not isinstance(obj, dict):
        return
    try:
        fid = int(obj.get("lmessage_friend_id"))
    except Exception:
        fid = None
    if fid == FR:
        return
    for k in PERSONAL_FIELDS + ("last_message",):
        if k in obj and obj[k] not in (None, ""):
            obj[k] = RED
    if isinstance(obj.get("friend_info"), list):
        for fi in obj["friend_info"]:
            if isinstance(fi, dict) and "value" in fi:
                fi["value"] = RED


def redact(path, js):
    if not isinstance(js, dict):
        return js
    js = copy.deepcopy(js)
    d = js.get("data")
    p = path.split("?")[0]
    if p.endswith("/friends") and isinstance(d, dict):
        for f in d.get("friend_detail") or []:
            _red_friend(f)
    elif p.endswith("/friends/detail") and isinstance(d, dict):
        _red_friend(d.get("friend"))
    elif p.endswith("/conversations") and isinstance(d, dict):
        for c in d.get("conversations") or []:
            _red_friend(c)
    elif p.endswith("/conversations/detail") and isinstance(d, dict):
        try:
            fid = int(d.get("lmessage_friend_id"))
        except Exception:
            fid = None
        if fid != FR:
            for m in d.get("messages") or []:
                if isinstance(m, dict) and m.get("data") is not None:
                    m["data"] = RED
    return js


# ============================================================================
# Giới hạn tốc độ phía client
# ============================================================================
class Limiter:
    def __init__(self):
        self.lock = threading.Lock()
        self.q = {"read": collections.deque(), "write": collections.deque()}
        self.last = 0.0

    def acquire(self, kind):
        cap = GET_CAP_PER_WIN if kind == "read" else POST_CAP_PER_WIN
        while True:
            with self.lock:
                now = time.monotonic()
                dq = self.q[kind]
                while dq and now - dq[0] >= WIN_SEC:
                    dq.popleft()
                gap = 0.12 - (now - self.last)
                if len(dq) < cap and gap <= 0:
                    dq.append(now)
                    self.last = now
                    return
                wait = max(gap, (WIN_SEC - (now - dq[0])) if len(dq) >= cap else 0, 0.05)
            time.sleep(min(wait, 5))

    def note(self, kind):
        """Ghi nhận request đi tắt limiter (burst rate limit) để các request sau tự chờ."""
        with self.lock:
            self.q[kind].append(time.monotonic())


# ============================================================================
# Client HTTP (http.client — kiểm soát method / header / body thô)
# ============================================================================
class Client:
    def __init__(self, keys, evidence_path):
        self.keys = keys or {}
        self.ev_path = evidence_path
        self.ev_lock = threading.Lock()
        self.limiter = Limiter()
        self.ctx = None
        self.fr_line_id = None
        self.safe = {"tag": set(FIX_TAG_IDS), "scenario": {SC, SC2}, "template": set(FIX_TPL_IDS)}
        self.allow_builtin_neg = False
        self.n_requests = 0
        self.last_date_hdr = None

    # ----------------------------------------------------------- bảo mật
    def scrub(self, s):
        if not isinstance(s, str):
            return s
        for v in self.keys.values():
            if v and len(v) >= 8 and v in s:
                s = s.replace(v, mask_key(v))
        return RE_KEYLIKE.sub(lambda m: mask_key(m.group(0)), s)

    def key_alias(self, key):
        if key is None:
            return "none"
        if isinstance(key, tuple):
            if key[0] == "lit":
                return "literal:%s" % (mask_key(key[1]) if key[1] else "<empty>")
            if key[0] == "suffix":
                return "%s+suffix" % key[1]
        return str(key)

    def key_value(self, key):
        if key is None:
            return None
        if isinstance(key, tuple):
            if key[0] == "lit":
                return key[1]
            if key[0] == "suffix":
                base = self.keys.get(key[1]) or ""
                if not base:
                    raise Skip("thiếu key %s trong .env" % KEY_NAMES.get(key[1], key[1]))
                return base + key[2]
        v = self.keys.get(key)
        if not v:
            raise Skip("thiếu key %s trong .env" % KEY_NAMES.get(key, key))
        return v

    # ----------------------------------------------------------- an toàn ghi
    def _safe_friend(self, x):
        if x is None or isinstance(x, (bool, dict)):
            return True
        if isinstance(x, list):
            return all(self._safe_friend(i) for i in x)
        if isinstance(x, (int, float)):
            return int(x) == FR or int(x) >= FAKE or int(x) <= 0
        if isinstance(x, str):
            s = x.strip()
            if re.fullmatch(r"-?\d+", s):
                return self._safe_friend(int(s))
            if re.fullmatch(r"-?\d+\.\d+", s):
                return self._safe_friend(float(s))
            if s.startswith("U"):
                return s in (FAKE_LINE_ID, self.fr_line_id) and bool(s)
            return True
        return False

    def _safe_ids(self, kind, ids):
        if ids is None or isinstance(ids, (str, bool)):
            return True
        if not isinstance(ids, list):
            ids = [ids]
        for i in ids:
            if isinstance(i, bool) or not isinstance(i, (int, float)):
                continue
            i = int(i)
            if i >= FAKE or i <= 0 or i in self.safe.get(kind, set()):
                continue
            return False
        return True

    def guard(self, method, ep, body):
        if method == "GET" or not isinstance(body, dict):
            return
        if ep == "/do_action":
            if not self._safe_friend(body.get("lmessage_friend_ids")):
                raise SafetyAbort("CHẶN: do_action tới friend ngoài phạm vi: %s" % jdump(body.get("lmessage_friend_ids"), 120))
            for k in ("line_friend_ids", "friend_id", "lmessage_friend_id"):
                if k in body and not self._safe_friend(body.get(k)):
                    raise SafetyAbort("CHẶN: do_action %s ngoài phạm vi" % k)
            acts = body.get("actions")
            if isinstance(acts, list):
                has_sentinel = any(a == SENTINEL_ACT for a in acts)
                for a in acts:
                    if not isinstance(a, dict):
                        continue
                    t = str(a.get("type", "")).lower()
                    if t == "tag" and not self._safe_ids("tag", a.get("tag_ids")):
                        raise SafetyAbort("CHẶN: tag_ids ngoài fixture: %s" % a.get("tag_ids"))
                    if t == "scenario" and not self._safe_ids("scenario", a.get("scenario_id")):
                        raise SafetyAbort("CHẶN: scenario_id ngoài fixture: %s" % a.get("scenario_id"))
                    if t == "friend_info":
                        fid = a.get("field_id")
                        try:
                            fidi = int(fid) if fid is not None and not isinstance(fid, bool) else None
                        except Exception:
                            fidi = None
                        if fid is None or fidi is None:
                            continue
                        if fidi in FIX_FIELD_IDS or fidi in NONEXIST_FIELD_IDS or fidi >= FAKE:
                            continue
                        if fidi == -6 and self.allow_builtin_neg and has_sentinel:
                            continue
                        raise SafetyAbort("CHẶN: friend_info field_id %s không phải fixture" % fid)
        elif ep in ("/messages/push", "/messages/template"):
            if not self._safe_friend(body.get("friend_id")):
                raise SafetyAbort("CHẶN: gửi tin tới friend ngoài phạm vi: %s" % body.get("friend_id"))
            if ep == "/messages/template" and isinstance(body.get("templates"), list):
                for t in body["templates"]:
                    if isinstance(t, dict) and not self._safe_ids("template", t.get("template_id")):
                        raise SafetyAbort("CHẶN: template_id ngoài fixture: %s" % t.get("template_id"))

    # ----------------------------------------------------------- request
    def request(self, method, path, query=None, body=_NOBODY, raw=None, key="full", ctype=JSON_CT,
                headers=None, test=None, bypass=False, absolute=False, timeout=75, retry429=True):
        full = path if absolute else API + path
        ep = full[len(API):] if full.startswith(API + "/") else full
        if isinstance(query, str):
            qs = query
        elif query:
            qs = urllib.parse.urlencode(query, doseq=True, quote_via=urllib.parse.quote, safe=",")
        else:
            qs = ""
        url = full + ("?" + qs if qs else "")
        if raw is not None:
            payload = raw.encode("utf-8") if isinstance(raw, str) else raw
            try:
                body_obj = json.loads(payload.decode("utf-8"))
            except Exception:
                body_obj = None
        elif body is not _NOBODY:
            payload = json.dumps(body, ensure_ascii=False).encode("utf-8")
            body_obj = body
        else:
            payload, body_obj = None, None
        self.guard(method, ep, body_obj)
        if self.ctx is not None:
            self.ctx.before_send(method, ep, body_obj)
        kv = self.key_value(key)
        hdrs = []
        if kv is not None:
            hdrs.append(("X-LME-API-KEY", kv))
        if ctype is not None and (payload is not None or method != "GET"):
            hdrs.append(("Content-Type", ctype))
        for k, v in (headers or {}).items():
            hdrs.append((k, v))
        kind = "read" if method == "GET" else "write"
        attempt = 0
        while True:
            attempt += 1
            if not bypass:
                self.limiter.acquire(kind)
            t0 = time.monotonic()
            try:
                conn = http.client.HTTPSConnection(HOST, timeout=timeout, context=ssl.create_default_context())
                conn.putrequest(method, url, skip_accept_encoding=True)
                for k, v in hdrs:
                    conn.putheader(k, v)
                if payload is not None:
                    conn.putheader("Content-Length", str(len(payload)))
                conn.endheaders(payload)
                r = conn.getresponse()
                rawresp = r.read().decode("utf-8", "replace")
                rh = {k.lower(): v for k, v in r.getheaders()}
                resp = Resp(r.status, rh, rawresp, time.monotonic() - t0)
                conn.close()
            except Exception as e:  # timeout / mạng
                resp = Resp(None, {}, "", time.monotonic() - t0, err="%s: %s" % (type(e).__name__, e))
            self.n_requests += 1
            if resp.h("Date"):
                self.last_date_hdr = resp.h("Date")
            self.log(test, method, url, kv, key, headers, body_obj, payload, resp)
            if resp.status == 429 and retry429 and not bypass and attempt == 1:
                ra = resp.intv("Retry-After") or 30
                if self.ctx:
                    self.ctx.notes.append("429 → chờ %ss rồi gửi lại 1 lần" % ra)
                time.sleep(min(max(ra, 1), 65) + 1)
                continue
            break
        if self.ctx is not None:
            self.ctx.after_send(method, ep, body_obj, resp)
        return resp

    def log(self, test, method, url, kv, key, headers, body_obj, payload, resp):
        try:
            if body_obj is not None:
                b = body_obj
            elif payload is not None:
                b = payload.decode("utf-8", "replace")[:3000]
            else:
                b = None
            sel = {}
            for h in ("X-Request-Id", "X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset",
                      "Retry-After", "Idempotency-Replayed", "Content-Type", "Date"):
                if resp.h(h) is not None:
                    sel[h] = resp.h(h)
            if resp.js is not None:
                rb = redact(url, resp.js)
            else:
                rb = (resp.raw or "")[:3000]
            rq_h = {k: v for k, v in (headers or {}).items() if k.lower() != "x-lme-api-key"}
            path, _, q = url.partition("?")
            rec = {"t": iso(now_jst()), "test": test, "method": method, "path": path, "query": q or None,
                   "key": self.key_alias(key), "req_headers": rq_h or None, "body": b, "status": resp.status,
                   "elapsed_ms": int(resp.elapsed * 1000), "resp_headers": sel, "resp_body": rb}
            if resp.err:
                rec["error"] = resp.err
            line = self.scrub(json.dumps(rec, ensure_ascii=False))
            with self.ev_lock:
                with open(self.ev_path, "a", encoding="utf-8") as f:
                    f.write(line + "\n")
        except Exception as e:  # không để lỗi ghi log làm hỏng test
            sys.stderr.write("[evidence] lỗi ghi log: %s\n" % e)


# ============================================================================
# Registry test
# ============================================================================
class TDef:
    def __init__(self, tid, ref, claim, fn, writes, conflict, group, kind="test", reason="", how=""):
        self.id, self.ref, self.claim, self.fn = tid, ref, claim, fn
        self.writes, self.conflict, self.group = writes, conflict, group
        self.kind, self.reason, self.how = kind, reason, how


TESTS = []
GROUPS = collections.OrderedDict()
_CUR = ["?"]
WRITES_LABEL = {"no": "Không", "guard": "Chỉ khi server lệch docs (có chốt chặn)", "yes": "Có"}


def group(name, title):
    _CUR[0] = name
    GROUPS[name] = title


def T(tid, ref, claim, writes="no", conflict=""):
    def deco(fn):
        TESTS.append(TDef(tid, ref, claim, fn, writes, conflict, _CUR[0]))
        return fn
    return deco


def UNV(tid, ref, claim, reason, how, conflict=""):
    TESTS.append(TDef(tid, ref, claim, None, "no", conflict, _CUR[0], kind="unv", reason=reason, how=how))


def R(verdict, req="", expected="", actual="", note=""):
    return {"verdict": verdict, "req": req, "expected": expected, "actual": actual, "note": note}


def judge(ok, req="", expected="", actual="", note="", fail="FAIL"):
    return R("PASS" if ok else fail, req, expected, actual, note)


def match(r, status, code=None, msg=None, mode="exact"):
    if r.status != status:
        return False
    if code is not None and r.code != code:
        return False
    if msg is None:
        return True
    m = r.msg or ""
    if mode == "exact":
        return m == msg
    if mode == "prefix":
        return m.startswith(msg)
    if mode == "regex":
        return re.search(msg, m) is not None
    if mode == "contains":
        return msg in m
    return False


def exp_str(status, code=None, msg=None, mode="exact"):
    s = str(status) + (" " + code if code else "")
    if msg is not None:
        s += " " + {"exact": "'%s'", "prefix": "bắt đầu '%s'", "regex": "khớp /%s/", "contains": "chứa '%s'"}[mode] % msg
    return s


def describe(method, ep, query=None, body=_NOBODY, raw=None, key="full"):
    s = "%s %s" % (method, ep)
    if query:
        s += "?" + (query if isinstance(query, str) else urllib.parse.urlencode(query, doseq=True, safe=","))
    if raw is not None:
        s += " raw=" + (raw if isinstance(raw, str) else raw.decode("utf-8", "replace"))[:200]
    elif body is not _NOBODY:
        s += " body=" + jdump(body, 300)
    if key != "full":
        s += " [key=%s]" % (key if isinstance(key, str) or key is None else key[0])
    return s


def E(tid, ref, claim, method, ep, status, code=None, msg=None, mode="exact", query=None, body=_NOBODY,
      raw=None, key="full", ctype=JSON_CT, conflict="", writes="no", absolute=False, headers=None, note="",
      post=None, need=None):
    """Test 1 request → so status / error.code / error.message với docs JP."""
    def fn(ctx, t):
        if need:
            ctx.need(need)
        q = query(ctx) if callable(query) else query
        b = body(ctx) if callable(body) else body
        m = msg(ctx) if callable(msg) else msg
        r = ctx.c.request(method, ep, query=q, body=b, raw=raw, key=key, ctype=ctype, headers=headers,
                          test=t.id, absolute=absolute)
        ok = match(r, status, code, m, mode)
        n = note
        if post is not None:
            ok2, n2 = post(ctx, r)
            ok = ok and ok2
            n = (n + " · " if n else "") + (n2 or "")
        return judge(ok, describe(method, ep, q, b, raw, key), exp_str(status, code, m, mode), r.short(), n)
    T(tid, ref, claim, writes, conflict)(fn)


# ============================================================================
# Ngữ cảnh chạy
# ============================================================================
class Ctx:
    def __init__(self, client, out_dir, args):
        self.c = client
        client.ctx = self
        self.out = out_dir
        self.args = args
        self.results = []
        self.state = {}
        self.cache = {}
        self.notes = []
        self.msg_sent = 0
        self.sc_starts = 0
        self.sent_log = []
        self.snapshot = None
        self.run_start = now_jst()
        self.clock_skew = dt.timedelta(0)
        self.fix = {}
        self.tags = []
        self.fields = []
        self.scenarios = []
        self.templates = []
        self.hs = []
        self.other = {}
        self.cur = None
        self.sentinel_ok = None
        self.tpl_sentinel_ok = None
        self.mark = "APIVJP" + now_jst().strftime("%m%d%H%M")
        self.lock = threading.Lock()

    # ---------------------------------------------------------------- thời gian
    def now(self):
        return now_jst() + self.clock_skew

    def sync_clock(self):
        h = self.c.last_date_hdr
        if not h:
            return
        try:
            srv = email.utils.parsedate_to_datetime(h).astimezone(JST)
            self.clock_skew = srv - now_jst()
        except Exception:
            pass

    # ---------------------------------------------------------------- gửi tin: trần
    def _targets_fr(self, ep, body):
        if not isinstance(body, dict):
            return False
        if ep == "/do_action":
            ids = body.get("lmessage_friend_ids")
            ids = ids if isinstance(ids, list) else [ids]
            return any(str(i).strip() in (str(FR), str(self.c.fr_line_id)) for i in ids if i is not None)
        fid = body.get("friend_id")
        return fid is not None and str(fid).strip() in (str(FR), str(self.c.fr_line_id))

    def potential(self, ep, body):
        if not self._targets_fr(ep, body):
            return 0, 0
        if ep == "/messages/push":
            m = body.get("messages")
            return (len(m) if isinstance(m, list) else 0), 0
        if ep == "/messages/template":
            ts = body.get("templates")
            if not isinstance(ts, list):
                return 0, 0
            return sum(2 if isinstance(x, dict) and x.get("template_id") == TPL_GRP else 1 for x in ts), 0
        if ep == "/do_action":
            acts = body.get("actions") if isinstance(body.get("actions"), list) else []
            sc = [a for a in acts if isinstance(a, dict) and str(a.get("type", "")).lower() == "scenario"
                  and str(a.get("action", "")).lower() in ("start", "resume")]
            return len(sc), sum(1 for a in sc if str(a.get("action", "")).lower() == "start")
        return 0, 0

    def before_send(self, method, ep, body):
        if method == "GET":
            return
        n, s = self.potential(ep, body)
        if n and self.msg_sent + n > MSG_CAP:
            raise Skip("chạm trần tin: đã gửi %d/%d, request này có thể sinh tối đa %d tin" % (self.msg_sent, MSG_CAP, n))
        if s and self.sc_starts + s > SC_START_CAP:
            raise Skip("chạm trần scenario.start: đã %d/%d" % (self.sc_starts, SC_START_CAP))

    def after_send(self, method, ep, body, resp):
        if method == "GET" or not resp.ok or resp.replayed or not self._targets_fr(ep, body):
            return
        n = 0
        if ep in ("/messages/push", "/messages/template"):
            n = self.potential(ep, body)[0]
        elif ep == "/do_action":
            acts = body.get("actions") if isinstance(body.get("actions"), list) else []
            sc = [a for a in acts if isinstance(a, dict) and str(a.get("type", "")).lower() == "scenario"]
            if sc:
                last = sc[-1]
                act = str(last.get("action", "")).lower()
                if act == "start":
                    n = 1
                    with self.lock:
                        self.sc_starts += 1
                elif act == "resume" and str(last.get("start_from")) in ("0", "0.0"):
                    n = 1
        if n:
            with self.lock:
                self.msg_sent += n
                self.sent_log.append({"t": iso(now_jst()), "test": self.cur, "ep": ep, "n": n, "total": self.msg_sent})

    def add_sent(self, n, why):
        with self.lock:
            self.msg_sent += n
            self.sent_log.append({"t": iso(now_jst()), "test": self.cur, "ep": why, "n": n, "total": self.msg_sent})

    def reconcile(self):
        """Đếm tin LINE_OA mới trong lịch sử friend 59907930 kể từ lúc chạy; nâng bộ đếm nếu lớn hơn."""
        try:
            msgs = self.fr_msgs()
        except Skip:
            return self.msg_sent
        t0 = self.run_start + self.clock_skew - dt.timedelta(seconds=5)
        cnt = sum(1 for m in msgs if m.get("sender") == "LINE_OA" and is_real_msg(m)
                  and (parse_dt(m.get("delivery_date")) or t0) >= t0)
        if cnt > self.msg_sent:
            self.sent_log.append({"t": iso(now_jst()), "test": self.cur, "ep": "reconcile", "n": cnt - self.msg_sent, "total": cnt})
            self.msg_sent = cnt
        return cnt

    def need_msgs(self, n):
        if self.msg_sent + n > MSG_CAP:
            self.reconcile()
            raise Skip("không đủ ngân sách tin: đã gửi %d/%d, test cần tối đa %d" % (self.msg_sent, MSG_CAP, n))

    # ---------------------------------------------------------------- điều kiện
    def need(self, what):
        for w in (what if isinstance(what, (list, tuple)) else [what]):
            if w.startswith("key:"):
                k = w[4:]
                if not self.c.keys.get(k):
                    raise Skip("thiếu key %s trong .env" % KEY_NAMES[k])
            elif w.startswith("tag:"):
                if not self.fix.get("tag:" + w[4:]):
                    raise Skip("fixture tag %s không còn trên bot" % w[4:])
            elif w.startswith("field:"):
                if not self.fix.get("field:" + w[6:]):
                    raise Skip("fixture field %s không còn trên bot" % w[6:])
            elif w.startswith("sc:"):
                if not self.fix.get("sc:" + w[3:]):
                    raise Skip("fixture scenario %s không còn trên bot" % w[3:])
            elif w.startswith("tpl:"):
                if not self.fix.get("tpl:" + w[4:]):
                    raise Skip("template %s không có trong /templates" % w[4:])
            elif w == "sentinel":
                if self.sentinel_ok is False:
                    raise Skip("PV-00 cho thấy push không all-or-nothing → không dùng phần tử chặn để thăm dò (tránh gửi tin)")
                if self.sentinel_ok is None:
                    raise Skip("chưa chạy PV-00 (kiểm push all-or-nothing) → không thăm dò bằng phần tử chặn")
            elif w == "tpl_sentinel":
                if self.tpl_sentinel_ok is not True:
                    raise Skip("TV-00 chưa xác nhận template all-or-nothing → không thăm dò bằng phần tử chặn")
            elif w == "no_following":
                if self.state.get("snap_following"):
                    raise Skip("friend 59907930 đang nhận ステップ配信 %s lúc snapshot → bỏ test làm dừng scenario (không khôi phục được)"
                               % self.state["snap_following"])
            elif w == "normal":
                if self.snapshot and self.snapshot.get("block_status") != "normal":
                    raise Skip("block_status của friend 59907930 lúc snapshot = %s (không phải normal)" % self.snapshot.get("block_status"))
            elif w == "builtin_neg":
                if not self.c.allow_builtin_neg:
                    raise Skip("test gửi set vào field built-in -6 (luôn kèm action chặn) — chỉ chạy khi có --allow-builtin-negative")
            elif w.startswith("state:"):
                if not self.state.get(w[6:]):
                    raise Skip("thiếu trạng thái tiền đề '%s' (chạy cả nhóm theo thứ tự)" % w[6:])

    # ---------------------------------------------------------------- request ngắn
    def get(self, ep, query=None, key="full", **kw):
        return self.c.request("GET", ep, query=query, key=key, test=self.cur, **kw)

    def post(self, ep, body=_NOBODY, key="full", idem=None, raw=None, ctype=JSON_CT, headers=None, **kw):
        h = dict(headers or {})
        if idem is not None:
            h["Idempotency-Key"] = idem
        return self.c.request("POST", ep, body=body, raw=raw, key=key, ctype=ctype, headers=h, test=self.cur, **kw)

    def do(self, actions, ids=None, **kw):
        return self.post("/do_action", {"lmessage_friend_ids": [FR] if ids is None else ids, "actions": actions}, **kw)

    def do_ok(self, actions, label=""):
        r = self.do(actions)
        if not r.ok:
            raise Skip("bước chuẩn bị %s thất bại: %s" % (label or jdump(actions, 120), r.short()))
        return r

    def list_all(self, ep, arr, key="full", limit=500, max_pages=30):
        out, page = [], 1
        while page <= max_pages:
            r = self.get(ep, {"page": page, "limit": limit}, key=key)
            if not r.ok or not isinstance(r.data, dict):
                raise Skip("không đọc được %s (page %d): %s" % (ep, page, r.short()))
            items = r.data.get(arr) or []
            out.extend(items)
            pg = r.js.get("pagination") or {}
            if ep == "/friends":
                if page >= (r.data.get("total_pages") or 0):
                    break
            elif not pg.get("has_next"):
                break
            page += 1
        return out

    # ---------------------------------------------------------------- trạng thái friend 59907930
    def fr_detail(self):
        r = self.get("/friends/detail", {"lmessage_friend_id": FR})
        if r.status != 200 or not isinstance(r.data, dict):
            raise Skip("không đọc được /friends/detail của %d: %s" % (FR, r.short()))
        return r.data.get("friend") or {}

    def fr_conv(self):
        r = self.get("/conversations/detail", {"lmessage_friend_id": FR})
        if r.status != 200 or not isinstance(r.data, dict):
            raise Skip("không đọc được /conversations/detail của %d: %s" % (FR, r.short()))
        return r.data

    def fr_msgs(self):
        return self.fr_conv().get("messages") or []

    def conv_rows(self, query=None):
        q = {"limit": 500}
        q.update(query or {})
        out, page = [], 1
        while page <= 10:
            q["page"] = page
            r = self.get("/conversations", dict(q))
            if not r.ok or not isinstance(r.data, dict):
                raise Skip("không đọc được /conversations %s: %s" % (jdump(query), r.short()))
            out.extend(r.data.get("conversations") or [])
            if not (r.js.get("pagination") or {}).get("has_next"):
                break
            page += 1
        return out

    def fr_row(self, display="all"):
        for i, row in enumerate(self.conv_rows({"display_status": display})):
            if row.get("lmessage_friend_id") == FR:
                row = dict(row)
                row["_index"] = i
                return row
        return None

    def fr_tags(self):
        return {t.get("id") for t in self.fr_detail().get("tags") or []}

    def fr_fi(self):
        return {fi.get("id"): fi for fi in self.fr_detail().get("friend_info") or []}

    def fr_fival(self, fid):
        fi = self.fr_fi().get(fid)
        return fi.get("value") if fi else "<không có>"

    def fr_scen(self):
        return {s.get("id"): s.get("status") for s in self.fr_detail().get("scenarios") or []}

    def wait_msgs(self, pred, since, timeout=90, interval=5, want=1):
        """Chờ tới khi lịch sử của friend 59907930 có >= want message thoả pred với delivery_date >= since."""
        deadline = time.monotonic() + timeout
        found = []
        while True:
            msgs = self.fr_msgs()
            found = [m for m in msgs if (parse_dt(m.get("delivery_date")) or since) >= since and pred(m)]
            if len(found) >= want or time.monotonic() >= deadline:
                return found
            time.sleep(interval)

    def since(self, back=3):
        return self.now() - dt.timedelta(seconds=back)

    # ---------------------------------------------------------------- kết quả
    def record(self, t, res, extra_note=""):
        note = res.get("note") or ""
        if extra_note:
            note = (note + " · " if note else "") + extra_note
        rec = collections.OrderedDict()
        rec["id"] = t.id
        rec["ref"] = t.ref
        rec["conflict"] = t.conflict
        rec["claim"] = t.claim
        rec["req"] = self.c.scrub(str(res.get("req") or ""))
        rec["expected"] = self.c.scrub(str(res.get("expected") or ""))
        rec["actual"] = self.c.scrub(str(res.get("actual") or ""))
        rec["verdict"] = res.get("verdict")
        rec["note"] = self.c.scrub(note)
        rec["writes"] = t.writes
        rec["group"] = t.group
        rec["t"] = iso(now_jst())
        self.results.append(rec)
        return rec


def is_real_msg(m):
    """True nếu message là tin gửi thật (không phải log hệ thống / bản ghi bắt đầu-dừng scenario)."""
    mt = m.get("message_type")
    d = m.get("data")
    if mt in ("stop_scenario", "scenario_empty_step", "start_remind", "stop_remind"):
        return False
    if mt == "text" and (d is None or d in SYSLOG_FIXED or d in SYSLOG_CANDIDATES):
        return False
    if mt == "scenario" and isinstance(d, list) and d and isinstance(d[0], dict) and "scenario_name" in d[0]:
        return False
    return True


# ============================================================================
# Snapshot / khôi phục friend 59907930
# ============================================================================
def take_snapshot(ctx):
    f = ctx.fr_detail()
    conv = ctx.fr_conv()
    row = ctx.fr_row("all")
    snap = {
        "time": iso(now_jst()),
        "lmessage_friend_id": FR,
        "tags": sorted(t.get("id") for t in f.get("tags") or []),
        "friend_info": {str(fi.get("id")): {"type": fi.get("type"), "name": fi.get("name"), "value": fi.get("value")}
                        for fi in f.get("friend_info") or []},
        "scenarios": [{"id": s.get("id"), "name": s.get("name"), "status": s.get("status")} for s in f.get("scenarios") or []],
        "handling_status": conv.get("handling_status"),
        "display_status": conv.get("display_status"),
        "block_status": conv.get("block_status"),
        "favorite": conv.get("favorite"),
        "confirm_status": row.get("confirm_status") if row else None,
        "last_message_date": row.get("last_message_date") if row else None,
    }
    return snap


def state_of(ctx):
    s = take_snapshot(ctx)
    s.pop("time", None)
    return s


def diff_state(a, b):
    out = []
    if set(a["tags"]) != set(b["tags"]):
        out.append("tags: thừa %s · thiếu %s" % (sorted(set(b["tags"]) - set(a["tags"])), sorted(set(a["tags"]) - set(b["tags"]))))
    fa, fb = a["friend_info"], b["friend_info"]
    for k in sorted(set(fa) | set(fb)):
        va = fa.get(k, {}).get("value", "<không có>")
        vb = fb.get(k, {}).get("value", "<không có>")
        if va != vb:
            kind = "fixture" if int(k) in FIX_FIELD_IDS else "KHÔNG phải fixture"
            out.append("friend_info %s (%s): %s → %s" % (k, kind, jdump(va, 60), jdump(vb, 60)))
    for k in ("display_status", "block_status", "favorite", "confirm_status"):
        if a.get(k) != b.get(k):
            out.append("%s: %s → %s" % (k, a.get(k), b.get(k)))
    ha = (a.get("handling_status") or {}).get("id")
    hb = (b.get("handling_status") or {}).get("id")
    if ha != hb:
        out.append("handling_status: %s → %s" % (ha, hb))
    foll_a = {s["id"] for s in a["scenarios"] if s["status"] == "following"}
    foll_b = {s["id"] for s in b["scenarios"] if s["status"] == "following"}
    if foll_a != foll_b:
        out.append("scenario following: %s → %s" % (sorted(foll_a), sorted(foll_b)))
    return out


def restore(ctx):
    rep = {"time_start": iso(now_jst()), "snapshot": ctx.snapshot, "steps": [], "notes": []}
    path = os.path.join(ctx.out, "_restore.json")
    snap = ctx.snapshot
    if snap is None:
        rep["notes"].append("Không có snapshot (dừng trước khi snapshot) → không có test ghi nào chạy, không cần khôi phục.")
        _write_json(path, rep)
        return rep
    ctx.cur = "RESTORE"
    try:
        before = state_of(ctx)
        rep["before_restore"] = before
        rep["diff_before"] = diff_state(snap, before)

        def send(actions, label):
            last = None
            for attempt in range(3):
                try:
                    r = ctx.do(actions)
                except Skip as e:
                    rep["steps"].append({"step": label, "actions": actions, "result": "SKIP: %s" % e})
                    return None
                last = r
                if r.status == 429 or r.status is None or (r.status or 0) >= 500:
                    time.sleep(min((r.intv("Retry-After") or 20), 65) + 1)
                    continue
                break
            rep["steps"].append({"step": label, "actions": actions, "status": last.status if last else None,
                                 "result": last.short() if last else None})
            return last

        # 1. tag (riêng 1 request, vì action của tag có thể ghi đè trạng thái xử lý)
        cur_tags, snap_tags = set(before["tags"]), set(snap["tags"])
        to_add = sorted(t for t in snap_tags - cur_tags if t in FIX_TAG_IDS)
        removable = FIX_TAG_IDS | ctx.c.safe.get("tag", set())
        to_rm = sorted(t for t in cur_tags - snap_tags if t in removable)
        other_extra = sorted(t for t in cur_tags - snap_tags if t not in removable)
        if other_extra:
            rep["notes"].append("Tag lạ (không phải fixture) xuất hiện trên friend, KHÔNG tự gỡ: %s" % other_extra)
        acts = []
        if to_add:
            acts.append({"type": "tag", "action": "add", "tag_ids": to_add})
        if to_rm:
            acts.append({"type": "tag", "action": "remove", "tag_ids": to_rm})
        if acts:
            send(acts, "tags")
        # 2. friend_info 4 field fixture + trạng thái
        cur_fi = state_of(ctx)["friend_info"] if acts else before["friend_info"]
        fi_acts = []
        for fid in sorted(FIX_FIELD_IDS):
            sv = snap["friend_info"].get(str(fid))
            cv = cur_fi.get(str(fid))
            if (sv or {}).get("value") == (cv or {}).get("value") and bool(sv) == bool(cv):
                continue
            typ = FIX_FIELD_TYPES[fid]
            if not sv or sv.get("value") in (None, ""):
                fi_acts.append({"type": "friend_info", "action": "point_clear" if typ == "POINT" else "clear", "field_id": fid})
                if sv:
                    rep["notes"].append("field %s lúc snapshot có bản ghi rỗng → đã clear (bản ghi bị xoá hẳn)" % fid)
            elif typ == "POINT":
                v = sv["value"]
                if isinstance(v, (int, float)) and float(v).is_integer():
                    fi_acts.append({"type": "friend_info", "action": "point_replace", "field_id": fid, "value": str(int(v))})
                else:
                    rep["notes"].append("field POINT %s giá trị snapshot %r không phải số nguyên → không khôi phục được qua API" % (fid, v))
            elif typ == "SELECT":
                opt = None
                for f in ctx.fields:
                    if f.get("field_id") == fid:
                        for o in f.get("options") or []:
                            if o.get("label") == sv["value"]:
                                opt = o.get("option_id")
                if opt is None:
                    rep["notes"].append("field SELECT %s: không tìm thấy option có nhãn %r → không khôi phục" % (fid, sv["value"]))
                else:
                    fi_acts.append({"type": "friend_info", "action": "set", "field_id": fid, "option_id": opt})
            else:
                fi_acts.append({"type": "friend_info", "action": "set", "field_id": fid, "value": str(sv["value"])})
        st = []
        sh, ch = (snap.get("handling_status") or {}).get("id"), (state_of(ctx).get("handling_status") or {}).get("id")
        if sh != ch:
            st.append({"type": "handling_status", "action": "detach"} if sh is None
                      else {"type": "handling_status", "action": "attach", "handling_status_id": sh})
        now_s = state_of(ctx)
        if snap["block_status"] == "normal" and now_s["block_status"] == "block":
            st.append({"type": "block", "action": "unblock"})
        elif snap["block_status"] == "block" and now_s["block_status"] == "normal":
            st.append({"type": "block", "action": "block"})
        if snap["display_status"] != now_s["display_status"] and snap["display_status"] in ("display", "hidden"):
            st.append({"type": "block", "action": "show" if snap["display_status"] == "display" else "hide"})
        if snap["favorite"] != now_s["favorite"] and snap["favorite"] in ("yes", "no"):
            st.append({"type": "favorite", "action": "add" if snap["favorite"] == "yes" else "remove"})
        foll_snap = {s["id"] for s in snap["scenarios"] if s["status"] == "following"}
        foll_now = {s["id"] for s in now_s["scenarios"] if s["status"] == "following"}
        if foll_now - foll_snap and not foll_snap:
            st.append({"type": "scenario", "action": "stop"})
        elif foll_now != foll_snap:
            rep["notes"].append("scenario following khác snapshot nhưng snapshot có scenario đang chạy → không tự stop: %s → %s"
                                % (sorted(foll_snap), sorted(foll_now)))
        all_acts = fi_acts + st
        if all_acts:
            r = send(all_acts, "friend_info + trạng thái")
            if r is None or not r.ok:
                for a in all_acts:
                    send([a], "lẻ: %s" % jdump(a, 80))
        # 3. tag fixture thừa phát sinh sau bước 1 (vd action của tag ACT gắn lại C) → gỡ
        now_s = state_of(ctx)
        extra = sorted(t for t in set(now_s["tags"]) - set(snap["tags"]) if t in removable)
        if extra:
            send([{"type": "tag", "action": "remove", "tag_ids": extra}], "tags (lượt 2)")
            hs_now_id = (state_of(ctx).get("handling_status") or {}).get("id")
            if hs_now_id != sh:
                send([{"type": "handling_status", "action": "detach"} if sh is None
                      else {"type": "handling_status", "action": "attach", "handling_status_id": sh}], "handling_status (lượt 2)")
            now_s = state_of(ctx)
        # 4. confirm_status cuối cùng (hide / push có thể đổi)
        if snap.get("confirm_status") in ("read", "unread") and now_s.get("confirm_status") != snap["confirm_status"]:
            send([{"type": "confirm_status", "action": "confirm" if snap["confirm_status"] == "read" else "unconfirm"}], "confirm_status")
        after = state_of(ctx)
        rep["after"] = after
        rep["diff_after"] = diff_state(snap, after)
        rep["ok"] = not rep["diff_after"]
    except Exception as e:
        rep["error"] = "%s: %s" % (type(e).__name__, e)
        rep["traceback"] = traceback.format_exc()
        rep["ok"] = False
    rep["time_end"] = iso(now_jst())
    rep["messages_sent_counter"] = ctx.msg_sent
    rep["scenario_starts"] = ctx.sc_starts
    rep["sent_log"] = ctx.sent_log
    _write_json(path, rep, scrub=ctx.c.scrub)
    return rep


def _write_json(path, obj, scrub=None):
    s = json.dumps(obj, ensure_ascii=False, indent=1, default=str)
    if scrub:
        s = scrub(s)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)


# ============================================================================
# Preflight + scan dữ liệu dùng chung (chỉ đọc)
# ============================================================================
def preflight(ctx):
    r = ctx.get("/friends/detail", {"lmessage_friend_id": FR})
    ctx.sync_clock()
    if r.status != 200 or not isinstance(r.data, dict):
        raise SafetyAbort("Key FULL không đọc được friend %d (%s) → key không thuộc bot %d? DỪNG." % (FR, r.short(), BOT_ID))
    ctx.c.fr_line_id = (r.data.get("friend") or {}).get("line_friend_id")
    ctx.tags = ctx.list_all("/tags", "tags")
    ctx.fields = ctx.list_all("/friend-info-fields", "fields")
    ctx.scenarios = ctx.list_all("/scenarios", "scenarios")
    ctx.templates = ctx.list_all("/templates", "templates")
    rh = ctx.get("/handling-statuses")
    ctx.hs = rh.data if rh.ok and isinstance(rh.data, list) else []
    tag_ids = {t.get("id") for t in ctx.tags}
    for k, v in FIX_TAGS.items():
        ctx.fix["tag:" + k] = v in tag_ids
    fmap = {f.get("field_id"): f for f in ctx.fields}
    for k, v in FIX_FIELDS.items():
        ctx.fix["field:" + k] = v in fmap and fmap[v].get("field_type") == FIX_FIELD_TYPES[v]
    sc_ids = {s.get("scenario_id") for s in ctx.scenarios}
    ctx.fix["sc:SC"], ctx.fix["sc:SC2"] = SC in sc_ids, SC2 in sc_ids
    tpl_ids = {t.get("template_id") for t in ctx.templates}
    for name, tid in (("TEXT", TPL_TEXT), ("IMAGE", TPL_IMAGE), ("GRP", TPL_GRP), ("EMPTY", TPL_EMPTY)):
        ctx.fix["tpl:" + name] = tid in tpl_ids
    # tài nguyên của bot khác (chỉ đọc bằng key bot khác) — dùng làm ID "thuộc LOA khác"
    if ctx.c.keys.get("otherbot"):
        o = {}
        for ep, arr, kname, idk in (("/tags", "tags", "tag", "id"), ("/scenarios", "scenarios", "scenario", "scenario_id"),
                                    ("/templates", "templates", "template", "template_id")):
            rr = ctx.get(ep, {"limit": 1}, key="otherbot")
            items = (rr.data or {}).get(arr) if rr.ok and isinstance(rr.data, dict) else None
            if items:
                o[kname] = items[0].get(idk)
                ctx.c.safe[kname].add(o[kname])
        rr = ctx.get("/handling-statuses", key="otherbot")
        if rr.ok and isinstance(rr.data, list) and rr.data:
            o["hs"] = rr.data[0].get("id")
        rr = ctx.get("/friend-info-fields", {"limit": 20}, key="otherbot")
        if rr.ok and isinstance(rr.data, dict):
            o["fields"] = rr.data.get("fields") or []
        ctx.other = o
    ctx.snapshot = take_snapshot(ctx)
    foll = [s["id"] for s in ctx.snapshot["scenarios"] if s["status"] == "following"]
    ctx.state["snap_following"] = foll
    return ctx.snapshot


def scan(ctx):
    """Quét chỉ đọc: /friends, /conversations (3 chế độ), /friends/detail và /conversations/detail từng ID."""
    if "scan" in ctx.cache:
        return ctx.cache["scan"]
    S = {}
    S["friends"] = ctx.list_all("/friends", "friend_detail")
    S["conv_all"] = ctx.conv_rows({"display_status": "all"})
    S["conv_disp"] = ctx.conv_rows({})
    S["conv_hidden"] = ctx.conv_rows({"display_status": "hidden"})
    fids = [f.get("lmessage_friend_id") for f in S["friends"]]
    cids = [c.get("lmessage_friend_id") for c in S["conv_all"]]
    S["detail"], S["detail_status"] = {}, {}
    for i in sorted(set(fids) | set(cids), key=lambda x: (x is None, x)):
        if i is None:
            continue
        r = ctx.get("/friends/detail", {"lmessage_friend_id": i})
        S["detail_status"][i] = r.status
        if r.ok and isinstance(r.data, dict):
            S["detail"][i] = r.data.get("friend") or {}
    S["cdetail"], S["cdetail_status"] = {}, {}
    for i in sorted(set(cids) | set(fids), key=lambda x: (x is None, x)):
        if i is None:
            continue
        r = ctx.get("/conversations/detail", {"lmessage_friend_id": i})
        S["cdetail_status"][i] = r.status
        if r.ok and isinstance(r.data, dict):
            S["cdetail"][i] = r.data
    S["fields"] = {f.get("field_id"): f for f in ctx.fields}
    ctx.cache["scan"] = S
    return S


def pick_tags(ctx, S):
    """2 tag (không phải fixture) có 1–30 friend, tập friend khác nhau; dùng cho test lọc chỉ đọc."""
    sets = {}
    for fid, d in S["detail"].items():
        for t in d.get("tags") or []:
            sets.setdefault(t.get("id"), set()).add(fid)
    cands = [t for t in ctx.tags if t.get("id") not in FIX_TAG_IDS and 1 <= (t.get("friend_count") or 0) <= 30
             and t.get("id") in sets]
    cands.sort(key=lambda t: -(t.get("friend_count") or 0))
    for i, a in enumerate(cands):
        for b in cands[i + 1:]:
            sa, sb = sets[a["id"]], sets[b["id"]]
            if sa != sb and (sa & sb or True):
                return a, b, sets
    raise Skip("không tìm được 2 tag phù hợp (1–30 friend, tập khác nhau) để thử lọc")


def oth(ctx, k):
    v = ctx.other.get(k)
    if v is None:
        raise Skip("không lấy được %s của bot khác (thiếu LME_API_KEY_OTHERBOT hoặc bot khác không có dữ liệu)" % k)
    return v


def first_hs(ctx, n=0):
    if len(ctx.hs) <= n:
        raise Skip("bot không có đủ 対応ステータス")
    return ctx.hs[n].get("id")


FAKE_DO = {"lmessage_friend_ids": [FAKE + 1], "actions": [FAV_ADD]}

# ============================================================================
# AU — §2.2 認証・権限スコープ
# ============================================================================
group("AU", "§2.2 認証（APIキー）・権限スコープ · lỗi xác thực §2.8")
E("AU-01", "L741 · L602 · L719", "Không gửi header X-LME-API-KEY → 401 unauthorized 'Missing X-LME-API-KEY header'",
  "GET", "/tags", 401, "unauthorized", "Missing X-LME-API-KEY header", key=None)
E("AU-02", "L741", "Header X-LME-API-KEY rỗng (「ヘッダーが未指定、または空」) → 401 'Missing X-LME-API-KEY header'",
  "GET", "/tags", 401, "unauthorized", "Missing X-LME-API-KEY header", key=("lit", ""))
E("AU-03", "L741", "Key đúng dạng lme_live_sk_<32hex> nhưng không tồn tại (入力誤り) → 401 'Invalid API key'",
  "GET", "/tags", 401, "unauthorized", "Invalid API key", key=("lit", "lme_live_sk_" + "0" * 32))
E("AU-04", "L741", "Key thật + thừa 1 ký tự (余分な文字) → 401 'Invalid API key'",
  "GET", "/tags", 401, "unauthorized", "Invalid API key", key=("suffix", "full", "x"))
E("AU-05", "L601", "Key truyền qua query string không được nhận (クエリ文字列では受け付けません) → 401 'Missing X-LME-API-KEY header'",
  "GET", "/tags", 401, "unauthorized", "Missing X-LME-API-KEY header", key=None,
  query=lambda ctx: {"X-LME-API-KEY": ctx.c.key_value("full")}, conflict="JS-25")
E("AU-06", "L601", "Key trong request body không được nhận (リクエストボディでは受け付けません) → 401 'Missing X-LME-API-KEY header'",
  "POST", "/do_action", 401, "unauthorized", "Missing X-LME-API-KEY header", key=None,
  body=lambda ctx: dict(FAKE_DO, **{"X-LME-API-KEY": ctx.c.key_value("full")}))
E("AU-07", "L719 · L741", "Key hết hạn gọi GET → 401 unauthorized 'API key expired'",
  "GET", "/tags", 401, "unauthorized", "API key expired", key="expired")
E("AU-08", "L719 · L741", "Key hết hạn gọi POST → 401 unauthorized 'API key expired'",
  "POST", "/do_action", 401, "unauthorized", "API key expired", key="expired", body=FAKE_DO)
E("AU-09", "L601 · L608", "Key read gọi GET → 200 (権限 read = chỉ đọc)", "GET", "/tags", 200, query={"limit": 1}, key="read")
E("AU-10a", "L608 · L720 · L741", "Key read gọi POST /do_action → 403 forbidden 'API key is read-only'",
  "POST", "/do_action", 403, "forbidden", "API key is read-only", key="read", body=FAKE_DO)
E("AU-10b", "L608 · L720 · L741", "Key read gọi POST /messages/push → 403 forbidden 'API key is read-only'",
  "POST", "/messages/push", 403, "forbidden", "API key is read-only", key="read",
  body={"friend_id": FAKE + 1, "messages": [SENTINEL_MSG]})
E("AU-10c", "L608 · L720 · L741", "Key read gọi POST /messages/template → 403 forbidden 'API key is read-only'",
  "POST", "/messages/template", 403, "forbidden", "API key is read-only", key="read",
  body={"friend_id": FAKE + 1, "templates": [SENTINEL_TPL]})


@T("AU-11", "L608 · L657", "(JV-10) L608: key read gọi 書き込みAPI（POST/PUT/DELETE）→ 403. Thử PUT /v1/do_action bằng key read: 403 read-only hay 404 (v1 không có endpoint PUT)",
   conflict="JV-10")
def _au11(ctx, t):
    r = ctx.c.request("PUT", "/do_action", body=FAKE_DO, key="read", test=t.id)
    v = "PASS" if match(r, 403, "forbidden", "API key is read-only") else ("INFO" if r.status == 404 else "FAIL")
    return R(v, "PUT /do_action body=%s [key=read]" % jdump(FAKE_DO), "403 forbidden 'API key is read-only' (L608)",
             "%s · X-RateLimit-Limit=%s" % (r.short(), r.limit),
             "404 = server coi PUT là method lạ (L553–L566 chỉ có GET/POST) → chữ PUT/DELETE ở L608/L657 thừa")


E("AU-12", "L722 · L912", "Key bot khác đọc friend 59907930 (thuộc LOA khác) → 404 not_found 'Friend not found'",
  "GET", "/friends/detail", 404, "not_found", "Friend not found", query={"lmessage_friend_id": FR}, key="otherbot")
E("AU-13", "L722 · L1736", "Key bot khác đọc hội thoại 59907930 → 404 'Conversation not found'",
  "GET", "/conversations/detail", 404, "not_found", "Conversation not found", query={"lmessage_friend_id": FR}, key="otherbot")
E("AU-14", "L722 · L1945 · L1980", "Key bot khác + /do_action friend 59907930 → 404 'lmessage_friend_ids not found: [59907930]' (không ghi gì)",
  "POST", "/do_action", 404, "not_found", "lmessage_friend_ids not found: [%d]" % FR, key="otherbot",
  body={"lmessage_friend_ids": [FR], "actions": [FAV_ADD, SENTINEL_ACT]}, writes="guard")
E("AU-15", "L722 · L1415", "Key bot khác + /messages/push tới 59907930 → 404 'friend not found: 59907930'",
  "POST", "/messages/push", 404, "not_found", "friend not found: %d" % FR, key="otherbot",
  body={"friend_id": FR, "messages": [SENTINEL_MSG]}, writes="guard")
E("AU-16", "L722 · L1535", "Key bot khác + /messages/template tới 59907930 → 404 (lỗi friend như メッセージ送信)",
  "POST", "/messages/template", 404, "not_found", "friend not found: %d" % FR, key="otherbot",
  body={"friend_id": FR, "templates": [SENTINEL_TPL]}, writes="guard")
E("AU-17", "L722 · L779 · L811", "Key bot khác + /friends?tag_ids=<tag fixture A của bot 45545> → 404 'tag_ids not found: [2740461]. Use GET /v1/tags to list available tags.'",
  "GET", "/friends", 404, "not_found", "tag_ids not found: [%d]. Use GET /v1/tags to list available tags." % FIX_TAGS["A"],
  query={"tag_ids": FIX_TAGS["A"]}, key="otherbot")
E("AU-18", "L722 · L1635", "Key bot khác + /conversations?handling_status_ids=<対応ステータス của bot 45545> → 404",
  "GET", "/conversations", 404, "not_found",
  msg=lambda ctx: "handling_status_ids not found: [%s]. Use GET /v1/handling-statuses to list available statuses." % first_hs(ctx),
  query=lambda ctx: {"handling_status_ids": first_hs(ctx)}, key="otherbot")
E("AU-19", "L722 · L779 · L811", "Key bot 45545 + /friends?tag_ids=<tag của bot khác> → 404 tag_ids not found",
  "GET", "/friends", 404, "not_found",
  msg=lambda ctx: "tag_ids not found: [%s]. Use GET /v1/tags to list available tags." % oth(ctx, "tag"),
  query=lambda ctx: {"tag_ids": oth(ctx, "tag")})
E("AU-20", "L722 · L1957 · L2107", "/do_action tag.add tag của bot khác → 404 'actions[0] tag_ids not found: [<id>]'",
  "POST", "/do_action", 404, "not_found", msg=lambda ctx: "actions[0] tag_ids not found: [%s]" % oth(ctx, "tag"),
  body=lambda ctx: {"lmessage_friend_ids": [FR], "actions": [{"type": "tag", "action": "add", "tag_ids": [oth(ctx, "tag")]}, SENTINEL_ACT]},
  writes="guard")
E("AU-21", "L722 · L2107", "/do_action scenario.start scenario của bot khác → 404 'actions[0] scenario_id not found: <id>'",
  "POST", "/do_action", 404, "not_found", msg=lambda ctx: "actions[0] scenario_id not found: %s" % oth(ctx, "scenario"),
  body=lambda ctx: {"lmessage_friend_ids": [FR], "actions": [{"type": "scenario", "action": "start", "scenario_id": oth(ctx, "scenario")}, SENTINEL_ACT]},
  writes="guard")
E("AU-22", "L722 · L2107", "/do_action handling_status.attach trạng thái của bot khác → 404 'actions[0] handling_status_id not found: <id>'",
  "POST", "/do_action", 404, "not_found", msg=lambda ctx: "actions[0] handling_status_id not found: %s" % oth(ctx, "hs"),
  body=lambda ctx: {"lmessage_friend_ids": [FR], "actions": [{"type": "handling_status", "action": "attach", "handling_status_id": oth(ctx, "hs")}, SENTINEL_ACT]},
  writes="guard")
E("AU-23", "L722 · L1535", "/messages/template template của bot khác → 404 'templates[0] template_id not found: <id>'",
  "POST", "/messages/template", 404, "not_found", msg=lambda ctx: "templates[0] template_id not found: %s" % oth(ctx, "template"),
  body=lambda ctx: {"friend_id": FR, "templates": [{"template_id": oth(ctx, "template")}, SENTINEL_TPL]}, writes="guard")
E("AU-24", "L722 · L1635", "/conversations?handling_status_ids=<trạng thái bot khác> → 404 handling_status_ids not found",
  "GET", "/conversations", 404, "not_found",
  msg=lambda ctx: "handling_status_ids not found: [%s]. Use GET /v1/handling-statuses to list available statuses." % oth(ctx, "hs"),
  query=lambda ctx: {"handling_status_ids": oth(ctx, "hs")})
E("AU-25", "L722 · L1635", "/conversations?tag_ids=<tag bot khác> → 404 'tag_ids not found: [<id>]. …'",
  "GET", "/conversations", 404, "not_found", msg=lambda ctx: "tag_ids not found: [%s]." % oth(ctx, "tag"), mode="prefix",
  query=lambda ctx: {"tag_ids": oth(ctx, "tag")})


@T("AU-26", "L602", "APIキー có dạng lme_live_sk_<32hex> (kiểm cục bộ các key trong .env — không in giá trị)")
def _au26(ctx, t):
    res = {a: bool(re.fullmatch(r"lme_live_sk_[0-9a-f]{32}", v)) for a, v in ctx.c.keys.items() if v}
    return judge(all(res.values()) and bool(res), "(cục bộ, không gọi mạng)", "mọi key khớp lme_live_sk_[0-9a-f]{32}", jdump(res))


UNV("AU-U01", "L601", "Hạn key 1日/1週間/30日/無期限; hết hạn 23:59:59 JST ngày phát hành + N; không gia hạn / không đổi sang 無期限",
    "Cần phát hành key mới trên màn API連携 và chờ qua mốc hết hạn", "Phát hành key 1日, gọi GET /tags trước và sau 23:59:59 JST ngày hôm sau")
UNV("AU-U02", "L601", "1 LOA tối đa 10 key (tính cả key hết hạn chưa xoá)", "Thao tác trên màn web", "Phát hành key thứ 11 trên API連携")
UNV("AU-U03", "L601", "Key xem lại được ở 「API連携」, mỗi lần xem ghi 操作履歴", "Màn web", "Xem key rồi kiểm 操作履歴 / アクティビティログ", conflict="JS-21")
UNV("AU-U04", "L601", "Key mới dùng được ngay; key cũ dùng tới hạn → xoay vòng không gián đoạn", "Cần phát hành key mới", "Phát hành key mới, gọi song song 2 key, xoá key cũ")
UNV("AU-U05", "L719 · L741", "Key đã xoá → 401 'API key has been deleted'", "Không có key đã xoá để thử", "Phát hành key test, xoá trên web rồi gọi GET /tags")
UNV("AU-U06", "L720 · L741", "403 'API key is no longer active' — chỉ khi dữ liệu không nhất quán; key bị 無効化 → 403", "Không dựng được trạng thái key này trên prd",
    "Dev dựng dữ liệu key status=2 chưa hết hạn", conflict="JV-5 · JS-26")
UNV("AU-U07", "L720 · L741", "LOA đã xoá → 403 'Bot not found or not accessible'", "Không xoá bot prd", "Bot test riêng, phát hành key rồi xoá bot")
UNV("AU-U08", "L514", "API連携 dùng được ở mọi gói kể cả gói free, không thu phí thêm", "Bot 45545 là bot trả phí", "Bot gói free phát hành key rồi gọi API")
UNV("AU-U09", "L515", "Operator cần 主管理者 cấp quyền API連携 mới phát hành key được", "Màn phân quyền web", "Tài khoản 運用者 mở màn API連携", conflict="JS-10 · JS-11")
UNV("AU-U10", "L610", "Không nhúng key vào phía client (khuyến nghị)", "Khuyến nghị, không phải hành vi server", "—")

# ============================================================================
# HD — §2.5 header · §2.7 共通レスポンス · §2.8 hình dạng lỗi
# ============================================================================
group("HD", "§2.5 header X-RateLimit-* / X-Request-Id · §2.7 共通レスポンス · §2.8 hình dạng lỗi")


@T("HD-01", "L666 · L667", "401 (không key) vẫn có X-RateLimit-Limit/Remaining/Reset; Remaining = Limit (認証エラー)")
def _hd01(ctx, t):
    r = ctx.c.request("GET", "/tags", key=None, test=t.id)
    ok = r.status == 401 and r.limit is not None and r.remaining == r.limit and r.reset is not None
    return judge(ok, "GET /tags (không key)", "401 + đủ 3 header, Remaining = Limit",
                 "status=%s Limit=%s Remaining=%s Reset=%s" % (r.status, r.limit, r.remaining, r.reset))


@T("HD-02", "L666 · L667", "403 (key read gọi POST) có X-RateLimit-*; Remaining = Limit")
def _hd02(ctx, t):
    r = ctx.c.request("POST", "/do_action", body=FAKE_DO, key="read", test=t.id)
    ok = r.status == 403 and r.limit is not None and r.reset is not None
    note = "Remaining %s Limit (L667 chỉ nói cho 認証エラー)" % ("=" if r.remaining == r.limit else "≠")
    return judge(ok, "POST /do_action [key=read]", "403 + đủ X-RateLimit-*", "status=%s Limit=%s Remaining=%s Reset=%s"
                 % (r.status, r.limit, r.remaining, r.reset), note)


@T("HD-03", "L656 · L666", "GET thành công: X-RateLimit-Limit = 300")
def _hd03(ctx, t):
    r = ctx.get("/tags", {"limit": 1})
    return judge(r.ok and r.limit == 300, "GET /tags?limit=1", "X-RateLimit-Limit: 300", "status=%s Limit=%s" % (r.status, r.limit))


@T("HD-04", "L657 · L666", "POST (kể cả response 422): X-RateLimit-Limit = 60")
def _hd04(ctx, t):
    r = ctx.do([])
    return judge(r.status == 422 and r.limit == 60, "POST /do_action actions=[]", "422 + X-RateLimit-Limit: 60",
                 "%s Limit=%s" % (r.short(), r.limit))


@T("HD-05", "L668 · L651", "X-RateLimit-Reset = Unix giây (UTC) của đầu phút kế tiếp (fixed window, reset đầu mỗi phút)")
def _hd05(ctx, t):
    r = ctx.get("/tags", {"limit": 1})
    ctx.sync_clock()
    srv = ctx.now().timestamp()
    rs = r.reset
    ok = rs is not None and rs % 60 == 0 and 0 < rs - srv <= 61
    return judge(ok, "GET /tags?limit=1", "Reset chia hết 60 và 0 < Reset − now ≤ 60",
                 "Reset=%s (%s JST) · Reset−now=%.1fs" % (rs, iso(dt.datetime.fromtimestamp(rs, JST)) if rs else None,
                                                          (rs - srv) if rs else float("nan")))


@T("HD-06", "L669", "Retry-After chỉ có ở response 429 (200 / 400 / 401 / 404 / 422 không có)")
def _hd06(ctx, t):
    rs = [("200", ctx.get("/tags", {"limit": 1})),
          ("400", ctx.get("/tags", {"page": "abc"})),
          ("401", ctx.c.request("GET", "/tags", key=None, test=t.id)),
          ("404", ctx.get("/unknown-apivjp")),
          ("422", ctx.do([]))]
    bad = [k for k, r in rs if r.h("Retry-After") is not None]
    return judge(not bad, "GET /tags · ?page=abc · không key · /unknown-apivjp · POST /do_action actions=[]",
                 "không response nào có Retry-After", "có Retry-After ở: %s" % (bad or "không"))


@T("HD-07", "L670 · L704", "X-Request-Id có ở mọi response (200 / 401 / 404 endpoint lạ / 422) và trùng body request_id")
def _hd07(ctx, t):
    rs = [("200", ctx.get("/tags", {"limit": 1})), ("401", ctx.c.request("GET", "/tags", key=None, test=t.id)),
          ("404", ctx.get("/unknown-apivjp")), ("422", ctx.do([]))]
    det = {k: (r.h("X-Request-Id"), r.rid) for k, r in rs}
    ok = all(h and h == b for h, b in det.values())
    return judge(ok, "4 request (200/401/404/422)", "header X-Request-Id = body request_id ở cả 4", jdump(det))


@T("HD-08", "L704 · L695", "request_id dạng req_YYYYMMDD_xxxxxxxx (8 hex), YYYYMMDD = ngày JST; ví dụ L695 'req_20260730_001' không đúng format này",
   conflict="JI-4")
def _hd08(ctx, t):
    rids = []
    for q in ({"limit": 1}, {"page": "abc"}):
        r = ctx.get("/tags", q)
        rids.append(r.rid)
    r = ctx.do([])
    rids.append(r.rid)
    today = ctx.now().strftime("%Y%m%d")
    ok = all(isinstance(x, str) and RE_RID.match(x) and RE_RID.match(x).group(1) == today for x in rids)
    return judge(ok, "GET /tags (200, 400) · POST /do_action (422)", "khớp ^req_<JST hôm nay>_[0-9a-f]{8}$", jdump(rids),
                 "L695 dùng 'req_20260730_001' (đuôi 3 ký tự) — mâu thuẫn nội bộ JI-4, chỉ docs")


@T("HD-09", "L703 · L733", "Response lỗi chỉ gồm success=false, request_id, error{code, message} (không có data)")
def _hd09(ctx, t):
    out, ok = {}, True
    for k, r in (("401", ctx.c.request("GET", "/tags", key=None, test=t.id)), ("400", ctx.get("/tags", {"page": "abc"})),
                 ("404", ctx.get("/friends/detail", {"lmessage_friend_id": FAKE + 1})), ("422", ctx.do([]))):
        js = r.js if isinstance(r.js, dict) else {}
        keys = sorted(js.keys())
        e = js.get("error") if isinstance(js.get("error"), dict) else {}
        good = keys == ["error", "request_id", "success"] and js.get("success") is False and sorted(e.keys()) == ["code", "message"]
        ok = ok and good
        out[k] = keys
    return judge(ok, "401 / 400 / 404 / 422", "keys = [error, request_id, success], success=false, error = {code, message}", jdump(out))


@T("HD-10", "L706 · L642 · L1304", "pagination chỉ có ở /tags, /friend-info-fields, /scenarios, /templates, /conversations; không có ở /friends, /friends/detail, /handling-statuses, /conversations/detail")
def _hd10(ctx, t):
    want = {"/tags": True, "/friend-info-fields": True, "/scenarios": True, "/templates": True, "/conversations": True,
            "/friends": False, "/friends/detail": False, "/handling-statuses": False, "/conversations/detail": False}
    got = {}
    for ep in want:
        q = {"lmessage_friend_id": FR} if ep.endswith("/detail") else ({} if ep == "/handling-statuses" else {"limit": 1})
        r = ctx.get(ep, q)
        got[ep] = isinstance(r.js, dict) and "pagination" in r.js
    bad = {k: v for k, v in got.items() if v != want[k]}
    return judge(not bad, "GET 9 endpoint", jdump(want), "lệch: %s" % (jdump(bad) if bad else "không"))


@T("HD-11", "L733", "error.message của lỗi do API sinh ra là tiếng Anh (chỉ lỗi từ 配信システム mới có thể là tiếng Nhật)")
def _hd11(ctx, t):
    msgs = [ctx.c.request("GET", "/tags", key=None, test=t.id).msg, ctx.get("/tags", {"page": "abc"}).msg,
            ctx.get("/friends/detail", {"lmessage_friend_id": FAKE + 1}).msg, ctx.do([]).msg]
    ok = all(isinstance(m, str) and all(ord(ch) < 128 for ch in m) for m in msgs)
    return judge(ok, "401 / 400 / 404 / 422", "message chỉ gồm ký tự ASCII", jdump(msgs))


# ============================================================================
# RQ — §2.1 ベースURL · §2.3 リクエスト形式 · path / method
# ============================================================================
group("RQ", "§2.1 ベースURL · §2.3 リクエスト形式 · path / method sai (§2.8)")


@T("RQ-01", "L592 · L596", "(JV-6) Base https://api.lmes.jp + mọi endpoint dưới /v1: /v1/tags → 200; /tags (thiếu /v1) và /v1/v1/tags (ghép base VN + path JP) không phải endpoint",
   conflict="JV-6")
def _rq01(ctx, t):
    a = ctx.get("/tags", {"limit": 1})
    b = ctx.c.request("GET", "/tags", query={"limit": 1}, absolute=True, test=t.id)
    c = ctx.c.request("GET", "/v1/v1/tags", query={"limit": 1}, absolute=True, test=t.id)
    ok = a.ok and not b.ok and not c.ok
    return judge(ok, "GET https://api.lmes.jp/v1/tags · /tags · /v1/v1/tags", "200 · không 200 · không 200",
                 "%s · %s · %s" % (a.short(), b.short(), c.short()),
                 "Ghi nhận format lỗi của /tags và /v1/v1/tags (P-10 ngày 22/11: 401 format khác Public API)")


E("RQ-02", "L596", "Path phân biệt hoa/thường: GET /v1/Tags → 404 not_found 'Endpoint not found: GET /v1/Tags'",
  "GET", "/Tags", 404, "not_found", "Endpoint not found: GET /v1/Tags")
E("RQ-03", "L596", "/do_action dùng gạch dưới: POST /v1/do-action → 404 'Endpoint not found: POST /v1/do-action'",
  "POST", "/do-action", 404, "not_found", "Endpoint not found: POST /v1/do-action", body=FAKE_DO)
E("RQ-04", "L596", "Path khác dùng gạch nối: GET /v1/friend_info_fields → 404 'Endpoint not found: GET /v1/friend_info_fields'",
  "GET", "/friend_info_fields", 404, "not_found", "Endpoint not found: GET /v1/friend_info_fields")
E("RQ-05", "L596", "GET /v1/handling_statuses → 404 'Endpoint not found: GET /v1/handling_statuses'",
  "GET", "/handling_statuses", 404, "not_found", "Endpoint not found: GET /v1/handling_statuses")
E("RQ-06", "L741", "Sai method: POST /v1/tags (có Content-Type) → 404 'Endpoint not found: POST /v1/tags'",
  "POST", "/tags", 404, "not_found", "Endpoint not found: POST /v1/tags", body={})
E("RQ-07", "L741", "Sai method: GET /v1/do_action → 404 'Endpoint not found: GET /v1/do_action'",
  "GET", "/do_action", 404, "not_found", "Endpoint not found: GET /v1/do_action")
E("RQ-08", "L741", "Path không tồn tại: GET /v1/unknown → 404 'Endpoint not found: GET /v1/unknown'",
  "GET", "/unknown", 404, "not_found", "Endpoint not found: GET /v1/unknown")
E("RQ-09", "L741 · L608 · L657", "(JV-10) DELETE /v1/tags KHÔNG Content-Type → 404 'Endpoint not found: DELETE /v1/tags' (L741: lỗi Content-Type chỉ cho POST; F-14 ngày 22/11 trả 400)",
  "DELETE", "/tags", 404, "not_found", "Endpoint not found: DELETE /v1/tags", ctype=None, conflict="JV-10")
E("RQ-10", "L741 · L657", "(JV-10) PUT /v1/do_action (có Content-Type) → 404 'Endpoint not found: PUT /v1/do_action'",
  "PUT", "/do_action", 404, "not_found", "Endpoint not found: PUT /v1/do_action", body=FAKE_DO, conflict="JV-10",
  post=lambda ctx, r: (True, "X-RateLimit-Limit=%s (60 = PUT tính vào nhóm ghi như L657)" % r.limit))
E("RQ-11", "L741", "(JV-10) PATCH /v1/do_action KHÔNG Content-Type → 404 Endpoint not found (sai method)",
  "PATCH", "/do_action", 404, "not_found", "Endpoint not found: PATCH /v1/do_action", ctype=None, conflict="JV-10")
E("RQ-12", "L741 · L619 · L732", "POST thiếu Content-Type → 400 invalid_request 'Content-Type must be application/json'",
  "POST", "/do_action", 400, "invalid_request", "Content-Type must be application/json", body=FAKE_DO, ctype=None)
E("RQ-13", "L741 · L619", "POST Content-Type text/plain → 400 'Content-Type must be application/json'",
  "POST", "/do_action", 400, "invalid_request", "Content-Type must be application/json", body=FAKE_DO, ctype="text/plain")
E("RQ-14", "L619", "(thăm dò) Content-Type 'application/json; charset=utf-8' được nhận (đi tới bước validate → 422 actions)",
  "POST", "/do_action", 422, "validation_error", "actions must be a non-empty array.",
  body={"lmessage_friend_ids": [FR], "actions": []}, ctype="application/json; charset=utf-8")


@T("RQ-15", "L718 · L741 · L732", "JSON bị cắt giữa chừng → luôn 400 invalid_request 'Request body is invalid (malformed JSON or wrong field type).' dạng JSON (lặp 5 lần; F-07 ngày 22/11 ~50% trả 500 HTML)")
def _rq15(ctx, t):
    raw = '{"lmessage_friend_ids": [%d,' % (FAKE + 1)
    out = []
    for _ in range(5):
        r = ctx.post("/do_action", raw=raw)
        out.append(r.short())
    good = [s for s in out if s.startswith("400 invalid_request 'Request body is invalid (malformed JSON or wrong field type).'")]
    return judge(len(good) == 5, "POST /do_action raw=%s ×5" % raw, "5/5 × 400 invalid_request 'Request body is invalid …'", jdump(out, 900))


E("RQ-16", "L741", "JSON sai cú pháp khác ('{bad json}') → 400 'Request body is invalid (malformed JSON or wrong field type).'",
  "POST", "/do_action", 400, "invalid_request", "Request body is invalid (malformed JSON or wrong field type).", raw="{bad json}")
E("RQ-17", "L741 · L732", "Sai kiểu field (tag_ids là chuỗi) → 400 'Request body is invalid (malformed JSON or wrong field type).'",
  "POST", "/do_action", 400, "invalid_request", "Request body is invalid (malformed JSON or wrong field type).",
  body={"lmessage_friend_ids": [FR], "actions": [{"type": "tag", "action": "add", "tag_ids": str(FIX_TAGS["A"])}, SENTINEL_ACT]},
  writes="guard")
E("RQ-18", "L741", "Sai kiểu field (lmessage_friend_ids là chuỗi) → 400 'Request body is invalid …'",
  "POST", "/do_action", 400, "invalid_request", "Request body is invalid (malformed JSON or wrong field type).",
  body={"lmessage_friend_ids": str(FAKE + 1), "actions": [FAV_ADD]})
E("RQ-19", "L741", "(thăm dò) Body là mảng JSON / rỗng → 400 'Request body is invalid …'",
  "POST", "/do_action", 400, "invalid_request", "Request body is invalid (malformed JSON or wrong field type).", raw="[1,2]")
E("RQ-20", "L623 · L1980", "Viết sai tên field bắt buộc (lmessage_friend_id thiếu 's') → lỗi '… is required': 400 'lmessage_friend_ids is required.'",
  "POST", "/do_action", 400, "invalid_request", "lmessage_friend_ids is required.",
  body={"lmessage_friend_id": [FAKE + 1], "actions": [FAV_ADD]})
E("RQ-21", "L623 · L1415", "Viết sai tên field bắt buộc ở push ('friendId') → 400 'friend_id is required.'",
  "POST", "/messages/push", 400, "invalid_request", "friend_id is required.", body={"friendId": FR, "messages": [SENTINEL_MSG]},
  writes="guard")


@T("RQ-22", "L624", "(thăm dò) URL ~9 KB (docs: URL nên < 8 KB) → ghi nhận response (F-15 ngày 22/11: 414 HTML Apache)")
def _rq22(ctx, t):
    r = ctx.get("/friends", {"line_names": "a" * 9000})
    return R("INFO", "GET /friends?line_names=a×9000", "JP chỉ khuyến nghị < 8 KB, không nói response", r.short(),
             "JSON=%s · X-Request-Id=%s" % (r.is_json, r.h("X-Request-Id")))


@T("RQ-23", "L596 · L741", "(thăm dò) version không tồn tại /v2/tags → ghi nhận message (JP không có dòng lỗi riêng)")
def _rq23(ctx, t):
    r = ctx.c.request("GET", "/v2/tags", absolute=True, test=t.id)
    return R("INFO" if r.status == 404 else "FAIL", "GET https://api.lmes.jp/v2/tags", "404 (không phải endpoint /v1)", r.short())


UNV("RQ-U01", "L590 · L592", "Docs JP chỉ có môi trường Production (không có Staging như hợp đồng 1.2.0 / docs VN)", "Bộ test chỉ chạy prd theo phạm vi được giao",
    "Gọi https://api-stg.lmes.jp/v1/tags bằng key staging (nếu staging mở cho khách)", conflict="JS-23")

# ============================================================================
# PG — §2.4 ページング
# ============================================================================
group("PG", "§2.4 ページング (6 endpoint danh sách + /handling-statuses + /conversations/detail)")
PG_EPS = [("FR", "/friends", "friend_detail", "lmessage_friend_id", "L776 · L777"),
          ("TG", "/tags", "tags", "id", "L1009 · L1010"),
          ("FF", "/friend-info-fields", "fields", "field_id", "L1071 · L1072"),
          ("SC", "/scenarios", "scenarios", "scenario_id", "L1161 · L1162"),
          ("TP", "/templates", "templates", "template_id", "L1230 · L1231"),
          ("CV", "/conversations", "conversations", "lmessage_friend_id", "L1598 · L1599")]


def pg_items(r, arr):
    return (r.data or {}).get(arr) if isinstance(r.data, dict) else None


def pg_meta(r, ep):
    if ep == "/friends":
        d = r.data if isinstance(r.data, dict) else {}
        return {"total_items": d.get("total_items"), "total_pages": d.get("total_pages")}
    return (r.js or {}).get("pagination") or {} if isinstance(r.js, dict) else {}


def _pg_ids(r, arr, idk):
    it = pg_items(r, arr)
    return [x.get(idk) for x in it] if isinstance(it, list) else None


def make_pg(s, ep, arr, idk, lref):
    P = "PG-%s-" % s

    @T(P + "01", "L637 · L638 · L642 · L643 · " + lref, "%s mặc định page=1, limit=100: ≤100 phần tử; %s" % (
        ep, "data.total_pages = ceil(total_items/100)" if ep == "/friends" else "pagination page=1 limit=100, total_pages=ceil(total_items/limit), has_next đúng"))
    def _f01(ctx, t):
        r = ctx.get(ep)
        it, m = pg_items(r, arr), pg_meta(r, ep)
        tot = m.get("total_items")
        ok = r.ok and isinstance(it, list) and len(it) <= 100 and isinstance(tot, int) \
            and m.get("total_pages") == math.ceil(tot / 100)
        if ep != "/friends":
            ok = ok and m.get("page") == 1 and m.get("limit") == 100 and m.get("has_next") == (m.get("total_pages", 0) > 1)
        return judge(ok, "GET %s" % ep, "như claim", "status=%s n=%s meta=%s" % (r.status, len(it) if isinstance(it, list) else None, jdump(m)))

    for tid, val, ref2 in (("02", 0, "page=0"), ("03", -1, "page=-1")):
        @T(P + tid, "L637", "%s %s → xử lý như page 1 (0以下の値は1)" % (ep, ref2))
        def _fpz(ctx, t, val=val):
            a = ctx.get(ep, {"limit": 5})
            b = ctx.get(ep, {"limit": 5, "page": val})
            ia, ib = _pg_ids(a, arr, idk), _pg_ids(b, arr, idk)
            pm = pg_meta(b, ep).get("page")
            ok = b.ok and ia == ib and (ep == "/friends" or pm == 1)
            return judge(ok, "GET %s?limit=5&page=%s" % (ep, val), "200, cùng ID với page=1%s" % ("" if ep == "/friends" else ", pagination.page=1"),
                         "%s · trùng page 1=%s · pagination.page=%s" % (b.short(), ia == ib, pm))

    @T(P + "04", "L637", "%s page vượt tổng số trang → 200 + mảng rỗng%s" % (ep, "" if ep == "/friends" else ", has_next=false"))
    def _f04(ctx, t):
        r = ctx.get(ep, {"page": 99999, "limit": 500})
        it = pg_items(r, arr)
        ok = r.ok and it == [] and (ep == "/friends" or pg_meta(r, ep).get("has_next") is False)
        return judge(ok, "GET %s?page=99999&limit=500" % ep, "200, [] ", "%s n=%s meta=%s" % (r.short(), None if it is None else len(it), jdump(pg_meta(r, ep))))

    E(P + "05", "L637 · L741 · L732", "%s page=abc → 400 invalid_request 'Parameter 'page' has an invalid format (expected a numeric value).'" % ep,
      "GET", ep, 400, "invalid_request", "Parameter 'page' has an invalid format (expected a numeric value).", query={"page": "abc"})
    E(P + "06", "L741 · L732", "%s page=1.5 (không phải số nguyên — 整数でない) → 400 'Parameter 'page' has an invalid format …'" % ep,
      "GET", ep, 400, "invalid_request", "Parameter 'page' has an invalid format (expected a numeric value).", query={"page": "1.5"})
    E(P + "07", "L741 · L732", "%s limit=abc → 400 'Parameter 'limit' has an invalid format (expected a numeric value).' (message suy theo mẫu của page)" % ep,
      "GET", ep, 400, "invalid_request", "Parameter 'limit' has an invalid format (expected a numeric value).", query={"limit": "abc"})
    E(P + "08", "L638 · L741", "%s limit=0 → 400 'limit must be a positive integer (1..500), got: 0'" % ep,
      "GET", ep, 400, "invalid_request", "limit must be a positive integer (1..500), got: 0", query={"limit": 0})
    E(P + "09", "L638 · L741", "%s limit=-5 → 400 'limit must be a positive integer (1..500), got: -5'" % ep,
      "GET", ep, 400, "invalid_request", "limit must be a positive integer (1..500), got: -5", query={"limit": -5})

    @T(P + "10", "L638 · L797 · L1024", "%s limit=501 → kẹp về 500 + data.warnings = [\"limit_clamped\"]" % ep)
    def _f10(ctx, t):
        r = ctx.get(ep, {"limit": 501})
        m = pg_meta(r, ep)
        w = (r.data or {}).get("warnings") if isinstance(r.data, dict) else None
        lim_ok = (m.get("limit") == 500) if ep != "/friends" else (m.get("total_pages") == math.ceil((m.get("total_items") or 0) / 500))
        return judge(r.ok and w == ["limit_clamped"] and lim_ok, "GET %s?limit=501" % ep, "limit áp dụng 500, warnings=['limit_clamped']",
                     "%s warnings=%s meta=%s" % (r.short(), w, jdump(m)))

    @T(P + "11", "L797 · L1024", "%s limit=500 (không vượt) → KHÔNG có data.warnings" % ep)
    def _f11(ctx, t):
        r = ctx.get(ep, {"limit": 500})
        has = isinstance(r.data, dict) and "warnings" in r.data
        return judge(r.ok and not has, "GET %s?limit=500" % ep, "không có key warnings", "%s warnings=%s" % (r.short(), (r.data or {}).get("warnings") if isinstance(r.data, dict) else None))

    @T(P + "12", "L642 · L643" + (" · L1082" if ep == "/friend-info-fields" else ""),
       "%s limit=3: total_pages = ceil(total_items/3), has_next đúng, trang 1 và trang 2 không trùng phần tử%s" % (
           ep, " (F-06 22/11: limit < 9 lặp trang)" if ep == "/friend-info-fields" else ""))
    def _f12(ctx, t):
        a = ctx.get(ep, {"limit": 3, "page": 1})
        b = ctx.get(ep, {"limit": 3, "page": 2})
        ma, mb = pg_meta(a, ep), pg_meta(b, ep)
        ia, ib = _pg_ids(a, arr, idk) or [], _pg_ids(b, arr, idk) or []
        tot = ma.get("total_items") or 0
        ok = a.ok and b.ok and ma.get("total_pages") == math.ceil(tot / 3) and not (set(ia) & set(ib))
        if ep != "/friends":
            ok = ok and ma.get("has_next") == (ma.get("total_pages", 0) > 1) and mb.get("page") == 2
        if tot > 3:
            ok = ok and len(ib) > 0
        return judge(ok, "GET %s?limit=3&page=1,2" % ep, "như claim", "p1=%s p2=%s meta1=%s" % (ia, ib, jdump(ma)))


for _s, _ep, _arr, _idk, _lref in PG_EPS:
    make_pg(_s, _ep, _arr, _idk, _lref)


@T("PG-FF-13", "L1082 · L642 · L2366", "/friend-info-fields limit=2 duyệt trang 1–5: 10 field khác nhau, gồm đủ built-in -1,-2,-3,-4,-6,-7,-8,-9 theo thứ tự (F-06 ngày 22/11: lặp trang, mất built-in)")
def _pgff13(ctx, t):
    ids = []
    for p in range(1, 6):
        ids.extend(_pg_ids(ctx.get("/friend-info-fields", {"limit": 2, "page": p}), "fields", "field_id") or [])
    ok = len(ids) == 10 and len(set(ids)) == 10 and ids[:8] == [-1, -2, -3, -4, -6, -7, -8, -9]
    return judge(ok, "GET /friend-info-fields?limit=2&page=1..5", "[-1,-2,-3,-4,-6,-7,-8,-9,-10,<custom>] không lặp", jdump(ids))


@T("PG-HS-01", "L1292 ↔ L741", "(JI-2) /handling-statuses?page=abc: L1292 nói page/limit bị bỏ qua → 200; L741 nói page không phải số → 400. Verdict tính theo L1292",
   conflict="JI-2")
def _pghs01(ctx, t):
    a = ctx.get("/handling-statuses")
    b = ctx.get("/handling-statuses", {"page": "abc", "limit": "x"})
    ok = b.ok and b.data == a.data
    return judge(ok, "GET /handling-statuses?page=abc&limit=x", "200, dữ liệu giống không truyền tham số (L1292)", b.short(),
                 "Nếu 400 → L741 đúng, L1292 cần thêm ngoại lệ")


@T("PG-HS-02", "L1292 · L1304", "/handling-statuses?page=2&limit=1 → tham số bị bỏ qua: cùng danh sách, không có pagination")
def _pghs02(ctx, t):
    a = ctx.get("/handling-statuses")
    b = ctx.get("/handling-statuses", {"page": 2, "limit": 1})
    ok = b.ok and b.data == a.data and "pagination" not in (b.js or {})
    return judge(ok, "GET /handling-statuses?page=2&limit=1", "giống không tham số, không pagination",
                 "%s n=%s vs %s" % (b.short(), len(b.data) if isinstance(b.data, list) else None, len(a.data) if isinstance(a.data, list) else None))


@T("PG-CVD-01", "L642 · L1699", "/conversations/detail không phân trang: page=2&limit=1 bị bỏ qua, không có pagination")
def _pgcvd(ctx, t):
    a = ctx.get("/conversations/detail", {"lmessage_friend_id": FR})
    b = ctx.get("/conversations/detail", {"lmessage_friend_id": FR, "page": 2, "limit": 1})
    na = len((a.data or {}).get("messages") or []) if isinstance(a.data, dict) else None
    nb = len((b.data or {}).get("messages") or []) if isinstance(b.data, dict) else None
    ok = b.ok and na == nb and "pagination" not in (b.js or {})
    return judge(ok, "GET /conversations/detail?lmessage_friend_id=%d&page=2&limit=1" % FR, "cùng số message, không pagination",
                 "n=%s vs %s · pagination=%s" % (nb, na, "pagination" in (b.js or {})))


@T("PG-ZERO-01", "L643 · L1620", "/conversations không khớp gì → total_items 0, total_pages 0 (該当がない場合は0), has_next false, conversations []")
def _pgz1(ctx, t):
    r = ctx.get("/conversations", {"line_names": "apivjp-khong-ton-tai-xyz"})
    m = pg_meta(r, "/conversations")
    ok = r.ok and m.get("total_items") == 0 and m.get("total_pages") == 0 and m.get("has_next") is False and pg_items(r, "conversations") == []
    return judge(ok, "GET /conversations?line_names=apivjp-khong-ton-tai-xyz", "0 / 0 / false / []", "%s meta=%s" % (r.short(), jdump(m)))


@T("PG-ZERO-02", "L795 · L796 · L798", "/friends không khớp gì → data.total_items 0, data.total_pages 0, friend_detail []")
def _pgz2(ctx, t):
    r = ctx.get("/friends", {"line_names": "apivjp-khong-ton-tai-xyz"})
    d = r.data if isinstance(r.data, dict) else {}
    ok = r.ok and d.get("total_items") == 0 and d.get("total_pages") == 0 and d.get("friend_detail") == []
    return judge(ok, "GET /friends?line_names=apivjp-khong-ton-tai-xyz", "0 / 0 / []", "%s data=%s" % (r.short(), jdump(d)))


UNV("PG-U01", "L644", "Phân trang offset: dữ liệu đổi giữa chừng có thể lặp / sót (khuyến nghị lọc trùng theo ID)",
    "Khuyến nghị cho client, không phải khẳng định kiểm được", "—")


# ============================================================================
# FR — §3.1 GET /friends
# ============================================================================
group("FR", "§3.1 友だち一覧の取得 GET /friends (chỉ đọc)")
FR_KEYS = {"added_time", "friendtype", "line_friend_id", "lmessage_friend_id", "line_name", "system_name", "email", "phone"}


def fr_entry(ctx, S):
    for f in S["friends"]:
        if f.get("lmessage_friend_id") == FR:
            return f
    raise Skip("friend %d không có trong /friends" % FR)


def friend_ids(ctx, query):
    q = dict(query)
    q.setdefault("limit", 500)
    r = ctx.get("/friends", q)
    if not r.ok or not isinstance(r.data, dict):
        return r, None
    return r, [f.get("lmessage_friend_id") for f in r.data.get("friend_detail") or []]


def names_of(S, fid):
    f = next((x for x in S["friends"] if x.get("lmessage_friend_id") == fid), {})
    return [(f.get("line_name") or ""), (f.get("system_name") or "")]


def fr_sub(ctx, S):
    ln = fr_entry(ctx, S).get("line_name") or ""
    if len(ln) < 2:
        raise Skip("friend %d không có LINE名 đủ dài để thử line_names" % FR)
    return ln[: min(len(ln), 4)]


@T("FR-01", "L791–L806", "friend_detail[]: mỗi phần tử đúng 8 field (added_time, friendtype, line_friend_id, lmessage_friend_id, line_name, system_name, email, phone); lmessage_friend_id integer")
def _fr01(ctx, t):
    S = scan(ctx)
    bad = [f.get("lmessage_friend_id") for f in S["friends"] if set(f.keys()) != FR_KEYS or not isinstance(f.get("lmessage_friend_id"), int)]
    return judge(not bad, "GET /friends?limit=500 (toàn bộ %d friend)" % len(S["friends"]), "8 field đúng tên", "lệch ở ID: %s" % (bad or "không"))


@T("FR-02", "L803", "line_name luôn là string; không có LINE名 thì \"\" (không phải null)")
def _fr02(ctx, t):
    S = scan(ctx)
    bad = [f.get("lmessage_friend_id") for f in S["friends"] if not isinstance(f.get("line_name"), str)]
    empty = sum(1 for f in S["friends"] if f.get("line_name") == "")
    return judge(not bad, "GET /friends", "line_name kiểu string", "không phải string: %s · số friend line_name \"\": %d" % (bad or "không", empty))


@T("FR-03", "L800", "friendtype ∈ {new, old}")
def _fr03(ctx, t):
    S = scan(ctx)
    vals = collections.Counter(f.get("friendtype") for f in S["friends"])
    return judge(set(vals) <= {"new", "old"}, "GET /friends", "chỉ new / old", jdump(dict(vals)))


@T("FR-04", "L799", "added_time dạng YYYY-MM-DD hoặc null")
def _fr04(ctx, t):
    S = scan(ctx)
    bad = [f.get("lmessage_friend_id") for f in S["friends"] if not (f.get("added_time") is None or RE_DATE.match(str(f.get("added_time"))))]
    return judge(not bad, "GET /friends", "YYYY-MM-DD | null", "sai ở: %s" % (bad or "không"))


@T("FR-05", "L798", "Sắp xếp: ngày kết bạn mới nhất trước (added_time không tăng)")
def _fr05(ctx, t):
    S = scan(ctx)
    ds = [f.get("added_time") for f in S["friends"]]
    nn = [d for d in ds if d]
    inv = sum(1 for a, b in zip(nn, nn[1:]) if a < b)
    return judge(inv == 0, "GET /friends?limit=500", "added_time không tăng dần", "số cặp đảo thứ tự: %d · null: %d" % (inv, ds.count(None)),
                 "added_time của friend old là ngày LME lấy về (L799) nên vẫn có thể lệch ngày kết bạn thật")


@T("FR-06", "L798", "/friends gồm cả friend chặn LINE OA (blocked), bị LME chặn (block), hội thoại ẩn (hidden) — đối chiếu block_status / display_status của /conversations/detail")
def _fr06(ctx, t):
    S = scan(ctx)
    fset = {f.get("lmessage_friend_id") for f in S["friends"]}
    grp = {"blocked": [], "block": [], "hidden": []}
    miss = []
    for cid, cd in S["cdetail"].items():
        if S["detail_status"].get(cid) != 200:
            continue
        for k, cond in (("blocked", cd.get("block_status") == "blocked"), ("block", cd.get("block_status") == "block"),
                        ("hidden", cd.get("display_status") == "hidden")):
            if cond:
                grp[k].append(cid)
                if cid not in fset:
                    miss.append(cid)
    if not any(grp.values()):
        return R("INFO", "scan", "có friend blocked/block/hidden để đối chiếu", "bot không có friend ở 3 trạng thái này")
    return judge(not miss, "GET /friends + /conversations/detail × N", "mọi friend blocked/block/hidden đều có trong /friends",
                 "số lượng %s · thiếu: %s" % (jdump({k: len(v) for k, v in grp.items()}), miss or "không"))


@T("FR-07", "L795 · L796", "data.total_items = tổng friend khớp; data.total_pages = ceil(total_items/limit)")
def _fr07(ctx, t):
    r = ctx.get("/friends", {"limit": 7})
    d = r.data if isinstance(r.data, dict) else {}
    S = scan(ctx)
    ok = r.ok and d.get("total_items") == len(S["friends"]) and d.get("total_pages") == math.ceil(len(S["friends"]) / 7)
    return judge(ok, "GET /friends?limit=7", "total_items=%d total_pages=%d" % (len(S["friends"]), math.ceil(len(S["friends"]) / 7)),
                 "total_items=%s total_pages=%s" % (d.get("total_items"), d.get("total_pages")))


@T("FR-08", "L778", "line_names tìm gần đúng (部分一致) theo LINE名: chuỗi con của tên friend 59907930 → có 59907930; mọi kết quả đều chứa chuỗi đó ở LINE名 hoặc システム表示名")
def _fr08(ctx, t):
    S = scan(ctx)
    sub = fr_sub(ctx, S)
    r, ids = friend_ids(ctx, {"line_names": sub})
    if ids is None:
        return R("FAIL", "GET /friends?line_names=<chuỗi con>", "200", r.short())
    bad = [i for i in ids if not any(sub.lower() in n.lower() for n in names_of(S, i))]
    return judge(FR in ids and not bad, "GET /friends?line_names=%s" % pii(sub), "có %d, mọi kết quả chứa chuỗi" % FR,
                 "n=%d có FR=%s · không chứa: %s" % (len(ids), FR in ids, bad or "không"))


@T("FR-09", "L778", "line_names không phân biệt hoa/thường (大文字・小文字を区別しません)")
def _fr09(ctx, t):
    S = scan(ctx)
    sub = fr_sub(ctx, S)
    if not re.search(r"[A-Za-z]", sub):
        raise Skip("tên của friend %d không có chữ Latin để đổi hoa/thường" % FR)
    sw = sub.swapcase()
    r, ids = friend_ids(ctx, {"line_names": sw})
    return judge(ids is not None and FR in ids, "GET /friends?line_names=<đảo hoa/thường>", "có %d" % FR, "n=%s có FR=%s" % (len(ids or []), FR in (ids or [])))


@T("FR-10", "L778 · L804", "line_names khớp cả システム表示名 (system_name)")
def _fr10(ctx, t):
    S = scan(ctx)
    e = fr_entry(ctx, S)
    sn, ln = e.get("system_name") or "", e.get("line_name") or ""
    if not sn or sn.lower() in ln.lower():
        raise Skip("friend %d không có system_name khác LINE名" % FR)
    r, ids = friend_ids(ctx, {"line_names": sn})
    return judge(ids is not None and FR in ids, "GET /friends?line_names=<system_name của %d>" % FR, "có %d" % FR, "n=%s có FR=%s" % (len(ids or []), FR in (ids or [])))


@T("FR-11", "L778 · L786", "line_names nhiều giá trị (CSV) → OR")
def _fr11(ctx, t):
    S = scan(ctx)
    sub = fr_sub(ctx, S)
    _, a = friend_ids(ctx, {"line_names": sub})
    _, b = friend_ids(ctx, {"line_names": sub + ",apivjp-khong-ton-tai"})
    return judge(a is not None and a == b, "GET /friends?line_names=<sub>,apivjp-khong-ton-tai", "giống line_names=<sub>", "n=%s vs %s" % (len(b or []), len(a or [])))


for _tid, _ch in (("FR-12", "%"), ("FR-13", "_")):
    @T(_tid, "L778", "line_names: ký tự '%s' hiểu theo nghĩa đen (文字どおり), không phải wildcard" % _ch)
    def _frlit(ctx, t, ch=_ch):
        S = scan(ctx)
        exp = {f.get("lmessage_friend_id") for f in S["friends"] if any(ch in n for n in names_of(S, f.get("lmessage_friend_id")))}
        r, ids = friend_ids(ctx, {"line_names": ch})
        return judge(ids is not None and set(ids) == exp, "GET /friends?line_names=%s" % urllib.parse.quote(ch), "= tập friend có '%s' trong tên (%d)" % (ch, len(exp)),
                     "%s n=%s" % (r.short(), None if ids is None else len(ids)))


@T("FR-14", "L779", "tag_ids lọc friend có tag (so với tags[] của /friends/detail)")
def _fr14(ctx, t):
    S = scan(ctx)
    a, b, sets = pick_tags(ctx, S)
    r, ids = friend_ids(ctx, {"tag_ids": a["id"]})
    return judge(ids is not None and set(ids) == sets[a["id"]], "GET /friends?tag_ids=%s" % a["id"], "%d friend" % len(sets[a["id"]]),
                 "%s n=%s" % (r.short(), None if ids is None else len(ids)))


@T("FR-15", "L779 · L786", "tag_ids CSV nhiều tag → OR (hợp 2 tập)")
def _fr15(ctx, t):
    S = scan(ctx)
    a, b, sets = pick_tags(ctx, S)
    exp = sets[a["id"]] | sets[b["id"]]
    r, ids = friend_ids(ctx, {"tag_ids": "%s,%s" % (a["id"], b["id"])})
    return judge(ids is not None and set(ids) == exp, "GET /friends?tag_ids=%s,%s" % (a["id"], b["id"]), "%d friend (hợp)" % len(exp),
                 "%s n=%s" % (r.short(), None if ids is None else len(ids)))


@T("FR-16", "L786", "(chỉ JP nói) lặp tham số tag_ids=a&tag_ids=b → OR, giống CSV")
def _fr16(ctx, t):
    S = scan(ctx)
    a, b, sets = pick_tags(ctx, S)
    exp = sets[a["id"]] | sets[b["id"]]
    q = "tag_ids=%s&tag_ids=%s&limit=500" % (a["id"], b["id"])
    r = ctx.get("/friends", q)
    ids = [f.get("lmessage_friend_id") for f in (r.data or {}).get("friend_detail") or []] if isinstance(r.data, dict) else None
    v = "PASS" if ids is not None and set(ids) == exp else "FAIL"
    note = ""
    if ids is not None and v == "FAIL":
        if set(ids) == sets[b["id"]]:
            note = "chỉ giá trị cuối có hiệu lực"
        elif set(ids) == sets[a["id"]]:
            note = "chỉ giá trị đầu có hiệu lực"
    return R(v, "GET /friends?" + q, "%d friend (hợp)" % len(exp), "%s n=%s" % (r.short(), None if ids is None else len(ids)), note)


E("FR-17", "L779 · L811", "tag_ids không tồn tại → 404 'tag_ids not found: [<id>]. Use GET /v1/tags to list available tags.'",
  "GET", "/friends", 404, "not_found", "tag_ids not found: [%d]. Use GET /v1/tags to list available tags." % (FAKE + 1),
  query={"tag_ids": FAKE + 1})
E("FR-18", "L779", "Mọi tag_ids phải tồn tại: 1 tag fixture hợp lệ + 1 ID lạ → 404 (chỉ nêu ID lạ)",
  "GET", "/friends", 404, "not_found", "tag_ids not found: [%d]. Use GET /v1/tags to list available tags." % (FAKE + 1),
  query={"tag_ids": "%d,%d" % (FIX_TAGS["A"], FAKE + 1)}, need="tag:A")
E("FR-19", "L811", "tag_ids=abc → 422 'tag_ids must contain positive integer IDs (comma-separated), got: abc'",
  "GET", "/friends", 422, "validation_error", "tag_ids must contain positive integer IDs (comma-separated), got: abc", query={"tag_ids": "abc"})
for _i, _v in enumerate(["0", "-1", "1.5"]):
    E("FR-20%s" % "abc"[_i], "L811 · L779", "tag_ids=%s (không phải số nguyên dương) → 422 '… got: %s'" % (_v, _v),
      "GET", "/friends", 422, "validation_error", "tag_ids must contain positive integer IDs (comma-separated), got: %s" % _v,
      query={"tag_ids": _v})


@T("FR-21", "L779", "/friends không hỗ trợ tag_names (タグ名による絞り込みには対応していません) → tham số không lọc")
def _fr21(ctx, t):
    S = scan(ctx)
    name = next((x.get("name") for x in ctx.tags if x.get("id") == FIX_TAGS["A"]), None) or "APIV1122_A"
    r = ctx.get("/friends", {"tag_names": name, "limit": 1})
    tot = (r.data or {}).get("total_items") if isinstance(r.data, dict) else None
    v = "PASS" if r.ok and tot == len(S["friends"]) else ("INFO" if not r.ok else "FAIL")
    return R(v, "GET /friends?tag_names=%s" % name, "không lọc (total_items = %d)" % len(S["friends"]), "%s total_items=%s" % (r.short(), tot),
             "JP không nói tham số bị bỏ qua hay báo lỗi")


def fr_email(ctx, S):
    e = fr_entry(ctx, S).get("email")
    if not e or "@" not in e:
        raise Skip("friend %d không có email (field -3) — không ghi built-in theo ràng buộc an toàn" % FR)
    return e


@T("FR-22", "L780", "emails khớp chính xác (完全一致): email của friend 59907930 → có 59907930")
def _fr22(ctx, t):
    S = scan(ctx)
    r, ids = friend_ids(ctx, {"emails": fr_email(ctx, S)})
    return judge(ids is not None and FR in ids, "GET /friends?emails=<email của %d>" % FR, "có %d" % FR, "n=%s" % (None if ids is None else len(ids)))


@T("FR-23", "L780", "emails 完全一致: đổi hoa/thường email → KHÔNG khớp (F-16 ngày 22/11: server không phân biệt hoa/thường)")
def _fr23(ctx, t):
    S = scan(ctx)
    e = fr_email(ctx, S)
    sw = e.swapcase()
    if sw == e:
        raise Skip("email không có chữ Latin")
    r, ids = friend_ids(ctx, {"emails": sw})
    return judge(ids is not None and FR not in ids, "GET /friends?emails=<email đảo hoa/thường>", "không có %d" % FR,
                 "%s có FR=%s" % (r.short(), FR in (ids or [])))


@T("FR-24", "L780", "emails không khớp gần đúng: chỉ phần domain → không có friend 59907930")
def _fr24(ctx, t):
    S = scan(ctx)
    dom = fr_email(ctx, S).split("@", 1)[1]
    r, ids = friend_ids(ctx, {"emails": dom})
    return judge(ids is not None and FR not in ids, "GET /friends?emails=<domain>", "không có %d" % FR, "%s n=%s" % (r.short(), None if ids is None else len(ids)))


@T("FR-25", "L780", "(thăm dò) emails có khoảng trắng 2 đầu — 完全一致 nghĩa là không khớp?")
def _fr25(ctx, t):
    S = scan(ctx)
    r, ids = friend_ids(ctx, {"emails": " %s " % fr_email(ctx, S)})
    return R("INFO", "GET /friends?emails=%20<email>%20", "JP không nói về trim", "%s có FR=%s" % (r.short(), FR in (ids or [])))


@T("FR-26", "L780 · L786", "emails nhiều giá trị (CSV) → OR")
def _fr26(ctx, t):
    S = scan(ctx)
    r, ids = friend_ids(ctx, {"emails": fr_email(ctx, S) + ",apivjp-none@example.invalid"})
    return judge(ids is not None and FR in ids, "GET /friends?emails=<email>,apivjp-none@example.invalid", "có %d" % FR, "n=%s" % (None if ids is None else len(ids)))


def fr_added(ctx, S):
    d = fr_entry(ctx, S).get("added_time")
    if not d:
        raise Skip("friend %d không có added_time" % FR)
    return dt.date.fromisoformat(d)


@T("FR-27", "L781 · L782", "added_date_from = added_date_to = ngày kết bạn của 59907930 → có 59907930 (指定日を含みます)")
def _fr27(ctx, t):
    S = scan(ctx)
    d = fr_added(ctx, S).isoformat()
    r, ids = friend_ids(ctx, {"added_date_from": d, "added_date_to": d})
    return judge(ids is not None and FR in ids, "GET /friends?added_date_from=%s&added_date_to=%s" % (d, d), "có %d" % FR, "%s n=%s" % (r.short(), None if ids is None else len(ids)))


@T("FR-28", "L781 · L782", "added_date_from = ngày kết bạn + 1 → không có 59907930; added_date_to = ngày kết bạn − 1 → không có")
def _fr28(ctx, t):
    S = scan(ctx)
    d = fr_added(ctx, S)
    _, a = friend_ids(ctx, {"added_date_from": (d + dt.timedelta(days=1)).isoformat()})
    _, b = friend_ids(ctx, {"added_date_to": (d - dt.timedelta(days=1)).isoformat()})
    ok = a is not None and b is not None and FR not in a and FR not in b
    return judge(ok, "GET /friends?added_date_from=<d+1> · ?added_date_to=<d−1>", "cả 2 không có %d" % FR,
                 "from d+1: có FR=%s · to d−1: có FR=%s" % (FR in (a or []), FR in (b or [])))


for _p in ("added_date_from", "added_date_to"):
    for _j, _v in enumerate(["2026/10/12", "20261012", "2026-1-5", "abc"]):
        E("FR-29%s%d" % ("f" if _p.endswith("from") else "t", _j + 1), "L811 · L781 · L782", "%s=%s → 422 '%s must be in format YYYY-MM-DD'" % (_p, _v, _p),
          "GET", "/friends", 422, "validation_error", "%s must be in format YYYY-MM-DD" % _p, query={_p: _v})
for _j, _v in enumerate(["2026-02-30", "2025-02-29", "2026-04-31"]):
    E("FR-30%s" % "abc"[_j], "L622 · L811", "Ngày không tồn tại %s (存在しない日付) → 422 'added_date_from must be in format YYYY-MM-DD'" % _v,
      "GET", "/friends", 422, "validation_error", "added_date_from must be in format YYYY-MM-DD", query={"added_date_from": _v})
E("FR-31", "L622 · L781", "Ngày nhuận hợp lệ 2024-02-29 → 200", "GET", "/friends", 200, query={"added_date_from": "2024-02-29", "limit": 1})
E("FR-32", "L811 · L782", "added_date_from > added_date_to → 422 'added_date_from must be <= added_date_to'",
  "GET", "/friends", 422, "validation_error", "added_date_from must be <= added_date_to",
  query={"added_date_from": "2026-10-31", "added_date_to": "2026-10-01"})


@T("FR-33", "L786", "Filter khác nhau kết hợp AND: line_names + tag_ids (tag friend 59907930 không có) → không có 59907930; line_names + added_date_from = ngày kết bạn → có")
def _fr33(ctx, t):
    S = scan(ctx)
    sub = fr_sub(ctx, S)
    frtags = {x.get("id") for x in (S["detail"].get(FR) or {}).get("tags") or []}
    other = next((x for x in ctx.tags if x.get("id") not in frtags and (x.get("friend_count") or 0) > 0 and x.get("id") not in FIX_TAG_IDS), None)
    if not other:
        raise Skip("không có tag nào mà friend %d không có" % FR)
    _, a = friend_ids(ctx, {"line_names": sub, "tag_ids": other["id"]})
    _, b = friend_ids(ctx, {"line_names": sub, "added_date_from": fr_added(ctx, S).isoformat()})
    ok = a is not None and b is not None and FR not in a and FR in b
    return judge(ok, "GET /friends?line_names=<sub>&tag_ids=%s · ?line_names=<sub>&added_date_from=<d>" % other["id"], "không có / có",
                 "có FR=%s / %s" % (FR in (a or []), FR in (b or [])))


@T("FR-34", "L623", "(thăm dò) query param lạ (foo, tag_id) bị bỏ qua — không lọc, không lỗi")
def _fr34(ctx, t):
    S = scan(ctx)
    r = ctx.get("/friends", {"foo": "bar", "tag_id": FAKE + 1, "limit": 1})
    tot = (r.data or {}).get("total_items") if isinstance(r.data, dict) else None
    return R("PASS" if r.ok and tot == len(S["friends"]) else "INFO", "GET /friends?foo=bar&tag_id=%d" % (FAKE + 1),
             "200, total_items=%d" % len(S["friends"]), "%s total_items=%s" % (r.short(), tot), "L623 nói cho body; query không nói")


@T("FR-35", "L872 ↔ L776–L782", "(JI-1) L872 bảo 'chỉ biết LINE Friend ID thì tra lmessage_friend_id qua /friends' — nhưng /friends có lọc theo line_friend_id không? Thử ?line_friend_ids=<U… của 59907930>",
   conflict="JI-1")
def _fr35(ctx, t):
    S = scan(ctx)
    lid = ctx.c.fr_line_id
    if not lid:
        raise Skip("friend %d không có line_friend_id" % FR)
    r, ids = friend_ids(ctx, {"line_friend_ids": lid})
    filtered = ids is not None and ids == [FR]
    return R("INFO", "GET /friends?line_friend_ids=<U…>", "JP L776–L782 không có tham số này",
             "%s · n=%s · lọc đúng 1 friend=%s" % (r.short(), None if ids is None else len(ids), filtered),
             "Không lọc (trả toàn bộ %d) = client phải duyệt hết /friends và so line_friend_id → L872 cần ghi rõ" % len(S["friends"]))


UNV("FR-U01", "L622 · L781", "Lọc ngày theo giờ JST ở ranh giới 00:00", "Không có friend kết bạn sát 00:00 JST", "Friend test kết bạn 23:30–00:30 JST rồi lọc 2 ngày liền kề")
UNV("FR-U02", "L799 · L800", "added_time của friend old = ngày LME lấy về (không phải ngày kết bạn LINE OA); new/old theo thời điểm kết nối", "Chỉ kiểm được enum, không biết ngày thật", "Đối chiếu màn 友だちリスト")

# ============================================================================
# FD — §3.2 GET /friends/detail
# ============================================================================
group("FD", "§3.2 友だち詳細の取得 GET /friends/detail (chỉ đọc)")
E("FD-01", "L912", "Thiếu lmessage_friend_id → 400 'Missing required parameter 'lmessage_friend_id'.'",
  "GET", "/friends/detail", 400, "invalid_request", "Missing required parameter 'lmessage_friend_id'.")
E("FD-02", "L912 · L872", "Truyền LINE Friend ID (U…) vào lmessage_friend_id → 400 'Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).'",
  "GET", "/friends/detail", 400, "invalid_request", "Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).",
  query={"lmessage_friend_id": FAKE_LINE_ID})
E("FD-03", "L912", "lmessage_friend_id=abc → 400 invalid format",
  "GET", "/friends/detail", 400, "invalid_request", "Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).",
  query={"lmessage_friend_id": "abc"})
E("FD-04", "L912 · L732", "lmessage_friend_id=1.5 (không phải số nguyên) → 400 invalid format",
  "GET", "/friends/detail", 400, "invalid_request", "Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).",
  query={"lmessage_friend_id": "1.5"})
E("FD-05", "L912", "Friend không tồn tại → 404 not_found 'Friend not found'",
  "GET", "/friends/detail", 404, "not_found", "Friend not found", query={"lmessage_friend_id": FAKE + 1})


@T("FD-06", "L509 ↔ L872 · L536", "(JV-7) L509: mọi use case chỉ định friend bằng lmessage_friend_id HOẶC line_friend_id. Thử GET /friends/detail?line_friend_id=<LINE ID của 59907930> (L872: chỉ nhận lmessage_friend_id). Verdict tính theo L509",
   conflict="JV-7")
def _fd06(ctx, t):
    lid = ctx.c.fr_line_id
    if not lid:
        raise Skip("friend %d không có line_friend_id" % FR)
    r = ctx.get("/friends/detail", {"line_friend_id": lid})
    ok = r.ok and ((r.data or {}).get("friend") or {}).get("lmessage_friend_id") == FR
    return judge(ok, "GET /friends/detail?line_friend_id=<U… của %d>" % FR, "200 friend %d (theo L509)" % FR, r.short(),
                 "400 Missing required … = L872/L536 đúng, L509 cần sửa")


@T("FD-07", "L872", "Email / số điện thoại không dùng làm khoá: GET /friends/detail?email=<email> → 400 Missing required parameter 'lmessage_friend_id'.")
def _fd07(ctx, t):
    S = scan(ctx)
    r = ctx.get("/friends/detail", {"email": fr_email(ctx, S)})
    return judge(match(r, 400, "invalid_request", "Missing required parameter 'lmessage_friend_id'."), "GET /friends/detail?email=<email>",
                 exp_str(400, "invalid_request", "Missing required parameter 'lmessage_friend_id'."), r.short())


FD_KEYS = {"lmessage_friend_id", "line_friend_id", "line_name", "system_name", "email", "phone", "tags", "friend_info", "scenarios"}


@T("FD-08", "L891–L907", "data.friend đúng 9 field (lmessage_friend_id, line_friend_id, line_name, system_name, email, phone, tags, friend_info, scenarios)")
def _fd08(ctx, t):
    S = scan(ctx)
    bad = [i for i, d in S["detail"].items() if set(d.keys()) != FD_KEYS]
    return judge(not bad, "GET /friends/detail × %d" % len(S["detail"]), "9 field", "lệch ở: %s" % (bad or "không"))


@T("FD-09", "L894", "line_name = null khi không có LINE名 (/friends trả \"\"); /friends/detail không bao giờ trả \"\"")
def _fd09(ctx, t):
    S = scan(ctx)
    bad = []
    for f in S["friends"]:
        d = S["detail"].get(f.get("lmessage_friend_id"))
        if d is None:
            continue
        if d.get("line_name") == "" or (f.get("line_name") == "" and d.get("line_name") is not None):
            bad.append(f.get("lmessage_friend_id"))
    n = sum(1 for f in S["friends"] if f.get("line_name") == "")
    v = "PASS" if not bad else "FAIL"
    if n == 0 and not bad:
        v = "INFO"
    return R(v, "GET /friends + /friends/detail × N", "detail null ↔ list \"\"", "lệch: %s · số friend không LINE名: %d" % (bad or "không", n),
             "INFO = không có friend nào không LINE名 để đối chiếu" if v == "INFO" else "")


@T("FD-10", "L895 · L896 · L897 · L804–L806", "system_name = giá trị field -1, email = -3, phone = -2 (và trùng với /friends)")
def _fd10(ctx, t):
    S = scan(ctx)
    bad = collections.Counter()
    lst = {f.get("lmessage_friend_id"): f for f in S["friends"]}
    for i, d in S["detail"].items():
        fi = {x.get("id"): x.get("value") for x in d.get("friend_info") or []}
        for k, fid in (("system_name", -1), ("email", -3), ("phone", -2)):
            if d.get(k) != fi.get(fid):
                bad[k + "≠field%d" % fid] += 1
            if i in lst and lst[i].get(k) != d.get(k):
                bad[k + "≠/friends"] += 1
    return judge(not bad, "GET /friends/detail × N", "khớp toàn bộ", jdump(dict(bad)) if bad else "khớp")


@T("FD-11", "L898 · L1020", "tags[] = [{id, name}], id/name khớp /tags")
def _fd11(ctx, t):
    S = scan(ctx)
    tmap = {x.get("id"): x.get("name") for x in ctx.tags}
    bad = []
    for i, d in S["detail"].items():
        for tg in d.get("tags") or []:
            if set(tg.keys()) != {"id", "name"} or tmap.get(tg.get("id")) != tg.get("name"):
                bad.append((i, tg.get("id")))
    return judge(not bad, "GET /friends/detail × N", "{id,name} khớp /tags", "lệch: %s" % (bad[:10] or "không"))


@T("FD-12", "L899 · L903", "friend_info[] chỉ gồm field có giá trị: phần tử {id, type, name, value}; value null chỉ khi bản ghi rỗng hoặc POINT không parse được")
def _fd12(ctx, t):
    S = scan(ctx)
    badk, nulls = 0, collections.Counter()
    for d in S["detail"].values():
        for fi in d.get("friend_info") or []:
            if set(fi.keys()) != {"id", "type", "name", "value"}:
                badk += 1
            if fi.get("value") is None:
                nulls[fi.get("type")] += 1
    v = "PASS" if badk == 0 and not nulls else ("FAIL" if badk else "INFO")
    return R(v, "GET /friends/detail × N", "4 key; value null hiếm (bản ghi rỗng / POINT lỗi)", "sai key: %d · null theo type: %s" % (badk, jdump(dict(nulls))),
             "Không phân biệt được null do bản ghi rỗng hay do lỗi → INFO" if v == "INFO" else "")


@T("FD-13", "L901 · L1083 · L1084", "friend_info.type ∈ {TEXT, POINT, DATE, SELECT, IMAGE, FILE} và trùng field_type, name trùng title ở /friend-info-fields")
def _fd13(ctx, t):
    S = scan(ctx)
    bad = []
    for i, d in S["detail"].items():
        for fi in d.get("friend_info") or []:
            f = S["fields"].get(fi.get("id"))
            if fi.get("type") not in ("TEXT", "POINT", "DATE", "SELECT", "IMAGE", "FILE") or not f or f.get("field_type") != fi.get("type") \
                    or f.get("title") != fi.get("name"):
                bad.append((i, fi.get("id")))
    return judge(not bad, "GET /friends/detail × N + /friend-info-fields", "khớp", "lệch: %s" % (bad[:10] or "không"))


def fi_values(S, typ):
    for i, d in S["detail"].items():
        for fi in d.get("friend_info") or []:
            if fi.get("type") == typ:
                yield i, fi


@T("FD-14", "L903", "POINT → number (số nguyên hoặc thập phân) hoặc null")
def _fd14(ctx, t):
    S = scan(ctx)
    vals = list(fi_values(S, "POINT"))
    bad = [(i, fi.get("id")) for i, fi in vals if not (fi.get("value") is None or (isinstance(fi.get("value"), (int, float)) and not isinstance(fi.get("value"), bool)))]
    return judge(not bad, "GET /friends/detail × N", "number | null", "%d giá trị POINT · sai kiểu: %s" % (len(vals), bad or "không"))


@T("FD-15", "L903", "DATE → YYYY-MM-DD (giá trị không nhận dạng được trả nguyên chuỗi)")
def _fd15(ctx, t):
    S = scan(ctx)
    vals = list(fi_values(S, "DATE"))
    raw = [(i, fi.get("id")) for i, fi in vals if not (isinstance(fi.get("value"), str) and RE_DATE.match(fi.get("value")))]
    return R("PASS" if not raw else "INFO", "GET /friends/detail × N", "YYYY-MM-DD", "%d giá trị DATE · không phải YYYY-MM-DD: %s" % (len(vals), raw or "không"),
             "Docs cho phép trả nguyên chuỗi nếu không nhận dạng được → INFO" if raw else "")


@T("FD-16", "L903 · L1086 · L2378", "SELECT → nhãn option (string, khớp chính xác label ở /friend-info-fields); -6 → 1 trong 47 tên tỉnh (F-12 ngày 22/11: label có khoảng trắng cuối / -6 ngoài 47 tỉnh)")
def _fd16(ctx, t):
    S = scan(ctx)
    bad, n = [], 0
    for i, fi in fi_values(S, "SELECT"):
        n += 1
        v = fi.get("value")
        if fi.get("id") == -6:
            if v not in PREFS:
                bad.append((i, -6))
        else:
            labels = [o.get("label") for o in (S["fields"].get(fi.get("id")) or {}).get("options") or []]
            if v not in labels:
                bad.append((i, fi.get("id")))
    return judge(not bad, "GET /friends/detail × N + options[]", "mọi giá trị SELECT là 1 label", "%d giá trị · không khớp label: %s" % (n, bad or "không"))


@T("FD-17", "L903", "(JS-19) IMAGE / FILE → URL (string) dùng được ngay; kiểm có phải URL tuyệt đối http(s)://… (F-11 ngày 22/11: có đường dẫn tương đối /ext-media-bak/…)",
   conflict="JS-19")
def _fd17(ctx, t):
    S = scan(ctx)
    rel, absu = collections.Counter(), 0
    for typ in ("IMAGE", "FILE"):
        for i, fi in fi_values(S, typ):
            v = fi.get("value")
            if isinstance(v, str) and re.match(r"^https?://", v):
                absu += 1
            else:
                rel[url_prefix(v)] += 1
    if not rel and not absu:
        return R("INFO", "scan", "có giá trị IMAGE/FILE", "bot không có giá trị IMAGE/FILE nào")
    return judge(not rel, "GET /friends/detail × N", "mọi giá trị là URL tuyệt đối", "tuyệt đối: %d · khác: %s" % (absu, jdump(dict(rel))))


@T("FD-18", "L904 · L907", "scenarios[] = [{id, name, status}], status ∈ following / completed / stopped")
def _fd18(ctx, t):
    S = scan(ctx)
    bad, st = [], collections.Counter()
    for i, d in S["detail"].items():
        for s in d.get("scenarios") or []:
            st[s.get("status")] += 1
            if set(s.keys()) != {"id", "name", "status"} or s.get("status") not in ("following", "completed", "stopped"):
                bad.append((i, s.get("id")))
    return judge(not bad, "GET /friends/detail × N", "3 field, 3 status", "status: %s · lệch: %s" % (jdump(dict(st)), bad[:10] or "không"))


@T("FD-19", "L870 ↔ L904", "(JV-8) L870: /friends/detail trả 「配信中のステップ配信」. Kiểm: scenarios[] chỉ có status following? (L904: 「友だちが参加したステップ配信」 → có cả completed/stopped). Verdict tính theo L870",
   conflict="JV-8")
def _fd19(ctx, t):
    S = scan(ctx)
    st = collections.Counter(s.get("status") for d in S["detail"].values() for s in d.get("scenarios") or [])
    fr_st = [(s.get("id"), s.get("status")) for s in (S["detail"].get(FR) or {}).get("scenarios") or []]
    return judge(set(st) <= {"following"}, "GET /friends/detail × N", "chỉ following (theo L870)", "status: %s · friend %d: %s" % (jdump(dict(st)), FR, fr_st),
                 "FAIL = L904 đúng (gồm completed/stopped), L870 cần sửa 「参加したステップ配信」")


UNV("FD-U01", "L903", "DATE dạng cũ (2002.06.21, 2026/1/5) được chuẩn hoá; POINT không parse được → null",
    "Phụ thuộc dữ liệu cũ trên bot (FD-15 chỉ ghi nhận giá trị hiện có)", "Dev dựng bản ghi DATE/POINT dạng cũ rồi gọi /friends/detail")

# ============================================================================
# MS — §4 マスタ取得 + §8.1
# ============================================================================
group("MS", "§4.1–§4.5 マスタ取得 · §8.1 標準フィールドID一覧 (chỉ đọc)")


@T("MS-TG-01", "L1020–L1023", "tags[] = [{id, name, friend_count}] (integer / string / integer)")
def _mstg1(ctx, t):
    bad = [x.get("id") for x in ctx.tags if set(x.keys()) != {"id", "name", "friend_count"} or not isinstance(x.get("id"), int)
           or not isinstance(x.get("name"), str) or not isinstance(x.get("friend_count"), int)]
    return judge(not bad, "GET /tags (toàn bộ %d)" % len(ctx.tags), "đúng 3 field + kiểu", "lệch: %s" % (bad[:10] or "không"))


@T("MS-TG-02", "L1020", "Sắp theo ngày tạo mới nhất trước (ID giảm dần)")
def _mstg2(ctx, t):
    ids = [x.get("id") for x in ctx.tags]
    inv = sum(1 for a, b in zip(ids, ids[1:]) if a < b)
    return judge(inv == 0, "GET /tags (mọi trang)", "ID giảm dần", "số cặp đảo: %d" % inv)


@T("MS-TG-03", "L1023 · L779", "friend_count = số friend đang gắn tag (= total_items của /friends?tag_ids=<id>) — 6 tag fixture + 3 tag khác")
def _mstg3(ctx, t):
    pick = [x for x in ctx.tags if x.get("id") in FIX_TAG_IDS]
    pick += [x for x in ctx.tags if x.get("id") not in FIX_TAG_IDS and 0 < (x.get("friend_count") or 0) <= 30][:3]
    bad, out = [], {}
    for x in pick:
        r = ctx.get("/friends", {"tag_ids": x["id"], "limit": 1})
        n = (r.data or {}).get("total_items") if isinstance(r.data, dict) else None
        out[x["id"]] = (x.get("friend_count"), n)
        if n != x.get("friend_count"):
            bad.append(x["id"])
    return judge(not bad, "GET /tags vs /friends?tag_ids=<id>", "bằng nhau", jdump(out))


@T("MS-TG-04", "L1003 · L1020", "6 tag fixture APIV1122_* còn trên bot (không bị xoá)")
def _mstg4(ctx, t):
    st = {k: ctx.fix.get("tag:" + k) for k in FIX_TAGS}
    return R("PASS" if all(st.values()) else "INFO", "GET /tags", "đủ 6 tag", jdump(st), "thiếu fixture → test liên quan SKIP")


@T("MS-FF-01", "L1082 · L1064", "fields[]: trang 1 bắt đầu bằng field chuẩn (ID âm), sau đó field custom (ID dương), không xen kẽ")
def _msff1(ctx, t):
    ids = [f.get("field_id") for f in ctx.fields]
    first_pos = next((i for i, x in enumerate(ids) if isinstance(x, int) and x > 0), len(ids))
    ok = all(isinstance(x, int) and x < 0 for x in ids[:first_pos]) and all(isinstance(x, int) and x > 0 for x in ids[first_pos:])
    return judge(ok and first_pos > 0, "GET /friend-info-fields (mọi trang, limit=500)", "âm… rồi dương…", "10 ID đầu: %s · số field: %d" % (ids[:10], len(ids)))


@T("MS-FF-02", "L2366–L2374 · L2378 · L1104–L1116", "Field chuẩn = đúng 9 ID -1,-2,-3,-4,-6,-7,-8,-9,-10 (không có -5); title + field_type khớp bảng §8.1")
def _msff2(ctx, t):
    got = {f.get("field_id"): (f.get("title"), f.get("field_type")) for f in ctx.fields if isinstance(f.get("field_id"), int) and f.get("field_id") < 0}
    diff = {k: (got.get(k), BUILTIN_TABLE.get(k)) for k in set(got) | set(BUILTIN_TABLE) if got.get(k) != BUILTIN_TABLE.get(k)}
    return judge(not diff, "GET /friend-info-fields", "khớp bảng §8.1", "lệch: %s" % (jdump(diff) if diff else "không"))


@T("MS-FF-03", "L1086 · L2378", "-6 都道府県名: options đúng 47 phần tử, option_id 1–47 → nhãn khớp bảng §8.1 từng dòng")
def _msff3(ctx, t):
    f6 = next((f for f in ctx.fields if f.get("field_id") == -6), None)
    if not f6:
        return R("FAIL", "GET /friend-info-fields", "có -6", "không có -6")
    opts = f6.get("options") or []
    got = {o.get("option_id"): o.get("label") for o in opts}
    exp = {i + 1: p for i, p in enumerate(PREFS)}
    diff = {k: (got.get(k), exp.get(k)) for k in set(got) | set(exp) if got.get(k) != exp.get(k)}
    return judge(len(opts) == 47 and not diff, "GET /friend-info-fields", "47 option khớp §8.1", "n=%d lệch: %s" % (len(opts), jdump(diff) if diff else "không"))


@T("MS-FF-04", "L1086", "options[] chỉ có giá trị khi field_type SELECT và đã có option; mọi trường hợp khác là null (SELECT chưa có option → null, không phải [])")
def _msff4(ctx, t):
    bad = []
    for f in ctx.fields:
        o = f.get("options")
        if f.get("field_type") != "SELECT":
            if o is not None:
                bad.append(f.get("field_id"))
        elif o is not None and (not isinstance(o, list) or not o or any(set(x.keys()) != {"option_id", "label"} for x in o)):
            bad.append(f.get("field_id"))
    nsel_null = sum(1 for f in ctx.fields if f.get("field_type") == "SELECT" and f.get("options") is None)
    return judge(not bad, "GET /friend-info-fields", "như claim", "lệch: %s · SELECT options=null: %d" % (bad[:10] or "không", nsel_null))


@T("MS-FF-05", "L1083–L1085", "field_id integer; title string; field_type ∈ {TEXT, POINT, DATE, SELECT, IMAGE, FILE}")
def _msff5(ctx, t):
    bad = [f.get("field_id") for f in ctx.fields if not isinstance(f.get("field_id"), int) or not isinstance(f.get("title"), str)
           or f.get("field_type") not in ("TEXT", "POINT", "DATE", "SELECT", "IMAGE", "FILE") or set(f.keys()) != {"field_id", "title", "field_type", "options"}]
    return judge(not bad, "GET /friend-info-fields", "như claim", "lệch: %s" % (bad[:10] or "không"))


@T("MS-FF-06", "L2378", "Field chuẩn có ID chung cho mọi LOA: so field âm của bot khác (key bot khác) với bot 45545")
def _msff6(ctx, t):
    of = ctx.other.get("fields")
    if of is None:
        raise Skip("thiếu key bot khác hoặc không đọc được /friend-info-fields của bot khác")
    a = {f.get("field_id"): (f.get("title"), f.get("field_type")) for f in ctx.fields if (f.get("field_id") or 0) < 0}
    b = {f.get("field_id"): (f.get("title"), f.get("field_type")) for f in of if (f.get("field_id") or 0) < 0}
    return judge(a == b, "GET /friend-info-fields (2 key)", "giống nhau", "bot 45545: %s · bot khác: %s" % (sorted(a), sorted(b)))


@T("MS-FF-07", "L1083 · L1086", "4 field fixture còn trên bot đúng kiểu (TXT TEXT · DATE DATE · PT POINT · SEL SELECT có options)")
def _msff7(ctx, t):
    st = {k: ctx.fix.get("field:" + k) for k in FIX_FIELDS}
    return R("PASS" if all(st.values()) else "INFO", "GET /friend-info-fields", "đủ 4 field", jdump(st), "thiếu fixture → test liên quan SKIP")


@T("MS-SC-01", "L1174–L1179", "scenarios[] = [{scenario_id, name, followers_count, completed_count, dropped_count}] (int/string/int/int/int)")
def _mssc1(ctx, t):
    keys = {"scenario_id", "name", "followers_count", "completed_count", "dropped_count"}
    bad = [s.get("scenario_id") for s in ctx.scenarios if set(s.keys()) != keys
           or not all(isinstance(s.get(k), int) for k in keys - {"name"}) or not isinstance(s.get("name"), str)]
    return judge(not bad, "GET /scenarios (toàn bộ %d)" % len(ctx.scenarios), "đúng 5 field", "lệch: %s" % (bad[:10] or "không"))


@T("MS-SC-02", "L1174", "Sắp theo ngày tạo mới nhất trước (ID giảm dần)")
def _mssc2(ctx, t):
    ids = [s.get("scenario_id") for s in ctx.scenarios]
    inv = sum(1 for a, b in zip(ids, ids[1:]) if a < b)
    return judge(inv == 0, "GET /scenarios", "ID giảm dần", "số cặp đảo: %d" % inv)


@T("MS-SC-03", "L1174", "2 scenario fixture APIV1122_SC (346191) / APIV1122_SC2 (346189) còn trên bot")
def _mssc3(ctx, t):
    st = {"SC": ctx.fix.get("sc:SC"), "SC2": ctx.fix.get("sc:SC2")}
    return R("PASS" if all(st.values()) else "INFO", "GET /scenarios", "có cả 2", jdump(st), "thiếu fixture → test SC-* SKIP")


@T("MS-TP-01", "L1243 · L1244 · L1245", "templates[] chỉ có {template_id, name} (テンプレートの種別や内容は返しません)")
def _mstp1(ctx, t):
    bad = [x.get("template_id") for x in ctx.templates if set(x.keys()) != {"template_id", "name"} or not isinstance(x.get("template_id"), int)]
    return judge(not bad, "GET /templates (toàn bộ %d)" % len(ctx.templates), "đúng 2 field", "lệch: %s" % (bad[:10] or "không"))


@T("MS-TP-02", "L1243 · L1503", "Template con trong グループテンプレート không có trong danh sách (chỉ trả template nhóm): 16976069 / 16976073 vắng, nhóm 16976065 có")
def _mstp2(ctx, t):
    ids = {x.get("template_id") for x in ctx.templates}
    ok = TPL_GRP in ids and not (set(TPL_GRP_CHILDREN) & ids)
    return judge(ok, "GET /templates", "có %d, không có %s" % (TPL_GRP, list(TPL_GRP_CHILDREN)),
                 "nhóm có=%s · con có=%s" % (TPL_GRP in ids, sorted(set(TPL_GRP_CHILDREN) & ids)))


@T("MS-TP-03", "L1243", "(JS-13) Trong 1 thư mục: 並び順の降順, cùng thứ tự thì ID lớn trước → APIV1122_EMPTY (16976067, tạo sau) đứng trước APIV1122_GRP (16976065). Giả định 2 template cùng thư mục (tạo liền nhau qua MCP 22/11)",
   conflict="JS-13")
def _mstp3(ctx, t):
    ids = [x.get("template_id") for x in ctx.templates]
    if TPL_GRP not in ids or TPL_EMPTY not in ids:
        raise Skip("thiếu template fixture GRP / EMPTY trong /templates")
    i, j = ids.index(TPL_EMPTY), ids.index(TPL_GRP)
    desc = sum(1 for a, b in zip(ids, ids[1:]) if a > b)
    return judge(i < j, "GET /templates (mọi trang)", "vị trí 16976067 < vị trí 16976065", "16976067 ở #%d · 16976065 ở #%d" % (i, j),
                 "Tỷ lệ cặp liền kề ID giảm: %d/%d. Nếu 16976065 đứng trước → thứ tự tăng như màn テンプレート (spec message-template L99), JP L1243 cần sửa" % (desc, max(len(ids) - 1, 1)))


@T("MS-TP-04", "L1243 · L643", "Duyệt hết các trang: không lặp template_id; số phần tử = pagination.total_items")
def _mstp4(ctx, t):
    ids = [x.get("template_id") for x in ctx.templates]
    r = ctx.get("/templates", {"limit": 1})
    tot = ((r.js or {}).get("pagination") or {}).get("total_items") if isinstance(r.js, dict) else None
    return judge(len(ids) == len(set(ids)) and tot == len(ids), "GET /templates (mọi trang)", "không lặp, = total_items",
                 "n=%d unique=%d total_items=%s" % (len(ids), len(set(ids)), tot))


@T("MS-HS-01", "L1304–L1306", "data[] = [{id, name}] mảng phẳng; không có pagination")
def _mshs1(ctx, t):
    r = ctx.get("/handling-statuses")
    d = r.data
    ok = r.ok and isinstance(d, list) and all(isinstance(x, dict) and set(x.keys()) == {"id", "name"} for x in d) and "pagination" not in (r.js or {})
    return judge(ok, "GET /handling-statuses", "như claim", "%s n=%s" % (r.short(), len(d) if isinstance(d, list) else None))


@T("MS-HS-02", "L1285 · L1601", "ID của /handling-statuses dùng được cho /conversations?handling_status_ids (3 ID đầu → 200, không 404)")
def _mshs2(ctx, t):
    out = {}
    for h in ctx.hs[:3]:
        out[h.get("id")] = ctx.get("/conversations", {"handling_status_ids": h.get("id"), "limit": 1}).status
    if not out:
        raise Skip("bot không có 対応ステータス")
    return judge(all(v == 200 for v in out.values()), "GET /conversations?handling_status_ids=<id>", "200", jdump(out))


UNV("MS-U01", "L1020 · L1174 · L1243", "Tag / scenario đã xoá và template thuộc thư mục đã xoá không có trong danh sách", "Không có tool xoá trên prd trong phạm vi test",
    "Xoá 1 tag / scenario / thư mục template test trên web rồi gọi lại API")
UNV("MS-U02", "L1243", "Template nội bộ (gắn 一斉配信) không có trong /templates; thứ tự thư mục như màn hình (フォルダ未所属が先頭)", "Không biết ID template nội bộ / thứ tự thư mục qua API",
    "Lấy ID template của broadcast qua MCP rồi tìm trong /templates; đối chiếu màn テンプレート")
UNV("MS-U03", "L1003", "Màn quản trị không hiển thị tag ID", "Màn web", "Mở màn タグ管理")
UNV("MS-U04", "L1177–L1179", "3 số đếm = 購読中 / 読了済 / 途中で終了 của màn ステップ配信 (có realtime không)", "Cần đối chiếu màn web", "So /scenarios với màn ステップ配信 sau test SC-*")


# ============================================================================
# CV — §5.3 GET /conversations (chỉ đọc)
# ============================================================================
group("CV", "§5.3 カンバセーション一覧の取得 GET /conversations (chỉ đọc)")
CV_KEYS = {"lmessage_friend_id", "line_friend_id", "line_name", "system_name", "last_message", "last_message_date",
           "confirm_status", "handling_status"}


def conv_ids(ctx, query):
    try:
        return [c.get("lmessage_friend_id") for c in ctx.conv_rows(query)]
    except Skip:
        return None


@T("CV-01", "L1620–L1628", "conversations[]: đúng 8 field, KHÔNG có favorite (一覧のレスポンスにはブックマークの状態は含まれません)")
def _cv01(ctx, t):
    S = scan(ctx)
    bad = [c.get("lmessage_friend_id") for c in S["conv_all"] if set(c.keys()) != CV_KEYS]
    return judge(not bad, "GET /conversations?display_status=all (%d)" % len(S["conv_all"]), "8 field, không favorite", "lệch: %s" % (bad[:10] or "không"))


@T("CV-02", "L1623 · L1621", "line_name luôn string (\"\" khi không có); lmessage_friend_id integer")
def _cv02(ctx, t):
    S = scan(ctx)
    bad = [c.get("lmessage_friend_id") for c in S["conv_all"] if not isinstance(c.get("line_name"), str) or not isinstance(c.get("lmessage_friend_id"), int)]
    return judge(not bad, "GET /conversations?display_status=all", "như claim", "lệch: %s" % (bad or "không"))


@T("CV-03", "L1627", "confirm_status ∈ {read, unread}")
def _cv03(ctx, t):
    S = scan(ctx)
    c = collections.Counter(x.get("confirm_status") for x in S["conv_all"])
    return judge(set(c) <= {"read", "unread"}, "GET /conversations?display_status=all", "read / unread", jdump(dict(c)))


@T("CV-04", "L1628", "handling_status = null hoặc {id, name}")
def _cv04(ctx, t):
    S = scan(ctx)
    bad = [x.get("lmessage_friend_id") for x in S["conv_all"] if not (x.get("handling_status") is None or
           (isinstance(x.get("handling_status"), dict) and set(x["handling_status"].keys()) == {"id", "name"}))]
    return judge(not bad, "GET /conversations?display_status=all", "null | {id,name}", "lệch: %s" % (bad or "không"))


@T("CV-05", "L1626 · L622", "last_message_date = null hoặc datetime dạng YYYY-MM-DDTHH:mm:ss+09:00")
def _cv05(ctx, t):
    S = scan(ctx)
    bad = [x.get("lmessage_friend_id") for x in S["conv_all"] if not (x.get("last_message_date") is None or RE_DT09.match(str(x.get("last_message_date"))))]
    return judge(not bad, "GET /conversations?display_status=all", "null | …+09:00", "lệch: %s" % (bad or "không"))


@T("CV-06", "L1591 · L1620 · L1589", "Thứ tự mặc định: hội thoại ブックマーク (favorite=yes ở /conversations/detail) đứng đầu, sau đó last_message_date mới nhất trước")
def _cv06(ctx, t):
    S = scan(ctx)
    rows = S["conv_disp"]
    fav = [(S["cdetail"].get(r.get("lmessage_friend_id")) or {}).get("favorite") for r in rows]
    last_yes = max([i for i, f in enumerate(fav) if f == "yes"], default=-1)
    first_no = min([i for i, f in enumerate(fav) if f == "no"], default=len(rows))
    ok_fav = last_yes < first_no
    inv = 0
    for grp in ("yes", "no"):
        ds = [parse_dt(r.get("last_message_date")) for r, f in zip(rows, fav) if f == grp]
        ds = [d for d in ds if d]
        inv += sum(1 for a, b in zip(ds, ds[1:]) if a < b)
    return judge(ok_fav and inv == 0, "GET /conversations (mặc định) + /conversations/detail × N", "favorite trước, rồi ngày giảm dần",
                 "favorite trước=%s · số cặp ngày đảo: %d · favorite=%d/%d" % (ok_fav, inv, fav.count("yes"), len(rows)),
                 "Có thể lệch nhẹ nếu có tin mới giữa lúc đọc danh sách và đọc detail")


@T("CV-07", "L1600 · L1627", "confirm_status=0 → chỉ read (確認済み); =1 → chỉ unread; 0 ∪ 1 = danh sách mặc định")
def _cv07(ctx, t):
    S = scan(ctx)
    a = ctx.conv_rows({"confirm_status": 0})
    b = ctx.conv_rows({"confirm_status": 1})
    ok = all(x.get("confirm_status") == "read" for x in a) and all(x.get("confirm_status") == "unread" for x in b) \
        and {x.get("lmessage_friend_id") for x in a} | {x.get("lmessage_friend_id") for x in b} == {x.get("lmessage_friend_id") for x in S["conv_disp"]}
    return judge(ok, "GET /conversations?confirm_status=0 · =1", "như claim", "0: %d · 1: %d · mặc định: %d" % (len(a), len(b), len(S["conv_disp"])))


E("CV-08", "L1635", "confirm_status=2 → 422 'confirm_status must be 0 (read) or 1 (unread), got: 2'",
  "GET", "/conversations", 422, "validation_error", "confirm_status must be 0 (read) or 1 (unread), got: 2", query={"confirm_status": 2})
E("CV-09", "L1635", "confirm_status=-1 → 422 '… got: -1'",
  "GET", "/conversations", 422, "validation_error", "confirm_status must be 0 (read) or 1 (unread), got: -1", query={"confirm_status": -1})


@T("CV-10", "L1600 · L732", "(thăm dò) confirm_status=abc (không phải số; L732: tham số số không phải số → 400?) — ghi nhận")
def _cv10(ctx, t):
    r = ctx.get("/conversations", {"confirm_status": "abc"})
    return R("INFO", "GET /conversations?confirm_status=abc", "JP: integer; L732 chỉ liệt kê page/limit/lmessage_friend_id cho 400", r.short())


def hs_pick(ctx, S):
    c = collections.Counter((x.get("handling_status") or {}).get("id") for x in S["conv_disp"] if x.get("handling_status"))
    if not c:
        raise Skip("không hội thoại nào có 対応ステータス")
    ids = [k for k, _ in c.most_common()]
    names = {(x.get("handling_status") or {}).get("id"): (x.get("handling_status") or {}).get("name") for x in S["conv_disp"] if x.get("handling_status")}
    return ids, names


@T("CV-11", "L1601", "handling_status_ids=<id> → mọi dòng có handling_status.id = id, đủ số dòng")
def _cv11(ctx, t):
    S = scan(ctx)
    ids, _ = hs_pick(ctx, S)
    h = ids[0]
    exp = {x.get("lmessage_friend_id") for x in S["conv_disp"] if (x.get("handling_status") or {}).get("id") == h}
    got = conv_ids(ctx, {"handling_status_ids": h})
    return judge(got is not None and set(got) == exp, "GET /conversations?handling_status_ids=%s" % h, "%d hội thoại" % len(exp), "n=%s" % (None if got is None else len(got)))


@T("CV-12", "L1601", "handling_status_ids CSV 2 ID → OR")
def _cv12(ctx, t):
    S = scan(ctx)
    ids, _ = hs_pick(ctx, S)
    if len(ids) < 2:
        raise Skip("cần 2 対応ステータス đang được dùng")
    exp = {x.get("lmessage_friend_id") for x in S["conv_disp"] if (x.get("handling_status") or {}).get("id") in ids[:2]}
    got = conv_ids(ctx, {"handling_status_ids": "%s,%s" % (ids[0], ids[1])})
    return judge(got is not None and set(got) == exp, "GET /conversations?handling_status_ids=%s,%s" % (ids[0], ids[1]), "%d" % len(exp), "n=%s" % (None if got is None else len(got)))


E("CV-13", "L1635", "handling_status_ids=x → 422 'handling_status_ids must contain positive integer IDs (comma-separated), got: x'",
  "GET", "/conversations", 422, "validation_error", "handling_status_ids must contain positive integer IDs (comma-separated), got: x",
  query={"handling_status_ids": "x"})
E("CV-14", "L1635", "handling_status_ids không tồn tại → 404 'handling_status_ids not found: [<id>]. Use GET /v1/handling-statuses to list available statuses.'",
  "GET", "/conversations", 404, "not_found",
  "handling_status_ids not found: [%d]. Use GET /v1/handling-statuses to list available statuses." % (FAKE + 1), query={"handling_status_ids": FAKE + 1})


@T("CV-15", "L1602", "handling_status_names khớp chính xác, không phân biệt hoa/thường → mọi trạng thái cùng tên")
def _cv15(ctx, t):
    S = scan(ctx)
    ids, names = hs_pick(ctx, S)
    nm = names[ids[0]]
    q = nm.swapcase() if re.search(r"[A-Za-z]", nm) else nm
    exp = {x.get("lmessage_friend_id") for x in S["conv_disp"] if ((x.get("handling_status") or {}).get("name") or "").lower() == nm.lower()}
    got = conv_ids(ctx, {"handling_status_names": q})
    return judge(got is not None and set(got) == exp, "GET /conversations?handling_status_names=%s" % q, "%d" % len(exp), "n=%s" % (None if got is None else len(got)),
                 "đã đảo hoa/thường" if q != nm else "tên không có chữ Latin — chỉ kiểm khớp chính xác")


@T("CV-16", "L1602", "handling_status_ids + handling_status_names gộp OR")
def _cv16(ctx, t):
    S = scan(ctx)
    ids, names = hs_pick(ctx, S)
    if len(ids) < 2:
        raise Skip("cần 2 対応ステータス đang được dùng")
    nm = names[ids[1]]
    exp = {x.get("lmessage_friend_id") for x in S["conv_disp"] if (x.get("handling_status") or {}).get("id") == ids[0]
           or ((x.get("handling_status") or {}).get("name") or "").lower() == nm.lower()}
    got = conv_ids(ctx, {"handling_status_ids": ids[0], "handling_status_names": nm})
    return judge(got is not None and set(got) == exp, "GET /conversations?handling_status_ids=%s&handling_status_names=<tên>" % ids[0], "%d" % len(exp),
                 "n=%s" % (None if got is None else len(got)))


E("CV-17", "L1635", "handling_status_names không khớp → 404 'handling_status_names not found: [フォローアップAPIVJP]. …'",
  "GET", "/conversations", 404, "not_found", "handling_status_names not found: [フォローアップAPIVJP].", mode="prefix",
  query={"handling_status_names": "フォローアップAPIVJP"})


@T("CV-18", "L1603", "line_names gần đúng, không phân biệt hoa/thường, khớp cả システム表示名 → có hội thoại 59907930")
def _cv18(ctx, t):
    S = scan(ctx)
    sub = fr_sub(ctx, S)
    q = sub.swapcase() if re.search(r"[A-Za-z]", sub) else sub
    got = conv_ids(ctx, {"line_names": q, "display_status": "all"})
    return judge(got is not None and FR in got, "GET /conversations?display_status=all&line_names=<chuỗi con, đảo hoa/thường>", "có %d" % FR,
                 "n=%s có FR=%s" % (None if got is None else len(got), FR in (got or [])))


def conv_tag_sets(ctx, S):
    a, b, sets = pick_tags(ctx, S)
    disp = {x.get("lmessage_friend_id") for x in S["conv_disp"]}
    return a, b, {k: v & disp for k, v in sets.items()}


@T("CV-19", "L1604 · L1606", "tag_ids 2 tag, tag_mode mặc định or → hội thoại có ít nhất 1 tag")
def _cv19(ctx, t):
    S = scan(ctx)
    a, b, sets = conv_tag_sets(ctx, S)
    exp = sets.get(a["id"], set()) | sets.get(b["id"], set())
    got = conv_ids(ctx, {"tag_ids": "%s,%s" % (a["id"], b["id"])})
    return judge(got is not None and set(got) == exp, "GET /conversations?tag_ids=%s,%s" % (a["id"], b["id"]), "%d" % len(exp), "n=%s" % (None if got is None else len(got)))


@T("CV-20", "L1606", "tag_mode=and → hội thoại có đủ mọi tag")
def _cv20(ctx, t):
    S = scan(ctx)
    a, b, sets = conv_tag_sets(ctx, S)
    exp = sets.get(a["id"], set()) & sets.get(b["id"], set())
    got = conv_ids(ctx, {"tag_ids": "%s,%s" % (a["id"], b["id"]), "tag_mode": "and"})
    return judge(got is not None and set(got) == exp, "GET /conversations?tag_ids=%s,%s&tag_mode=and" % (a["id"], b["id"]), "%d" % len(exp),
                 "n=%s" % (None if got is None else len(got)))


@T("CV-21", "L1605", "tag_names khớp chính xác, không phân biệt hoa/thường → cùng kết quả với tag_ids của tag đó")
def _cv21(ctx, t):
    S = scan(ctx)
    a, b, sets = conv_tag_sets(ctx, S)
    q = a["name"].swapcase() if re.search(r"[A-Za-z]", a["name"]) else a["name"]
    if "," in q:
        raise Skip("tên tag có dấu phẩy (L1611)")
    got = conv_ids(ctx, {"tag_names": q})
    same_name = [x["id"] for x in ctx.tags if (x.get("name") or "").lower() == a["name"].lower()]
    exp = set()
    for tid in same_name:
        exp |= sets.get(tid, set())
    return judge(got is not None and set(got) == exp, "GET /conversations?tag_names=<tên tag đảo hoa/thường>", "%d" % len(exp), "n=%s" % (None if got is None else len(got)))


@T("CV-22", "L1604 · L1605 · L1606", "tag_ids và tag_names 統合 rồi áp tag_mode: tag_ids=a&tag_names=<tên b>&tag_mode=and → có cả a và b")
def _cv22(ctx, t):
    S = scan(ctx)
    a, b, sets = conv_tag_sets(ctx, S)
    if "," in b["name"]:
        raise Skip("tên tag có dấu phẩy")
    exp = sets.get(a["id"], set()) & sets.get(b["id"], set())
    got = conv_ids(ctx, {"tag_ids": a["id"], "tag_names": b["name"], "tag_mode": "and"})
    return judge(got is not None and set(got) == exp, "GET /conversations?tag_ids=%s&tag_names=<tên b>&tag_mode=and" % a["id"], "%d" % len(exp),
                 "n=%s" % (None if got is None else len(got)))


E("CV-23", "L1605 · L1635", "tag_names chỉ khớp chính xác: một phần tên tag fixture ('APIV1122') → 404 'tag_names not found: [APIV1122]. …'",
  "GET", "/conversations", 404, "not_found", "tag_names not found: [APIV1122].", mode="prefix", query={"tag_names": "APIV1122"})
E("CV-24", "L1635", "tag_ids không tồn tại → 404 'tag_ids not found: [<id>]. …'",
  "GET", "/conversations", 404, "not_found", "tag_ids not found: [%d]." % (FAKE + 1), mode="prefix", query={"tag_ids": FAKE + 1})
E("CV-25", "L1635", "tag_mode=xor (có tag_ids) → 422 'tag_mode must be or|and, got: xor'",
  "GET", "/conversations", 422, "validation_error", "tag_mode must be or|and, got: xor", query={"tag_ids": FIX_TAGS["A"], "tag_mode": "xor"}, need="tag:A")


@T("CV-26", "L1606", "(thăm dò) tag_mode=xor KHÔNG kèm tag_ids/tag_names — L1606 nói tag_mode chỉ có tác dụng khi có tag")
def _cv26(ctx, t):
    r = ctx.get("/conversations", {"tag_mode": "xor", "limit": 1})
    return R("INFO", "GET /conversations?tag_mode=xor", "JP không nói có kiểm giá trị khi không có tag", r.short(), "P-03 ngày 22/11: 422")


E("CV-27", "L1635", "display_status=show → 422 'display_status must be display|hidden|all, got: show'",
  "GET", "/conversations", 422, "validation_error", "display_status must be display|hidden|all, got: show", query={"display_status": "show"})


@T("CV-28", "L1607", "display_status: mặc định = display; hidden ∩ display = ∅; all = display ∪ hidden")
def _cv28(ctx, t):
    S = scan(ctx)
    d = {x.get("lmessage_friend_id") for x in S["conv_disp"]}
    h = {x.get("lmessage_friend_id") for x in S["conv_hidden"]}
    a = {x.get("lmessage_friend_id") for x in S["conv_all"]}
    e = conv_ids(ctx, {"display_status": "display"})
    ok = not (d & h) and a == d | h and e is not None and set(e) == d
    return judge(ok, "GET /conversations (mặc định / display / hidden / all)", "như claim", "display=%d hidden=%d all=%d giao=%d" % (len(d), len(h), len(a), len(d & h)))


@T("CV-29", "L1589 ↔ L1607", "(JV-103 · JS-18) L1589: 「display_status=all で非表示やブロックの友だちも取得対象に含められます」 → danh sách mặc định KHÔNG có hội thoại block_status blocked/block. Kiểm bằng block_status ở /conversations/detail",
   conflict="JV-103 · JS-18")
def _cv29(ctx, t):
    S = scan(ctx)
    found = collections.Counter()
    for x in S["conv_disp"]:
        bs = (S["cdetail"].get(x.get("lmessage_friend_id")) or {}).get("block_status")
        if bs in ("blocked", "block"):
            found[bs] += 1
    tot = collections.Counter((S["cdetail"].get(x.get("lmessage_friend_id")) or {}).get("block_status") for x in S["conv_all"])
    if not (tot.get("blocked") or tot.get("block")):
        return R("INFO", "scan", "có hội thoại bị chặn để đối chiếu", "không có hội thoại blocked/block trên bot", "SC-13 kiểm lại khi friend 59907930 bị block")
    return judge(not found, "GET /conversations (mặc định) + /conversations/detail × N", "0 hội thoại blocked/block trong danh sách mặc định",
                 "trong mặc định: %s · toàn bot: %s" % (jdump(dict(found)), jdump(dict(tot))),
                 "FAIL = friend bị chặn có sẵn trong display (VN / spec chat-11 đúng) → JP L1589 bỏ 「やブロック」")


@T("CV-30", "L1591 · L1621", "(JS-3) /conversations chỉ là hội thoại 1:1 với friend; lmessage_friend_id của mọi dòng dùng được cho /friends/detail (không 404)",
   conflict="JS-3")
def _cv30(ctx, t):
    S = scan(ctx)
    bad = {cid: S["detail_status"].get(cid) for cid in (x.get("lmessage_friend_id") for x in S["conv_all"]) if S["detail_status"].get(cid) != 200}
    fset = {f.get("lmessage_friend_id") for f in S["friends"]}
    notin = [cid for cid in (x.get("lmessage_friend_id") for x in S["conv_all"]) if cid not in fset]
    return judge(not bad, "GET /conversations?display_status=all + /friends/detail × N", "mọi ID → 200",
                 "ID không dùng được: %s · không có trong /friends: %s" % (jdump(bad) if bad else "không", notin or "không"),
                 "F-10 ngày 22/11: 61903630 (hội thoại nhóm) · 60435425")


@T("CV-31", "L1607 · L1729", "display_status ở danh sách khớp data.display_status của /conversations/detail")
def _cv31(ctx, t):
    S = scan(ctx)
    bad = [x.get("lmessage_friend_id") for x in S["conv_disp"] if (S["cdetail"].get(x.get("lmessage_friend_id")) or {}).get("display_status") != "display"]
    bad += [x.get("lmessage_friend_id") for x in S["conv_hidden"] if (S["cdetail"].get(x.get("lmessage_friend_id")) or {}).get("display_status") != "hidden"]
    return judge(not bad, "GET /conversations (display/hidden) + detail", "khớp", "lệch: %s" % (bad or "không"))


@T("CV-32", "L1611", "Filter khác nhau kết hợp AND: confirm_status=<trạng thái hiện tại của 59907930> + line_names → có; confirm_status ngược lại → không")
def _cv32(ctx, t):
    S = scan(ctx)
    row = next((x for x in S["conv_all"] if x.get("lmessage_friend_id") == FR), None)
    if not row:
        raise Skip("không thấy hội thoại %d" % FR)
    cs = 0 if row.get("confirm_status") == "read" else 1
    sub = fr_sub(ctx, S)
    a = conv_ids(ctx, {"confirm_status": cs, "line_names": sub, "display_status": "all"})
    b = conv_ids(ctx, {"confirm_status": 1 - cs, "line_names": sub, "display_status": "all"})
    return judge(a is not None and b is not None and FR in a and FR not in b, "GET /conversations?confirm_status=%d|%d&line_names=<sub>" % (cs, 1 - cs),
                 "có / không", "có FR=%s / %s" % (FR in (a or []), FR in (b or [])))


@T("CV-33", "L1611", "(thăm dò) lặp tham số tag_ids=a&tag_ids=b ở /conversations (L1611 không nhắc lặp tham số, khác L786 của /friends)")
def _cv33(ctx, t):
    S = scan(ctx)
    a, b, sets = conv_tag_sets(ctx, S)
    q = "tag_ids=%s&tag_ids=%s&limit=500" % (a["id"], b["id"])
    r = ctx.get("/conversations", q)
    got = {x.get("lmessage_friend_id") for x in (r.data or {}).get("conversations") or []} if isinstance(r.data, dict) else None
    exp = sets.get(a["id"], set()) | sets.get(b["id"], set())
    return R("INFO", "GET /conversations?" + q, "OR = %d (nếu hỗ trợ như /friends)" % len(exp),
             "%s n=%s · =OR: %s · =chỉ b: %s" % (r.short(), None if got is None else len(got), got == exp, got == sets.get(b["id"])))


UNV("CV-U01", "L1589 · L1626", "last_message_date cập nhật khi staff trả lời tay; KHÔNG cập nhật khi 一斉配信", "Cần thao tác trên màn web (trả lời tay / tạo broadcast)",
    "Trả lời tay friend 59907930 trên web, đọc lại /conversations; gửi 一斉配信 test rồi đọc lại", conflict="JV-102")

# ============================================================================
# CVD — §5.4 GET /conversations/detail (chỉ đọc)
# ============================================================================
group("CVD", "§5.4 直近メッセージの取得 GET /conversations/detail (chỉ đọc)")
E("CVD-01", "L1736", "Thiếu lmessage_friend_id → 400 'Missing required parameter 'lmessage_friend_id'.'",
  "GET", "/conversations/detail", 400, "invalid_request", "Missing required parameter 'lmessage_friend_id'.")
E("CVD-02", "L1736", "lmessage_friend_id=abc → 400 'Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).'",
  "GET", "/conversations/detail", 400, "invalid_request", "Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).",
  query={"lmessage_friend_id": "abc"})
E("CVD-03", "L1736", "Friend không tồn tại → 404 'Conversation not found'",
  "GET", "/conversations/detail", 404, "not_found", "Conversation not found", query={"lmessage_friend_id": FAKE + 1})
CVD_KEYS = {"lmessage_friend_id", "messages", "handling_status", "display_status", "block_status", "favorite"}


@T("CVD-04", "L1722–L1731", "data = {lmessage_friend_id, messages, handling_status, display_status (display|hidden), block_status (normal|blocked|block), favorite (yes|no)}")
def _cvd04(ctx, t):
    S = scan(ctx)
    bad = []
    for i, d in S["cdetail"].items():
        if set(d.keys()) != CVD_KEYS or d.get("lmessage_friend_id") != i or d.get("display_status") not in ("display", "hidden") \
                or d.get("block_status") not in ("normal", "blocked", "block") or d.get("favorite") not in ("yes", "no") \
                or not (d.get("handling_status") is None or (isinstance(d.get("handling_status"), dict) and set(d["handling_status"]) == {"id", "name"})):
            bad.append(i)
    st = collections.Counter("%s/%s/%s" % (d.get("display_status"), d.get("block_status"), d.get("favorite")) for d in S["cdetail"].values())
    return judge(not bad, "GET /conversations/detail × %d" % len(S["cdetail"]), "như claim", "lệch: %s · tổ hợp gặp: %s" % (bad or "không", jdump(dict(st))))


@T("CVD-05", "L1699 · L1723", "messages ≤ 100, mới nhất trước (messages[0] mới nhất, delivery_date không tăng)")
def _cvd05(ctx, t):
    S = scan(ctx)
    bad = []
    for i, d in S["cdetail"].items():
        ms = d.get("messages") or []
        ds = [parse_dt(m.get("delivery_date")) for m in ms]
        ds = [x for x in ds if x]
        if len(ms) > 100 or any(a < b for a, b in zip(ds, ds[1:])):
            bad.append(i)
    mx = max((len(d.get("messages") or []) for d in S["cdetail"].values()), default=0)
    return judge(not bad, "GET /conversations/detail × N", "≤100, giảm dần", "lệch: %s · max=%d" % (bad or "không", mx))


@T("CVD-06", "L1724–L1726 · L622", "message = {delivery_date (+09:00), sender (friend | LINE_OA), message_type, data}")
def _cvd06(ctx, t):
    S = scan(ctx)
    bad = collections.Counter()
    for d in S["cdetail"].values():
        for m in d.get("messages") or []:
            if set(m.keys()) != {"delivery_date", "sender", "message_type", "data"}:
                bad["keys"] += 1
            if m.get("sender") not in ("friend", "LINE_OA"):
                bad["sender"] += 1
            if not RE_DT09.match(str(m.get("delivery_date"))):
                bad["delivery_date"] += 1
    return judge(not bad, "GET /conversations/detail × N", "như claim", jdump(dict(bad)) if bad else "khớp")


@T("CVD-07", "L1726", "message_type thuộc danh sách 21 giá trị (今後追加される場合があります)")
def _cvd07(ctx, t):
    S = scan(ctx)
    c = collections.Counter(m.get("message_type") for d in S["cdetail"].values() for m in d.get("messages") or [])
    extra = {k: v for k, v in c.items() if k not in MSG_TYPES}
    return R("PASS" if not extra else "INFO", "GET /conversations/detail × N", "⊆ 21 giá trị", "gặp: %s · ngoài danh sách: %s" % (jdump(dict(c)), jdump(extra) if extra else "không"),
             "Docs cho phép thêm loại mới → INFO" if extra else "")


OBJ_KEYS = {"pdf": {"file_name", "file_size", "url", "file_name_original"}, "sticker": {"packageId", "stickerId"},
            "location": {"address", "latitude", "longitude", "title"}, "scenario_empty_step": {"scenario_name", "start_day", "start_time"},
            "start_remind": {"remind_name", "startDateTime"}, "stop_remind": {"remind_name", "startDateTime"},
            "action_from_booking_salon": {"type", "calendar_name", "content"}, "action_from_booking_lesson": {"type", "calendar_name", "content"}}
SC_START_KEYS = {"scenario_name", "start_day", "start_time"}


def shape_issue(m):
    mt, d = m.get("message_type"), m.get("data")
    if mt == "text":
        return None if d is None or isinstance(d, str) else "text≠string|null"
    if mt in ("image", "video", "audio", "file", "action_from_booking"):
        return None if isinstance(d, str) else "%s≠string" % mt
    if mt in ("template", "broadcast", "event", "action", "scenario"):
        if isinstance(d, str):
            return None
        if not isinstance(d, list):
            return "%s≠array|string" % mt
        for el in d:
            if isinstance(el, dict) and set(el.keys()) == {"type", "content"}:
                continue
            if mt == "scenario" and isinstance(el, dict) and set(el.keys()) == SC_START_KEYS:
                continue
            return "%s phần tử lạ %s" % (mt, sorted(el.keys()) if isinstance(el, dict) else type(el).__name__)
        return None
    if mt == "stop_scenario":
        return None if isinstance(d, dict) and "scenario_name" in d and set(d.keys()) <= SC_START_KEYS else "stop_scenario keys"
    if mt in OBJ_KEYS:
        if not isinstance(d, dict) or set(d.keys()) != OBJ_KEYS[mt]:
            return "%s keys %s" % (mt, sorted(d.keys()) if isinstance(d, dict) else type(d).__name__)
        if mt == "sticker" and not all(isinstance(d.get(k), str) for k in ("packageId", "stickerId")):
            return "sticker ID không phải string"
        if mt == "location" and not all(d.get(k) is None or isinstance(d.get(k), str) for k in ("latitude", "longitude")):
            return "location lat/long không phải string|null"
        return None
    if mt == "unknown":
        return None
    return "message_type lạ %s" % mt


def el_issue(el):
    et, c = el.get("type"), el.get("content")
    if et in ("text", "image", "video"):
        return None if isinstance(c, str) else "%s≠string" % et
    if et == "audio":
        return None if isinstance(c, dict) and set(c.keys()) == {"file_name", "file_size", "url"} else "audio keys"
    if et == "sticker":
        return None if isinstance(c, dict) and set(c.keys()) == {"packageId", "stickerId"} else "sticker keys"
    if et == "location":
        return None if isinstance(c, dict) and set(c.keys()) == {"address", "latitude", "longitude", "title"} else "location keys"
    if et == "buttons":
        if not isinstance(c, dict):
            return "buttons≠object"
        if "data" in c:
            ok = isinstance(c["data"], list) and all(isinstance(p, dict) and {"title", "text", "buttons"} <= set(p.keys())
                                                      and isinstance(p.get("buttons"), list) for p in c["data"])
            return None if ok else "buttons(panel) thiếu title/text/buttons"
        return None if {"flag_type_content_quick_reply", "text", "content", "buttons"} <= set(c.keys()) else "buttons(quick reply) keys"
    if et == "introduction":
        return None if isinstance(c, dict) and set(c.keys()) == {"friend_name", "template_id", "url_addfriend", "content"} else "introduction keys"
    return "type lạ %s" % et


def msg_urls(m):
    mt, d = m.get("message_type"), m.get("data")
    out = []
    if mt in ("image", "video", "audio", "file") and isinstance(d, str):
        out.append(d)
    elif mt == "pdf" and isinstance(d, dict):
        out.append(d.get("url"))
    elif isinstance(d, list):
        for el in d:
            if not isinstance(el, dict):
                continue
            et, c = el.get("type"), el.get("content")
            if et in ("image", "video") and isinstance(c, str):
                out.append(c)
            elif et == "audio" and isinstance(c, dict):
                out.append(c.get("url"))
            elif et == "buttons" and isinstance(c, dict) and c.get("flag_type_content_quick_reply") == 2:
                out.extend(v for v in (c.get("text"), c.get("content")) if isinstance(v, str))
    return [u for u in out if isinstance(u, str) and u]


def all_msgs(S):
    for i, d in S["cdetail"].items():
        for m in d.get("messages") or []:
            yield i, m


@T("CVD-08", "L1727 · L1737–L1763", "data đúng dạng theo message_type (string / array [{type,content}] / object có key cố định / null cho log hệ thống)")
def _cvd08(ctx, t):
    S = scan(ctx)
    bad = collections.Counter()
    n = 0
    for _, m in all_msgs(S):
        n += 1
        iss = shape_issue(m)
        if iss:
            bad[iss] += 1
    return judge(not bad, "GET /conversations/detail × N (%d message)" % n, "khớp bảng message_type", jdump(dict(bad)) if bad else "khớp")


@T("CVD-09", "L1764–L1774", "Phần tử {type, content} của template/broadcast/scenario/event/action đúng dạng (text/image/video string · audio {file_name,file_size,url} · sticker · location · buttons panel/quick reply · introduction)")
def _cvd09(ctx, t):
    S = scan(ctx)
    bad, types = collections.Counter(), collections.Counter()
    for _, m in all_msgs(S):
        if isinstance(m.get("data"), list):
            for el in m["data"]:
                if isinstance(el, dict) and "type" in el:
                    types[el.get("type")] += 1
                    iss = el_issue(el)
                    if iss:
                        bad[iss] += 1
    return judge(not bad, "GET /conversations/detail × N", "khớp bảng phần tử", "type gặp: %s · lệch: %s" % (jdump(dict(types)), jdump(dict(bad)) if bad else "không"))


@T("CVD-10", "L1690 ↔ L1778", "(JV-104) L1690: 「URLで返す添付データには、ドメインからファイル名までを含む完全なURLが返ります」 → mọi URL media là tuyệt đối. Verdict tính theo L1690",
   conflict="JV-104")
def _cvd10(ctx, t):
    S = scan(ctx)
    rel, n = collections.Counter(), 0
    for _, m in all_msgs(S):
        for u in msg_urls(m):
            n += 1
            if not re.match(r"^https?://", u):
                rel[url_prefix(u)] += 1
    return judge(not rel, "GET /conversations/detail × N", "0 URL tương đối", "%d URL · tương đối: %s" % (n, jdump(dict(rel)) if rel else "không"),
                 "FAIL = L1778 (có đường dẫn tương đối) đúng, L1690 cần sửa")


@T("CVD-11", "L1778", "URL tương đối (nếu có) bắt đầu bằng /msg_template/… (F-13 ngày 22/11: gặp /ext-media-step/…, /ext-media/…)")
def _cvd11(ctx, t):
    S = scan(ctx)
    rel = collections.Counter()
    for _, m in all_msgs(S):
        for u in msg_urls(m):
            if u.startswith("/"):
                rel[url_prefix(u)] += 1
    if not rel:
        return R("INFO", "scan", "có URL tương đối để kiểm prefix", "không gặp URL tương đối")
    bad = {k: v for k, v in rel.items() if not k.startswith("/msg_template/")}
    return judge(not bad, "GET /conversations/detail × N", "mọi prefix /msg_template/", jdump(dict(rel)))


@T("CVD-12", "L1778", "(thăm dò) Host của URL tuyệt đối (docs: chủ yếu https://p.lmes.jp, dữ liệu cũ có thể host khác)")
def _cvd12(ctx, t):
    S = scan(ctx)
    hosts = collections.Counter()
    for _, m in all_msgs(S):
        for u in msg_urls(m):
            mm = re.match(r"^(https?://[^/]+)", u)
            if mm:
                hosts[mm.group(1)] += 1
    return R("INFO", "GET /conversations/detail × N", "phần lớn https://p.lmes.jp", jdump(dict(hosts.most_common(10))))


@T("CVD-13", "L1779", "(JS-17) Dòng log hệ thống (text, LINE_OA): data = null hoặc 1 trong 4 chuỗi cố định; không có chuỗi log khác như 「ブロックされました」",
   conflict="JS-17")
def _cvd13(ctx, t):
    S = scan(ctx)
    fixed, cand = collections.Counter(), collections.Counter()
    for _, m in all_msgs(S):
        if m.get("message_type") == "text" and m.get("sender") == "LINE_OA":
            d = m.get("data")
            if d in SYSLOG_FIXED:
                fixed[d] += 1
            elif d in SYSLOG_CANDIDATES:
                cand[d] += 1
    return judge(not cand, "GET /conversations/detail × N", "chỉ null / 4 chuỗi L1779", "cố định: %s · chuỗi log khác: %s" % (jdump(dict(fixed)), jdump(dict(cand)) if cand else "không"),
                 "Docs: 固定文字列は今後追加される場合があります. Chuỗi khác gặp được = danh sách L1779 thiếu")


@T("CVD-14", "L1700 · L2399", "Bot gói trả phí: chỉ trả message trong 365 ngày gần nhất (L Messageの契約プラン)")
def _cvd14(ctx, t):
    S = scan(ctx)
    now = ctx.now()
    ages = [(now - d).days for d in (parse_dt(m.get("delivery_date")) for _, m in all_msgs(S)) if d]
    if not ages:
        raise Skip("không có message nào")
    old = max(ages)
    over180 = sum(1 for a in ages if a > 180)
    return judge(old <= 366, "GET /conversations/detail × N", "message cũ nhất ≤ 365 ngày", "cũ nhất %d ngày · > 180 ngày: %d" % (old, over180),
                 "> 180 ngày tồn tại ⇒ bot đang được tính gói trả phí" if over180 else "Không có message > 180 ngày → không phân biệt được gói")


@T("CVD-15", "L1750", "(JJ-103) message_type scenario (開始の記録) có data = [{scenario_name, start_day, start_time}] — L1750", conflict="JJ-103")
def _cvd15(ctx, t):
    S = scan(ctx)
    n = sum(1 for _, m in all_msgs(S) if m.get("message_type") == "scenario" and isinstance(m.get("data"), list)
            and m["data"] and isinstance(m["data"][0], dict) and set(m["data"][0].keys()) == SC_START_KEYS)
    return R("PASS" if n else "INFO", "GET /conversations/detail × N", "có bản ghi dạng [{scenario_name,start_day,start_time}]", "%d bản ghi" % n,
             "" if n else "không gặp trong dữ liệu hiện có — SC-03 kiểm sau khi start")


@T("CVD-16", "L1727 · L1764 ↔ L1750", "(JJ-103) L1727/L1764: 「array [{type, content}]：…scenario」 — mọi phần tử của message scenario là {type, content}. Verdict tính theo L1727/L1764",
   conflict="JJ-103")
def _cvd16(ctx, t):
    S = scan(ctx)
    n = sum(1 for _, m in all_msgs(S) if m.get("message_type") == "scenario" and isinstance(m.get("data"), list)
            and any(isinstance(el, dict) and set(el.keys()) == SC_START_KEYS for el in m["data"]))
    return judge(n == 0, "GET /conversations/detail × N", "0 phần tử khác {type,content}", "%d message scenario có phần tử {scenario_name,…}" % n,
                 "FAIL = L1750 đúng; L1727/L1764 thiếu dạng thứ 2")


@T("CVD-17", "L1752 ↔ L1763", "(JJ-104 · thăm dò) message_type unknown có xuất hiện không (L1763: gồm tin action khi trả lời form; L1752 xếp chính tin đó vào action)",
   conflict="JJ-104")
def _cvd17(ctx, t):
    S = scan(ctx)
    c = collections.Counter(m.get("message_type") for _, m in all_msgs(S) if m.get("message_type") in ("unknown", "action"))
    return R("INFO", "GET /conversations/detail × N", "—", jdump(dict(c)))


@T("CVD-18", "L1737–L1763", "sender theo bảng: file / location chỉ từ friend; pdf / template / broadcast / scenario / event / remind / action / booking chỉ từ LINE_OA")
def _cvd18(ctx, t):
    S = scan(ctx)
    only_friend = {"file", "location"}
    only_oa = {"pdf", "template", "broadcast", "scenario", "stop_scenario", "scenario_empty_step", "event", "start_remind", "stop_remind",
               "action", "action_from_booking", "action_from_booking_salon", "action_from_booking_lesson", "unknown"}
    bad = collections.Counter()
    for _, m in all_msgs(S):
        mt, s = m.get("message_type"), m.get("sender")
        if (mt in only_friend and s != "friend") or (mt in only_oa and s != "LINE_OA"):
            bad["%s/%s" % (mt, s)] += 1
    return judge(not bad, "GET /conversations/detail × N", "như bảng", jdump(dict(bad)) if bad else "khớp")


UNV("CVD-U01", "L1700", "Gói free: chỉ trả 180 ngày gần nhất", "Bot 45545 là bot trả phí", "Bot gói free có message > 180 ngày")
UNV("CVD-U02", "L1736", "Friend chưa có hội thoại → 404 'Conversation not found'", "Mọi friend của bot đều có hội thoại", "Friend mới kết bạn chưa có message")
UNV("CVD-U03", "L1690", "Message trước khi bật API và message staff gửi từ PC/iPhone đều nằm trong 100 tin", "Cần biết thời điểm bật API / thiết bị gửi", "Gửi tin từ app LME iPhone rồi đọc lại")


# ============================================================================
# PV — §5.1 POST /messages/push: lỗi + thăm dò "được chấp nhận" (không gửi tin)
# ============================================================================
group("PV", "§5.1 メッセージ送信 — lỗi request / message object (luôn kèm phần tử chặn DNS ở cuối → không gửi tin)")
S_ERR = "media url host cannot be resolved: %s" % SENTINEL_HOST


def pbody(*els, **top):
    b = {"friend_id": FR, "messages": list(els) + [SENTINEL_MSG]}
    b.update(top)
    return {k: v for k, v in b.items() if v is not None}


def PV(tid, ref, claim, els, status, code, msg, mode="exact", conflict="", top=None, note=""):
    def body(ctx):
        tp = top(ctx) if callable(top) else (top or {})
        return pbody(*els, **tp)
    E(tid, ref, claim, "POST", "/messages/push", status, code, msg, mode=mode, body=body, writes="guard", conflict=conflict, note=note)


def PA(tid, ref, claim, els, conflict="", top=None, note=""):
    """Thăm dò 'được chấp nhận': [phần tử cần thử…, phần tử chặn] → lỗi phải nằm ở phần tử chặn (không gửi gì)."""
    def fn(ctx, t):
        ctx.need("sentinel")
        tp = top(ctx) if callable(top) else (top or {})
        b = pbody(*els, **tp)
        r = ctx.post("/messages/push", b)
        exp = "messages[%d] %s" % (len(els), S_ERR)
        return judge(match(r, 422, "validation_error", exp), describe("POST", "/messages/push", body=b),
                     "422 '%s' → các phần tử trước qua hết bước kiểm tra (không gửi vì phần tử chặn lỗi)" % exp, r.short(), note)
    T(tid, ref, claim, "guard", conflict)(fn)


@T("PV-00", "L1366 · L1409", "(chốt chặn an toàn — VN L987, JP không nói) Push có lỗi ở phần tử sau thì không gửi phần tử nào: [text <mark>, phần tử chặn] → 422 messages[1], text không xuất hiện trong lịch sử",
   writes="guard")
def _pv00(ctx, t):
    ctx.need_msgs(1)
    mark = ctx.mark + "-ATOM"
    since = ctx.since()
    b = {"friend_id": FR, "messages": [{"type": "text", "text": mark}, SENTINEL_MSG]}
    r = ctx.post("/messages/push", b)
    time.sleep(8)
    found = ctx.wait_msgs(lambda m: m.get("data") == mark, since, timeout=10)
    if found:
        ctx.add_sent(len(found), "PV-00: push không all-or-nothing")
    idx1 = r.status == 422 and (r.msg or "").startswith("messages[1]")
    ctx.sentinel_ok = bool(idx1 and not found)
    return judge(match(r, 422, "validation_error", "messages[1] " + S_ERR) and not found, describe("POST", "/messages/push", body=b),
                 "422 'messages[1] %s' + không có text trong lịch sử" % S_ERR, "%s · text trong lịch sử: %d" % (r.short(), len(found)),
                 "sentinel_ok=%s → các test PA-* %s" % (ctx.sentinel_ok, "được chạy" if ctx.sentinel_ok else "SKIP"))


PV("PV-01", "L1415", "friend_id thiếu → 400 'friend_id is required.'", [], 400, "invalid_request", "friend_id is required.", top={"friend_id": None})
PV("PV-02", "L1415", "id_type sai giá trị → 422 'id_type must be one of lmessage_friend_id|line_friend_id, got: line_user_id'", [],
   422, "validation_error", "id_type must be one of lmessage_friend_id|line_friend_id, got: line_user_id", top={"id_type": "line_user_id"})
PV("PV-03", "L1391 · L1415", "id_type phân biệt hoa/thường (大文字・小文字を区別します): 'LINE_FRIEND_ID' → 422 '… got: LINE_FRIEND_ID'", [],
   422, "validation_error", "id_type must be one of lmessage_friend_id|line_friend_id, got: LINE_FRIEND_ID",
   top=lambda ctx: {"friend_id": ctx.c.fr_line_id or FAKE_LINE_ID, "id_type": "LINE_FRIEND_ID"})
PV("PV-04", "L1415 · L732", "friend_id dạng U… nhưng không có id_type=line_friend_id → 422 'friend_id must be a numeric lmessage_friend_id.'", [],
   422, "validation_error", "friend_id must be a numeric lmessage_friend_id.", top=lambda ctx: {"friend_id": ctx.c.fr_line_id or FAKE_LINE_ID})
PV("PV-05", "L1415", "friend không tồn tại → 404 'friend not found: <id>'", [], 404, "not_found", "friend not found: %d" % (FAKE + 1), top={"friend_id": FAKE + 1})
PV("PV-06", "L1415", "line_friend_id không tồn tại → 404 'friend not found, line_friend_id: <U…>'", [], 404, "not_found",
   "friend not found, line_friend_id: %s" % FAKE_LINE_ID, top={"friend_id": FAKE_LINE_ID, "id_type": "line_friend_id"})
E("PV-07", "L1415", "messages thiếu → 400 'messages is required.'", "POST", "/messages/push", 400, "invalid_request", "messages is required.",
  body={"friend_id": FR}, writes="guard")
E("PV-08", "L1415", "messages = [] → 422 'messages must be a non-empty array.'", "POST", "/messages/push", 422, "validation_error",
  "messages must be a non-empty array.", body={"friend_id": FR, "messages": []}, writes="guard")
E("PV-09", "L1415 · L1373 · L2392", "6 message object → 422 'messages exceeds max 5 per request.'", "POST", "/messages/push", 422, "validation_error",
  "messages exceeds max 5 per request.", body={"friend_id": FR, "messages": [SENTINEL_MSG] * 6}, writes="guard")
PV("PV-10", "L1415", "Phần tử null → 400 'messages[0].type is required.'", [None], 400, "invalid_request", "messages[0].type is required.")
PV("PV-11", "L1415", "Thiếu type → 400 'messages[0].type is required.'", [{"text": "x"}], 400, "invalid_request", "messages[0].type is required.")
PV("PV-12", "L1415 · L1366", "type không hỗ trợ (sticker) → 422 'messages[0].type must be one of text|image|video|audio, got: sticker'",
   [{"type": "sticker", "packageId": "446", "stickerId": "1988"}], 422, "validation_error", "messages[0].type must be one of text|image|video|audio, got: sticker")
PV("PV-13", "L1416 · L1394", "text thiếu → 422 'messages[0] text requires non-blank text.'", [{"type": "text"}], 422, "validation_error", "messages[0] text requires non-blank text.")
PV("PV-14", "L1416 · L1394", "text rỗng → 422 'messages[0] text requires non-blank text.'", [{"type": "text", "text": ""}], 422, "validation_error", "messages[0] text requires non-blank text.")
PV("PV-15", "L1416 · L1394", "text chỉ khoảng trắng (空白のみは不可) → 422 'messages[0] text requires non-blank text.'", [{"type": "text", "text": "   \n\t "}],
   422, "validation_error", "messages[0] text requires non-blank text.")
PV("PV-16", "L1416 · L1374 · L2393", "text 5.001 ký tự → 422 'messages[0] text exceeds 5000 chars.'", [{"type": "text", "text": "a" * 5001}],
   422, "validation_error", "messages[0] text exceeds 5000 chars.")
PV("PV-17", "L1394", "Đếm theo UTF-16: 4.999 'a' + 1 emoji (2 code unit) = 5.001 → 422 'messages[0] text exceeds 5000 chars.'",
   [{"type": "text", "text": "a" * 4999 + "\U0001F600"}], 422, "validation_error", "messages[0] text exceeds 5000 chars.")
PV("PV-18", "L1384 · L1394", "Giới hạn 5.000 tính TRƯỚC khi thay token: 4.995 'a' + '{name}' (= 5.001) → 422 'messages[0] text exceeds 5000 chars.'",
   [{"type": "text", "text": "a" * 4995 + "{name}"}], 422, "validation_error", "messages[0] text exceeds 5000 chars.")
PV("PV-19", "L1416 · L623", "text kèm preview_url → 422 'messages[0] preview_url is only allowed for image/video messages.'",
   [{"type": "text", "text": "x", "preview_url": MEDIA["preview"]}], 422, "validation_error", "messages[0] preview_url is only allowed for image/video messages.")
PV("PV-20", "L1416 · L623", "audio kèm preview_url → 422 'messages[0] preview_url is only allowed for image/video messages.'",
   [{"type": "audio", "url": MEDIA["audio"], "duration": 1000, "preview_url": MEDIA["preview"]}], 422, "validation_error",
   "messages[0] preview_url is only allowed for image/video messages.")
PV("PV-21", "L1416 · L1397", "audio thiếu duration → 422 'messages[0] audio requires duration (milliseconds).'",
   [{"type": "audio", "url": MEDIA["audio"]}], 422, "validation_error", "messages[0] audio requires duration (milliseconds).")
PV("PV-22", "L1416 · L1397", "duration = 0 → 422 'messages[0] duration must be a positive integer (milliseconds).'",
   [{"type": "audio", "url": MEDIA["audio"], "duration": 0}], 422, "validation_error", "messages[0] duration must be a positive integer (milliseconds).")
PV("PV-23", "L1416 · L1397", "duration = -1 → 422 'messages[0] duration must be a positive integer (milliseconds).'",
   [{"type": "audio", "url": MEDIA["audio"], "duration": -1}], 422, "validation_error", "messages[0] duration must be a positive integer (milliseconds).")
PV("PV-24", "L1397 · L732", "duration = 1.5 (không phải số nguyên; 正の整数) → 422 'messages[0] duration must be a positive integer (milliseconds).' (F-17 ngày 22/11: được chấp nhận)",
   [{"type": "audio", "url": MEDIA["audio"], "duration": 1.5}], 422, "validation_error", "messages[0] duration must be a positive integer (milliseconds).")


@T("PV-25", "L1397 · L741", "(thăm dò) duration = \"60000\" (chuỗi) — JP: integer; sai kiểu field → 400 'Request body is invalid…'?", writes="guard")
def _pv25(ctx, t):
    b = pbody({"type": "audio", "url": MEDIA["audio"], "duration": "60000"})
    r = ctx.post("/messages/push", b)
    return R("INFO", describe("POST", "/messages/push", body=b), "400 sai kiểu (L741) hoặc chấp nhận", r.short(),
             "422 ở phần tử chặn messages[1] = chuỗi số được chấp nhận")


PV("PV-26", "L1416 · L1395", "image url ftp:// → 422 'messages[0] image requires a valid http(s) url.'",
   [{"type": "image", "url": "ftp://example.com/a.jpg"}], 422, "validation_error", "messages[0] image requires a valid http(s) url.")
PV("PV-27", "L1416 · L732", "image thiếu url → 422 'messages[0] image requires a valid http(s) url.'",
   [{"type": "image"}], 422, "validation_error", "messages[0] image requires a valid http(s) url.")
PV("PV-28", "L1416", "video url ftp:// → 422 'messages[0] video requires a valid http(s) url.' (mẫu message của image áp cho video)",
   [{"type": "video", "url": "ftp://example.com/a.mp4"}], 422, "validation_error", "messages[0] video requires a valid http(s) url.")
PV("PV-29", "L1416 · L1375 · L2394", "url 2.001 ký tự → 422 'messages[0] url exceeds 2000 chars.'",
   [{"type": "image", "url": ("https://httpbin.org/image/jpeg?x=" + "a" * 2001)[:2001]}], 422, "validation_error", "messages[0] url exceeds 2000 chars.")
PV("PV-30", "L1416", "url không có host ('https://') → 422 'messages[0] media url is not a valid URL.' / '… has no host.'",
   [{"type": "image", "url": "https://"}], 422, "validation_error", r"^messages\[0\] media url (is not a valid URL\.|has no host\.)$", mode="regex")
PV("PV-31", "L1416", "url sai định dạng (có khoảng trắng) → 422 'messages[0] media url is not a valid URL.' / '… has no host.'",
   [{"type": "image", "url": "https://exa mple.com/a b.jpg"}], 422, "validation_error", r"^messages\[0\] media url (is not a valid URL\.|has no host\.)$", mode="regex")
PV("PV-32", "L1416", "Host không phân giải DNS → 422 'messages[0] media url host cannot be resolved: cdn.example.invalid'",
   [{"type": "image", "url": "https://cdn.example.invalid/a.jpg"}], 422, "validation_error", "messages[0] media url host cannot be resolved: cdn.example.invalid")
for _j, _u in enumerate(["http://localhost/a.jpg", "http://127.0.0.1/a.jpg", "http://10.0.0.1/a.jpg", "http://172.16.0.1/a.jpg",
                         "http://192.168.1.1/a.jpg", "http://169.254.169.254/latest/meta-data/", "http://[::1]/a.jpg"]):
    PV("PV-33%s" % "abcdefg"[_j], "L1416", "Địa chỉ không công khai %s → 422 'messages[0] media url must be a public URL (internal address rejected).'" % _u,
       [{"type": "image", "url": _u}], 422, "validation_error", "messages[0] media url must be a public URL (internal address rejected).")
PV("PV-34", "L1416", "Không kết nối được trong 5 giây (httpbin /delay/10) → 422 'messages[0] media url is not reachable: …'",
   [{"type": "image", "url": MEDIA["delay"]}], 422, "validation_error", "messages[0] media url is not reachable:", mode="prefix")
PV("PV-35", "L1416", "HTTP 404 → 422 'messages[0] media url returned HTTP 404.'", [{"type": "image", "url": MEDIA["s404"]}],
   422, "validation_error", "messages[0] media url returned HTTP 404.")
PV("PV-36", "L1416", "Storage từ chối HEAD (405) → 422 'messages[0] media url returned HTTP 405.'", [{"type": "image", "url": MEDIA["s405"]}],
   422, "validation_error", "messages[0] media url returned HTTP 405.")
PV("PV-37", "L1416 · L1376", "Ảnh GIF → 422 nguyên văn 'messages[0] unsupported media Content-Type 'image/gif' for type=image. Allowed: [image/jpeg, image/jpg, image/png].' (F-19: server liệt kê khác thứ tự)",
   [{"type": "image", "url": MEDIA["gif"]}], 422, "validation_error",
   "messages[0] unsupported media Content-Type 'image/gif' for type=image. Allowed: [image/jpeg, image/jpg, image/png].")
PV("PV-38", "L1416 · L1376", "Ảnh WebP → 422 'messages[0] unsupported media Content-Type 'image/webp' for type=image. …'",
   [{"type": "image", "url": MEDIA["webp"]}], 422, "validation_error", r"^messages\[0\] unsupported media Content-Type 'image/webp' for type=image\.", mode="regex")
PV("PV-39", "L1416 · L1376 · L2395", "Ảnh > 10 MB → 422 'messages[0] image exceeds max size 10MB (Content-Length=<n>).'",
   [{"type": "image", "url": MEDIA["big_jpeg"]}], 422, "validation_error", r"^messages\[0\] image exceeds max size 10MB \(Content-Length=\d+\)\.$", mode="regex")
PV("PV-40", "L1366 · L1378", "video với URL ảnh JPEG (chỉ MP4) → 422 'messages[0] unsupported media Content-Type 'image/jpeg' for type=video. …'",
   [{"type": "video", "url": MEDIA["preview"], "preview_url": MEDIA["preview"]}], 422, "validation_error",
   r"^messages\[0\] unsupported media Content-Type 'image/jpeg' for type=video\.", mode="regex")
PV("PV-41", "L1379", "audio với URL ảnh JPEG (chỉ M4A/MP3) → 422 'messages[0] unsupported media Content-Type 'image/jpeg' for type=audio. …'",
   [{"type": "audio", "url": MEDIA["preview"], "duration": 1000}], 422, "validation_error",
   r"^messages\[0\] unsupported media Content-Type 'image/jpeg' for type=audio\.", mode="regex")
PV("PV-42", "L1416 · L1375 · L1396", "preview_url http:// → 422 'messages[0] preview_url must be a valid https url.'",
   [{"type": "image", "url": MEDIA["image"], "preview_url": MEDIA["http_image"]}], 422, "validation_error", "messages[0] preview_url must be a valid https url.")
PV("PV-43", "L1416", "preview_url 2.001 ký tự → 422 'messages[0] preview_url exceeds 2000 chars.'",
   [{"type": "image", "url": MEDIA["image"], "preview_url": (MEDIA["preview"] + "?x=" + "a" * 2001)[:2001]}], 422, "validation_error",
   "messages[0] preview_url exceeds 2000 chars.")
PV("PV-44", "L1416 · L1396", "preview_url trả 302 (redirect không được phép) → 422 'messages[0] preview_url returned HTTP 302 (redirects are not allowed for preview_url).'",
   [{"type": "image", "url": MEDIA["image"], "preview_url": "https://httpbin.org/redirect-to?url=" + urllib.parse.quote(MEDIA["preview"], safe="")}],
   422, "validation_error", "messages[0] preview_url returned HTTP 302 (redirects are not allowed for preview_url).")
PV("PV-45", "L1416", "preview_url WebP → 422 'messages[0] preview_url must be JPEG/PNG, got Content-Type 'image/webp'.'",
   [{"type": "image", "url": MEDIA["image"], "preview_url": MEDIA["webp"]}], 422, "validation_error",
   "messages[0] preview_url must be JPEG/PNG, got Content-Type 'image/webp'.")
PV("PV-46", "L1416 · L1377", "preview_url > 1 MB → 422 'messages[0] preview_url exceeds max size 1MB (Content-Length=<n>).'",
   [{"type": "image", "url": MEDIA["image"], "preview_url": MEDIA["big_preview"]}], 422, "validation_error",
   r"^messages\[0\] preview_url exceeds max size 1MB \(Content-Length=\d+\)\.$", mode="regex")
PV("PV-47", "L1416", "preview_url trả 404 (ステータスが300以上) → 422 'messages[0] preview_url returned HTTP 404…'",
   [{"type": "image", "url": MEDIA["image"], "preview_url": MEDIA["s404"]}], 422, "validation_error", r"^messages\[0\] preview_url returned HTTP 404", mode="regex")
PV("PV-48", "L1416", "(thăm dò) preview_url host không phân giải → 422 (message không có trong bảng JP)",
   [{"type": "image", "url": MEDIA["image"], "preview_url": "https://cdn.example.invalid/a.jpg"}], 422, "validation_error",
   r"^messages\[0\] preview_url", mode="regex", note="JP chỉ liệt kê lỗi DNS cho url")
PV("PV-49", "L1416", "(thăm dò) preview_url địa chỉ nội bộ → 422 (message không có trong bảng JP)",
   [{"type": "image", "url": MEDIA["image"], "preview_url": "https://127.0.0.1/a.jpg"}], 422, "validation_error", r"^messages\[0\] preview_url", mode="regex")

PA("PA-01", "L1375 · L1395 ↔ L2394", "(JI-3) url http:// được bước kiểm tra chấp nhận (APIの検証では http:// も受け付けます) — §8.2 L2394 lại ghi 「HTTPS（TLS 1.2以上）」",
   [{"type": "image", "url": MEDIA["http_image"]}], conflict="JI-3", note="PASS = §5 đúng; §8.2 L2394 cần ghi 'url: http:// vẫn nhận'")
PA("PA-02", "L1416", "(F-09) url redirect sang host khác được theo (リダイレクトは追従): httpbin → p.lmes.jp", [{"type": "image", "url": MEDIA["redirect_cross"]}],
   note="22/11: 422 'media url returned HTTP 403'")
PA("PA-03", "L1416", "url redirect cùng host được theo: httpbin → httpbin/image/jpeg", [{"type": "image", "url": MEDIA["redirect_same"]}])
PA("PA-04", "L1379 · L1395 · L2396", "(JS-8) audio MP3 được nhận (M4A／MP3)", [{"type": "audio", "url": MEDIA["mp3"], "duration": 2000}], conflict="JS-8")
PA("PA-05", "L1379 · L1395", "audio M4A + duration được nhận", [{"type": "audio", "url": MEDIA["audio"], "duration": 60000}])
PA("PA-06", "L1378 · L1396", "video MP4 + preview_url JPEG được nhận", [{"type": "video", "url": MEDIA["video"], "preview_url": MEDIA["preview"]}])
PA("PA-07", "L1396", "image không preview_url được nhận (dùng url làm preview)", [{"type": "image", "url": MEDIA["image"]}])
PA("PA-08", "L623 · L1397", "image kèm duration: duration bị bỏ qua, không lỗi", [{"type": "image", "url": MEDIA["image"], "duration": 1000}])
PA("PA-09", "L1374 · L1394", "text đúng 5.000 ký tự được nhận", [{"type": "text", "text": "a" * 5000}])
PA("PA-10", "L1384 · L1394", "text 4.994 'a' + '{name}' (= 5.000 trước khi thay) được nhận", [{"type": "text", "text": "a" * 4994 + "{name}"}])
PA("PA-11", "L1393", "type không phân biệt hoa/thường ('TEXT', 'Image')", [{"type": "TEXT", "text": "x"}, {"type": "Image", "url": MEDIA["image"]}])
PA("PA-12", "L1390", "friend_id dạng chuỗi số \"59907930\" được nhận", [{"type": "text", "text": "x"}], top={"friend_id": str(FR)})
PA("PA-13", "L1390 · L1391 · L1497 · L537", "(JV-7) friend_id = LINE ID (U…) + id_type=line_friend_id được nhận ở /messages/push",
   [{"type": "text", "text": "x"}], top=lambda ctx: {"friend_id": ctx.c.fr_line_id or FAKE_LINE_ID, "id_type": "line_friend_id"}, conflict="JV-7")
PA("PA-14", "L623", "Field không định nghĩa (top-level 'foo', trong phần tử 'bar') bị bỏ qua", [{"type": "text", "text": "x", "bar": 1}], top={"foo": 1})
PA("PA-15", "L1391", "id_type=lmessage_friend_id tường minh được nhận", [{"type": "text", "text": "x"}], top={"id_type": "lmessage_friend_id"})

UNV("PV-U01", "L1378 · L1379 · L2396", "video / audio tối đa 200 MB", "Không có file công khai > 200 MB đúng định dạng", "Tự host file MP4 / M4A 201 MB")
UNV("PV-U02", "L1416", "url không có Content-Length → GET đếm byte; presigned URL S3 (HEAD 403) → 422 HTTP 403", "Không có host phù hợp", "Tự dựng host không trả Content-Length / presigned S3")
UNV("PV-U03", "L1416", "preview_url không có Content-Type → xét đuôi .jpg/.jpeg/.png", "Không có host phù hợp", "Tự dựng host")
UNV("PV-U04", "L1362 · L1375", "Phía LINE: hiển thị tên/icon LINE OA (không 送信者プロフィール); http:// / preview > 1 MB có thể không hiển thị", "Cần xem trên app LINE",
    "Xem tin đã gửi trên LINE của friend 59907930")
UNV("PV-U05", "L1415 · L721 · L1535", "403 quota_exceeded '月1000通の配信上限が超えました。' / 'LINEプランの配信上限に達しました。'", "Không làm hết hạn mức trên prd",
    "Bot gói free đã dùng 1.000 tin / LINE OA hết hạn mức", conflict="JV-9 · JS-14 · JS-15")
UNV("PV-U06", "L1415 · L1535", "422 'Bot plan expired (over 7 days). Sending is disabled.'", "Không có bot hết hạn > 7 ngày", "Bot test hết hạn hợp đồng > 7 ngày")
UNV("PV-U07", "L1415 · L1535", "422 do 配信システム từ chối (error.message = nội dung hệ thống gửi)", "Không biết input kích hoạt", "Hỏi Dev điều kiện")
UNV("PV-U08", "L1415 · L1535 · L1947", "Friend đã chặn LINE OA (block_status=blocked) → 422 'ブロックしていますので送信できません。'", "Chỉ được gửi tới friend 59907930 (không chặn OA)",
    "Friend test tự chặn LINE OA rồi gọi push")

# ============================================================================
# TV — §5.2 POST /messages/template: lỗi + thăm dò (không gửi)
# ============================================================================
group("TV", "§5.2 テンプレートメッセージの送信 — lỗi (luôn kèm template chặn ID giả ở cuối → không gửi)")
T_ERR = "template_id not found: %d" % SENTINEL_TPL["template_id"]


def tbody(*els, **top):
    b = {"friend_id": FR, "templates": list(els) + [SENTINEL_TPL]}
    b.update(top)
    return {k: v for k, v in b.items() if v is not None}


def TVE(tid, ref, claim, els, status, code, msg, mode="exact", top=None, note="", conflict="", need=None):
    def body(ctx):
        tp = top(ctx) if callable(top) else (top or {})
        return tbody(*els, **tp)
    E(tid, ref, claim, "POST", "/messages/template", status, code, msg, mode=mode, body=body, writes="guard", note=note, conflict=conflict, need=need)


def TA(tid, ref, claim, els, top=None, note="", conflict="", need=None):
    def fn(ctx, t):
        ctx.need(["tpl_sentinel"] + (need or []))
        tp = top(ctx) if callable(top) else (top or {})
        b = tbody(*els, **tp)
        r = ctx.post("/messages/template", b)
        exp = "templates[%d] %s" % (len(els), T_ERR)
        return judge(match(r, 404, "not_found", exp), describe("POST", "/messages/template", body=b),
                     "404 '%s' → các template trước qua hết bước kiểm tra (không gửi)" % exp, r.short(), note)
    T(tid, ref, claim, "guard", conflict)(fn)


@T("TV-00", "L1517 · L1529", "(chốt chặn an toàn — VN L1095, JP chỉ nói cho edited_content) Có template lỗi thì không gửi template nào: [template text, template ID giả] → 404 templates[1], không có tin mới",
   writes="guard")
def _tv00(ctx, t):
    ctx.need(["tpl:TEXT"])
    ctx.need_msgs(1)
    since = ctx.since()
    b = {"friend_id": FR, "templates": [{"template_id": TPL_TEXT}, SENTINEL_TPL]}
    r = ctx.post("/messages/template", b)
    time.sleep(8)
    found = ctx.wait_msgs(lambda m: m.get("sender") == "LINE_OA" and m.get("message_type") == "template", since, timeout=10)
    if found:
        ctx.add_sent(len(found), "TV-00: template không all-or-nothing")
    ctx.tpl_sentinel_ok = bool(r.status == 404 and (r.msg or "").startswith("templates[1]") and not found)
    return judge(match(r, 404, "not_found", "templates[1] " + T_ERR) and not found, describe("POST", "/messages/template", body=b),
                 "404 'templates[1] %s' + không có tin template mới" % T_ERR, "%s · tin mới: %d" % (r.short(), len(found)),
                 "tpl_sentinel_ok=%s" % ctx.tpl_sentinel_ok)


TVE("TV-01", "L1535 · L1415", "friend_id thiếu → 400 'friend_id is required.'", [], 400, "invalid_request", "friend_id is required.", top={"friend_id": None})
TVE("TV-02", "L1535 · L1415", "friend không tồn tại → 404 'friend not found: <id>'", [], 404, "not_found", "friend not found: %d" % (FAKE + 1), top={"friend_id": FAKE + 1})
TVE("TV-03", "L1535 · L1514", "id_type sai → 422 'id_type must be one of lmessage_friend_id|line_friend_id, got: line_user_id'", [],
    422, "validation_error", "id_type must be one of lmessage_friend_id|line_friend_id, got: line_user_id", top={"id_type": "line_user_id"})
E("TV-04", "L1535", "templates thiếu → 400 'templates is required.'", "POST", "/messages/template", 400, "invalid_request", "templates is required.",
  body={"friend_id": FR}, writes="guard")
E("TV-05", "L1535", "templates = [] → 422 'templates must be a non-empty array.'", "POST", "/messages/template", 422, "validation_error",
  "templates must be a non-empty array.", body={"friend_id": FR, "templates": []}, writes="guard")
E("TV-06", "L1515 · L1535 · L2397", "6 template → 422 'templates exceeds max 5 per request.'", "POST", "/messages/template", 422, "validation_error",
  "templates exceeds max 5 per request.", body={"friend_id": FR, "templates": [SENTINEL_TPL] * 6}, writes="guard")
TVE("TV-07", "L1535", "Phần tử {} (thiếu template_id) → 400 'templates[0].template_id is required.'", [{}], 400, "invalid_request", "templates[0].template_id is required.")
TVE("TV-08", "L1535", "(thăm dò) phần tử null → 400 'templates[0].template_id is required.' (JP không nêu riêng)", [None], 400, "invalid_request",
    "templates[0].template_id is required.")
TVE("TV-09", "L1535", "template_id không tồn tại → 404 'templates[0] template_id not found: <id>'", [{"template_id": FAKE + 1}], 404, "not_found",
    "templates[0] template_id not found: %d" % (FAKE + 1))
TVE("TV-10", "L1535 · L1243", "template con trong グループテンプレート → 404 'templates[0] template_id not found: 16976069'", [{"template_id": TPL_GRP_CHILDREN[0]}],
    404, "not_found", "templates[0] template_id not found: %d" % TPL_GRP_CHILDREN[0], need="tpl:GRP")
TVE("TV-11", "L1517 · L1535", "edited_content cho template ảnh → 422 'templates[0] edited_content is only allowed for text templates, template 16323723 has type: …'",
    [{"template_id": TPL_IMAGE, "edited_content": "APIVJP"}], 422, "validation_error",
    r"^templates\[0\] edited_content is only allowed for text templates, template %d has type: \S+" % TPL_IMAGE, mode="regex", need="tpl:IMAGE")
TVE("TV-12", "L1517 · L1535", "edited_content cho template nhóm → 422 '… template 16976065 has type: …'", [{"template_id": TPL_GRP, "edited_content": "APIVJP"}],
    422, "validation_error", r"^templates\[0\] edited_content is only allowed for text templates, template %d has type: \S+" % TPL_GRP, mode="regex", need="tpl:GRP")
TVE("TV-13", "L1535", "Template nhóm không có template con gửi được → 422 'templates[0] template 16976067 has no sendable message.'",
    [{"template_id": TPL_EMPTY}], 422, "validation_error", "templates[0] template %d has no sendable message." % TPL_EMPTY, need="tpl:EMPTY")


@T("TV-14", "L1517", "edited_content cho template không phải text → 422 và 「何も送信されません」: [template text, nhóm + edited_content] → 422 templates[1], template text không được gửi",
   writes="guard")
def _tv14(ctx, t):
    ctx.need(["tpl:TEXT", "tpl:GRP"])
    ctx.need_msgs(3)
    since = ctx.since()
    b = {"friend_id": FR, "templates": [{"template_id": TPL_TEXT}, {"template_id": TPL_GRP, "edited_content": "APIVJP"}]}
    r = ctx.post("/messages/template", b)
    time.sleep(8)
    found = ctx.wait_msgs(lambda m: m.get("sender") == "LINE_OA" and m.get("message_type") == "template", since, timeout=10)
    if found:
        ctx.add_sent(len(found), "TV-14")
    ok = r.status == 422 and (r.msg or "").startswith("templates[1] edited_content is only allowed for text templates") and not found
    return judge(ok, describe("POST", "/messages/template", body=b), "422 templates[1] edited_content… + không có tin mới",
                 "%s · tin mới: %d" % (r.short(), len(found)))


@T("TV-15", "L1516", "(thăm dò) template_id dạng chuỗi 'abc' — JP: integer", writes="guard")
def _tv15(ctx, t):
    b = tbody({"template_id": "abc"})
    r = ctx.post("/messages/template", b)
    return R("INFO", describe("POST", "/messages/template", body=b), "400 sai kiểu (L741) hoặc 404", r.short())


TA("TA-01", "L1517", "edited_content > 5.000 ký tự KHÔNG bị API kiểm độ dài (APIでは長さを検証しない)", [{"template_id": TPL_TEXT, "edited_content": "a" * 5001}], need=["tpl:TEXT"])
TA("TA-02", "L1517", "edited_content = \"\" được nhận (空文字列の場合は置き換えません)", [{"template_id": TPL_TEXT, "edited_content": ""}], need=["tpl:TEXT"])
TA("TA-03", "L1514 · L537", "(JV-7) id_type=line_friend_id + LINE ID của 59907930 được nhận ở /messages/template", [{"template_id": TPL_TEXT}],
   top=lambda ctx: {"friend_id": ctx.c.fr_line_id or FAKE_LINE_ID, "id_type": "line_friend_id"}, conflict="JV-7", need=["tpl:TEXT"])
TA("TA-04", "L1503", "Template nhóm có template con gửi được → qua bước kiểm tra", [{"template_id": TPL_GRP}], need=["tpl:GRP"])
TA("TA-05", "L1503", "Template ảnh (không edited_content) → qua bước kiểm tra", [{"template_id": TPL_IMAGE}], need=["tpl:IMAGE"])

UNV("TV-U01", "L1503", "Nút trong template giữ action đã cấu hình; bấm trên LINE chạy như gửi từ màn quản trị", "Cần bấm nút trên app LINE", "Gửi template nút tới friend test rồi bấm")
UNV("TV-U02", "L1535", "Template đơn rỗng: không bị chặn lúc nhận request, 200 rồi lỗi gửi", "Không tạo được template đơn rỗng trong phạm vi test", "Tạo template text rỗng trên web")

# ============================================================================
# DV — §6.1 POST /do_action: lỗi (luôn kèm action chặn → không thực thi gì)
# ============================================================================
group("DV", "§6.1 友だち一括アクション — lỗi request / từng loại action (kèm action chặn tag_ids=[] ở cuối → không thực thi)")
A_ERR = "tag requires non-empty tag_ids."


def dbody(*acts, ids=None):
    return {"lmessage_friend_ids": [FR] if ids is None else ids, "actions": list(acts) + [SENTINEL_ACT]}


def DVE(tid, ref, claim, acts, status, code, msg, mode="exact", need=None, note="", conflict=""):
    E(tid, ref, claim, "POST", "/do_action", status, code, msg, mode=mode, body=dbody(*acts), writes="guard", need=need, note=note, conflict=conflict)


def DA(tid, ref, claim, acts, conflict="", note="", need=None, ids=None):
    def fn(ctx, t):
        if need:
            ctx.need(need)
        a = [x(ctx) if callable(x) else x for x in acts]
        b = dbody(*a, ids=ids)
        r = ctx.post("/do_action", b)
        exp = "actions[%d] %s" % (len(a), A_ERR)
        return judge(match(r, 422, "validation_error", exp), describe("POST", "/do_action", body=b),
                     "422 '%s' → các action trước qua hết bước kiểm tra (không thực thi vì action chặn lỗi)" % exp, r.short(), note)
    T(tid, ref, claim, "guard", conflict)(fn)


E("DV-01", "L1980", "lmessage_friend_ids thiếu → 400 'lmessage_friend_ids is required.'", "POST", "/do_action", 400, "invalid_request",
  "lmessage_friend_ids is required.", body={"actions": [SENTINEL_ACT]})
E("DV-02", "L1980", "lmessage_friend_ids = [] → 422 'lmessage_friend_ids must be a non-empty array.'", "POST", "/do_action", 422, "validation_error",
  "lmessage_friend_ids must be a non-empty array.", body={"lmessage_friend_ids": [], "actions": [SENTINEL_ACT]})
E("DV-03", "L1953 · L1980 · L2400", "101 friend khác nhau (59907930 + 100 ID giả) → 422 'lmessage_friend_ids exceeds max 100 per request.'",
  "POST", "/do_action", 422, "validation_error", "lmessage_friend_ids exceeds max 100 per request.",
  body={"lmessage_friend_ids": [FR] + [FAKE + 100 + i for i in range(100)], "actions": [SENTINEL_ACT]}, writes="guard")
E("DV-04", "L1945 · L1980", "Mọi friend đều không thuộc LOA → 404 'lmessage_friend_ids not found: [<id1>, <id2>]'", "POST", "/do_action", 404, "not_found",
  "lmessage_friend_ids not found: [%d, %d]" % (FAKE + 1, FAKE + 2), body={"lmessage_friend_ids": [FAKE + 1, FAKE + 2], "actions": [FAV_ADD]})
E("DV-05", "L1980", "actions thiếu → 400 'actions is required.'", "POST", "/do_action", 400, "invalid_request", "actions is required.",
  body={"lmessage_friend_ids": [FR]})
E("DV-06", "L1980", "actions = [] → 422 'actions must be a non-empty array.'", "POST", "/do_action", 422, "validation_error",
  "actions must be a non-empty array.", body={"lmessage_friend_ids": [FR], "actions": []})
E("DV-07", "L1954 · L1980 · L2401", "11 action → 422 'actions exceeds max 10 per request.'", "POST", "/do_action", 422, "validation_error",
  "actions exceeds max 10 per request.", body={"lmessage_friend_ids": [FR], "actions": [SENTINEL_ACT] * 11}, writes="guard")
DVE("DV-08", "L1980", "Phần tử null → 400 'actions[0].type is required.'", [None], 400, "invalid_request", "actions[0].type is required.")
DVE("DV-09", "L1980", "Thiếu type → 400 'actions[0].type is required.'", [{"action": "add"}], 400, "invalid_request", "actions[0].type is required.")
DVE("DV-10", "L1980 · L1955", "type sai 'tags' → 422 'actions[0] unknown type 'tags'. Valid: tag|friend_info|scenario|handling_status|block|favorite|confirm_status.'",
    [{"type": "tags", "action": "add", "tag_ids": [FIX_TAGS["A"]]}], 422, "validation_error",
    "actions[0] unknown type 'tags'. Valid: tag|friend_info|scenario|handling_status|block|favorite|confirm_status.")
DVE("DV-11", "L1980", "tag thiếu action → 422 'actions[0] invalid action for type 'tag'. Allowed: add|remove.'", [{"type": "tag", "tag_ids": [FIX_TAGS["A"]]}],
    422, "validation_error", "actions[0] invalid action for type 'tag'. Allowed: add|remove.")
DVE("DV-12", "L1980 · L2094", "tag action 'attach' → 422 'actions[0] invalid action for type 'tag'. Allowed: add|remove.'",
    [{"type": "tag", "action": "attach", "tag_ids": [FIX_TAGS["A"]]}], 422, "validation_error", "actions[0] invalid action for type 'tag'. Allowed: add|remove.")
DVE("DV-T1", "L2107 · L1957", "tag thiếu tag_ids → 422 'actions[0] tag requires non-empty tag_ids.'", [{"type": "tag", "action": "add"}],
    422, "validation_error", "actions[0] tag requires non-empty tag_ids.")
DVE("DV-T2", "L2107", "tag tag_ids = [] → 422 'actions[0] tag requires non-empty tag_ids.'", [{"type": "tag", "action": "remove", "tag_ids": []}],
    422, "validation_error", "actions[0] tag requires non-empty tag_ids.")
DVE("DV-T3", "L2107", "tag không tồn tại → 404 'actions[0] tag_ids not found: [<id>]'", [{"type": "tag", "action": "add", "tag_ids": [FAKE + 1]}],
    404, "not_found", "actions[0] tag_ids not found: [%d]" % (FAKE + 1))


@T("DV-T4", "L1957 · L2107 · L1945", "tag_ids phải tồn tại hết: [tag fixture A, ID giả] → 404 'actions[0] tag_ids not found: [<giả>]' và tag A KHÔNG được gắn", writes="guard")
def _dvt4(ctx, t):
    ctx.need("tag:A")
    before = FIX_TAGS["A"] in ctx.fr_tags()
    b = dbody({"type": "tag", "action": "add", "tag_ids": [FIX_TAGS["A"], FAKE + 1]})
    r = ctx.post("/do_action", b)
    after = FIX_TAGS["A"] in ctx.fr_tags()
    ok = match(r, 404, "not_found", "actions[0] tag_ids not found: [%d]" % (FAKE + 1)) and before == after
    return judge(ok, describe("POST", "/do_action", body=b), "404 + trạng thái tag A không đổi", "%s · A trước=%s sau=%s" % (r.short(), before, after))


_FI = lambda **kw: dict({"type": "friend_info"}, **kw)
TXT, DATE, PT, SEL = FIX_FIELDS["TXT"], FIX_FIELDS["DATE"], FIX_FIELDS["PT"], FIX_FIELDS["SEL"]
for _tid, _ref, _claim, _act, _st, _code, _msg, _mode, _need in [
    ("DV-F01", "L2107", "friend_info thiếu field_id → 422 'actions[0] friend_info requires field_id.'", _FI(action="set", value="x"), 422, "validation_error",
     "actions[0] friend_info requires field_id.", "exact", None),
    ("DV-F02", "L2107", "field_id không tồn tại → 404 'actions[0] friend_info field_id not found: <id>'", _FI(action="set", field_id=FAKE + 1, value="x"),
     404, "not_found", "actions[0] friend_info field_id not found: %d" % (FAKE + 1), "exact", None),
    ("DV-F03", "L2107 · L2378", "-5 (không có trong bảng field chuẩn) → 404 'actions[0] friend_info field_id not found: -5'", _FI(action="set", field_id=-5, value="x"),
     404, "not_found", "actions[0] friend_info field_id not found: -5", "exact", None),
    ("DV-F04", "L2107", "-11 → 404 'actions[0] friend_info field_id not found: -11'", _FI(action="set", field_id=-11, value="x"),
     404, "not_found", "actions[0] friend_info field_id not found: -11", "exact", None),
    ("DV-F05", "L2107 · L1960", "SELECT set bằng value → 422 'actions[0] friend_info set on SELECT field requires option_id (value is not accepted).'",
     _FI(action="set", field_id=SEL, value="OptA"), 422, "validation_error",
     "actions[0] friend_info set on SELECT field requires option_id (value is not accepted).", "exact", "field:SEL"),
    ("DV-F06", "L2107 · L1960", "SELECT set không option_id, không value → 422 cùng message", _FI(action="set", field_id=SEL), 422, "validation_error",
     "actions[0] friend_info set on SELECT field requires option_id (value is not accepted).", "exact", "field:SEL"),
    ("DV-F07", "L2107", "option_id không thuộc field → 404 'actions[0] option_id not found in field 375325: 9'", _FI(action="set", field_id=SEL, option_id=9),
     404, "not_found", "actions[0] option_id not found in field %d: 9" % SEL, "exact", "field:SEL"),
    ("DV-F08", "L2107 · L1960", "-6 option_id 48 → 404 'actions[0] option_id not found in field -6: 48 … (valid: 1..47)'", _FI(action="set", field_id=-6, option_id=48),
     404, "not_found", r"^actions\[0\] option_id not found in field -6: 48.*1\.\.47", "regex", "builtin_neg"),
    ("DV-F09", "L2107 · L1960", "-6 option_id 0 → 404 '… (valid: 1..47)'", _FI(action="set", field_id=-6, option_id=0),
     404, "not_found", r"^actions\[0\] option_id not found in field -6: 0.*1\.\.47", "regex", "builtin_neg"),
    ("DV-F10", "L2107 · L1959", "TEXT set thiếu value → 422 'actions[0] friend_info set requires value.'", _FI(action="set", field_id=TXT), 422, "validation_error",
     "actions[0] friend_info set requires value.", "exact", "field:TXT"),
    ("DV-F11", "L2107", "TEXT set value \"\" → 422 'actions[0] friend_info set requires value.'", _FI(action="set", field_id=TXT, value=""), 422, "validation_error",
     "actions[0] friend_info set requires value.", "exact", "field:TXT"),
    ("DV-F12", "L1959 · L2107", "TEXT set value chỉ khoảng trắng (前後の空白は除去) → 422 'actions[0] friend_info set requires value.'",
     _FI(action="set", field_id=TXT, value="   "), 422, "validation_error", "actions[0] friend_info set requires value.", "exact", "field:TXT"),
    ("DV-F13", "L2107 · L1959", "DATE sai định dạng → 422 'actions[0] DATE field value must be in format YYYY-MM-DD, got: 2026/11/16'",
     _FI(action="set", field_id=DATE, value="2026/11/16"), 422, "validation_error", "actions[0] DATE field value must be in format YYYY-MM-DD, got: 2026/11/16", "exact", "field:DATE"),
    ("DV-F14", "L622 · L2107", "DATE ngày không tồn tại 2026-02-30 → 422 '… got: 2026-02-30'", _FI(action="set", field_id=DATE, value="2026-02-30"), 422, "validation_error",
     "actions[0] DATE field value must be in format YYYY-MM-DD, got: 2026-02-30", "exact", "field:DATE"),
    ("DV-F15", "L622 · L2107", "DATE 2025-02-29 (năm không nhuận) → 422", _FI(action="set", field_id=DATE, value="2025-02-29"), 422, "validation_error",
     "actions[0] DATE field value must be in format YYYY-MM-DD, got: 2025-02-29", "exact", "field:DATE"),
    ("DV-F16", "L622 · L2107", "DATE 2026-04-31 → 422", _FI(action="set", field_id=DATE, value="2026-04-31"), 422, "validation_error",
     "actions[0] DATE field value must be in format YYYY-MM-DD, got: 2026-04-31", "exact", "field:DATE"),
    ("DV-F17", "L2107 · L1959", "POINT set '1.5' (小数は不可) → 422 'actions[0] POINT field value must be an integer, got: 1.5'",
     _FI(action="set", field_id=PT, value="1.5"), 422, "validation_error", "actions[0] POINT field value must be an integer, got: 1.5", "exact", "field:PT"),
    ("DV-F18", "L2107", "POINT set 'abc' → 422 '… must be an integer, got: abc'", _FI(action="set", field_id=PT, value="abc"), 422, "validation_error",
     "actions[0] POINT field value must be an integer, got: abc", "exact", "field:PT"),
    ("DV-F19", "L2107 · L2104", "today trên POINT → 422 'actions[0] friend_info today only applies to DATE fields, field 375323 is not a DATE field.'",
     _FI(action="today", field_id=PT), 422, "validation_error", "actions[0] friend_info today only applies to DATE fields, field %d is not a DATE field." % PT, "exact", "field:PT"),
    ("DV-F20", "L2104", "today trên TEXT → 422 '… field 375319 is not a DATE field.'", _FI(action="today", field_id=TXT), 422, "validation_error",
     "actions[0] friend_info today only applies to DATE fields, field %d is not a DATE field." % TXT, "exact", "field:TXT"),
    ("DV-F21", "L2107 · L2104", "point_plus trên TEXT → 422 'actions[0] friend_info point_plus only applies to POINT fields, field 375319 is not a POINT field.'",
     _FI(action="point_plus", field_id=TXT, value="1"), 422, "validation_error",
     "actions[0] friend_info point_plus only applies to POINT fields, field %d is not a POINT field." % TXT, "exact", "field:TXT"),
    ("DV-F22", "L2104", "point_replace trên DATE → 422 '… point_replace only applies to POINT fields, field 375321 …'", _FI(action="point_replace", field_id=DATE, value="1"),
     422, "validation_error", "actions[0] friend_info point_replace only applies to POINT fields, field %d is not a POINT field." % DATE, "exact", "field:DATE"),
    ("DV-F23", "L2104", "point_minus trên SELECT → 422 '… point_minus only applies to POINT fields, field 375325 …'", _FI(action="point_minus", field_id=SEL, value="1"),
     422, "validation_error", "actions[0] friend_info point_minus only applies to POINT fields, field %d is not a POINT field." % SEL, "exact", "field:SEL"),
    ("DV-F24", "L2104", "point_clear trên TEXT → 422 '… point_clear only applies to POINT fields, field 375319 …'", _FI(action="point_clear", field_id=TXT),
     422, "validation_error", "actions[0] friend_info point_clear only applies to POINT fields, field %d is not a POINT field." % TXT, "exact", "field:TXT"),
    ("DV-F25", "L2107", "point_plus thiếu value → 422 'actions[0] friend_info point_plus requires value (number).'", _FI(action="point_plus", field_id=PT),
     422, "validation_error", "actions[0] friend_info point_plus requires value (number).", "exact", "field:PT"),
    ("DV-F26", "L2107", "point_plus 'ten' → 422 'actions[0] friend_info point_plus value must be an integer, got: ten'", _FI(action="point_plus", field_id=PT, value="ten"),
     422, "validation_error", "actions[0] friend_info point_plus value must be an integer, got: ten", "exact", "field:PT"),
    ("DV-F27", "L2107 · L1959", "point_plus '1.5' → 422 '… point_plus value must be an integer, got: 1.5'", _FI(action="point_plus", field_id=PT, value="1.5"),
     422, "validation_error", "actions[0] friend_info point_plus value must be an integer, got: 1.5", "exact", "field:PT"),
    ("DV-F28", "L2107", "point_minus thiếu value → 422 'actions[0] friend_info point_minus requires value (number).' (mẫu của point_plus)", _FI(action="point_minus", field_id=PT),
     422, "validation_error", "actions[0] friend_info point_minus requires value (number).", "exact", "field:PT"),
    ("DV-F29", "L2107 · L2095", "friend_info action sai 'add' → 422 'actions[0] invalid action for type 'friend_info'. Allowed: set|clear|today|point_replace|point_plus|point_minus|point_clear.'",
     _FI(action="add", field_id=TXT), 422, "validation_error",
     "actions[0] invalid action for type 'friend_info'. Allowed: set|clear|today|point_replace|point_plus|point_minus|point_clear.", "exact", "field:TXT"),
    ("DV-S1", "L2107 · L1961", "scenario start thiếu scenario_id → 422 'actions[0] scenario start/resume requires scenario_id.'", {"type": "scenario", "action": "start"},
     422, "validation_error", "actions[0] scenario start/resume requires scenario_id.", "exact", None),
    ("DV-S2", "L2107 · L1961", "scenario resume thiếu scenario_id → 422 cùng message", {"type": "scenario", "action": "resume", "start_from": 1},
     422, "validation_error", "actions[0] scenario start/resume requires scenario_id.", "exact", None),
    ("DV-S3", "L2107", "scenario không tồn tại → 404 'actions[0] scenario_id not found: <id>'", {"type": "scenario", "action": "start", "scenario_id": FAKE + 1},
     404, "not_found", "actions[0] scenario_id not found: %d" % (FAKE + 1), "exact", None),
    ("DV-S4", "L2107 · L1962", "resume thiếu start_from → 422 'actions[0] scenario resume requires start_from (>=0).'", {"type": "scenario", "action": "resume", "scenario_id": SC},
     422, "validation_error", "actions[0] scenario resume requires start_from (>=0).", "exact", "sc:SC"),
    ("DV-S5", "L2107 · L1962", "resume start_from = -1 → 422 '… requires start_from (>=0).'", {"type": "scenario", "action": "resume", "scenario_id": SC, "start_from": -1},
     422, "validation_error", "actions[0] scenario resume requires start_from (>=0).", "exact", "sc:SC"),
    ("DV-S6", "L2107 · L2096", "scenario action 'pause' → 422 'actions[0] invalid action for type 'scenario'. Allowed: start|stop|resume.'",
     {"type": "scenario", "action": "pause", "scenario_id": SC}, 422, "validation_error", "actions[0] invalid action for type 'scenario'. Allowed: start|stop|resume.", "exact", "sc:SC"),
    ("DV-H1", "L2107 · L1963", "attach thiếu handling_status_id → 422 'actions[0] handling_status attach requires handling_status_id.'",
     {"type": "handling_status", "action": "attach"}, 422, "validation_error", "actions[0] handling_status attach requires handling_status_id.", "exact", None),
    ("DV-H2", "L2107", "handling_status_id không tồn tại → 404 'actions[0] handling_status_id not found: <id>'",
     {"type": "handling_status", "action": "attach", "handling_status_id": FAKE + 1}, 404, "not_found", "actions[0] handling_status_id not found: %d" % (FAKE + 1), "exact", None),
    ("DV-H3", "L2107 · L2097", "handling_status action 'set' → 422 'actions[0] invalid action for type 'handling_status'. Allowed: attach|detach.'",
     {"type": "handling_status", "action": "set", "handling_status_id": FAKE + 1}, 422, "validation_error",
     "actions[0] invalid action for type 'handling_status'. Allowed: attach|detach.", "exact", None),
    ("DV-B1", "L2098 · L1980", "block action sai 'delete' → 422 'actions[0] invalid action for type 'block'. …' (message chỉ suy theo mẫu, JP không liệt kê)",
     {"type": "block", "action": "delete"}, 422, "validation_error", "actions[0] invalid action for type 'block'.", "prefix", None),
    ("DV-B2", "L2099 · L1980", "favorite action sai 'toggle' → 422 'actions[0] invalid action for type 'favorite'. …'", {"type": "favorite", "action": "toggle"},
     422, "validation_error", "actions[0] invalid action for type 'favorite'.", "prefix", None),
    ("DV-B3", "L2100 · L1980", "confirm_status action sai 'read' → 422 'actions[0] invalid action for type 'confirm_status'. …'", {"type": "confirm_status", "action": "read"},
     422, "validation_error", "actions[0] invalid action for type 'confirm_status'.", "prefix", None),
]:
    DVE(_tid, _ref, _claim, [_act], _st, _code, _msg, mode=_mode, need=_need)


@T("DV-X1", "L1945", "実行前の検証: 1 action sai thì KHÔNG action nào chạy — [favorite đảo trạng thái hiện tại, tag ID giả] → 404, favorite không đổi", writes="guard")
def _dvx1(ctx, t):
    fav = ctx.fr_conv().get("favorite")
    flip = {"type": "favorite", "action": "remove" if fav == "yes" else "add"}
    b = {"lmessage_friend_ids": [FR], "actions": [flip, {"type": "tag", "action": "add", "tag_ids": [FAKE + 1]}]}
    r = ctx.post("/do_action", b)
    fav2 = ctx.fr_conv().get("favorite")
    ok = match(r, 404, "not_found", "actions[1] tag_ids not found: [%d]" % (FAKE + 1)) and fav2 == fav
    return judge(ok, describe("POST", "/do_action", body=b), "404 actions[1] + favorite giữ nguyên", "%s · favorite %s → %s" % (r.short(), fav, fav2))


DA("DV-X2", "L1945 · L1953", "(JV-4) Friend không thuộc LOA bị loại khỏi đối tượng, KHÔNG lỗi khi còn ≥1 friend hợp lệ: [59907930, ID giả] qua bước kiểm friend",
   [], ids=[FR, FAKE + 5], conflict="JV-4")
DA("DV-X3", "L1961 ↔ L540 · L1175", "(JV-3 · JV-4) stop: scenario_id truyền kèm KHÔNG bị kiểm (チェックされず) — stop + scenario_id giả qua bước kiểm tra",
   [{"type": "scenario", "action": "stop", "scenario_id": FAKE + 1}], conflict="JV-3 · JV-4", note="L540 / L1175 nói stop chỉ định bằng scenario_id")
DA("DV-X4", "L1961", "(JV-4) stop + scenario_id của bot khác cũng qua bước kiểm tra", [lambda ctx: {"type": "scenario", "action": "stop", "scenario_id": oth(ctx, "scenario")}],
   conflict="JV-4")
DA("DV-X5", "L1963", "(JV-4 · O-16) detach: handling_status_id không cần — gửi kèm ID giả vẫn qua bước kiểm tra", [{"type": "handling_status", "action": "detach", "handling_status_id": FAKE + 1}],
   conflict="JV-4")
DA("DV-X6", "L1955", "type không phân biệt hoa/thường ('TAG', 'Favorite')", [{"type": "TAG", "action": "add", "tag_ids": [FIX_TAGS["A"]]}, {"type": "Favorite", "action": "add"}],
   need="tag:A")
DA("DV-X7", "L1962", "start: start_from bị bỏ qua — start + start_from=-1 vẫn qua bước kiểm tra (start では無視されます)",
   [{"type": "scenario", "action": "start", "scenario_id": SC, "start_from": -1}], need="sc:SC")
DA("DV-X8", "L1959 · L2104", "DATE set value có khoảng trắng 2 đầu (前後の空白は除去) qua bước kiểm tra", [_FI(action="set", field_id=DATE, value=" 2026-11-16 ")], need="field:DATE")
DA("DV-X9", "L2104", "Bảng action × field: set TEXT / set DATE / set POINT / set SELECT(option_id) / clear / today / point_* hợp lệ cùng qua kiểm tra (9 action)",
   [_FI(action="set", field_id=TXT, value="x"), _FI(action="set", field_id=DATE, value="2026-01-05"), _FI(action="set", field_id=PT, value="3"),
    lambda ctx: _FI(action="set", field_id=SEL, option_id=sel_opt(ctx, 0)), _FI(action="clear", field_id=TXT), _FI(action="today", field_id=DATE),
    _FI(action="point_replace", field_id=PT, value="1"), _FI(action="point_plus", field_id=PT, value="1"), _FI(action="point_clear", field_id=PT)],
   need=["field:TXT", "field:DATE", "field:PT", "field:SEL"])


@T("DV-X10", "L1956", "(thăm dò) action viết hoa 'ADD' — JP chỉ nói type không phân biệt hoa/thường", writes="guard")
def _dvx10(ctx, t):
    ctx.need("tag:A")
    b = dbody({"type": "tag", "action": "ADD", "tag_ids": [FIX_TAGS["A"]]})
    r = ctx.post("/do_action", b)
    return R("INFO", describe("POST", "/do_action", body=b), "—", r.short(), "lỗi ở actions[1] = 'ADD' được chấp nhận")


def sel_opt(ctx, i):
    f = next((x for x in ctx.fields if x.get("field_id") == SEL), None)
    opts = (f or {}).get("options") or []
    if len(opts) <= i:
        raise Skip("field SELECT fixture không đủ option")
    return opts[i].get("option_id")


UNV("DV-U01", "L1958 · L1085 · L2104", "IMAGE / FILE không cập nhật được qua /do_action", "Ràng buộc an toàn cấm gửi set/clear tới field IMAGE/FILE (22/11: clear đã xoá file thật)",
    "Tạo field IMAGE/FILE test riêng (không có dữ liệu thật), set/clear trên friend test", conflict="JS-2")
UNV("DV-U02", "L1086 · L1960", "SELECT chưa có option không ghi được qua API", "Field ngoài 4 fixture → không gửi", "Tạo field SELECT test không option rồi set")
UNV("DV-U03", "L1959", "-2 携帯電話 / -3 メールアドレス nhận chuỗi bất kỳ (web kiểm định dạng)", "Cấm ghi field built-in", "Friend test riêng, set -3='abc'", conflict="JS-20")


# ============================================================================
# Tiện ích cho test ghi
# ============================================================================
def hs_now(ctx):
    return (ctx.fr_conv().get("handling_status") or {}).get("id")


def hs_other(ctx, *exclude):
    for h in ctx.hs:
        if h.get("id") not in exclude:
            return h.get("id")
    raise Skip("bot không đủ 対応ステータス khác %s" % (exclude,))


def tag_count(ctx, tid):
    for lim in (100, 500):
        r = ctx.get("/tags", {"limit": lim})
        for x in (r.data or {}).get("tags") or [] if isinstance(r.data, dict) else []:
            if x.get("id") == tid:
                return x.get("friend_count")
    for x in ctx.list_all("/tags", "tags"):
        if x.get("id") == tid:
            return x.get("friend_count")
    return None


def fi_act(action, fid, **kw):
    d = {"type": "friend_info", "action": action, "field_id": fid}
    d.update(kw)
    return d


def tag_act(action, *ids):
    return {"type": "tag", "action": action, "tag_ids": list(ids)}


def new_since(ctx, since, pred=lambda m: True):
    return [m for m in ctx.fr_msgs() if (parse_dt(m.get("delivery_date")) or since) >= since and pred(m)]


def is_syslog(m, text):
    return m.get("message_type") == "text" and m.get("sender") == "LINE_OA" and m.get("data") == text


def is_step_msg(name_part):
    rx = re.compile(re.escape(name_part) + r"(?![0-9A-Za-z_])")

    def p(m):
        d = m.get("data")
        return m.get("message_type") == "scenario" and isinstance(d, list) and any(
            isinstance(e, dict) and e.get("type") == "text" and isinstance(e.get("content"), str) and rx.search(e["content"]) for e in d)
    return p


def is_sc_start(name):
    def p(m):
        d = m.get("data")
        return m.get("message_type") == "scenario" and isinstance(d, list) and any(
            isinstance(e, dict) and set(e.keys()) == SC_START_KEYS and e.get("scenario_name") == name for e in d)
    return p


def sc_name(ctx, sid):
    return next((s.get("name") for s in ctx.scenarios if s.get("scenario_id") == sid), None) or ("APIV1122_SC" if sid == SC else "APIV1122_SC2")


# ============================================================================
# DW — §6.1 / §6.2 /do_action ghi lên friend 59907930 (không gửi tin)
# ============================================================================
group("DW", "§6.1 / §6.2 /do_action — ghi thật lên friend 59907930 (tag fixture, 4 field fixture, trạng thái hội thoại); không gửi tin")
A_, B_, C_, D_, LIM_, ACT_ = (FIX_TAGS[k] for k in ("A", "B", "C", "D", "LIM", "ACT"))
ACT_HS_HINT = 2139661   # 22/11: action của tag ACT attach trạng thái này -> chọn trạng thái xuất phát khác


@T("DW-00", "L703 · L705 · L1974", "POST thành công: body chỉ {success: true, request_id}, không có data", writes="yes")
def _dw00(ctx, t):
    r = ctx.do([FAV_ADD])
    keys = sorted(r.js.keys()) if isinstance(r.js, dict) else None
    return judge(r.status == 200 and keys == ["request_id", "success"] and r.js.get("success") is True, "POST /do_action [favorite.add]",
                 "200 {success:true, request_id}", "%s keys=%s" % (r.short(), keys))


@T("DW-TG-01", "L2094 · L1974", "tag.add [A, B] → 200; /friends/detail thấy ngay A, B (タグの変更は応答前に実行されます)", writes="yes")
def _dwtg01(ctx, t):
    ctx.need(["tag:A", "tag:B"])
    ctx.do_ok([tag_act("remove", A_, B_)])
    r = ctx.do([tag_act("add", A_, B_)])
    tg = ctx.fr_tags()
    return judge(r.ok and {A_, B_} <= tg, "POST /do_action [tag.add A,B]", "200 + A,B có ngay", "%s · A=%s B=%s" % (r.short(), A_ in tg, B_ in tg))


@T("DW-TG-02", "L1957", "add tag đã gắn (A) + remove tag chưa gắn (D) → 200, không lỗi (付与済みの add、未付与の remove はエラーになりません)", writes="yes")
def _dwtg02(ctx, t):
    ctx.need(["tag:A", "tag:D"])
    ctx.do_ok([tag_act("add", A_)])
    ctx.do_ok([tag_act("remove", D_)])
    r = ctx.do([tag_act("add", A_), tag_act("remove", D_)])
    tg = ctx.fr_tags()
    return judge(r.ok and A_ in tg and D_ not in tg, "POST /do_action [tag.add A (đã có), tag.remove D (chưa có)]", "200, A còn, D không", "%s" % r.short())


@T("DW-TG-03", "L1945", "Thứ tự: mọi tag.add chạy trước mọi tag.remove (宣言順どおりとは限りません): [remove D, add D] với D chưa gắn → kết quả D KHÔNG gắn", writes="yes", conflict="JS-22")
def _dwtg03(ctx, t):
    ctx.need("tag:D")
    ctx.do_ok([tag_act("remove", D_)])
    r = ctx.do([tag_act("remove", D_), tag_act("add", D_)])
    has = D_ in ctx.fr_tags()
    return judge(r.ok and not has, "POST /do_action [tag.remove D, tag.add D]", "200, D không gắn", "%s · D gắn=%s" % (r.short(), has),
                 "JS-22: hợp đồng 1.2.0 nói chạy theo thứ tự khai báo")


@T("DW-TG-04", "L1945", "Cùng 1 tag vừa add vừa remove → trạng thái cuối là gỡ: [add C, remove C]", writes="yes")
def _dwtg04(ctx, t):
    ctx.need("tag:C")
    r = ctx.do([tag_act("add", C_), tag_act("remove", C_)])
    has = C_ in ctx.fr_tags()
    return judge(r.ok and not has, "POST /do_action [tag.add C, tag.remove C]", "C không gắn", "%s · C gắn=%s" % (r.short(), has))


@T("DW-TG-05", "L1023", "friend_count của tag (/tags) tăng 1 ngay sau khi gắn cho friend 59907930", writes="yes")
def _dwtg05(ctx, t):
    ctx.need("tag:D")
    ctx.do_ok([tag_act("remove", D_)])
    c0 = tag_count(ctx, D_)
    ctx.do_ok([tag_act("add", D_)])
    c1 = tag_count(ctx, D_)
    ctx.do_ok([tag_act("remove", D_)])
    return judge(c0 is not None and c1 == c0 + 1, "GET /tags trước/sau tag.add D", "+1", "%s → %s" % (c0, c1))


@T("DW-TG-06", "L1945", "ID trùng trong lmessage_friend_ids xử lý 1 lần (重複したIDは1人として扱います): [59907930]×3 + point_plus 1 → chỉ +1", writes="yes")
def _dwtg06(ctx, t):
    ctx.need("field:PT")
    ctx.do_ok([fi_act("point_replace", PT, value="0")])
    r = ctx.do([fi_act("point_plus", PT, value="1")], ids=[FR, FR, FR])
    v = ctx.fr_fival(PT)
    return judge(r.ok and v == 1, "POST /do_action ids=[FR,FR,FR] point_plus 1 (từ 0)", "1", "%s · giá trị=%s" % (r.short(), v))


@T("DW-TG-07", "L1945 · L1953", "(JV-4) Friend không thuộc LOA bị bỏ qua, friend hợp lệ vẫn chạy: ids=[59907930, ID giả] tag.add B → 200, B được gắn", writes="yes", conflict="JV-4")
def _dwtg07(ctx, t):
    ctx.need("tag:B")
    ctx.do_ok([tag_act("remove", B_)])
    r = ctx.do([tag_act("add", B_)], ids=[FR, FAKE + 7])
    has = B_ in ctx.fr_tags()
    return judge(r.ok and has, "POST /do_action ids=[%d, %d] tag.add B" % (FR, FAKE + 7), "200 + B gắn (L722 nói ID LOA khác → 404)", "%s · B=%s" % (r.short(), has))


@T("DW-TG-08", "L1953 · L1945 · L1980", "(O-03) 150 phần tử cùng 1 friend (= 1 người sau khi bỏ trùng) → 200; JP L1980 chỉ nói '101人以上 → 422'", writes="yes")
def _dwtg08(ctx, t):
    r = ctx.do([FAV_ADD], ids=[FR] * 150)
    return R("PASS" if r.ok else ("FAIL" if r.status == 422 else "INFO"), "POST /do_action ids=[FR]×150 favorite.add", "200 (đếm sau khi bỏ trùng)", r.short(),
             "JP không nói rõ đếm trước hay sau khi bỏ trùng; 422 = đếm phần tử")


@T("DW-FI-01", "L1959 · L2104", "TEXT set: value được trim 2 đầu ('  APIVJP hello  ' → 'APIVJP hello')", writes="yes")
def _dwfi01(ctx, t):
    ctx.need("field:TXT")
    r = ctx.do([fi_act("set", TXT, value="  APIVJP hello  ")])
    v = ctx.fr_fival(TXT)
    return judge(r.ok and v == "APIVJP hello", "set TXT '  APIVJP hello  '", "'APIVJP hello'", "%s · %r" % (r.short(), v))


def _txt_len_test(n, ch):
    def fn(ctx, t):
        ctx.need("field:TXT")
        ctx.do_ok([fi_act("set", TXT, value="seed")])
        r = ctx.do([fi_act("set", TXT, value=ch * n)])
        v = ctx.fr_fival(TXT)
        stored = isinstance(v, str) and v == ch * n
        return judge(r.ok and stored, "set TXT = '%s'×%d (seed 'seed' trước)" % (ch, n), "200 và lưu đủ %d ký tự" % n,
                     "%s · giá trị sau: %s" % (r.short(), ("%d ký tự" % len(v)) if isinstance(v, str) and v != "seed" else repr(v)),
                     "F-04 ngày 22/11: > 500 ký tự → 200 nhưng KHÔNG lưu" if n > 500 else "")
    return fn


T("DW-FI-02", "L1959 · L2104", "(JS-1) TEXT 500 ký tự → lưu đủ (mốc cột DB 500)", writes="yes", conflict="JS-1")(_txt_len_test(500, "b"))
T("DW-FI-03", "L1959 · L2104", "(JS-1) TEXT 「任意の文字列」: 501 ký tự → lưu đủ", writes="yes", conflict="JS-1")(_txt_len_test(501, "c"))
T("DW-FI-04", "L1959 · L2104", "(JS-1) TEXT 「任意の文字列」: 2.000 ký tự → lưu đủ", writes="yes", conflict="JS-1")(_txt_len_test(2000, "d"))


@T("DW-FI-05", "L1959 · L2104 · L622", "DATE set 2024-02-29 (ngày nhuận hợp lệ) → đọc ra '2024-02-29'", writes="yes")
def _dwfi05(ctx, t):
    ctx.need("field:DATE")
    r = ctx.do([fi_act("set", DATE, value="2024-02-29")])
    v = ctx.fr_fival(DATE)
    return judge(r.ok and v == "2024-02-29", "set DATE 2024-02-29", "'2024-02-29'", "%s · %r" % (r.short(), v))


@T("DW-FI-06", "L2104", "today → ngày hôm nay theo giờ Nhật (今日の日付（日本時間）)", writes="yes")
def _dwfi06(ctx, t):
    ctx.need("field:DATE")
    ctx.sync_clock()
    r = ctx.do([fi_act("today", DATE)])
    v = ctx.fr_fival(DATE)
    today = ctx.now().date().isoformat()
    return judge(r.ok and v == today, "friend_info.today DATE", today, "%s · %r" % (r.short(), v))


@T("DW-FI-07", "L2104 · L899", "clear DATE → field biến mất khỏi friend_info[] (không trả value null)", writes="yes")
def _dwfi07(ctx, t):
    ctx.need("field:DATE")
    r = ctx.do([fi_act("clear", DATE)])
    present = DATE in ctx.fr_fi()
    return judge(r.ok and not present, "friend_info.clear DATE", "không còn trong friend_info[]", "%s · còn=%s" % (r.short(), present))


_PT_STEPS = [("DW-PT-01", "L2104", "point_replace '20' → 20", fi_act("point_replace", PT, value="20"), 20, None),
             ("DW-PT-02", "L2104", "point_plus '5' → 25", fi_act("point_plus", PT, value="5"), 25, "DW-PT-01"),
             ("DW-PT-03", "L2104 · L1959", "point_minus '30' → -5 (負の値は可)", fi_act("point_minus", PT, value="30"), -5, "DW-PT-02"),
             ("DW-PT-04", "L2104 · L1959", "set '-7' trên POINT → -7", fi_act("set", PT, value="-7"), -7, None),
             ("DW-PT-05", "L1959", "point_plus ' 3 ' (khoảng trắng 2 đầu bị bỏ) → -4", fi_act("point_plus", PT, value=" 3 "), -4, "DW-PT-04")]
for _tid, _ref, _claim, _act, _exp, _dep in _PT_STEPS:
    @T(_tid, _ref, "POINT " + _claim, writes="yes")
    def _dwpt(ctx, t, act=_act, exp=_exp, dep=_dep):
        ctx.need("field:PT")
        if dep and not ctx.state.get(dep):
            raise Skip("cần chạy %s trước (giá trị nền)" % dep)
        r = ctx.do([act])
        v = ctx.fr_fival(PT)
        ok = r.ok and v == exp
        ctx.state[t.id] = ok
        return judge(ok, "friend_info %s" % jdump(act), str(exp), "%s · %r" % (r.short(), v))


@T("DW-PT-06", "L1947", "再送時の注意: point_plus gửi lại (không Idempotency-Key) thì cộng lần nữa: 2 request point_plus '1' từ 0 → 2", writes="yes")
def _dwpt06(ctx, t):
    ctx.need("field:PT")
    ctx.do_ok([fi_act("point_replace", PT, value="0")])
    b = json.dumps({"lmessage_friend_ids": [FR], "actions": [fi_act("point_plus", PT, value="1")]}, ensure_ascii=False)
    r1 = ctx.post("/do_action", raw=b)
    r2 = ctx.post("/do_action", raw=b)
    v = ctx.fr_fival(PT)
    return judge(r1.ok and r2.ok and v == 2, "POST /do_action point_plus 1 ×2 (cùng body, không key)", "2", "%s / %s · %r" % (r1.short(), r2.short(), v))


@T("DW-PT-07", "L2104 · L899", "point_clear → field POINT biến mất khỏi friend_info[]", writes="yes")
def _dwpt07(ctx, t):
    ctx.need("field:PT")
    r = ctx.do([fi_act("point_clear", PT)])
    present = PT in ctx.fr_fi()
    return judge(r.ok and not present, "friend_info.point_clear", "không còn", "%s · còn=%s" % (r.short(), present))


@T("DW-PT-08", "L1959", "(thăm dò F-05) POINT không nêu giới hạn: point_replace '2147483647' rồi point_plus '1' → ghi nhận giá trị", writes="yes")
def _dwpt08(ctx, t):
    ctx.need("field:PT")
    ctx.do_ok([fi_act("point_replace", PT, value="2147483647")])
    r = ctx.do([fi_act("point_plus", PT, value="1")])
    v = ctx.fr_fival(PT)
    return R("INFO" if v == 2147483648 else "FAIL", "point_replace 2147483647 → point_plus 1", "2147483648 (JP không nêu min/max)", "%s · %r" % (r.short(), v),
             "F-05 ngày 22/11: tràn số nguyên 32-bit → -2147483648")


@T("DW-SEL-01", "L1960 · L903 · L1086", "SELECT set option_id → /friends/detail trả NHÃN option (không phải option_id)", writes="yes")
def _dwsel01(ctx, t):
    ctx.need("field:SEL")
    f = next((x for x in ctx.fields if x.get("field_id") == SEL), {})
    opt = (f.get("options") or [{}])[0]
    r = ctx.do([fi_act("set", SEL, option_id=opt.get("option_id"))])
    v = ctx.fr_fival(SEL)
    return judge(r.ok and v == opt.get("label"), "set SEL option_id=%s" % opt.get("option_id"), repr(opt.get("label")), "%s · %r" % (r.short(), v))


@T("DW-SEL-02", "L2104 · L899", "clear SELECT → field biến mất khỏi friend_info[]", writes="yes")
def _dwsel02(ctx, t):
    ctx.need("field:SEL")
    r = ctx.do([fi_act("clear", SEL)])
    present = SEL in ctx.fr_fi()
    return judge(r.ok and not present, "friend_info.clear SEL", "không còn", "%s · còn=%s" % (r.short(), present))


@T("DW-FI-08", "L1945", "friend_info chạy theo thứ tự khai báo: [set TXT 'first', set TXT 'second'] → 'second'", writes="yes")
def _dwfi08(ctx, t):
    ctx.need("field:TXT")
    r = ctx.do([fi_act("set", TXT, value="first"), fi_act("set", TXT, value="second")])
    v = ctx.fr_fival(TXT)
    return judge(r.ok and v == "second", "set TXT first → second", "'second'", "%s · %r" % (r.short(), v))


@T("DW-FI-09", "L2104 · L899", "clear TEXT → field biến mất khỏi friend_info[]", writes="yes")
def _dwfi09(ctx, t):
    ctx.need("field:TXT")
    r = ctx.do([fi_act("clear", TXT)])
    present = TXT in ctx.fr_fi()
    return judge(r.ok and not present, "friend_info.clear TXT", "không còn", "%s · còn=%s" % (r.short(), present))


@T("DW-HS-01", "L1963 · L2097 · L1628", "attach → 対応ステータス = ID đó; /conversations?handling_status_ids=<ID> có 59907930 với handling_status {id, name}", writes="yes")
def _dwhs01(ctx, t):
    x = first_hs(ctx, 0)
    r = ctx.do([{"type": "handling_status", "action": "attach", "handling_status_id": x}])
    rows = ctx.conv_rows({"handling_status_ids": x, "display_status": "all"})
    row = next((c for c in rows if c.get("lmessage_friend_id") == FR), None)
    ok = r.ok and hs_now(ctx) == x and row is not None and (row.get("handling_status") or {}).get("id") == x
    return judge(ok, "handling_status.attach %s" % x, "hs = %s, có trong filter" % x, "%s · row=%s" % (r.short(), jdump(row and row.get("handling_status"))))


@T("DW-HS-02", "L1963", "attach thay trạng thái hiện tại (attach は現在のステータスを置き換えます)", writes="yes")
def _dwhs02(ctx, t):
    x = first_hs(ctx, 0)
    y = hs_other(ctx, x)
    ctx.do_ok([{"type": "handling_status", "action": "attach", "handling_status_id": x}])
    r = ctx.do([{"type": "handling_status", "action": "attach", "handling_status_id": y}])
    return judge(r.ok and hs_now(ctx) == y, "attach %s rồi attach %s" % (x, y), str(y), "%s · hs=%s" % (r.short(), hs_now(ctx)))


@T("DW-HS-03", "L1963 · L1945", "(JV-4) detach: handling_status_id không cần; gửi kèm ID giả vẫn 200 và gỡ trạng thái", writes="yes", conflict="JV-4")
def _dwhs03(ctx, t):
    ctx.do_ok([{"type": "handling_status", "action": "attach", "handling_status_id": first_hs(ctx, 0)}])
    r = ctx.do([{"type": "handling_status", "action": "detach", "handling_status_id": FAKE + 1}])
    return judge(r.ok and hs_now(ctx) is None, "detach + handling_status_id %d" % (FAKE + 1), "200, hs=null", "%s · hs=%s" % (r.short(), hs_now(ctx)))


@T("DW-HS-04", "L1945", "handling_status chạy theo thứ tự khai báo: [attach X, attach Y] → Y", writes="yes")
def _dwhs04(ctx, t):
    x = first_hs(ctx, 0)
    y = hs_other(ctx, x)
    r = ctx.do([{"type": "handling_status", "action": "attach", "handling_status_id": x}, {"type": "handling_status", "action": "attach", "handling_status_id": y}])
    return judge(r.ok and hs_now(ctx) == y, "[attach %s, attach %s]" % (x, y), str(y), "%s · hs=%s" % (r.short(), hs_now(ctx)))


@T("DW-FAV-01", "L2105 · L1591 · L1620", "favorite.add → favorite 'yes' và hội thoại nằm trong nhóm ブックマーク ở đầu /conversations", writes="yes")
def _dwfav01(ctx, t):
    r = ctx.do([FAV_ADD])
    fav = ctx.fr_conv().get("favorite")
    S = scan(ctx)
    k = sum(1 for i, d in S["cdetail"].items() if i != FR and d.get("favorite") == "yes")
    row = ctx.fr_row("all")
    idx = row.get("_index") if row else None
    return judge(r.ok and fav == "yes" and idx is not None and idx <= k, "favorite.add", "yes · vị trí ≤ %d (số hội thoại favorite khác)" % k,
                 "%s · favorite=%s · vị trí=%s" % (r.short(), fav, idx))


@T("DW-FAV-02", "L2105", "favorite.remove → favorite 'no'", writes="yes")
def _dwfav02(ctx, t):
    r = ctx.do([{"type": "favorite", "action": "remove"}])
    fav = ctx.fr_conv().get("favorite")
    return judge(r.ok and fav == "no", "favorite.remove", "no", "%s · %s" % (r.short(), fav))


@T("DW-CF-01", "L2105 · L1600", "confirm_status.unconfirm → 'unread'; có trong /conversations?confirm_status=1", writes="yes")
def _dwcf01(ctx, t):
    r = ctx.do([{"type": "confirm_status", "action": "unconfirm"}])
    row = ctx.fr_row("all")
    ids = conv_ids(ctx, {"confirm_status": 1, "display_status": "all"}) or []
    ok = r.ok and row and row.get("confirm_status") == "unread" and FR in ids
    ctx.state["unconfirmed"] = bool(ok)
    return judge(ok, "confirm_status.unconfirm", "unread + trong filter 1", "%s · %s · trong filter=%s" % (r.short(), row and row.get("confirm_status"), FR in ids))


@T("DW-CF-02", "L1589", "(chỉ JP) Gọi API đọc KHÔNG đổi 確認状態 / 対応ステータス: sau unconfirm, gọi /conversations/detail ×2 + /friends/detail + /conversations → vẫn unread, hs giữ nguyên", writes="yes")
def _dwcf02(ctx, t):
    ctx.need("state:unconfirmed")
    h0 = hs_now(ctx)
    for _ in range(2):
        ctx.fr_conv()
    ctx.fr_detail()
    ctx.get("/conversations", {"limit": 5})
    row = ctx.fr_row("all")
    h1 = hs_now(ctx)
    return judge(row and row.get("confirm_status") == "unread" and h0 == h1, "GET /conversations/detail ×2 + /friends/detail + /conversations",
                 "unread, hs không đổi", "%s · hs %s → %s" % (row and row.get("confirm_status"), h0, h1))


@T("DW-CF-03", "L2105 · L1600", "confirm_status.confirm → 'read'; có trong /conversations?confirm_status=0", writes="yes")
def _dwcf03(ctx, t):
    r = ctx.do([{"type": "confirm_status", "action": "confirm"}])
    row = ctx.fr_row("all")
    ids = conv_ids(ctx, {"confirm_status": 0, "display_status": "all"}) or []
    return judge(r.ok and row and row.get("confirm_status") == "read" and FR in ids, "confirm_status.confirm", "read + trong filter 0",
                 "%s · %s" % (r.short(), row and row.get("confirm_status")))


@T("DW-HD-01", "L2105 · L1947 · L1779", "block.hide → display_status 'hidden', tin chưa xác nhận thành 確認済み, lịch sử có 「非表示しました」", writes="yes")
def _dwhd01(ctx, t):
    ctx.do_ok([{"type": "confirm_status", "action": "unconfirm"}])
    since = ctx.since()
    r = ctx.do([{"type": "block", "action": "hide"}])
    conv = ctx.fr_conv()
    row = ctx.fr_row("all")
    logs = [m for m in conv.get("messages") or [] if (parse_dt(m.get("delivery_date")) or since) >= since and is_syslog(m, "非表示しました")]
    ok = r.ok and conv.get("display_status") == "hidden" and row and row.get("confirm_status") == "read" and logs
    ctx.state["hidden"] = r.ok
    return judge(ok, "block.hide (trước đó unconfirm)", "hidden + read + log 非表示しました",
                 "%s · display=%s confirm=%s log=%d" % (r.short(), conv.get("display_status"), row and row.get("confirm_status"), len(logs)))


@T("DW-HD-02", "L1607", "Hội thoại đã ẩn: có trong ?display_status=hidden, không có trong mặc định", writes="yes")
def _dwhd02(ctx, t):
    ctx.need("state:hidden")
    h = conv_ids(ctx, {"display_status": "hidden"}) or []
    d = conv_ids(ctx, {}) or []
    return judge(FR in h and FR not in d, "GET /conversations?display_status=hidden · mặc định", "có / không", "%s / %s" % (FR in h, FR in d))


@T("DW-HD-03", "L798", "/friends vẫn có friend 59907930 khi hội thoại bị ẩn (非表示の友だちも含まれます)", writes="yes")
def _dwhd03(ctx, t):
    ctx.need("state:hidden")
    _, ids = friend_ids(ctx, {})
    return judge(ids is not None and FR in ids, "GET /friends?limit=500", "có %d" % FR, "có=%s" % (FR in (ids or [])))


@T("DW-HD-04", "L2105", "block.show → display_status 'display', có lại trong danh sách mặc định", writes="yes")
def _dwhd04(ctx, t):
    r = ctx.do([{"type": "block", "action": "show"}])
    conv = ctx.fr_conv()
    d = conv_ids(ctx, {}) or []
    return judge(r.ok and conv.get("display_status") == "display" and FR in d, "block.show", "display + có trong mặc định",
                 "%s · %s · có=%s" % (r.short(), conv.get("display_status"), FR in d))


def act_effect(ctx, x, wait=15):
    """Chờ tối đa `wait` giây xem action của tag ACT có chạy không (gắn C hoặc đổi trạng thái khỏi x)."""
    deadline = time.monotonic() + wait
    while True:
        tg = ctx.fr_tags()
        h = hs_now(ctx)
        if C_ in tg or (h is not None and h != x) or time.monotonic() > deadline:
            return C_ in tg, h
        time.sleep(4)


@T("DW-ACT-01", "L1947", "tag.add chạy 「タグ追加時のアクション」 như khi gắn trên màn quản trị: tag ACT (action fixture: gắn tag C + đổi 対応ステータス) → C được gắn / trạng thái đổi", writes="yes")
def _dwact01(ctx, t):
    ctx.need(["tag:ACT", "tag:C"])
    x = hs_other(ctx, ACT_HS_HINT)
    ctx.do_ok([tag_act("remove", ACT_, C_)])
    ctx.do_ok([{"type": "handling_status", "action": "attach", "handling_status_id": x}])
    r = ctx.do([tag_act("add", ACT_)])
    c, h = act_effect(ctx, x)
    ctx.state["act_y"] = h if h != x else None
    ctx.state["act_ok"] = r.ok and (c or h != x)
    return judge(ctx.state["act_ok"], "trạng thái %s → tag.add ACT" % x, "C gắn và/hoặc trạng thái đổi", "%s · C=%s · hs %s → %s" % (r.short(), c, x, h),
                 "Không thấy hiệu ứng → fixture ACT có thể đã mất action (22/11: gắn C + attach 2139661)")


@T("DW-ACT-02", "L1945", "Action của tag ghi đè giá trị cùng request (タグのアクションが…同じリクエストで指定した値を上書きします): [attach X, tag.add ACT] → trạng thái = trạng thái của action ACT", writes="yes")
def _dwact02(ctx, t):
    ctx.need(["tag:ACT", "state:act_y"])
    y = ctx.state["act_y"]
    x = hs_other(ctx, y)
    ctx.do_ok([tag_act("remove", ACT_, C_)])
    r = ctx.do([{"type": "handling_status", "action": "attach", "handling_status_id": x}, tag_act("add", ACT_)])
    c, h = act_effect(ctx, x)
    return judge(r.ok and h == y, "[handling_status.attach %s, tag.add ACT]" % x, "hs = %s (của action ACT)" % y, "%s · hs=%s C=%s" % (r.short(), h, c))


@T("DW-ACT-03", "L1947", "「1度のみアクション稼働」: friend ĐANG có tag ACT → tag.add ACT lại KHÔNG chạy action (trạng thái giữ X, C không gắn lại)", writes="yes")
def _dwact03(ctx, t):
    ctx.need(["tag:ACT", "state:act_ok"])
    if ACT_ not in ctx.fr_tags():
        ctx.do_ok([tag_act("add", ACT_)])
        time.sleep(5)
    x = hs_other(ctx, ctx.state.get("act_y"))
    ctx.do_ok([tag_act("remove", C_)])
    ctx.do_ok([{"type": "handling_status", "action": "attach", "handling_status_id": x}])
    r = ctx.do([tag_act("add", ACT_)])
    time.sleep(10)
    tg, h = ctx.fr_tags(), hs_now(ctx)
    return judge(r.ok and h == x and C_ not in tg, "ACT đang gắn → tag.add ACT", "hs giữ %s, C không gắn" % x, "%s · hs=%s C=%s" % (r.short(), h, C_ in tg))


@T("DW-ACT-04", "L1947", "(JS-7) API chỉ xét tag đang gắn: gỡ ACT rồi tag.add ACT qua API → action CHẠY LẠI (管理画面では再実行されません)", writes="yes", conflict="JS-7")
def _dwact04(ctx, t):
    ctx.need(["tag:ACT", "state:act_ok"])
    x = hs_other(ctx, ctx.state.get("act_y"))
    ctx.do_ok([tag_act("remove", ACT_, C_)])
    ctx.do_ok([{"type": "handling_status", "action": "attach", "handling_status_id": x}])
    r = ctx.do([tag_act("add", ACT_)])
    c, h = act_effect(ctx, x)
    ctx.do_ok([tag_act("remove", ACT_, C_)])
    return judge(r.ok and (c or h != x), "gỡ ACT → tag.add ACT", "action chạy lại (C gắn / hs đổi)", "%s · C=%s hs %s → %s" % (r.short(), c, x, h))


@T("DW-LIM-01", "L1947", "Tag 人数上限 (fixture LIM, giới hạn 1 người): friend_count=0 → gắn được cho 59907930; nếu đã đủ người khác → không gắn, không lỗi (200)", writes="yes")
def _dwlim01(ctx, t):
    ctx.need("tag:LIM")
    has = LIM_ in ctx.fr_tags()
    cnt = tag_count(ctx, LIM_)
    r = ctx.do([tag_act("add", LIM_)])
    has2 = LIM_ in ctx.fr_tags()
    if has:
        return R("INFO", "tag.add LIM", "—", "59907930 đã có LIM từ trước · %s" % r.short())
    if cnt == 0:
        return judge(r.ok and has2, "tag.add LIM (friend_count=0)", "200 + gắn", "%s · gắn=%s" % (r.short(), has2))
    return judge(r.ok and not has2, "tag.add LIM (friend_count=%s ≥ giới hạn)" % cnt, "200 + KHÔNG gắn (上限に達したタグは新しい友だちに付与されず)",
                 "%s · gắn=%s" % (r.short(), has2), "Giả định giới hạn = 1 (fixture tạo 22/11)")


@T("DW-LIM-02", "L1947", "Friend đã có tag giới hạn không bị tính là vượt: tag.add LIM lần 2 → 200, vẫn gắn", writes="yes")
def _dwlim02(ctx, t):
    ctx.need("tag:LIM")
    if LIM_ not in ctx.fr_tags():
        raise Skip("59907930 không có LIM (giới hạn đã đủ người khác)")
    r = ctx.do([tag_act("add", LIM_)])
    return judge(r.ok and LIM_ in ctx.fr_tags(), "tag.add LIM lần 2", "200 + vẫn gắn", r.short())


@T("DW-JV7-01", "L509 ↔ L536 · L1953", "(JV-7) L509: chỉ định friend bằng line_friend_id ở mọi use case → /do_action với lmessage_friend_ids=[\"<U… của 59907930>\"] (favorite.add). Verdict tính theo L509",
   writes="yes", conflict="JV-7")
def _dwjv701(ctx, t):
    lid = ctx.c.fr_line_id
    if not lid:
        raise Skip("friend %d không có line_friend_id" % FR)
    ctx.do_ok([{"type": "favorite", "action": "remove"}])
    r = ctx.do([FAV_ADD], ids=[lid])
    fav = ctx.fr_conv().get("favorite")
    return judge(r.ok and fav == "yes", "POST /do_action lmessage_friend_ids=[<U…>] favorite.add", "200 + áp cho 59907930", "%s · favorite=%s" % (r.short(), fav),
                 "4xx = L536/L1953 đúng (chỉ ID số), L509 cần sửa")


@T("DW-JV7-02", "L509", "(JV-7 · thăm dò) /do_action với id_type=line_friend_id + lmessage_friend_ids=[\"<U…>\"]", writes="yes", conflict="JV-7")
def _dwjv702(ctx, t):
    lid = ctx.c.fr_line_id
    if not lid:
        raise Skip("friend %d không có line_friend_id" % FR)
    r = ctx.post("/do_action", {"lmessage_friend_ids": [lid], "id_type": "line_friend_id", "actions": [FAV_ADD]})
    return R("INFO", "POST /do_action id_type=line_friend_id ids=[<U…>]", "JP không định nghĩa id_type cho /do_action", r.short())


UNV("DW-U01", "L1945", "Lỗi khi chạy cho 1 friend không dừng friend khác; thay đổi đã áp không rollback", "Không tạo được lỗi riêng lẻ trong lúc chạy", "Dev giả lập lỗi giữa chừng", conflict="O-20")
UNV("DW-U02", "L1945", "Request lớn có thể lâu → khuyến nghị timeout ≥ 60 s", "Khuyến nghị", "—")
UNV("DW-U03", "L1934", "handling_status không compare-and-set; không khoá với thao tác tay của staff", "Cần thao tác đồng thời trên web", "Staff đổi trạng thái trên web cùng lúc gọi API", conflict="O-19")
UNV("DW-U04", "L1947", "「何度でもアクション稼働」 chạy lại cả khi đang có tag; trong 1 request mỗi tag chạy tối đa 1 lần / friend", "Fixture ACT là 1度のみ; không quan sát được số lần", "Tag test cấu hình 何度でも")
UNV("DW-U05", "L1947", "Tag đạt 人数上限: chạy 「上限到達時のアクション」 (1 lần / friend hoặc mỗi lần gọi)", "Cần friend thứ 2 (chỉ được ghi friend 59907930)", "Tag giới hạn có action + 2 friend test")
UNV("DW-U06", "L1947", "friend_info có action (選択肢 / 年月日 / ポイント — POINT chạy khi bằng đúng giá trị, không phải vượt ngưỡng; 1回のみ)", "4 field fixture không gắn action",
    "Field test có action, đổi giá trị nhảy qua ngưỡng", conflict="JS-16")
UNV("DW-U07", "L1947", "Friend đã chặn LINE OA: tag / friend_info / trạng thái vẫn áp, action của tag vẫn chạy, scenario.start/resume bị bỏ qua", "Chỉ được ghi friend 59907930 (không chặn OA)",
    "Friend test tự chặn LINE OA", conflict="JS-5")
UNV("DW-U08", "L1947 · L2105", "unblock friend đang chặn LINE OA (blocked) → block_status về normal nhưng tin vẫn không tới; block không đổi được 'blocked'", "Không có friend test đang chặn OA",
    "Friend test tự chặn LINE OA rồi gọi unblock", conflict="JS-6 · JJ-105")
UNV("DW-U09", "L1947", "Tag có ステップ配信 chọn trực tiếp thắng action scenario cùng request; tag có action start scenario → không xác định", "Không có fixture tag kèm scenario",
    "Tag test cấu hình scenario", conflict="JS-24")
UNV("DW-U10", "L1947", "/do_action không kiểm hạn mức trước; chạm hạn mức giữa chừng vẫn 200, tin lỗi không hiện ở /conversations/detail", "Cần bot gói free sát hạn mức", "Bot free còn vài tin")
UNV("DW-U11", "L1947", "Thay đổi qua API được ghi như chủ key thao tác trên màn quản trị (操作の記録)", "Cần xem 操作履歴 trên web",
    "Xem 操作履歴 của bot 45545 trong khung giờ chạy test")
UNV("DW-U12", "L2105", "block: 1対1チャットで友だちからのメッセージを受け付けない", "Cần friend gửi tin từ app LINE", "Friend 59907930 nhắn khi đang bị block")

# ============================================================================
# SC — §6.1 ステップ配信 + block (gửi tin: step gửi ngay của fixture)
# ============================================================================
group("SC", "§6.1 ステップ配信 · block/unblock · §5.3 last_message_date · §5.4 bản ghi scenario (gửi tin: step0 của fixture, tối đa 3 lần start)")
SC_NEED = ["sc:SC", "sc:SC2", "no_following", "normal"]


@T("SC-01", "L1947 · L1961 · L1974", "scenario.start → 200; friend nhận ステップ配信 (following); step gửi ngay được gửi (即時送信のステップは…すぐ送信)", writes="yes")
def _sc01(ctx, t):
    ctx.need(SC_NEED)
    row0 = ctx.fr_row("all")
    ctx.state["lmd0"] = row0.get("last_message_date") if row0 else None
    since = ctx.since()
    ctx.state["sc1_since"] = since
    r = ctx.do([{"type": "scenario", "action": "start", "scenario_id": SC}])
    if not r.ok:
        return R("FAIL", "scenario.start %d" % SC, "200", r.short())
    t0 = time.monotonic()
    found = ctx.wait_msgs(is_step_msg("APIV1122_SC"), since, timeout=90)
    lag = time.monotonic() - t0
    st = ctx.fr_scen().get(SC)
    ctx.state["sc_started"] = True
    ctx.state["sc1_step"] = found[0] if found else None
    return judge(st == "following" and found, "POST /do_action scenario.start %d" % SC, "following + step gửi ngay có trong lịch sử",
                 "%s · status=%s · step mới=%d (thấy sau ~%.0fs)" % (r.short(), st, len(found), lag))


@T("SC-02", "L1589 · L1626", "(JV-102) last_message_date KHÔNG cập nhật khi ステップ配信 gửi tin (一斉配信とステップ配信では更新されません): so /conversations trước start và sau khi step0 xuất hiện + 15 s",
   writes="yes", conflict="JV-102")
def _sc02(ctx, t):
    ctx.need("state:sc1_step")
    time.sleep(15)
    row1 = ctx.fr_row("all")
    lmd0, lmd1 = ctx.state.get("lmd0"), row1.get("last_message_date") if row1 else None
    step_t = ctx.state["sc1_step"].get("delivery_date")
    return judge(lmd1 == lmd0, "GET /conversations trước/sau step0 của APIV1122_SC", "last_message_date không đổi (= %s)" % lmd0,
                 "trước=%s · sau=%s · step0 delivery_date=%s" % (lmd0, lmd1, step_t), "FAIL = step cập nhật last_message_date → JP L1589/L1626 sai")


@T("SC-03", "L1750", "(JJ-103) Bản ghi bắt đầu scenario: message_type scenario, data = [{scenario_name, start_day, start_time}], scenario_name = tên scenario", writes="yes", conflict="JJ-103")
def _sc03(ctx, t):
    ctx.need("state:sc_started")
    rows = new_since(ctx, ctx.state["sc1_since"], is_sc_start(sc_name(ctx, SC)))
    return R("PASS" if rows else "FAIL", "đọc /conversations/detail sau SC-01", "có 1 bản ghi [{scenario_name, start_day, start_time}]", "số bản ghi=%d · %s" % (len(rows), jdump(rows[:1], 200)))


@T("SC-04", "L1727 · L1764", "(JJ-103) L1727/L1764: message scenario luôn là mảng {type, content} → sau start KHÔNG có phần tử dạng khác. Verdict tính theo L1727/L1764",
   writes="yes", conflict="JJ-103")
def _sc04(ctx, t):
    ctx.need("state:sc_started")
    rows = new_since(ctx, ctx.state["sc1_since"], is_sc_start(sc_name(ctx, SC)))
    return judge(not rows, "đọc /conversations/detail sau SC-01", "0 phần tử ngoài {type, content}", "%d bản ghi dạng {scenario_name…}" % len(rows))


@T("SC-05", "L1750 · L1764", "Tin step: message_type scenario, data = [{type: text, content: <nội dung>}], sender LINE_OA", writes="yes")
def _sc05(ctx, t):
    ctx.need("state:sc1_step")
    m = ctx.state["sc1_step"]
    d = m.get("data")
    ok = m.get("sender") == "LINE_OA" and isinstance(d, list) and all(isinstance(e, dict) and set(e.keys()) == {"type", "content"} for e in d)
    return judge(ok, "message step0", "như claim", jdump(m, 250))


@T("SC-06", "L1177", "(thăm dò) followers_count của /scenarios cho APIV1122_SC sau khi start (có cập nhật ngay không)", writes="yes")
def _sc06(ctx, t):
    ctx.need("state:sc_started")
    before = next((s for s in ctx.scenarios if s.get("scenario_id") == SC), {})
    now = next((s for s in ctx.list_all("/scenarios", "scenarios") if s.get("scenario_id") == SC), {})
    return R("INFO", "GET /scenarios", "—", "trước %s/%s/%s → sau %s/%s/%s (followers/completed/dropped)" % (
        before.get("followers_count"), before.get("completed_count"), before.get("dropped_count"),
        now.get("followers_count"), now.get("completed_count"), now.get("dropped_count")))


@T("SC-07", "L1961 ↔ L540 · L1175", "(JV-3) stop dừng MỌI ステップ配信 đang chạy, scenario_id không giới hạn phạm vi: friend đang nhận SC, gửi stop kèm scenario_id = SC2 → SC bị dừng. Verdict tính theo L1961",
   writes="yes", conflict="JV-3")
def _sc07(ctx, t):
    ctx.need("state:sc_started")
    if ctx.fr_scen().get(SC) != "following":
        raise Skip("SC không ở trạng thái following")
    since = ctx.since()
    ctx.state["sc7_since"] = since
    r = ctx.do([{"type": "scenario", "action": "stop", "scenario_id": SC2}])
    st = ctx.fr_scen().get(SC)
    return judge(r.ok and st == "stopped", "scenario.stop scenario_id=%d (đang chạy %d)" % (SC2, SC), "SC → stopped", "%s · SC=%s" % (r.short(), st),
                 "Nếu SC vẫn following → L540/L1175 đúng (stop theo scenario_id), L1961 sai")


@T("SC-08", "L1750", "Dừng scenario ghi bản ghi stop_scenario: data = {scenario_name, …} (object)", writes="yes")
def _sc08(ctx, t):
    ctx.need("state:sc7_since")
    rows = new_since(ctx, ctx.state["sc7_since"], lambda m: m.get("message_type") == "stop_scenario")
    ok = bool(rows) and all(isinstance(m.get("data"), dict) and m["data"].get("scenario_name") for m in rows)
    return R("PASS" if ok else ("INFO" if not rows else "FAIL"), "đọc lịch sử sau SC-07", "có stop_scenario {scenario_name}", "%d bản ghi · %s" % (len(rows), jdump(rows[:1], 200)),
             "Không có bản ghi → stop qua API không ghi log (JP không nói bắt buộc)" if not rows else "")


@T("SC-09", "L870 ↔ L904", "(JV-8) L870: /friends/detail chỉ trả 「配信中のステップ配信」 → sau khi dừng, SC không còn trong scenarios[]. Verdict tính theo L870", writes="yes", conflict="JV-8")
def _sc09(ctx, t):
    ctx.need("state:sc7_since")
    sc = ctx.fr_scen()
    return judge(SC not in sc, "GET /friends/detail sau SC-07", "SC không có trong scenarios[]", "scenarios=%s" % jdump(sc),
                 "FAIL = trả cả stopped/completed (L904 đúng) → sửa L870")


@T("SC-10", "L1962", "resume start_from=3: bỏ step trước ngày 3 và step gửi ngay (1以上の場合は即時送信…もスキップ) → following, KHÔNG có step0 mới (chờ 20 s)", writes="yes")
def _sc10(ctx, t):
    ctx.need("state:sc_started")
    since = ctx.since()
    r = ctx.do([{"type": "scenario", "action": "resume", "scenario_id": SC, "start_from": 3}])
    time.sleep(20)
    new = new_since(ctx, since, is_step_msg("APIV1122_SC"))
    if new:
        ctx.add_sent(len(new), "SC-10 step0 ngoài dự kiến")
    st = ctx.fr_scen().get(SC)
    ctx.state["sc_following"] = st == "following"
    return judge(r.ok and st == "following" and not new, "scenario.resume %d start_from=3" % SC, "following, 0 step mới", "%s · %s · step mới=%d" % (r.short(), st, len(new)))


@T("SC-11", "L1945", "Nhiều action scenario trong 1 request → chỉ action khai báo CUỐI có hiệu lực: [resume SC start_from=3, stop] → dừng; [stop, resume SC start_from=3] → following", writes="yes")
def _sc11(ctx, t):
    ctx.need("state:sc_following")
    since = ctx.since()
    r1 = ctx.do([{"type": "scenario", "action": "resume", "scenario_id": SC, "start_from": 3}, {"type": "scenario", "action": "stop"}])
    s1 = ctx.fr_scen().get(SC)
    r2 = ctx.do([{"type": "scenario", "action": "stop"}, {"type": "scenario", "action": "resume", "scenario_id": SC, "start_from": 3}])
    s2 = ctx.fr_scen().get(SC)
    time.sleep(10)
    new = new_since(ctx, since, is_step_msg("APIV1122_SC"))
    if new:
        ctx.add_sent(len(new), "SC-11 step0 ngoài dự kiến")
    ctx.state["sc_following"] = s2 == "following"
    return judge(r1.ok and r2.ok and s1 != "following" and s2 == "following", "[resume, stop] · [stop, resume]", "≠following · following",
                 "%s → %s · %s → %s" % (r1.short(), s1, r2.short(), s2))


@T("SC-12", "L1947 · L2105", "(JS-12) block.block: block_status 'block'; dừng mọi ステップ配信 đang chạy; lịch sử có 「ブロックしました」; 対応ステータス KHÔNG bị gỡ", writes="yes", conflict="JS-12")
def _sc12(ctx, t):
    ctx.need(["state:sc_following", "normal"])
    x = hs_now(ctx) or first_hs(ctx, 0)
    ctx.do_ok([{"type": "handling_status", "action": "attach", "handling_status_id": x}])
    since = ctx.since()
    r = ctx.do([{"type": "block", "action": "block"}])
    conv = ctx.fr_conv()
    st = ctx.fr_scen().get(SC)
    logs = [m for m in conv.get("messages") or [] if (parse_dt(m.get("delivery_date")) or since) >= since and is_syslog(m, "ブロックしました")]
    h = (conv.get("handling_status") or {}).get("id")
    ctx.state["blocked"] = r.ok and conv.get("block_status") == "block"
    ok = ctx.state["blocked"] and st != "following" and logs and h == x
    return judge(ok, "block.block (SC following, hs=%s)" % x, "block · SC dừng · log ブロックしました · hs giữ %s" % x,
                 "%s · block_status=%s · SC=%s · log=%d · hs=%s" % (r.short(), conv.get("block_status"), st, len(logs), h),
                 "hs bị gỡ → spec detail-friend (web gỡ id_status) đúng, JP L2105 sai")


@T("SC-13", "L1589 ↔ L1607", "(JV-103 · JS-18) Khi friend 59907930 bị block: L1589 ngụ ý cần display_status=all mới lấy được friend bị chặn → danh sách mặc định KHÔNG có 59907930",
   writes="yes", conflict="JV-103 · JS-18")
def _sc13(ctx, t):
    ctx.need("state:blocked")
    d = conv_ids(ctx, {}) or []
    a = conv_ids(ctx, {"display_status": "all"}) or []
    return judge(FR not in d, "GET /conversations (mặc định) · ?display_status=all", "không có trong mặc định", "mặc định=%s · all=%s" % (FR in d, FR in a),
                 "FAIL = friend bị chặn vẫn ở display → L1589 bỏ 「やブロック」")


@T("SC-14", "L798", "/friends vẫn có friend bị エルメ chặn (エルメでブロックした友だち…も含まれます)", writes="yes")
def _sc14(ctx, t):
    ctx.need("state:blocked")
    _, ids = friend_ids(ctx, {})
    return judge(ids is not None and FR in ids, "GET /friends?limit=500", "có %d" % FR, "có=%s" % (FR in (ids or [])))


@T("SC-15", "L1415", "Push tới friend bị エルメ chặn → 422 'ブロックしていますので送信できません。'", writes="yes")
def _sc15(ctx, t):
    ctx.need("state:blocked")
    ctx.need_msgs(1)
    b = {"friend_id": FR, "messages": [{"type": "text", "text": ctx.mark + "-BLOCKED"}]}
    r = ctx.post("/messages/push", b)
    return judge(match(r, 422, "validation_error", "ブロックしていますので送信できません。"), describe("POST", "/messages/push", body=b),
                 exp_str(422, "validation_error", "ブロックしていますので送信できません。"), r.short())


@T("SC-16", "L1535", "Template tới friend bị エルメ chặn → 422 'ブロックしていますので送信できません。'", writes="yes")
def _sc16(ctx, t):
    ctx.need(["state:blocked", "tpl:TEXT"])
    ctx.need_msgs(1)
    b = {"friend_id": FR, "templates": [{"template_id": TPL_TEXT}]}
    r = ctx.post("/messages/template", b)
    return judge(match(r, 422, "validation_error", "ブロックしていますので送信できません。"), describe("POST", "/messages/template", body=b),
                 exp_str(422, "validation_error", "ブロックしていますので送信できません。"), r.short())


@T("SC-17", "L2105 · L1947", "unblock → block_status 'normal'; ステップ配信 đã dừng KHÔNG tự chạy lại", writes="yes")
def _sc17(ctx, t):
    ctx.need("state:blocked")
    since = ctx.since()
    ctx.state["unblock_since"] = since
    r = ctx.do([{"type": "block", "action": "unblock"}])
    time.sleep(10)
    bs = ctx.fr_conv().get("block_status")
    st = ctx.fr_scen().get(SC)
    ctx.state["blocked"] = bs == "block"
    ctx.state["unblocked"] = bs == "normal"
    return judge(r.ok and bs == "normal" and st != "following", "block.unblock", "normal + SC không following", "%s · %s · SC=%s" % (r.short(), bs, st))


@T("SC-18", "L1779", "(JS-17 · F-18 · thăm dò) unblock qua API có ghi log 「ブロックを解除しました」 không (L1779 liệt kê chuỗi này)", writes="yes", conflict="JS-17")
def _sc18(ctx, t):
    ctx.need("state:unblocked")
    time.sleep(10)
    rows = new_since(ctx, ctx.state["unblock_since"], lambda m: is_syslog(m, "ブロックを解除しました"))
    return R("INFO", "đọc lịch sử 20 s sau unblock", "—", "log ブロックを解除しました: %d" % len(rows), "22/11: không có log")


@T("SC-19", "L1962", "resume start_from=0 → step gửi ngay ĐƯỢC gửi (chỉ bỏ khi start_from ≥ 1); following", writes="yes")
def _sc19(ctx, t):
    ctx.need(["state:unblocked", "sc:SC"])
    ctx.need_msgs(1)
    since = ctx.since()
    r = ctx.do([{"type": "scenario", "action": "resume", "scenario_id": SC, "start_from": 0}])
    found = ctx.wait_msgs(is_step_msg("APIV1122_SC"), since, timeout=90)
    st = ctx.fr_scen().get(SC)
    ctx.state["sc_following"] = st == "following"
    return judge(r.ok and found and st == "following", "scenario.resume %d start_from=0" % SC, "step0 gửi + following", "%s · step mới=%d · %s" % (r.short(), len(found), st))


@T("SC-20", "L1947 · L1962", "start scenario ĐANG nhận → làm lại từ ngày 0 (0日目からやり直します): step0 gửi lại; start_from=5 kèm theo bị bỏ qua (start では無視)", writes="yes")
def _sc20(ctx, t):
    ctx.need("state:sc_following")
    since = ctx.since()
    r = ctx.do([{"type": "scenario", "action": "start", "scenario_id": SC, "start_from": 5}])
    found = ctx.wait_msgs(is_step_msg("APIV1122_SC"), since, timeout=90)
    st = ctx.fr_scen().get(SC)
    return judge(r.ok and found and st == "following", "scenario.start %d start_from=5 (đang following)" % SC, "step0 gửi lại + following",
                 "%s · step mới=%d · %s" % (r.short(), len(found), st))


@T("SC-21", "L1947 · L1364", "(JS-9 · JJ-101) start scenario KHÁC → dừng scenario đang chạy + xoá step chờ: start SC2 khi SC following → SC dừng, SC2 gửi step0", writes="yes", conflict="JS-9 · JJ-101")
def _sc21(ctx, t):
    ctx.need(["state:sc_following", "sc:SC2"])
    since = ctx.since()
    r = ctx.do([{"type": "scenario", "action": "start", "scenario_id": SC2}])
    found = ctx.wait_msgs(is_step_msg("APIV1122_SC2"), since, timeout=90)
    sc = ctx.fr_scen()
    ok = r.ok and sc.get(SC) != "following" and found
    return judge(ok, "scenario.start %d (đang chạy %d)" % (SC2, SC), "SC dừng · SC2 gửi step0", "%s · SC=%s SC2=%s · step SC2 mới=%d" % (
        r.short(), sc.get(SC), sc.get(SC2), len(found)), "Hệ quả cho khuyến nghị L1364 (gửi hàng loạt bằng scenario.start)")


@T("SC-22", "L1962", "(thăm dò O-11) resume start_from lớn hơn ngày step cuối (99) → ghi nhận trạng thái SC và 終了後シナリオ (JP không nói)", writes="yes")
def _sc22(ctx, t):
    ctx.need(["state:unblocked", "sc:SC"])
    ctx.need_msgs(1)
    since = ctx.since()
    r = ctx.do([{"type": "scenario", "action": "resume", "scenario_id": SC, "start_from": 99}])
    time.sleep(20)
    new2 = new_since(ctx, since, is_step_msg("APIV1122_SC2"))
    if new2:
        ctx.add_sent(len(new2), "SC-22 終了後シナリオ SC2")
    sc = ctx.fr_scen()
    return R("INFO", "scenario.resume %d start_from=99" % SC, "JP không nói", "%s · SC=%s · SC2=%s · step SC2 mới=%d" % (r.short(), sc.get(SC), sc.get(SC2), len(new2)),
             "22/11: SC completed + 終了後シナリオ SC2 chạy ngay")


@T("SC-23", "L1961", "stop (không scenario_id) → không còn ステップ配信 nào following", writes="yes")
def _sc23(ctx, t):
    ctx.need("state:sc_started")
    r = ctx.do([{"type": "scenario", "action": "stop"}])
    foll = [k for k, v in ctx.fr_scen().items() if v == "following"]
    return judge(r.ok and not foll, "scenario.stop", "0 following", "%s · following=%s" % (r.short(), foll))


UNV("SC-U01", "L1947", "Cùng friend + cùng scenario start > 10 lần / giờ → phần vượt bị bỏ qua (200)", "Ràng buộc an toàn: tối đa 3 lần scenario.start",
    "Friend test riêng, start cùng scenario 11 lần trong 1 giờ, đếm step0", conflict="JS-4")

# ============================================================================
# SD — §5.1 / §5.2 gửi tin thật tới friend 59907930
# ============================================================================
group("SD", "§5.1 / §5.2 gửi tin thật tới friend 59907930 + đọc lại ở /conversations/detail")


@T("SD-01", "L1364 · L1398", "mark_confirmed=false → không đổi 確認状態 (unconfirm trước → push → vẫn unread); tin hiện ở lịch sử như text của LINE_OA", writes="yes")
def _sd01(ctx, t):
    ctx.need_msgs(1)
    ctx.do_ok([{"type": "confirm_status", "action": "unconfirm"}])
    row0 = ctx.fr_row("all")
    ctx.state["sd_lmd0"] = row0.get("last_message_date") if row0 else None
    text = ctx.mark + "-SD01"
    since = ctx.since()
    r = ctx.post("/messages/push", {"friend_id": FR, "messages": [{"type": "text", "text": text}], "mark_confirmed": False})
    found = ctx.wait_msgs(lambda m: m.get("data") == text, since, timeout=60)
    row = ctx.fr_row("all")
    ctx.state["sd01_msg"] = found[0] if found else None
    ok = r.ok and found and found[0].get("message_type") == "text" and found[0].get("sender") == "LINE_OA" and row and row.get("confirm_status") == "unread"
    return judge(ok, "push text mark_confirmed=false", "200 · text/LINE_OA trong lịch sử · unread", "%s · tin=%d · confirm=%s" % (r.short(), len(found), row and row.get("confirm_status")))


@T("SD-02", "L1589 · L1626", "(JV-102 · thăm dò) last_message_date có đổi khi gửi qua /messages/push không (JP chỉ nói: staff trả lời tay → đổi; 一斉配信 / ステップ配信 → không)", writes="yes", conflict="JV-102")
def _sd02(ctx, t):
    ctx.need("state:sd01_msg")
    time.sleep(10)
    row = ctx.fr_row("all")
    return R("INFO", "GET /conversations trước/sau SD-01", "JP im lặng với tin API", "trước=%s · sau=%s · delivery_date tin=%s · vị trí=%s" % (
        ctx.state.get("sd_lmd0"), row and row.get("last_message_date"), ctx.state["sd01_msg"].get("delivery_date"), row and row.get("_index")))


@T("SD-03", "L1398", "mark_confirmed=true → sau khi gửi, hội thoại thành 確認済み (read)", writes="yes")
def _sd03(ctx, t):
    ctx.need_msgs(1)
    ctx.do_ok([{"type": "confirm_status", "action": "unconfirm"}])
    text = ctx.mark + "-SD03"
    since = ctx.since()
    r = ctx.post("/messages/push", {"friend_id": FR, "messages": [{"type": "text", "text": text}], "mark_confirmed": True})
    ctx.wait_msgs(lambda m: m.get("data") == text, since, timeout=30)
    row = ctx.fr_row("all")
    return judge(r.ok and row and row.get("confirm_status") == "read", "unconfirm → push mark_confirmed=true", "read", "%s · %s" % (r.short(), row and row.get("confirm_status")))


TOKENS = "{name}|[name]|[FRIEND_INFO_system_name]|[FRIEND_INFO_province]|[FRIEND_INFO_%d]|[date]|[date add=3]|[date_format=Y/n/j]|[date add=7 format=n/j]|[remain to=2026-12-31]" % SEL


@T("SD-04", "L1384 · L1777 · L1398", "Text có token: /conversations/detail lưu bản TRƯỚC khi thay; [FRIEND_INFO_<field_id>] lưu dạng ID mã hoá; mark_confirmed bỏ trống → không đổi 確認状態", writes="yes")
def _sd04(ctx, t):
    ctx.need(["field:SEL"])
    ctx.need_msgs(1)
    ctx.do_ok([{"type": "confirm_status", "action": "unconfirm"}])
    text = ctx.mark + "-SD04 " + TOKENS
    since = ctx.since()
    r = ctx.post("/messages/push", {"friend_id": FR, "messages": [{"type": "text", "text": text}]})
    found = ctx.wait_msgs(lambda m: isinstance(m.get("data"), str) and m["data"].startswith(ctx.mark + "-SD04"), since, timeout=60)
    row = ctx.fr_row("all")
    if not found:
        return R("FAIL", "push text token", "có trong lịch sử", r.short())
    got = found[0]["data"]
    enc = re.search(r"\[FRIEND_INFO_([^\]]+)\]", got.replace("[FRIEND_INFO_system_name]", "").replace("[FRIEND_INFO_province]", ""))
    enc_ok = enc is not None and enc.group(1) != str(SEL)
    rest_ok = enc is not None and got.replace(enc.group(0), "[FRIEND_INFO_%d]" % SEL) == text
    ok = bool(r.ok and enc_ok and rest_ok and row and row.get("confirm_status") == "unread")
    return judge(ok, "push text '%s'" % text, "lưu nguyên token, FRIEND_INFO_%d → mã hoá, vẫn unread" % SEL, "%s · lưu=%r · confirm=%s" % (r.short(), got, row and row.get("confirm_status")))


@T("SD-05", "L1366 · L1392 · L1777", "messages[] trộn text + image + video + audio gửi đúng thứ tự; đọc lại: message_type text / image / video / audio, data = đúng url đã gửi", writes="yes")
def _sd05(ctx, t):
    ctx.need_msgs(4)
    text = ctx.mark + "-SD05"
    msgs = [{"type": "text", "text": text}, {"type": "image", "url": MEDIA["image"]},
            {"type": "video", "url": MEDIA["video"], "preview_url": MEDIA["preview"]}, {"type": "audio", "url": MEDIA["audio"], "duration": 60000}]
    since = ctx.since()
    r = ctx.post("/messages/push", {"friend_id": FR, "messages": msgs})
    if not r.ok:
        return R("FAIL", "push 4 message", "200", r.short(), "Nếu lỗi media URL → fixture media không còn truy cập được")
    ctx.wait_msgs(lambda m: m.get("message_type") == "audio" and m.get("sender") == "LINE_OA", since, timeout=60)
    new = [m for m in new_since(ctx, since) if m.get("sender") == "LINE_OA" and is_real_msg(m)]
    seq = list(reversed(new))[:4]
    types = [m.get("message_type") for m in seq]
    datas = [m.get("data") for m in seq]
    exp_d = [text, MEDIA["image"], MEDIA["video"], MEDIA["audio"]]
    ok = types == ["text", "image", "video", "audio"] and datas[:3] == exp_d[:3] and isinstance(datas[3], str) and datas[3].split("?")[0] == MEDIA["audio"]
    return judge(ok, "push [text, image, video, audio]", "thứ tự + data = url", "types=%s · data khớp=%s · audio=%s" % (
        types, [a == b for a, b in zip(datas, exp_d)], url_prefix(datas[3]) if len(datas) > 3 else None),
        "L1737: audio có thể thêm ?duration=" if len(datas) > 3 and datas[3] != MEDIA["audio"] else "")


@T("SD-T1", "L1503 · L1506 · L1515 · L1777", "Template: [text, text+edited_content, text+edited_content \"\", nhóm] → gửi theo thứ tự; đọc lại: template → mảng phần tử · edited_content → message_type text · \"\" → giữ nội dung gốc · nhóm → nhiều tin; mark_confirmed=true → read",
   writes="yes")
def _sdt1(ctx, t):
    ctx.need(["tpl:TEXT", "tpl:GRP", "field:SEL"])
    ctx.need_msgs(5)
    ctx.do_ok([{"type": "confirm_status", "action": "unconfirm"}])
    edited = ctx.mark + "-SDT1 {name} [FRIEND_INFO_%d]" % SEL
    since = ctx.since()
    b = {"friend_id": FR, "templates": [{"template_id": TPL_TEXT}, {"template_id": TPL_TEXT, "edited_content": edited},
                                        {"template_id": TPL_TEXT, "edited_content": ""}, {"template_id": TPL_GRP}], "mark_confirmed": True}
    r = ctx.post("/messages/template", b)
    if not r.ok:
        return R("FAIL", describe("POST", "/messages/template", body=b), "200", r.short())
    ctx.wait_msgs(lambda m: m.get("message_type") == "template" and "APIV1122_GRP msg 2/2" in jdump(m.get("data"), 2000), since, timeout=60)
    new = list(reversed([m for m in new_since(ctx, since) if m.get("sender") == "LINE_OA" and is_real_msg(m)]))
    types = [m.get("message_type") for m in new]
    txt = [m for m in new if m.get("message_type") == "text" and isinstance(m.get("data"), str) and m["data"].startswith(ctx.mark + "-SDT1")]
    ctx.state["sdt1"] = {"new": new, "txt": txt}
    row = ctx.fr_row("all")
    ok = types[:5] == ["template", "text", "template", "template", "template"] and row and row.get("confirm_status") == "read"
    return judge(ok, describe("POST", "/messages/template", body=b), "types = template, text, template, template(GRP 1/2), template(GRP 2/2) · read",
                 "types=%s · confirm=%s" % (types, row and row.get("confirm_status")))


@T("SD-T2", "L1777 · L1384", "edited_content lưu bản TRƯỚC khi thay token; [FRIEND_INFO_<field_id>] lưu dạng ID mã hoá", writes="yes")
def _sdt2(ctx, t):
    ctx.need("state:sdt1")
    txt = ctx.state["sdt1"]["txt"]
    if not txt:
        return R("FAIL", "đọc lại SD-T1", "có message text edited", "không có")
    d = txt[0]["data"]
    ok = "{name}" in d and "[FRIEND_INFO_%d]" % SEL not in d and re.search(r"\[FRIEND_INFO_[^\]]+\]", d)
    return judge(bool(ok), "đọc lại SD-T1", "giữ {name}, FRIEND_INFO mã hoá", repr(d))


@T("SD-T3", "L1503 · L1750 · L1764", "Template nhóm gửi thành nhiều message liên tiếp, mỗi message là mảng {type, content}", writes="yes")
def _sdt3(ctx, t):
    ctx.need("state:sdt1")
    grp = [m for m in ctx.state["sdt1"]["new"] if m.get("message_type") == "template" and "APIV1122_GRP" in jdump(m.get("data"), 2000)]
    ok = len(grp) >= 2 and all(isinstance(m.get("data"), list) and all(isinstance(e, dict) and set(e) == {"type", "content"} for e in m["data"]) for m in grp)
    return judge(ok, "đọc lại SD-T1", "≥ 2 message của APIV1122_GRP", "%d message · %s" % (len(grp), jdump([m.get("data") for m in grp], 300)))


@T("SD-T4", "L1517 · L1409 · L1529", "edited_content > 5.000: 200 rồi gửi lỗi → KHÔNG xuất hiện ở /conversations/detail (送信に失敗したメッセージは表示されません)", writes="yes")
def _sdt4(ctx, t):
    ctx.need("tpl:TEXT")
    ctx.need_msgs(1)
    edited = ctx.mark + "-SDT4" + "x" * 5100
    since = ctx.since()
    r = ctx.post("/messages/template", {"friend_id": FR, "templates": [{"template_id": TPL_TEXT, "edited_content": edited}]})
    time.sleep(30)
    found = new_since(ctx, since, lambda m: isinstance(m.get("data"), str) and m["data"].startswith(ctx.mark + "-SDT4"))
    return judge(r.ok and not found, "template edited_content %d ký tự" % len(edited), "200 + không có trong lịch sử", "%s · có=%d" % (r.short(), len(found)))


UNV("SD-U01", "L1384", "Token được thay bằng giá trị thật khi gửi ({name}, [FRIEND_INFO_*], [date…], [remain…]; friend chưa có giá trị → rỗng)", "API chỉ cho xem bản lưu trước khi thay",
    "Xem tin SD-04 / SD-T1 trên app LINE của friend 59907930")
UNV("SD-U02", "L1384", "URL trong text được rút gọn theo cài đặt bot / template", "Cần xem tin trên LINE", "Gửi text có URL, xem trên LINE")
UNV("SD-U03", "L1398 · L1518", "Cài đặt 「返信時の自動確認済み変更」 không áp dụng cho tin API", "Không biết bot đang bật hay tắt cài đặt", "Bật cài đặt trên web rồi chạy lại SD-01")
UNV("SD-U04", "L1362", "Tin trong hàng đợi thường gửi tới LINE trong vài giây", "Chỉ đo được thời điểm xuất hiện trong lịch sử (ghi ở note SC-01)", "So thời điểm nhận trên app LINE")

# ============================================================================
# ID — §2.6 冪等性（Idempotency-Key）
# ============================================================================
group("ID", "§2.6 冪等性（Idempotency-Key） — dùng /do_action favorite (không gửi tin) + 1 push / 1 template thật")
FAV_BODY = json.dumps({"lmessage_friend_ids": [FR], "actions": [FAV_ADD]}, ensure_ascii=False)


@T("ID-01", "L680 · L671", "Gửi lại cùng key + cùng body → trả response đã lưu kèm header Idempotency-Replayed: true", writes="yes")
def _id01(ctx, t):
    k = ctx.mark + "-ID01"
    r1 = ctx.post("/do_action", raw=FAV_BODY, idem=k)
    r2 = ctx.post("/do_action", raw=FAV_BODY, idem=k)
    ctx.state["id01"] = (k, r1, r2) if r1.ok else None
    return judge(r1.ok and not r1.replayed and r2.ok and r2.replayed, "POST /do_action favorite.add ×2, Idempotency-Key giống nhau", "lần 1 không replay · lần 2 replay",
                 "%s / %s" % (r1.short(), r2.short()))


@T("ID-02", "L670 · L680", "Replay: body giữ request_id lần đầu; header X-Request-Id là ID mới của lần gọi này", writes="yes")
def _id02(ctx, t):
    ctx.need("state:id01")
    k, r1, r2 = ctx.state["id01"]
    ok = r2.rid == r1.rid and r2.h("X-Request-Id") and r2.h("X-Request-Id") != r1.rid
    return judge(ok, "so ID-01", "body2.request_id = body1.request_id ≠ header2", "body1=%s body2=%s header2=%s" % (r1.rid, r2.rid, r2.h("X-Request-Id")))


@T("ID-03", "L680 · L671", "Replay KHÔNG thực thi lại: favorite.remove (không key) rồi gửi lại request favorite.add cùng key → favorite vẫn 'no'", writes="yes")
def _id03(ctx, t):
    ctx.need("state:id01")
    k = ctx.state["id01"][0]
    ctx.do_ok([{"type": "favorite", "action": "remove"}])
    r = ctx.post("/do_action", raw=FAV_BODY, idem=k)
    fav = ctx.fr_conv().get("favorite")
    return judge(r.ok and r.replayed and fav == "no", "remove → replay add (key ID-01)", "replay + favorite 'no'", "%s · favorite=%s" % (r.short(), fav))


@T("ID-04", "L680 · L723", "Cùng key, body khác → 409 conflict", writes="yes", conflict="JV-1")
def _id04(ctx, t):
    ctx.need("state:id01")
    r = ctx.post("/do_action", {"lmessage_friend_ids": [FR], "actions": [{"type": "favorite", "action": "remove"}]}, idem=ctx.state["id01"][0])
    return judge(r.status == 409 and r.code == "conflict", "key ID-01 + body favorite.remove", "409 conflict", r.short())


@T("ID-05", "L680", "(chỉ JP) Cùng nội dung nhưng đổi thứ tự key JSON / khoảng trắng → coi là body khác → 409 conflict", writes="yes", conflict="JV-1")
def _id05(ctx, t):
    ctx.need("state:id01")
    k = ctx.state["id01"][0]
    reorder = json.dumps({"actions": [FAV_ADD], "lmessage_friend_ids": [FR]}, ensure_ascii=False)
    spaced = FAV_BODY.replace(", ", ",  ")
    a = ctx.post("/do_action", raw=reorder, idem=k)
    b = ctx.post("/do_action", raw=spaced, idem=k)
    ok = a.status == 409 and a.code == "conflict" and b.status == 409 and b.code == "conflict"
    return judge(ok, "key ID-01 + body đổi thứ tự key · thêm khoảng trắng", "409 conflict ×2", "%s / %s" % (a.short(), b.short()))


@T("ID-06", "L680 · L723", "Cùng key + cùng body nhưng khác path (/messages/template) → 409 conflict (メソッド・パス・ボディ)", writes="yes")
def _id06(ctx, t):
    ctx.need("state:id01")
    r = ctx.post("/messages/template", raw=FAV_BODY, idem=ctx.state["id01"][0])
    return judge(r.status == 409 and r.code == "conflict", "POST /messages/template body=body ID-01 + key ID-01", "409 conflict", r.short())


@T("ID-07", "L684", "Key được trim 2 đầu: '  K  ' và 'K' là cùng 1 key → replay", writes="yes")
def _id07(ctx, t):
    k = ctx.mark + "-ID07"
    r1 = ctx.post("/do_action", raw=FAV_BODY, idem=k)
    r2 = ctx.post("/do_action", raw=FAV_BODY, idem="  %s  " % k)
    return judge(r1.ok and r2.ok and r2.replayed, "key 'K' rồi '  K  '", "lần 2 replay", "%s / %s" % (r1.short(), r2.short()))


@T("ID-08", "L681 · L741 · L2391", "Key 101 ký tự → 400 invalid_request 'Idempotency-Key must be at most 100 characters.'", writes="guard")
def _id08(ctx, t):
    r = ctx.post("/do_action", raw=FAV_BODY, idem="k" * 101)
    return judge(match(r, 400, "invalid_request", "Idempotency-Key must be at most 100 characters."), "key 101 ký tự",
                 exp_str(400, "invalid_request", "Idempotency-Key must be at most 100 characters."), r.short())


@T("ID-09", "L681 · L684", "Key đúng 100 ký tự (sau trim) → hợp lệ (200)", writes="yes")
def _id09(ctx, t):
    k = (ctx.mark + "-ID09-" + "a" * 100)[:100]
    r = ctx.post("/do_action", raw=FAV_BODY, idem=" %s " % k)
    return judge(r.ok, "key ' ' + 100 ký tự + ' '", "200", r.short())


for _tid, _val, _lbl in (("ID-10", "", "rỗng"), ("ID-11", "    ", "chỉ khoảng trắng")):
    @T(_tid, "L684", "Key %s → coi như không gửi key: 2 lần đều thực thi, không có Idempotency-Replayed" % _lbl, writes="yes")
    def _idempty(ctx, t, val=_val):
        r1 = ctx.post("/do_action", raw=FAV_BODY, idem=val)
        r2 = ctx.post("/do_action", raw=FAV_BODY, idem=val)
        return judge(r1.ok and r2.ok and not r1.replayed and not r2.replayed and r1.rid != r2.rid, "favorite.add ×2 với key %r" % val,
                     "200/200, không replay, request_id khác nhau", "%s / %s" % (r1.short(), r2.short()))


@T("ID-12", "L680", "Lần đầu lỗi 4xx thì kết quả không được lưu: cùng key gửi body đã sửa → thực thi bình thường (không replay)", writes="yes")
def _id12(ctx, t):
    k = ctx.mark + "-ID12"
    r1 = ctx.post("/do_action", {"lmessage_friend_ids": [FR], "actions": []}, idem=k)
    r2 = ctx.post("/do_action", raw=FAV_BODY, idem=k)
    return judge(r1.status == 422 and r2.ok and not r2.replayed, "key K: body lỗi (422) → body đúng", "422 → 200 không replay", "%s / %s" % (r1.short(), r2.short()))


@T("ID-13", "L684", "Key phân biệt theo API key: key bot khác dùng cùng giá trị + cùng body → KHÔNG replay (404 friend không thuộc bot đó)", writes="guard")
def _id13(ctx, t):
    ctx.need(["state:id01", "key:otherbot"])
    r = ctx.post("/do_action", raw=FAV_BODY, idem=ctx.state["id01"][0], key="otherbot")
    return judge(r.status == 404 and not r.replayed, "key bot khác + key ID-01 + body ID-01", "404, không replay", r.short())


@T("ID-14", "L681", "(thăm dò) GET kèm Idempotency-Key → bị bỏ qua (JP chỉ nêu 3 endpoint POST)")
def _id14(ctx, t):
    k = ctx.mark + "-ID14"
    a = ctx.get("/tags", {"limit": 1}, headers={"Idempotency-Key": k})
    b = ctx.get("/tags", {"limit": 1}, headers={"Idempotency-Key": k})
    return R("PASS" if a.ok and b.ok and not b.replayed and a.rid != b.rid else "INFO", "GET /tags ×2 cùng Idempotency-Key", "200/200, không replay",
             "%s / %s" % (a.short(), b.short()))


@T("ID-15", "L650", "(chỉ JP) Request gửi lại (replay) cũng tính 1 request vào hạn mức ghi: X-RateLimit-Remaining giảm 1 ở lần replay", writes="yes")
def _id15(ctx, t):
    ctx.need("state:id01")
    a = ctx.do([])
    b = ctx.post("/do_action", raw=FAV_BODY, idem=ctx.state["id01"][0])
    c = ctx.do([])
    seq = [a.remaining, b.remaining, c.remaining]
    if None in seq or a.reset != b.reset or b.reset != c.reset:
        return R("INFO", "POST 422 → replay → POST 422", "giảm 1 mỗi bước", "Remaining=%s Reset=%s/%s/%s" % (seq, a.reset, b.reset, c.reset), "Qua đầu phút giữa chừng → chạy lại")
    if a.remaining - 1 == b.remaining and b.remaining - 1 == c.remaining:
        v = "PASS"
    elif a.remaining == b.remaining and b.remaining - 1 == c.remaining:
        v = "FAIL"
    else:
        v = "INFO"
    return R(v, "POST 422 → replay (key ID-01) → POST 422", "Remaining: n → n−1 → n−2", "Remaining=%s · replay=%s" % (seq, b.replayed),
             "INFO = chuỗi không liên tục (có thể nhiều bộ đếm — F-03)" if v == "INFO" else "")


@T("ID-16", "L680 · L724", "Lần đầu đang xử lý → 409 in_progress: 4 request push đồng thời cùng key → đúng 1 lần thực thi, còn lại 409 in_progress (hoặc replay)", writes="yes")
def _id16(ctx, t):
    ctx.need_msgs(4)
    k = ctx.mark + "-ID16"
    raw = json.dumps({"friend_id": FR, "messages": [{"type": "image", "url": MEDIA["image"]}]}, ensure_ascii=False)
    with cf.ThreadPoolExecutor(4) as ex:
        rs = list(ex.map(lambda i: ctx.post("/messages/push", raw=raw, idem=k), range(4)))
    execd = sum(1 for r in rs if r.ok and not r.replayed)
    inprog = sum(1 for r in rs if r.status == 409 and r.code == "in_progress")
    return judge(execd == 1 and inprog >= 1, "4 × push image đồng thời, cùng key", "1 thực thi + ≥1 409 in_progress", jdump([r.short() for r in rs], 600),
                 "message 409 in_progress: %r" % next((r.msg for r in rs if r.code == "in_progress"), None))


@T("ID-17", "L1399 · L1362 · L680", "/messages/push gửi lại cùng key → không gửi trùng (lịch sử chỉ có 1 tin)", writes="yes")
def _id17(ctx, t):
    ctx.need_msgs(2)
    k = ctx.mark + "-ID17"
    text = ctx.mark + "-ID17"
    raw = json.dumps({"friend_id": FR, "messages": [{"type": "text", "text": text}]}, ensure_ascii=False)
    since = ctx.since()
    r1 = ctx.post("/messages/push", raw=raw, idem=k)
    ctx.wait_msgs(lambda m: m.get("data") == text, since, timeout=40)
    r2 = ctx.post("/messages/push", raw=raw, idem=k)
    time.sleep(10)
    n = len(new_since(ctx, since, lambda m: m.get("data") == text))
    return judge(r1.ok and r2.replayed and n == 1, "push text ×2 cùng key", "lần 2 replay, lịch sử 1 tin", "%s / %s · số tin=%d" % (r1.short(), r2.short(), n))


@T("ID-18", "L1519 · L681", "/messages/template hỗ trợ Idempotency-Key: gửi lại cùng key → replay, không gửi trùng", writes="yes")
def _id18(ctx, t):
    ctx.need("tpl:TEXT")
    ctx.need_msgs(2)
    k = ctx.mark + "-ID18"
    raw = json.dumps({"friend_id": FR, "templates": [{"template_id": TPL_TEXT, "edited_content": k}]}, ensure_ascii=False)
    since = ctx.since()
    r1 = ctx.post("/messages/template", raw=raw, idem=k)
    ctx.wait_msgs(lambda m: m.get("data") == k, since, timeout=40)
    r2 = ctx.post("/messages/template", raw=raw, idem=k)
    time.sleep(10)
    n = len(new_since(ctx, since, lambda m: m.get("data") == k))
    return judge(r1.ok and r2.replayed and n == 1, "template ×2 cùng key", "replay, 1 tin", "%s / %s · số tin=%d" % (r1.short(), r2.short(), n))


@T("ID-19", "L684", "(thăm dò) Key có ký tự ngoài khuyến nghị (khoảng trắng giữa, ký hiệu) → ghi nhận", writes="yes")
def _id19(ctx, t):
    k = ctx.mark + " ID19!#"
    r1 = ctx.post("/do_action", raw=FAV_BODY, idem=k)
    r2 = ctx.post("/do_action", raw=FAV_BODY, idem=k)
    return R("INFO", "favorite.add ×2 key %r" % k, "JP chỉ khuyến nghị A–Z a–z 0–9 - _", "%s / %s" % (r1.short(), r2.short()))


UNV("ID-U01", "L680", "Kết quả 2xx lưu ≥ 24 giờ rồi xoá định kỳ", "Cần chờ 24 giờ", "Gửi lại key ID-01 sau 24 giờ")
UNV("ID-U02", "L680", "Lần đầu chạy > 60 s chưa xong → giải phóng key, gửi lại được thực thi", "Không tạo được request treo > 60 s", "Dev giả lập")
UNV("ID-U03", "L680 · L731", "Lần đầu 5xx: không lưu, gửi lại được thực thi; có thể đã thực thi 1 phần", "Không tái hiện được 500 cho POST hợp lệ", "Dev giả lập", conflict="JV-2")
UNV("ID-U04", "L741 · L727", "500 server_error dạng JSON 'Internal server error'", "Không chủ động gây 500 (RQ-15 ghi nhận nếu gặp)", "Dev giả lập")

# ============================================================================
# RL — §2.5 レート制限 (chỉ 1 lần vượt 60 POST bằng request 422)
# ============================================================================
group("RL", "§2.5 レート制限 — đếm theo LOA, fixed window; 1 lần duy nhất vượt 60 POST/phút bằng POST /do_action không hợp lệ (≤ 70 request)")
BAD_POST = json.dumps({"lmessage_friend_ids": [FR], "actions": []})


def _same_window(*rs):
    return len({r.reset for r in rs}) == 1 and all(r.remaining is not None for r in rs)


@T("RL-01", "L651", "Các key cùng LOA dùng chung hạn mức đọc: GET key full → read → full: Remaining giảm liên tục 1, 1")
def _rl01(ctx, t):
    ctx.need("key:read")
    a = ctx.get("/handling-statuses")
    b = ctx.get("/handling-statuses", key="read")
    c = ctx.get("/handling-statuses")
    if not _same_window(a, b, c):
        return R("INFO", "GET full → read → full", "cùng cửa sổ", "Reset khác nhau — chạy lại")
    seq = [a.remaining, b.remaining, c.remaining]
    if seq[0] - 1 == seq[1] and seq[1] - 1 == seq[2]:
        v = "PASS"
    elif seq[0] - 1 == seq[2] and seq[1] != seq[0] - 1:
        v = "FAIL"
    else:
        v = "INFO"
    return R(v, "GET /handling-statuses: full → read → full", "n → n−1 → n−2", "Remaining=%s" % seq, "INFO = nhiễu (request khác cùng bot / nhiều bộ đếm F-03)" if v == "INFO" else "")


@T("RL-02", "L651", "Đọc và ghi đếm riêng: POST 422 → GET → POST 422: Remaining của POST giảm đúng 1, Limit 60 / 300")
def _rl02(ctx, t):
    a = ctx.post("/do_action", raw=BAD_POST)
    g = ctx.get("/handling-statuses")
    b = ctx.post("/do_action", raw=BAD_POST)
    if not _same_window(a, b):
        return R("INFO", "POST → GET → POST", "cùng cửa sổ", "Reset khác nhau — chạy lại")
    ok = a.remaining - 1 == b.remaining and a.limit == 60 and g.limit == 300
    return judge(ok, "POST 422 → GET → POST 422", "POST n → n−1; Limit 60/300", "POST %s→%s · GET Remaining=%s Limit=%s/%s" % (a.remaining, b.remaining, g.remaining, a.limit, g.limit))


@T("RL-03", "L651", "400 (Content-Type sai), 401, 403 không tính vào hạn mức ghi: POST 422 → [400 CT, 401, 403] → POST 422: Remaining chỉ giảm 1")
def _rl03(ctx, t):
    a = ctx.post("/do_action", raw=BAD_POST)
    x1 = ctx.post("/do_action", raw=BAD_POST, ctype=None)
    x2 = ctx.post("/do_action", raw=BAD_POST, key=("lit", "lme_live_sk_" + "0" * 32))
    x3 = ctx.post("/do_action", raw=BAD_POST, key="read") if ctx.c.keys.get("read") else None
    b = ctx.post("/do_action", raw=BAD_POST)
    if not _same_window(a, b):
        return R("INFO", "POST → 400/401/403 → POST", "cùng cửa sổ", "Reset khác nhau — chạy lại")
    ok = a.remaining - 1 == b.remaining
    return judge(ok, "POST 422 → 400 CT · 401 · 403 → POST 422", "n → n−1", "%s → %s · giữa: %s / %s / %s" % (a.remaining, b.remaining, x1.status, x2.status, x3.status if x3 else "không có key read"))


@T("RL-04", "L651", "401 không tính vào hạn mức đọc: GET → 2 GET key sai → GET: Remaining chỉ giảm 1")
def _rl04(ctx, t):
    a = ctx.get("/handling-statuses")
    for _ in range(2):
        ctx.get("/handling-statuses", key=("lit", "lme_live_sk_" + "0" * 32))
    b = ctx.get("/handling-statuses")
    if not _same_window(a, b):
        return R("INFO", "GET → 401 ×2 → GET", "cùng cửa sổ", "Reset khác nhau — chạy lại")
    return judge(a.remaining - 1 == b.remaining, "GET → 401 ×2 → GET", "n → n−1", "%s → %s" % (a.remaining, b.remaining))


@T("RL-05", "L651 · L657 · L726 · L675", "Vượt 60 POST trong 1 phút (fixed window) → 429 rate_limited. Bắn tối đa %d POST /do_action không hợp lệ (422, không tác dụng phụ) ngay đầu 1 phút" % RL_BURST_MAX,
   writes="no", conflict="F-03")
def _rl05(ctx, t):
    if ctx.state.get("rl_done"):
        raise Skip("đã chạy burst 1 lần")
    g = ctx.get("/handling-statuses")
    ctx.sync_clock()
    if g.reset:
        wait = g.reset - ctx.now().timestamp() + 0.8
        if 0 < wait <= 62:
            time.sleep(wait)
    ctx.state["rl_done"] = True
    t0 = time.monotonic()

    def one(i):
        return ctx.c.request("POST", "/do_action", raw=BAD_POST, bypass=True, retry429=False, test=t.id)
    with cf.ThreadPoolExecutor(5) as ex:
        rs = list(ex.map(one, range(RL_BURST_MAX)))
    for _ in rs:
        ctx.c.limiter.note("write")
    dur = time.monotonic() - t0
    st = collections.Counter(r.status for r in rs)
    r429 = [r for r in rs if r.status == 429]
    ctx.state["rl"] = {"rs": rs, "r429": r429, "dur": dur, "reset": rs[0].reset if rs else None}
    windows = collections.Counter(r.reset for r in rs)
    ok = bool(r429) and st.get(422, 0) <= 60
    return judge(ok, "%d × POST /do_action actions=[] (5 luồng, %.1f s)" % (RL_BURST_MAX, dur), "≤ 60 × 422 rồi 429",
                 "status=%s · cửa sổ Reset=%s" % (jdump(dict(st)), jdump(dict(windows))),
                 "Không có 429 → không đếm theo LOA (F-03: đếm theo node)" if not r429 else "")


@T("RL-06", "L675 · L669 · L741 · L726", "429: error.code rate_limited, có Retry-After (giây, ≥1), X-RateLimit-Remaining 0, Limit 60; message (JP chỉ có mẫu read) → ghi nhận")
def _rl06(ctx, t):
    ctx.need("state:rl")
    r429 = ctx.state["rl"]["r429"]
    if not r429:
        raise Skip("burst RL-05 không gặp 429")
    r = r429[0]
    ra = r.intv("Retry-After")
    ok = r.code == "rate_limited" and ra is not None and ra >= 1 and r.remaining == 0 and r.limit == 60
    return judge(ok, "response 429 đầu tiên của RL-05", "rate_limited · Retry-After ≥1 · Remaining 0 · Limit 60",
                 "%s · Retry-After=%s Remaining=%s Limit=%s" % (r.short(), ra, r.remaining, r.limit),
                 "JP L741 mẫu: 'Rate limit exceeded: 300 requests/minute (read)' — nhóm ghi thực tế: %r" % r.msg)


@T("RL-07", "L669 · L668", "Retry-After = số giây tới lúc reset (≈ X-RateLimit-Reset − thời điểm response, sai số ±2 s)")
def _rl07(ctx, t):
    ctx.need("state:rl")
    r429 = ctx.state["rl"]["r429"]
    if not r429:
        raise Skip("burst RL-05 không gặp 429")
    out = []
    for r in r429[:5]:
        try:
            dts = email.utils.parsedate_to_datetime(r.h("Date")).timestamp()
        except Exception:
            dts = None
        out.append((r.intv("Retry-After"), (r.reset - dts) if (dts and r.reset) else None))
    ok = all(a is not None and b is not None and abs(a - b) <= 2 for a, b in out)
    return judge(ok, "5 response 429", "|Retry-After − (Reset − Date)| ≤ 2", jdump(out))


@T("RL-08", "L649", "Request bị 429 KHÔNG được xử lý: ngay trong cửa sổ đã vượt, gửi favorite đảo trạng thái → 429 và favorite không đổi", writes="guard")
def _rl08(ctx, t):
    ctx.need("state:rl")
    rl = ctx.state["rl"]
    if not rl["r429"]:
        raise Skip("burst RL-05 không gặp 429")
    ctx.sync_clock()
    if rl["reset"] and rl["reset"] - ctx.now().timestamp() < 4:
        raise Skip("cửa sổ sắp reset — không kiểm được")
    fav = ctx.fr_conv().get("favorite")
    flip = {"type": "favorite", "action": "remove" if fav == "yes" else "add"}
    r = ctx.c.request("POST", "/do_action", body={"lmessage_friend_ids": [FR], "actions": [flip]}, bypass=True, retry429=False, test=t.id)
    ctx.c.limiter.note("write")
    fav2 = ctx.fr_conv().get("favorite")
    if r.status != 429:
        return R("INFO", "favorite %s trong cửa sổ đã vượt" % flip["action"], "429", "%s · favorite %s → %s" % (r.short(), fav, fav2),
                 "Không bị 429 (nhiều bộ đếm?) → không kiểm được")
    return judge(fav2 == fav, "favorite %s trong cửa sổ đã vượt" % flip["action"], "429 + favorite giữ nguyên", "%s · favorite %s → %s" % (r.short(), fav, fav2))


@T("RL-09", "L651 · L538", "(F-03) Hạn mức đếm theo LOA (1 bộ đếm): các giá trị X-RateLimit-Remaining của 422 trong burst không lặp lại", conflict="F-03")
def _rl09(ctx, t):
    ctx.need("state:rl")
    rs = [r for r in ctx.state["rl"]["rs"] if r.status == 422]
    rem = [r.remaining for r in rs]
    dup = {k: v for k, v in collections.Counter(rem).items() if v > 1}
    return judge(not dup and rs, "Remaining của %d response 422" % len(rs), "không giá trị nào lặp", "lặp: %s" % (jdump(dup) if dup else "không"),
                 "Giá trị lặp ⇒ nhiều bộ đếm song song (node), L651 「LOA単位」 không đúng thực tế")


@T("RL-10", "L651 · L668", "Fixed window: qua mốc X-RateLimit-Reset thì đếm lại từ đầu → POST đầu tiên có Remaining = 59")
def _rl10(ctx, t):
    ctx.need("state:rl")
    reset = ctx.state["rl"].get("reset")
    ctx.sync_clock()
    if reset:
        wait = reset - ctx.now().timestamp() + 1.0
        if 0 < wait <= 65:
            time.sleep(wait)
    r = ctx.c.request("POST", "/do_action", raw=BAD_POST, bypass=True, retry429=False, test=t.id)
    return judge(r.status == 422 and r.remaining == 59, "POST 422 ngay sau Reset", "422 + Remaining 59", "%s · Remaining=%s" % (r.short(), r.remaining))


UNV("RL-U01", "L649", "Response 429 không hiện ở 送信エラー一覧 trên màn quản trị", "Màn web", "Mở 送信エラー一覧 sau RL-05")
UNV("RL-U02", "L650", "Thao tác trên màn quản trị không tính vào hạn mức; hạn mức không đổi theo gói", "Cần thao tác web / bot gói khác", "So Remaining trước/sau thao tác web; so key bot gói free")
UNV("RL-U03", "L656 · L726", "Vượt 300 GET/phút → 429 'Rate limit exceeded: 300 requests/minute (read)'", "Ràng buộc an toàn: không burst GET hàng trăm request",
    "Môi trường riêng: 310 GET tuần tự trong 1 phút", conflict="F-03")


# ============================================================================
# Runner
# ============================================================================
DEPENDS = {"PA-": "PV-00", "TA-": "TV-00"}


def check_registry():
    ids = [t.id for t in TESTS]
    dup = [k for k, v in collections.Counter(ids).items() if v > 1]
    if dup:
        raise SystemExit("ID test bị trùng: %s" % dup)
    for t in TESTS:
        if not re.match(r"^L\d", t.ref):
            raise SystemExit("ref không bắt đầu bằng L<n>: %s %s" % (t.id, t.ref))
        if t.kind == "test" and not callable(t.fn):
            raise SystemExit("test không có hàm: %s" % t.id)
        if t.writes not in WRITES_LABEL:
            raise SystemExit("writes sai: %s %s" % (t.id, t.writes))


def select(args):
    tests = list(TESTS)
    if args.only:
        pfx = [p.strip() for p in args.only.split(",") if p.strip()]
        chosen = [t for t in tests if any(t.id.startswith(p) or t.group == p for p in pfx)]
        ids = {t.id for t in chosen}
        for pre, dep in DEPENDS.items():
            if any(i.startswith(pre) for i in ids) and dep not in ids:
                ids.add(dep)
        tests = [t for t in tests if t.id in ids]
    return tests


def rotate(path):
    if os.path.exists(path):
        base, ext = os.path.splitext(path)
        os.replace(path, "%s.prev-%s%s" % (base, now_jst().strftime("%Y%m%d-%H%M%S"), ext))


def save_results(ctx, path, extra=None):
    obj = ctx.results
    _write_json(path, obj, scrub=ctx.c.scrub)
    if extra is not None:
        _write_json(os.path.splitext(path)[0] + "-summary.json", extra, scrub=ctx.c.scrub)


def summary(ctx, started, rest):
    v = collections.Counter(r["verdict"] for r in ctx.results)
    by_g = collections.OrderedDict()
    for r in ctx.results:
        by_g.setdefault(r["group"], collections.Counter())[r["verdict"]] += 1
    return {"started": iso(started), "ended": iso(now_jst()), "requests": ctx.c.n_requests, "verdicts": dict(v),
            "by_group": {g: dict(c) for g, c in by_g.items()}, "messages_sent": ctx.msg_sent, "scenario_starts": ctx.sc_starts,
            "restore_ok": rest.get("ok") if rest else None, "restore_diff_after": rest.get("diff_after") if rest else None,
            "sentinel_ok": ctx.sentinel_ok, "tpl_sentinel_ok": ctx.tpl_sentinel_ok, "fixtures": ctx.fix}


def run(args):
    out = os.path.abspath(args.out or HERE)
    os.makedirs(out, exist_ok=True)
    env = args.env or DEFAULT_ENV
    if not os.path.exists(env):
        print("Không thấy file .env: %s" % env)
        return 2
    keys = load_env(env)
    if not keys.get("full"):
        print("Thiếu LME_API_KEY_FULL trong .env → dừng.")
        return 2
    print("Key: " + " · ".join("%s=%s" % (a, "có" if keys.get(a) else "thiếu") for a in KEY_NAMES))
    res_path = os.path.join(out, "_live-results.json")
    ev_path = os.path.join(out, "_live-evidence.jsonl")
    for p in (res_path, ev_path, os.path.join(out, "_restore.json"), os.path.join(out, "_live-results-summary.json")):
        rotate(p)
    client = Client(keys, ev_path)
    client.allow_builtin_neg = bool(args.allow_builtin_negative)
    ctx = Ctx(client, out, args)
    started = now_jst()
    tests = select(args)
    rest = None
    print("Chạy %d test (%s) → %s" % (len(tests), "chỉ không ghi" if args.no_write else "có ghi", out))
    try:
        ctx.cur = "PREFLIGHT"
        preflight(ctx)
        print("Preflight OK · fixture: %s" % jdump(ctx.fix, 600))
        print("Snapshot friend %d: tags=%d · hs=%s · display=%s · block=%s · favorite=%s · confirm=%s · following=%s" % (
            FR, len(ctx.snapshot["tags"]), (ctx.snapshot["handling_status"] or {}).get("id"), ctx.snapshot["display_status"],
            ctx.snapshot["block_status"], ctx.snapshot["favorite"], ctx.snapshot["confirm_status"], ctx.state.get("snap_following")))
        last_group = None
        for t in tests:
            if t.group != last_group:
                last_group = t.group
                print("\n== %s — %s" % (t.group, GROUPS.get(t.group, "")))
                if not args.no_write and any(x.group == t.group and x.writes != "no" for x in tests):
                    ctx.cur = t.group
                    ctx.reconcile()
            ctx.cur = t.id
            ctx.notes = []
            if t.kind == "unv":
                res = R("UNVERIFIABLE", "", "", "", "Lý do: %s · Cách verify: %s" % (t.reason, t.how))
            elif args.no_write and t.writes != "no":
                res = R("SKIP", note="--no-write: test có ghi dữ liệu (%s)" % WRITES_LABEL[t.writes])
            else:
                try:
                    res = t.fn(ctx, t)
                    if not isinstance(res, dict):
                        res = R("SKIP", note="Lỗi script: test không trả kết quả")
                except Skip as e:
                    res = R("SKIP", note=str(e))
                except SafetyAbort as e:
                    res = R("SKIP", note="CHẶN AN TOÀN (request không được gửi): %s" % e)
                except KeyboardInterrupt:
                    raise
                except Exception as e:
                    tb = traceback.format_exc().strip().splitlines()
                    res = R("SKIP", note="Lỗi script: %s: %s @ %s" % (type(e).__name__, e, " | ".join(tb[-3:])))
            rec = ctx.record(t, res, "; ".join(ctx.notes))
            print("[%-12s] %-14s %s" % (rec["verdict"], t.id, (rec["actual"] or rec["note"])[:150]))
            save_results(ctx, res_path)
    except SafetyAbort as e:
        print("\nDỪNG AN TOÀN: %s" % e)
    except Skip as e:
        print("\nDỪNG: preflight không đọc được dữ liệu cần thiết: %s" % e)
    except KeyboardInterrupt:
        print("\nBị ngắt (Ctrl+C) → chuyển sang khôi phục.")
    finally:
        try:
            ctx.cur = "RESTORE"
            if args.no_write:
                rest = {"note": "--no-write: không khôi phục, chỉ so trạng thái", "snapshot": ctx.snapshot}
                if ctx.snapshot is not None:
                    try:
                        after = state_of(ctx)
                        rest["after"] = after
                        rest["diff_after"] = diff_state(ctx.snapshot, after)
                        rest["ok"] = not rest["diff_after"]
                    except Exception as e:
                        rest["error"] = str(e)
                _write_json(os.path.join(out, "_restore.json"), rest, scrub=client.scrub)
            else:
                print("\n== Khôi phục friend %d …" % FR)
                rest = restore(ctx)
                print("Khôi phục: %s%s" % ("OK" if rest.get("ok") else "CÒN LỆCH",
                                           "" if rest.get("ok") else " → " + "; ".join(rest.get("diff_after") or [rest.get("error", "")])))
        except Exception as e:
            print("Lỗi khi khôi phục: %s" % e)
        summ = summary(ctx, started, rest)
        save_results(ctx, res_path, summ)
        print("\nKết quả: %s" % jdump(summ["verdicts"]))
        print("Tin đã gửi tới %d: %d/%d · scenario.start: %d/%d · request: %d" % (FR, ctx.msg_sent, MSG_CAP, ctx.sc_starts, SC_START_CAP, ctx.c.n_requests))
        print("File: %s · %s · %s" % (res_path, ev_path, os.path.join(out, "_restore.json")))
    return 0


# ============================================================================
# Dry-run / plan
# ============================================================================
def dry_run(args):
    tests = select(args)
    print("DRY-RUN — không gọi mạng, không đọc .env. %d test (%s)\n" % (len(tests), "lọc: " + args.only if args.only else "toàn bộ"))
    print("%-14s | %-26s | %-6s | %-14s | %s" % ("id", "ref", "ghi?", "conflict", "claim"))
    print("-" * 160)
    for t in tests:
        w = "UNV" if t.kind == "unv" else {"no": "không", "guard": "chặn", "yes": "CÓ"}[t.writes]
        print("%-14s | %-26s | %-6s | %-14s | %s" % (t.id, t.ref[:26], w, (t.conflict or "")[:14], t.claim[:150]))
    print("\nTổng theo nhóm:")
    for g, title in GROUPS.items():
        gt = [t for t in tests if t.group == g]
        if not gt:
            continue
        c = collections.Counter("UNV" if t.kind == "unv" else t.writes for t in gt)
        print("  %-4s %3d test · không ghi %3d · chặn %3d · CÓ ghi %3d · UNVERIFIABLE %3d — %s" % (
            g, len(gt), c.get("no", 0), c.get("guard", 0), c.get("yes", 0), c.get("UNV", 0), title))
    c = collections.Counter("UNV" if t.kind == "unv" else t.writes for t in tests)
    conf = sorted({x.strip() for t in tests for x in (t.conflict or "").split("·") if x.strip()})
    print("  TỔNG %d · không ghi %d · chặn (chỉ ghi nếu server lệch docs) %d · CÓ ghi %d · UNVERIFIABLE %d" % (
        len(tests), c.get("no", 0), c.get("guard", 0), c.get("yes", 0), c.get("UNV", 0)))
    print("  Mâu thuẫn được chốt bởi test: %s" % ", ".join(conf))
    return 0


def write_plan(path, args):
    tests = select(args)
    L = []
    L.append("# TEST-PLAN — verify docs JP 「L Message（エルメ）API/Webhook リファレンス」 (追記案 2026/11/23) trên production\n")
    L.append("> Sinh tự động bởi `python -I live_jp.py --write-plan TEST-PLAN.md` — sửa test thì sinh lại, không sửa tay.")
    L.append("> `ref` = `L<n>` trong HTML gốc `spec-features/api-public/docs/L_Message（エルメ）API_Webhook_リファレンス_株式会社ミショナ.html`. "
             "`conflict` = mã ở `API-DOCS/jp-apireference_2026-11-23/01-jp-vs-vi-docs.md` (JV-/JI-/JJ-/O-) và `02-jp-vs-spec-features.md` (JS-). Phạm vi API §2–§6, §8 (không §7 Webhook).\n")
    L.append("## 1. Tóm tắt\n")
    L.append("| Nhóm | Nội dung | Test | Không ghi | Chặn* | Có ghi | UNVERIFIABLE |")
    L.append("|---|---|---|---|---|---|---|")
    tot = collections.Counter()
    for g, title in GROUPS.items():
        gt = [t for t in tests if t.group == g]
        if not gt:
            continue
        c = collections.Counter("UNV" if t.kind == "unv" else t.writes for t in gt)
        tot.update(c)
        tot["n"] += len(gt)
        L.append("| %s | %s | %d | %d | %d | %d | %d |" % (g, title.replace("|", "/"), len(gt), c.get("no", 0), c.get("guard", 0), c.get("yes", 0), c.get("UNV", 0)))
    L.append("| **Tổng** | | **%d** | **%d** | **%d** | **%d** | **%d** |\n" % (tot["n"], tot.get("no", 0), tot.get("guard", 0), tot.get("yes", 0), tot.get("UNV", 0)))
    L.append("\\* **Chặn** = request POST tới friend 59907930 nhưng luôn kèm phần tử / action chặn (URL `.invalid`, template ID giả, `tag_ids: []`) "
             "hoặc mong đợi lỗi → chỉ ghi / gửi được nếu server lệch docs; `--no-write` bỏ cả nhóm này.\n")
    conf = collections.OrderedDict()
    for t in tests:
        for x in (t.conflict or "").split("·"):
            x = x.strip()
            if x:
                conf.setdefault(x, []).append(t.id)
    L.append("## 2. Mâu thuẫn → test chốt\n")
    L.append("| Mã | Test |")
    L.append("|---|---|")
    for k in sorted(conf, key=lambda s: (s.split("-")[0], int(re.sub(r"\D", "", s) or 0))):
        L.append("| %s | %s |" % (k, ", ".join(conf[k])))
    L.append("")
    L.append("## 3. An toàn & điều kiện chạy\n")
    L.append("| Hạng mục | Quy tắc (code tự áp) |")
    L.append("|---|---|")
    for a, b in [
        ("Friend ghi / gửi tin", "Chỉ %d (theo lmessage_friend_id hoặc LINE ID của chính friend này). ID khác trong POST phải là ID giả ≥ %d / U000…; vi phạm → request không được gửi (SKIP 'CHẶN AN TOÀN')." % (FR, FAKE)),
        ("Tag / scenario / template", "Chỉ fixture APIV1122_* hoặc ID giả / ID của bot khác (đọc bằng key bot khác)."),
        ("friend_info", "Chỉ 4 field fixture 375319 / 375321 / 375323 / 375325. Không set/clear IMAGE / FILE / built-in (-6 chỉ khi `--allow-builtin-negative` và có action chặn)."),
        ("Trần tin", "≤ %d tin tới %d (đếm request 2xx + đối chiếu lịch sử); scenario.start ≤ %d. Kiểm trước khi gửi theo số tin tối đa request có thể sinh." % (MSG_CAP, FR, SC_START_CAP)),
        ("Rate limit", "Client tự giới hạn %d GET / %d POST mỗi %.0f s. Chỉ RL-05 cố ý vượt 60 POST/phút: ≤ %d POST /do_action `actions: []` (422, không tác dụng phụ)." % (GET_CAP_PER_WIN, POST_CAP_PER_WIN, WIN_SEC, RL_BURST_MAX)),
        ("Khôi phục", "Snapshot trước khi chạy; `try/finally` khôi phục tag fixture, 4 field fixture, 対応ステータス, block, display, favorite, scenario (stop nếu lúc snapshot không có scenario following), confirm_status; so lại → `_restore.json`."),
        ("Evidence", "`_live-evidence.jsonl`: mọi request (method, path, query, body, status, header chọn lọc, body response, giờ JST); key che `…xxxx…yyyy`; line_name / system_name / email / phone / line_friend_id / giá trị friend_info / last_message / nội dung message của friend khác %d → `<redacted>`." % FR),
        ("Tiền đề", "Friend %d lúc snapshot: block_status = normal (nếu không, test block SKIP); KHÔNG đang nhận ステップ配信 nào (nếu có, mọi test SC-* SKIP vì start/block sẽ dừng scenario đó)." % FR),
    ]:
        L.append("| %s | %s |" % (a, b))
    L.append("")
    L.append("## 4. Danh sách test\n")
    for g, title in GROUPS.items():
        gt = [t for t in tests if t.group == g]
        if not gt:
            continue
        L.append("### %s — %s\n" % (g, title))
        L.append("| id | ref | claim | ghi dữ liệu? | conflict |")
        L.append("|---|---|---|---|---|")
        for t in gt:
            w = "— (UNVERIFIABLE: %s · Cách verify: %s)" % (t.reason, t.how) if t.kind == "unv" else WRITES_LABEL[t.writes]
            L.append("| %s | %s | %s | %s | %s |" % (t.id, t.ref, t.claim.replace("|", "\\|"), w.replace("|", "\\|"), t.conflict))
        L.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("Đã ghi %s (%d test)" % (path, len(tests)))
    return 0


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Verify docs JP LME Public API bằng request thật trên production.")
    m = ap.add_mutually_exclusive_group(required=True)
    m.add_argument("--dry-run", action="store_true", help="liệt kê test, không gọi mạng, không đọc .env")
    m.add_argument("--run", action="store_true", help="chạy thật trên production")
    m.add_argument("--write-plan", metavar="PATH", help="ghi TEST-PLAN.md (không gọi mạng)")
    ap.add_argument("--only", help="chỉ chạy test có id bắt đầu bằng tiền tố (hoặc tên nhóm), phân tách dấu phẩy")
    ap.add_argument("--no-write", action="store_true", help="bỏ mọi test có ghi / có thể ghi dữ liệu")
    ap.add_argument("--env", help="đường dẫn .env (mặc định: %s)" % DEFAULT_ENV)
    ap.add_argument("--out", help="thư mục ghi _live-results.json / _live-evidence.jsonl / _restore.json (mặc định: thư mục script)")
    ap.add_argument("--allow-builtin-negative", action="store_true", help="cho phép test lỗi option -6 (luôn kèm action chặn)")
    args = ap.parse_args(argv)
    check_registry()
    if args.dry_run:
        return dry_run(args)
    if args.write_plan:
        return write_plan(args.write_plan, args)
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
