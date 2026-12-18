#!/usr/bin/env python3
"""Dagens läge: sms och widget.

Claude skriver ett kort utkast efter morgonkollen eller söndagens djupdykning.
Skriptet lägger till kalendern och trafikljusen, sparar `widget/data.json`
(det som widgeten på hemskärmen visar) och skickar ett sms om användaren vill det.

Utkastet (JSON):
  {"typ": "dag" | "sondag",
   "rader": [{"bolag": "Lime", "text": "Ny order från en kommun", "paverkan": "starker|forsvagar|blandat|neutral"}],
   "att_gora": "Inget att göra"  eller  "Trafikljuset för Mildef blev rött. Ta ställning."}

Kör från datamappen:
  python3 -I dagens.py utkast.json          sparar widget/data.json och skickar sms (om "sms" finns i installningar.json)
  python3 -I dagens.py utkast.json --utan-sms
  python3 -I dagens.py --test               skickar ett testsms

Inställningen i installningar.json:
  "sms": {"till": "+4670...", "tjanst": "SMS"}
"SMS" (vanligt grönt sms via iPhonen) ger notis. "iMessage" till sitt eget nummer kommer fram
men plingar inte, eftersom iPhonen ser det som ett eget meddelande.
Bara på Mac. Skriv aldrig att användaren äger ett bolag.
"""
import json
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rot import DATA  # noqa: E402
from kalender import handelser  # noqa: E402

TECKEN = {"starker": "▲", "forsvagar": "▼", "blandat": "◆", "neutral": "•"}
VECKODAG = ["mån", "tis", "ons", "tor", "fre", "lör", "sön"]

APPLESCRIPT = """on run argv
set mottagare to item 1 of argv
set tjanst to item 2 of argv
set texten to item 3 of argv
tell application "Messages"
  if tjanst is "SMS" then
    set konto to 1st account whose service type = SMS
  else
    set konto to 1st account whose service type = iMessage
  end if
  send texten to participant mottagare of konto
end tell
end run"""


def installningar():
    return json.loads((DATA / "installningar.json").read_text(encoding="utf-8"))


def trafikljus():
    ljus = {"gront": 0, "gult": 0, "rott": 0}
    for p in DATA.glob("bolag/*/status.json"):
        try:
            s = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if s.get("beslut") == "Kasta":
            continue
        t = str(s.get("trafikljus") or "").lower()
        nyckel = {"gro": "gront", "grö": "gront", "gul": "gult", "rod": "rott", "röd": "rott", "rot": "rott", "röt": "rott"}.get(t[:3])
        if nyckel:
            ljus[nyckel] += 1
    return ljus


TYP = {"rapport": "Rapport", "stamma": "Stämma", "finansiering": "Finansiering", "massa": "Mässa", "studie": "Studieresultat", "ovrigt": "Händelse"}


def kort(s, n):
    """Kortar en text vid ett ordslut, så att widgeten aldrig klipper mitt i ett ord."""
    s = " ".join(str(s or "").split())
    if len(s) <= n:
        return s
    return s[:n + 1].rsplit(" ", 1)[0].rstrip(",.:;–-")


def kommande(dagar=14, antal=4):
    idag = date.today()
    slut = (idag + timedelta(days=dagar)).isoformat()
    ut = []
    for k in handelser():
        if k.get("ungefar") or len(k["datum"]) != 10 or not (idag.isoformat() <= k["datum"] <= slut):
            continue
        d = date.fromisoformat(k["datum"])
        ut.append({"datum": k["datum"], "dag": "i dag" if d == idag else "i morgon" if d == idag + timedelta(days=1) else f"{VECKODAG[d.weekday()]} {d.day}/{d.month}",
                   "bolag": (k.get("bolag") or "Makro")[:30], "text": k.get("text", "")[:70], "typ": k.get("typ", "ovrigt"),
                   "kort": k.get("text", "") if len(k.get("text", "")) <= 24 else TYP.get(k.get("typ"), "Händelse")})
    return ut[:antal]


def bygg(utkast, inst):
    rader = [{"bolag": str(r.get("bolag", ""))[:30], "text": kort(r.get("text", ""), 36), "paverkan": r.get("paverkan", "neutral")}
             for r in utkast.get("rader", [])][:8]
    att_gora = (utkast.get("att_gora") or "Inget att göra").strip()[:100]
    return {"at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "datum": date.today().isoformat(), "typ": utkast.get("typ", "dag"), "rader": rader,
            "att_gora": att_gora, "att_gora_kort": kort(utkast.get("att_gora_kort") or att_gora, 36), "behover_dig": not att_gora.lower().startswith("inget"),
            "kommande": kommande(), "ljus": trafikljus(), "sida_url": inst.get("sida_url", "")}


def smstext(d):
    idag = date.today()
    rubrik = ("Veckan" if d["typ"] == "sondag" else "Investerarhjälpen") + f" {idag.day}/{idag.month}"
    rader = [rubrik]
    for r in d["rader"][:5]:
        rader.append(f"{TECKEN.get(r['paverkan'], '•')} {r['bolag']}: {r['text']}")
    if len(d["rader"]) > 5:
        rader.append(f"+{len(d['rader']) - 5} till på sidan")
    if not d["rader"]:
        rader.append("Inget nytt i bolagen.")
    snart = [k for k in d["kommande"] if k["typ"] == "rapport" or d["typ"] == "sondag"][:3]
    if snart:
        rader.append("Snart: " + ", ".join(f"{k['dag']} {k['bolag']}" for k in snart))
    rader.append(("👉 " if d["behover_dig"] else "✓ ") + d["att_gora"])
    if d["sida_url"]:
        rader.append(d["sida_url"])
    return "\n".join(rader)


def skicka(text, inst):
    sms = inst.get("sms") or {}
    if not sms.get("till"):
        print("Inget sms: \"sms\" saknas i installningar.json.")
        return False
    if sys.platform != "darwin":
        print("Inget sms: fungerar bara på Mac.")
        return False
    r = subprocess.run(["osascript", "-e", APPLESCRIPT, sms["till"], sms.get("tjanst", "iMessage"), text],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("Sms misslyckades: " + r.stderr.strip())
        return False
    print("Sms skickat.")
    return True


def main(argv):
    inst = installningar()
    if "--test" in argv:
        skicka("Test från Investerarhjälpen ✓ Så här ser morgonens sms ut.", inst)
        return
    if not argv or argv[0].startswith("--"):
        print(__doc__)
        return
    utkast = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    d = bygg(utkast, inst)
    (DATA / "widget").mkdir(exist_ok=True)
    (DATA / "widget" / "data.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    text = smstext(d)
    print(text)
    print("---\nSparade widget/data.json.")
    if "--utan-sms" not in argv:
        skicka(text, inst)


if __name__ == "__main__":
    main(sys.argv[1:])
