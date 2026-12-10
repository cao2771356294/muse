# 每小时由 GitHub Actions 运行：取币安U本位永续成交额前40的 今日（北京0点起）持仓变化，写 oi.json
import json, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

HOSTS = ["https://www.binance.com", "https://fapi.binance.com"]

def get(path):
    err = None
    for h in HOSTS:
        try:
            req = urllib.request.Request(h + path, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.load(r)
        except Exception as e:
            err = e
    raise err

info = {s["symbol"]: s for s in get("/fapi/v1/exchangeInfo")["symbols"]}
tick = [t for t in get("/fapi/v1/ticker/24hr")
        if t["symbol"].endswith("USDT") and t["symbol"] in info
        and info[t["symbol"]].get("contractType") == "PERPETUAL"
        and info[t["symbol"]].get("status") == "TRADING"
        and info[t["symbol"]].get("underlyingType") == "COIN"]
tick.sort(key=lambda t: -float(t["quoteVolume"]))
MID = (int(time.time() * 1000) + 8 * 3600000) // 86400000 * 86400000 - 8 * 3600000  # 北京时间今日0点
syms = [t["symbol"] for t in tick[:40]]

def oi(sym):
    try:
        d = get(f"/futures/data/openInterestHist?symbol={sym}&period=15m&startTime={MID}&limit=200")
        f, l = float(d[0]["sumOpenInterest"]), float(d[-1]["sumOpenInterest"])
        return sym, round((l / f - 1) * 100, 2) if f > 0 else None
    except Exception:
        return sym, None

with ThreadPoolExecutor(8) as ex:
    res = dict(ex.map(oi, syms))

out = {"updated": int(time.time() * 1000), "oi": {k: v for k, v in res.items() if v is not None}}
json.dump(out, open("oi.json", "w"), separators=(",", ":"))
print(len(out["oi"]), "symbols")
