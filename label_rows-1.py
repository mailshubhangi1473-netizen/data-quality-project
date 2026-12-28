"""Label every ledger row: loaded / loaded with correction / set aside.
Usage: python label_rows.py data/     (folder with the 12 monthly CSV/XLSX files)
Names and phone numbers are never written to out/.
"""
import sys, hashlib
from pathlib import Path
import pandas as pd

TYPES = {"purchase": "Purchase", "kharidi": "Purchase", "member supply": "Purchase",
         "tender sale": "Tender Sale", "sale": "Tender Sale"}
VARIETIES = {"rashi": "Rashi", "rasi": "Rashi", "rashi idi": "Rashi Idi", "bette": "Bette", "betta": "Bette",
             "saraku": "Saraku", "sarak": "Saraku", "gorbalu": "Gorabalu", "gorabalu": "Gorabalu", "gora": "Gorabalu"}
GRADES = {"new": "New", "hosa": "New", "old": "Old", "hale": "Old",
          "current": "New", "previous year": "Old"}  # last two: confirm with client
UNITS = {"qtl": ("Qtl", 1.0), "kg": ("Kg", 0.01), "bag": ("Bag", 0.65)}
DATE_FORMATS = ["%Y-%m-%d", "%d-%m-%Y", "%d-%b-%y", "%d/%m/%y", "%d/%m/%Y"]  # day first: confirm

def read(path):
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path, dtype=str, keep_default_na=False)
    return pd.read_excel(path, dtype=str, keep_default_na=False)

def number(text):
    value = pd.to_numeric(text.replace(",", ""), errors="coerce")
    return None if pd.isna(value) else float(value)

def parse_date(text):
    for fmt in DATE_FORMATS:
        value = pd.to_datetime(text, format=fmt, errors="coerce")
        if not pd.isna(value):
            return value
    return None

def label(row, duplicate):
    get = lambda col: str(row.get(col, "")).strip()
    reasons, fixes, clean = [], [], {}

    if duplicate:
        reasons.append("exact duplicate")
    ids = f"{get('TXN_NO')} {get('PARTY_NAME')}".lower()
    if pd.Series([ids]).str.contains(r"(?:test|dummy|demo)").iloc[0]:
        reasons.append("test row")

    def mapped(col, table):
        raw = get(col)
        value = table.get(" ".join(raw.lower().split()))
        if value is None:
            reasons.append(f"unmapped {col}: '{raw}'")
        elif value != raw:
            fixes.append(f"{col} '{raw}' -> '{value}'")
        clean[col] = value

    mapped("TYPE", TYPES)
    mapped("VARIETY", VARIETIES)
    mapped("GRADE", GRADES)

    clean["VARIETY_AS_RECORDED"] = get("VARIETY")
    if get("REMARKS").lower() == "chali" and clean["VARIETY"] not in (None, "Rashi", "Rashi Idi"):
        fixes.append(f"chali remark: {clean['VARIETY']} -> Rashi (D4)")
        clean["VARIETY"] = "Rashi"

    date = parse_date(get("TXN_DATE"))
    if date is None:
        reasons.append("unreadable date")
    else:
        clean["TXN_DATE"] = date.strftime("%Y-%m-%d")
        if clean["TXN_DATE"] != get("TXN_DATE"):
            fixes.append("date format standardised")
        if not pd.Timestamp("2025-12-01") <= date <= pd.Timestamp("2026-11-30"):
            reasons.append("date outside Dec 2025 - Nov 2026")

    qty, unit = number(get("QTY")), UNITS.get(get("UNIT").lower())
    if qty is None or qty <= 0 or unit is None:
        reasons.append("missing or invalid quantity/unit")
    else:
        clean["QTY_QTL"] = round(qty * unit[1], 4)
        if unit[0] != "Qtl":
            fixes.append(f"{unit[0]} converted to Qtl")

    rate = number(get("RATE"))
    if rate is None or rate <= 0:
        reasons.append("missing or invalid rate")
    else:
        clean["RATE_PER_QTL"] = round(rate * 100 if rate < 1000 else rate, 2)
        if rate < 1000:
            fixes.append("per-kg rate x100")

    adv = get("ADVANCE_ADJ")
    clean["ADVANCE_ADJ"] = number(adv) if adv else 0.0
    if clean["ADVANCE_ADJ"] is None:
        reasons.append("invalid advance amount")
    elif "," in adv:
        fixes.append("comma removed from advance")

    member = get("MEMBER_NO").upper()
    if clean["TYPE"] == "Purchase":
        valid = member == "NM" or (member[:1] == "M" and member[1:].isdigit())
        if not member:
            clean["MEMBER_NO"] = "UNKNOWN"
            fixes.append("blank member no. marked UNKNOWN")  # confirm with client
        elif not valid:
            reasons.append("invalid member no.")
        else:
            clean["MEMBER_NO"] = member
    elif clean["TYPE"] == "Tender Sale" and get("PARTY_NAME"):
        clean["BUYER_CODE"] = "B" + hashlib.sha256(get("PARTY_NAME").lower().encode()).hexdigest()[:8]

    amount = number(get("AMOUNT"))
    if amount is None or amount <= 0:
        reasons.append("missing or invalid amount")
    elif clean.get("QTY_QTL"):
        # approved formula: amount before advance / quantity in quintals
        clean["RATE_PAID_PER_QTL"] = round(amount / clean["QTY_QTL"], 2)
        gross = clean["QTY_QTL"] * clean.get("RATE_PER_QTL", 0)
        clean["AMOUNT_MISMATCH"] = abs(amount - gross) > gross * 0.001 + 2

    status = "set aside" if reasons else "loaded with correction" if fixes else "loaded"
    return {"status": status, "reason": "; ".join(reasons), "corrections": "; ".join(fixes), **clean}

def main(folder):
    files = sorted(p for p in Path(folder).iterdir() if p.suffix.lower() in {".csv", ".xlsx", ".xls"})
    assert files, "No data files found"
    raw = pd.concat([read(p).assign(source_file=p.name) for p in files], ignore_index=True).fillna("")
    need = {"TXN_NO", "TXN_DATE", "TYPE", "VARIETY", "GRADE", "QTY", "UNIT", "RATE", "AMOUNT", "REMARKS", "MEMBER_NO", "ADVANCE_ADJ"}
    assert need <= set(raw.columns), f"Missing columns: {need - set(raw.columns)}"

    duplicates = raw.drop(columns="source_file").duplicated()
    rows = []
    for (_, row), dup in zip(raw.iterrows(), duplicates):
        rows.append({"source_file": row["source_file"], "TXN_NO": row["TXN_NO"], **label(row, dup)})
    result = pd.DataFrame(rows)

    counts = result.groupby(["source_file", "status"]).size().unstack(fill_value=0)
    counts["total"] = counts.sum(axis=1)
    assert counts["total"].sum() == len(raw), "Counts do not reconcile"

    out = Path("out"); out.mkdir(exist_ok=True)
    result.to_csv(out / "all_rows_labelled.csv", index=False)
    result[result.status == "set aside"][["source_file", "TXN_NO", "reason"]].to_csv(out / "set_aside.csv", index=False)
    counts.to_csv(out / "counts.csv")
    bad = result[(result.status != "set aside") & (result.AMOUNT_MISMATCH == True)]
    bad[["source_file", "TXN_NO", "QTY_QTL", "RATE_PER_QTL", "RATE_PAID_PER_QTL"]].to_csv(
        out / "amount_mismatch.csv", index=False)
    print(counts.to_string(), f"\nTotal rows: {len(raw)}")

if __name__ == "__main__":
    main(sys.argv[1])
