"""Starlink poller for the StarlinkStats Rainmeter skin.

Polls the dish's local gRPC-web API (http://192.168.100.1:9201) once per second
using only the Python standard library (protobuf is decoded by hand), and writes
the results to data.txt for the skin's WebParser measure.

Each module (Download, Upload, Latency) starts this script when loaded and
rewrites heartbeat.ini every few seconds while it is active. The script exits
when no module has touched heartbeat.ini for HEARTBEAT_TIMEOUT seconds.
A localhost socket guarantees a single instance.
"""

import os
import socket
import struct
import sys
import time
import urllib.request
from collections import deque
from datetime import datetime, timedelta

import translations

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(HERE, "data.txt")
HEARTBEAT_FILE = os.path.join(HERE, "heartbeat.ini")
SETTINGS_FILE = os.path.join(HERE, "Settings.inc")
HEARTBEAT_TIMEOUT = 20  # seconds

DISH_URL = "http://192.168.100.1:9201/SpaceX.API.Device.Device/Handle"
INTERVAL = 1.0          # seconds between polls
GRAPH_STEP = 3          # seconds per graph point (must match UpdateDivider in the skin)
GRAPH_POINTS = 300      # points in the graph (must match graph width in the skin)
WINDOW = GRAPH_STEP * GRAPH_POINTS  # seconds covered by the graph (15 min)
SINGLE_INSTANCE_PORT = 47391

# Request { get_status (field 1004): GetStatusRequest {} }
GET_STATUS = bytes([0xE2, 0x3E, 0x00])
# Request { get_history (field 1007): GetHistoryRequest {} }
GET_HISTORY = bytes([0xFA, 0x3E, 0x00])
HISTORY_EVERY = GRAPH_STEP  # seconds between history fetches (power, outages)

# Field numbers in Response / DishGetStatusResponse
F_DISH_GET_STATUS = 2004
F_DEVICE_STATE = 2       # DeviceState { uptime_s = 1 }
F_POP_DROP_RATE = 1003
F_DOWNLINK_BPS = 1007
F_UPLINK_BPS = 1008
F_POP_LATENCY_MS = 1009
F_OBSTRUCTION = 1004     # { fraction_obstructed = 1, currently_obstructed = 5 }
F_ALERTS = 1005          # DishAlerts: one bool per alert
F_GPS = 1015             # { gps_valid = 1, gps_sats = 2 }
F_ETH_SPEED = 1016
F_SNR_ABOVE_NOISE = 1018
F_SNR_PERSIST_LOW = 1022

# Field numbers in Response / DishGetHistoryResponse
F_DISH_GET_HISTORY = 2006
F_H_CURRENT = 1          # total samples so far; arrays are 900-sample ring buffers
F_H_OUTAGES = 1009       # repeated { cause = 1, start_ns (GPS time) = 2, duration_ns = 3 }
F_H_POWER = 1010         # power_in, W

# Seconds between the GPS epoch (1980-01-06) and the Unix epoch, minus leap seconds
GPS_TO_UNIX = 315964800 - 18




def _varint(buf, i):
    result = shift = 0
    while True:
        b = buf[i]
        i += 1
        result |= (b & 0x7F) << shift
        shift += 7
        if b < 0x80:
            return result, i


def parse_fields(buf):
    """Minimal protobuf decoder: returns {field_number: value} (last wins)."""
    out = {}
    i = 0
    while i < len(buf):
        key, i = _varint(buf, i)
        field, wire = key >> 3, key & 7
        if wire == 0:
            val, i = _varint(buf, i)
        elif wire == 1:
            val = struct.unpack("<d", buf[i:i + 8])[0]
            i += 8
        elif wire == 2:
            ln, i = _varint(buf, i)
            val = buf[i:i + ln]
            i += ln
        elif wire == 5:
            val = struct.unpack("<f", buf[i:i + 4])[0]
            i += 4
        else:
            raise ValueError("unsupported wire type %d" % wire)
        out[field] = val
    return out


def parse_repeated(buf, wanted):
    """All values of one (repeated) field, in order."""
    vals = []
    i = 0
    while i < len(buf):
        key, i = _varint(buf, i)
        field, wire = key >> 3, key & 7
        if wire == 0:
            val, i = _varint(buf, i)
        elif wire == 1:
            val = buf[i:i + 8]
            i += 8
        elif wire == 2:
            ln, i = _varint(buf, i)
            val = buf[i:i + ln]
            i += ln
        elif wire == 5:
            val = buf[i:i + 4]
            i += 4
        else:
            raise ValueError("unsupported wire type %d" % wire)
        if field == wanted:
            vals.append(val)
    return vals


def call(request):
    body = b"\x00" + struct.pack(">I", len(request)) + request
    req = urllib.request.Request(
        DISH_URL,
        data=body,
        headers={"Content-Type": "application/grpc-web+proto", "X-Grpc-Web": "1"},
    )
    raw = urllib.request.urlopen(req, timeout=2).read()
    if len(raw) < 5 or raw[0] != 0:
        raise ValueError("unexpected grpc-web frame")
    ln = struct.unpack(">I", raw[1:5])[0]
    return raw[5:5 + ln]


def get_status():
    status = parse_fields(parse_fields(call(GET_STATUS))[F_DISH_GET_STATUS])
    sub = lambda f: parse_fields(status.get(f, b""))
    obst = sub(F_OBSTRUCTION)
    gps = sub(F_GPS)
    alerts = [f for f, v in sorted(sub(F_ALERTS).items()) if v]
    if status.get(F_SNR_ABOVE_NOISE, 0) != 1:
        signal = "sig_noise"
    elif status.get(F_SNR_PERSIST_LOW, 0) == 1:
        signal = "sig_low"
    else:
        signal = "sig_ok"
    return {
        "dl": status.get(F_DOWNLINK_BPS, 0.0) / 1e6,      # Mbps
        "ul": status.get(F_UPLINK_BPS, 0.0) / 1e6,        # Mbps
        "lat": status.get(F_POP_LATENCY_MS, 0.0),         # ms
        "drop": status.get(F_POP_DROP_RATE, 0.0) * 100,   # %
        "uptime": sub(F_DEVICE_STATE).get(1, 0),
        "obst": obst.get(1, 0.0) * 100,                   # % of sky
        "obst_now": 1 if obst.get(5, 0) else 0,
        "gps_valid": gps.get(1, 0), "gps_sats": gps.get(2, 0),
        "eth": status.get(F_ETH_SPEED, 0),
        "signal": signal,
        "alerts": alerts,  # DishAlerts field numbers
    }


def get_history():
    """Latest power samples and the most recent outage from the dish history."""
    h = call(GET_HISTORY)
    hist = parse_fields(h)[F_DISH_GET_HISTORY]
    fields = parse_fields(hist)
    cur = fields.get(F_H_CURRENT, 0)
    raw = fields.get(F_H_POWER, b"")
    n = len(raw) // 4
    power = struct.unpack("<%df" % n, raw) if n else ()
    # ring buffer -> chronological order, only samples that exist
    if n:
        valid = min(cur, n)
        start = (cur - valid) % n
        power = [power[(start + k) % n] for k in range(valid)]
    last_outage = None
    for o in parse_repeated(hist, F_H_OUTAGES):
        d = parse_fields(o)
        start = d.get(2, 0) / 1e9 + GPS_TO_UNIX
        if last_outage is None or start > last_outage[1]:
            last_outage = (d.get(1, 0), start, d.get(3, 0) / 1e9)
    return list(power), last_outage


def fmt_outage(o, T):
    if not o:
        return T["no_outage"]
    cause, start, dur = o
    when = datetime.fromtimestamp(start)
    day = "" if when.date() == datetime.now().date() else when.strftime(T["date"]) + " "
    if dur < 60:
        dur_txt = T["dur_s"].format(s=int(round(dur)))
    else:
        m, sec = divmod(int(dur), 60)
        dur_txt = T["dur_ms"].format(m=m, s=sec)
    causes = T["causes"]
    cause_txt = causes[cause] if 0 <= cause < len(causes) else T["cause_n"].format(n=cause)
    return "%s%s - %s - %s" % (day, when.strftime("%H:%M"), dur_txt, cause_txt)


def fmt_alerts(alerts, T):
    if not alerts:
        return T["none"]
    names = []
    for f in alerts:
        key = translations.ALERT_KEYS.get(f)
        names.append(T["alerts"][key] if key else T["alert_n"].format(n=f))
    return ", ".join(names)


_lang = {"mtime": None, "code": translations.DEFAULT}


def current_language():
    """Language code from Settings.inc (re-read only when the file changes)."""
    try:
        mtime = os.path.getmtime(SETTINGS_FILE)
    except OSError:
        return translations.get(_lang["code"])
    if mtime != _lang["mtime"]:
        _lang["mtime"] = mtime
        with open(SETTINGS_FILE, "rb") as f:
            raw = f.read()
        if raw.startswith(b"\xff\xfe"):
            text = raw[2:].decode("utf-16-le", "replace")
        else:
            text = raw.decode("utf-8-sig", "replace")
        for line in text.splitlines():
            k, _, v = line.partition("=")
            if k.strip().lower() == "language":
                _lang["code"] = v.strip()
    return translations.get(_lang["code"])


_decimal = [","]


def fmt(v, decimals=2):
    return ("%.*f" % (decimals, v)).replace(".", _decimal[0])


def nice_max(v, floor):
    """Scale for the graph: the peak rounded up, at least `floor`."""
    v = max(v, floor)
    if v < 10:
        return float(int(v * 2 + 0.999)) / 2  # 0.5 steps
    return float(int(v + 0.999))


def fmt_scale(v):
    return fmt(v, 0) if v == int(v) else fmt(v, 1)


def fmt_uptime(s, T):
    d, s = divmod(int(s), 86400)
    h, s = divmod(s, 3600)
    m = s // 60
    if d:
        return T["up_dh"].format(d=d, h=h)
    if h:
        return T["up_hm"].format(h=h, m=m)
    return T["up_m"].format(m=m)


def should_stop(started):
    """True when no skin module has written a heartbeat recently."""
    if time.time() - started < HEARTBEAT_TIMEOUT:
        return False  # grace period at startup
    try:
        age = time.time() - os.path.getmtime(HEARTBEAT_FILE)
    except OSError:
        return True
    return age > HEARTBEAT_TIMEOUT


def write_data(fields):
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write("|".join(str(x) for x in fields) + "|\n")
    os.replace(tmp, DATA_FILE)


def main():
    lock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        lock.bind(("127.0.0.1", SINGLE_INSTANCE_PORT))
    except OSError:
        sys.exit(0)  # already running

    try:
        translations.build()  # keep the skins' language files in sync
    except Exception:
        pass

    # Rainmeter's !WriteKeyValue only writes to files that already exist.
    if not os.path.exists(HEARTBEAT_FILE):
        with open(HEARTBEAT_FILE, "w", encoding="ascii") as f:
            f.write("[Heartbeat]\n")

    # Keep the last WINDOW seconds of samples for the graph scale.
    hist = deque(maxlen=WINDOW)
    recent = deque(maxlen=GRAPH_STEP)
    next_t = time.monotonic()
    started = time.time()
    power, outage = [], None
    tick = 0

    while not should_stop(started):
        try:
            s = get_status()
            online = 1
        except Exception:
            s = {"dl": 0.0, "ul": 0.0, "lat": 0.0, "drop": 0.0, "uptime": 0,
                 "obst": 0.0, "obst_now": 0, "gps_valid": 0, "gps_sats": 0,
                 "eth": 0, "signal": None, "alerts": []}
            online = 0

        if tick % HISTORY_EVERY == 0:
            try:
                power, outage = get_history()
            except Exception:
                power = []
        tick += 1
        pw_now = power[-1] if power else 0.0
        pw_recent = power[-GRAPH_STEP:] or [0.0]
        g_pw = sum(pw_recent) / len(pw_recent)
        pw_max = nice_max(max(power[-WINDOW:]) if power else 0.0, 10.0)

        recent.append(s)
        hist.append(s)
        g_dl = sum(x["dl"] for x in recent) / len(recent)
        g_ul = sum(x["ul"] for x in recent) / len(recent)
        g_lat = sum(x["lat"] for x in recent) / len(recent)

        dl_max = nice_max(max(x["dl"] for x in hist), 1.0)
        ul_max = nice_max(max(x["ul"] for x in hist), 1.0)
        lat_max = nice_max(max(x["lat"] for x in hist), 50.0)

        T = current_language()
        _decimal[0] = T["decimal"]
        if not online:
            gps_txt = "-"
        elif s["gps_valid"]:
            gps_txt = T["gps_sats"].format(n=s["gps_sats"])
        else:
            gps_txt = T["gps_invalid"]

        now = datetime.now()
        t0 = (now - timedelta(seconds=WINDOW)).strftime("%H:%M")
        t1 = (now - timedelta(seconds=WINDOW / 2)).strftime("%H:%M")
        t2 = now.strftime("%H:%M")

        write_data([
            online,                                         # 1
            fmt(s["dl"]), fmt(s["ul"]), fmt(s["lat"], 0),   # 2-4  display values
            "%.4f" % g_dl, "%.4f" % g_ul, "%.2f" % g_lat,   # 5-7  graph values
            "%.4f" % dl_max, "%.4f" % ul_max, "%.2f" % lat_max,  # 8-10 graph scale
            fmt_scale(dl_max), fmt_scale(ul_max), fmt_scale(lat_max),  # 11-13 labels
            t0, t1, t2,                                     # 14-16 time axis
            fmt(s["drop"], 1), fmt_uptime(s["uptime"], T),     # 17-18
            # 19: heartbeat, in seconds since 1601 (Rainmeter Time measure, UTC)
            int(time.time() + 11644473600),
            # 20-23 power (W): display, graph value, graph scale, scale label
            fmt(pw_now, 1), "%.2f" % g_pw, "%.2f" % pw_max, fmt_scale(pw_max),
            # 24-25 obstruction: % of sky, currently obstructed
            fmt(s["obst"], 2), s["obst_now"],
            # 26-27 signal text, signal ok
            T[s["signal"]] if s["signal"] else "-", 1 if s["signal"] == "sig_ok" else 0,
            # 28-29 GPS, Ethernet
            gps_txt, ("%d Mbps" % s["eth"]) if s["eth"] else "-",
            # 30 last outage
            fmt_outage(outage, T),
            # 31-32 alerts text, alerts count
            fmt_alerts(s["alerts"], T), len(s["alerts"]),
        ])

        next_t += INTERVAL
        delay = next_t - time.monotonic()
        if delay > 0:
            time.sleep(delay)
        else:
            next_t = time.monotonic()

    try:
        write_data([0] + [""] * 31)
    except OSError:
        pass


if __name__ == "__main__":
    main()
