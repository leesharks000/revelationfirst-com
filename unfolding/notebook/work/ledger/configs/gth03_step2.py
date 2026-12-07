"""GTH-03 step 2: the root-layer corrections of GTH-RECON-03 §19, applied occurrence by occurrence.

The readable reconstruction set every word by sense; the root layer (gth03-thomas-greek.json) still carried the
alignment's homographs, antonyms and neighbour roots. Each correction here is made at the occurrences where the
readable Greek shows the sense (GTH-FACING-01), and logged with the root it replaces.
TACHYON (Claude), 2026-12-07.   python3 gth03_step2.py  ->  gth03-step2-thomas-greek.json, gth03-step2.json
"""
import json, copy
src = json.load(open("gth03-thomas-greek.json"))
out = copy.deepcopy(src); S = out["sayings"]
FALL = {"9", "19", "20", "32", "34"}            # ϩⲉ (V) 'fall': the sower (×4), the leaves (19), the seed (20), the city (32), the pit (34)
TAX = {"64", "100"}                              # ϣⲱⲙ 'tax' (ϫⲓ ϣⲱⲙ 64; 100): φόρος; elsewhere (19) 'summer', θέρος
log = []
def setw(k, i, w, root, tier, why):
    log.append({"saying": k, "index": i, "coptic": w["coptic"], "pos": w["pos"], "was": w["greek"], "was_tier": w["tier"], "now": root, "now_tier": tier, "why": why})
    w["greek"], w["tier"], w["step2"] = root, tier, why
for k, sy in S.items():
    pwh = [i for i, w in enumerate(sy["coptic"]) if w["coptic"] == "ⲡⲱϩ" and w["pos"] == "V"]
    for i, w in enumerate(sy["coptic"]):
        c, p = w["coptic"], w["pos"]
        if c == "ϩⲉ" and p == "V":
            if k in FALL: setw(k, i, w, "πιπτ", "TS", "homograph: ϩⲉ 'fall', not ϩⲉ 'find'")
        elif c == "ⲡⲉ" and p == "N":
            setw(k, i, w, "ουραν", "TS", "homograph: ⲡⲉ 'heaven', not the copula")
        elif c == "ϣⲱⲙ":
            if k in TAX: setw(k, i, w, "φορ", "TS", "homograph: ϣⲱⲙ 'tax' (φόρος)")
            else: setw(k, i, w, "θερ", "TS", "homograph: ϣⲱⲙ 'summer', not ϣⲱⲙ 'wash'")
        elif c == "ⲡⲱϩ" and p == "V":
            if k == "21": setw(k, i, w, "πεπαιν", "TS", "homograph: ⲡⲱϩ 'ripen'")
            elif k == "97": setw(k, i, w, "φθαν", "TS", "homograph: ⲡⲱϩ 'reach'")
            elif k == "77" and i == pwh[0]: setw(k, i, w, "φθαν", "TS", "homograph: ⲡⲱϩ 'reach' ('the All reached me'); the second ⲡⲱϩ of 77 is 'split'")
        elif c == "ⲙⲉ" and p == "V":
            setw(k, i, w, "αγαπ", "TS", "homograph: ⲙⲉ(ⲣⲉ) 'love', not ⲙⲉ 'truth'")
        elif c == "ϫⲱϩⲙ":
            setw(k, i, w, "μιαιν", "TS", "antonym: ϫⲱϩⲙ 'defile' had taken καθαρ")
        elif c == "ⲡⲁⲣⲁ":
            setw(k, i, w, "παρα", "T3", "untagged loan: παρά")
        elif c == "ⲥⲁ" and p == "N":
            setw(k, i, w, None, "SYN", "homograph: ⲥⲁ 'side', rendered by syntax (ἔσω, ἔξω), no root; not ⲥⲁ 'beauty'")
        elif c == "ⲉϩⲣⲁⲓ":
            setw(k, i, w, "επι" if k == "12" else "ανω", "TS", "neighbour root: ⲉϩⲣⲁⲓ had taken κυρι; 'up' (ἄνω), in 12 'over' (ἐπί)")
out["note"] = src["note"] + " GTH-03 step 2 (2026-12-07): the alignment corrections of GTH-RECON-03 §19 applied by occurrence, read against the readable Greek; tier SYN marks a word rendered by syntax with no root. Log: gth03-step2.json."
json.dump(out, open("gth03-step2-thomas-greek.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
tiers = Counter(w["tier"] for sy in S.values() for w in sy["coptic"])
json.dump({"changes": log, "n": len(log), "tiers_after": dict(tiers), "by_kind": dict(Counter(x["why"].split(":")[0] for x in log))}, open("gth03-step2.json", "w"), ensure_ascii=False, indent=1)
print(len(log), dict(tiers))
