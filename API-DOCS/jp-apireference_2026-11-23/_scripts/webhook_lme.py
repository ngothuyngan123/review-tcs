"""Test kênh L Messageデータ転送 (docs JP §7.4–§7.5) trên prd.

Thao tác qua Public API /do_action lên friend 59907930 với tag / field fixture APIV1122_*,
rồi đọc request nhận được ở requestbin (API public của link share) để đối chiếu header + payload.
Cuối cùng khôi phục tag / friend_info về snapshot ban đầu.
Key đọc từ .env, KHÔNG in / ghi key. X-Lme-Signature chỉ ghi dạng che.
"""
import json, re, sys, time, urllib.request, urllib.error, urllib.parse, datetime

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"d:/O E/Watermelon Projects/09. Line@Solution/LME-AI-2026/lme-review-TCs"
OUT = r"C:/Users/ngoth/AppData/Local/Temp/claude/e6cba7b7eb3bcf3f/086570d1-45e9-47aa-89e6-b94d0b59baa0/scratchpad/live"
BASE = "https://api.lmes.jp/v1"
RB = "https://requestbin.net/api/public/mock-endpoints/307TCWRlEZS-BpjBdJdB_vdtPUkpZgde/interactions?limit=100"
FRIEND = 59907930
TAG_A, TAG_B = 2740461, 2740463
F_TXT, F_DATE, F_PT, F_SEL = 375319, 375321, 375323, 375325
WAIT = 80  # giây chờ tối đa cho mỗi bước

env = {}
for l in open(ROOT + "/.env", encoding="utf-8-sig"):
    m = re.match(r"\s*([A-Za-z_]\w*)\s*=\s*(.*)", l)
    if m:
        env[m.group(1)] = m.group(2).strip().strip('"').strip("'")
KEY = env["LME_API_KEY_FULL"]
JST = datetime.timezone(datetime.timedelta(hours=9))
evidence = open(OUT + "/_webhook-evidence.jsonl", "a", encoding="utf-8")
results = []


def now():
    return datetime.datetime.now(JST).isoformat(timespec="seconds")


def mask_sig(v):
    return v[:6] + "…" + v[-4:] if v and len(v) > 12 else v


def api(method, path, query=None, body=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(query) if query else "")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "X-LME-API-KEY": KEY, "Content-Type": "application/json", "User-Agent": "lme-review-webhook-test"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            st, txt = r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        st, txt = e.code, e.read().decode()
    try:
        js = json.loads(txt)
    except Exception:
        js = txt
    evidence.write(json.dumps({"t": now(), "kind": "api", "method": method, "path": path, "query": query,
                               "body": body, "status": st, "resp": js}, ensure_ascii=False) + "\n")
    return st, js


def rb_posts():
    req = urllib.request.Request(RB, headers={"User-Agent": "lme-review-webhook-test"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read().decode())
    return [it for it in d.get("interactions", []) if it["method"] == "POST"]


def h1(it, name):
    for k, v in it["headers"].items():
        if k.lower() == name.lower():
            return v[0] if isinstance(v, list) else v
    return None


def wait_new(seen_ids, wait=WAIT, settle=12):
    """Chờ request POST mới; sau khi thấy request đầu tiên chờ thêm `settle` giây để gom các request cùng đợt."""
    t0 = time.time(); got = []; first = None
    while time.time() - t0 < wait:
        time.sleep(4)
        new = [it for it in rb_posts() if it["id"] not in seen_ids]
        if new and first is None:
            first = time.time()
        if new:
            got = new
        if first and time.time() - first >= settle:
            break
    for it in got:
        seen_ids.add(it["id"])
        rec = {"t": now(), "kind": "webhook", "occurredAt": it["occurredAt"], "status_returned": it.get("statusCode"),
               "path": it["path"],
               "headers": {k: (mask_sig(v[0]) if "signature" in k.lower() else v) for k, v in it["headers"].items()
                           if k.lower().startswith("x-lme") or k.lower() in ("content-type", "user-agent", "content-length")},
               "body": it["body"]}
        evidence.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return sorted(got, key=lambda x: x["occurredAt"])


def summarize(reqs):
    out = []
    for it in reqs:
        try:
            body = json.loads(it["body"])
        except Exception:
            body = it["body"]
        out.append({"occurredAt": it["occurredAt"], "returned": it.get("statusCode"),
                    "ct": h1(it, "Content-Type"), "sig": mask_sig(h1(it, "X-Lme-Signature") or ""),
                    "sig_prefix_ok": (h1(it, "X-Lme-Signature") or "").startswith("whsec_"),
                    "sig_raw_len": len(h1(it, "X-Lme-Signature") or ""),
                    "delivery": h1(it, "X-Lme-Delivery-Id"), "ts": h1(it, "X-Lme-Timestamp"),
                    "ua": h1(it, "User-Agent"), "body": body})
    return out


def step(sid, ref, claim, actions, expect):
    t_call = time.time()
    st, js = api("POST", "/do_action", body={"lmessage_friend_ids": [FRIEND], "actions": actions})
    got = wait_new(SEEN) if expect != "none" else wait_new(SEEN, wait=WAIT, settle=0)
    s = summarize(got)
    lat = None
    if got:
        oc = datetime.datetime.fromisoformat(got[0]["occurredAt"].replace("Z", "+00:00")).timestamp()
        lat = round(oc - t_call, 1)
    results.append({"id": sid, "ref": ref, "claim": claim, "req": actions, "api_status": st,
                    "api_resp": js, "expect": expect, "received": s, "latency_s": lat, "t": now()})
    print(f"[{sid}] api={st} received={len(got)} latency={lat}s")
    for x in s:
        print("    ", json.dumps({k: x[k] for k in ("returned", "ct", "sig", "sig_prefix_ok", "delivery", "ts")}, ensure_ascii=False))
        print("     body:", json.dumps(x["body"], ensure_ascii=False)[:600])
    return s


# ---------- chuẩn bị ----------
st, det = api("GET", "/friends/detail", {"lmessage_friend_id": FRIEND})
assert st == 200, det
fr = det["data"]["friend"]
tags0 = {t["id"] for t in fr["tags"]}
info0 = {i["id"]: i for i in fr["friend_info"]}
st, fl = api("GET", "/friend-info-fields", {"limit": 500})
fields = {}
page = 1
while True:
    st, fl = api("GET", "/friend-info-fields", {"limit": 500, "page": page})
    for f in fl["data"]["fields"]:
        fields[f["field_id"]] = f
    if not fl["pagination"]["has_next"]:
        break
    page += 1
for fid in (F_TXT, F_DATE, F_PT, F_SEL):
    assert fid in fields, f"fixture field {fid} missing"
sel_opts = fields[F_SEL]["options"] or []
st, tg = api("GET", "/tags", {"limit": 500})
tag_ids = {t["id"] for t in tg["data"]["tags"]}
assert TAG_A in tag_ids and TAG_B in tag_ids, "fixture tags missing"
snap = {"tags": sorted(tags0), "info": {k: info0.get(k) for k in (F_TXT, F_DATE, F_PT, F_SEL)}}
json.dump(snap, open(OUT + "/_webhook-snapshot.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("snapshot:", json.dumps(snap, ensure_ascii=False))
print("friend line_friend_id present:", bool(fr.get("line_friend_id")))
SEEN = {it["id"] for it in rb_posts()}
print("requestbin POST hiện có:", len(SEEN))

try:
    # đưa về trạng thái sạch: không có tag A/B
    if TAG_A in tags0 or TAG_B in tags0:
        api("POST", "/do_action", body={"lmessage_friend_ids": [FRIEND], "actions": [{"type": "tag", "action": "remove", "tag_ids": [TAG_A, TAG_B]}]})
        wait_new(SEEN)
    step("WH-01", "L2131 · L2210 · L2218–L2222 · L2274–L2282", "tag.add qua API → 1 event tag/add, đủ header", [{"type": "tag", "action": "add", "tag_ids": [TAG_A]}], "event")
    step("WH-02", "L2208", "Gắn lại tag đã có → không có event", [{"type": "tag", "action": "add", "tag_ids": [TAG_A]}], "none")
    step("WH-03", "L2210 · L2221", "tag.remove → event tag/remove", [{"type": "tag", "action": "remove", "tag_ids": [TAG_A]}], "event")
    step("WH-04", "L2208", "Gỡ rồi gắn lại → event add mới", [{"type": "tag", "action": "add", "tag_ids": [TAG_A]}], "event")
    step("WH-05", "L2210 · L2229–L2236", "1 request gắn 2 tag → 1 request events[] 2 phần tử hay 2 request", [{"type": "tag", "action": "add", "tag_ids": [TAG_B]}, {"type": "tag", "action": "remove", "tag_ids": [TAG_A]}], "event")
    step("WH-06", "L2210 · L2223–L2224", "friend_info set TEXT (custom) → event set, value = giá trị mới", [{"type": "friend_info", "action": "set", "field_id": F_TXT, "value": "WHTEST 1124 テキスト"}], "event")
    step("WH-07", "L2221 · L2224", "friend_info clear → event clear, KHÔNG có field value", [{"type": "friend_info", "action": "clear", "field_id": F_TXT}], "event")
    step("WH-08", "L2224", "DATE set → định dạng value", [{"type": "friend_info", "action": "set", "field_id": F_DATE, "value": "2026-11-24"}], "event")
    step("WH-09", "L2224", "POINT point_replace / point_plus → action + value trong event", [{"type": "friend_info", "action": "point_replace", "field_id": F_PT, "value": "7"}, {"type": "friend_info", "action": "point_plus", "field_id": F_PT, "value": "3"}], "event")
    if sel_opts:
        step("WH-10", "L2224", "SELECT set option_id → value là nhãn hay ID", [{"type": "friend_info", "action": "set", "field_id": F_SEL, "option_id": sel_opts[0]["option_id"]}], "event")
    step("WH-11", "L2241–L2267 (ví dụ trộn tag + friend_info) · JW-13", "tag + friend_info trong cùng 1 request API → cùng 1 webhook request hay tách", [{"type": "tag", "action": "add", "tag_ids": [TAG_A]}, {"type": "friend_info", "action": "set", "field_id": F_TXT, "value": "WHTEST mix"}], "event")
finally:
    # ---------- khôi phục ----------
    acts = []
    st, det2 = api("GET", "/friends/detail", {"lmessage_friend_id": FRIEND})
    cur_tags = {t["id"] for t in det2["data"]["friend"]["tags"]}
    add_back = [t for t in (TAG_A, TAG_B) if t in tags0 and t not in cur_tags]
    rm = [t for t in (TAG_A, TAG_B) if t not in tags0 and t in cur_tags]
    if rm:
        acts.append({"type": "tag", "action": "remove", "tag_ids": rm})
    if add_back:
        acts.append({"type": "tag", "action": "add", "tag_ids": add_back})
    for fid in (F_TXT, F_DATE, F_PT, F_SEL):
        old = snap["info"][fid]
        if old is None:
            acts.append({"type": "friend_info", "action": "clear", "field_id": fid})
        elif fid == F_SEL:
            lab = old["value"]
            oid = next((o["option_id"] for o in sel_opts if o["label"] == lab or o["label"].strip() == str(lab).strip()), None)
            acts.append({"type": "friend_info", "action": "set", "field_id": fid, "option_id": oid} if oid else {"type": "friend_info", "action": "clear", "field_id": fid})
        elif fid == F_PT:
            acts.append({"type": "friend_info", "action": "point_replace", "field_id": fid, "value": str(int(old["value"]))})
        else:
            acts.append({"type": "friend_info", "action": "set", "field_id": fid, "value": str(old["value"])})
    st, js = api("POST", "/do_action", body={"lmessage_friend_ids": [FRIEND], "actions": acts})
    rest = wait_new(SEEN)
    st, det3 = api("GET", "/friends/detail", {"lmessage_friend_id": FRIEND})
    f3 = det3["data"]["friend"]
    after = {"tags": sorted(t["id"] for t in f3["tags"]),
             "info": {k: next((i for i in f3["friend_info"] if i["id"] == k), None) for k in (F_TXT, F_DATE, F_PT, F_SEL)}}
    def val(x):
        return None if x is None else x.get("value")
    ok = after["tags"] == snap["tags"] and all(val(after["info"][k]) == val(snap["info"][k]) for k in (F_TXT, F_DATE, F_PT, F_SEL))
    results.append({"id": "WH-RESTORE", "claim": "khôi phục", "req": acts, "api_status": st, "received": summarize(rest),
                    "restore_ok": ok, "after": after, "t": now()})
    print("RESTORE api", st, "ok", ok, json.dumps(after, ensure_ascii=False))
    json.dump(results, open(OUT + "/_webhook-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    evidence.close()
