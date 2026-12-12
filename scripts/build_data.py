"""Download the GEC Standards Database (Excel) from Box and write data.json for the dashboard.

Usage:
  python scripts/build_data.py                    # downloads from the BOX_URL environment variable
  python scripts/build_data.py path/to/file.xlsx  # uses a local file instead
Reads the sheets "Standards Database" and "List of Documents" by their column headers,
so columns can be moved, but keep the header names and sheet names.
"""
import datetime, io, json, os, re, sys, urllib.request
import openpyxl

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data.json")
DB_SHEET = os.environ.get("DB_SHEET", "Standards Database")
DOC_SHEET = os.environ.get("DOC_SHEET", "List of Documents")


def load_bytes():
    if len(sys.argv) > 1:
        return open(sys.argv[1], "rb").read()
    url = os.environ.get("BOX_URL")
    if not url:
        sys.exit("No BOX_URL set and no local file given.")
    req = urllib.request.Request(url, headers={"User-Agent": "standards-dashboard-refresh"})
    data = urllib.request.urlopen(req, timeout=60).read()
    if not data.startswith(b"PK"):
        sys.exit("The Box link did not return an Excel file. Use the DIRECT download link "
                 "(https://<org>.box.com/shared/static/<id>.xlsx) shared with 'People with the link'.")
    return data


def txt(v):
    if v is None:
        return ""
    if isinstance(v, (datetime.datetime, datetime.date)):
        return v.strftime("%Y")
    return str(v).strip()


def find_header(ws, must):
    for row in ws.iter_rows(min_row=1, max_row=15):
        names = [txt(c.value) for c in row]
        if all(m in names for m in must):
            return row[0].row, {n: i for i, n in enumerate(names) if n}
    sys.exit(f"Could not find the header row with {must} in sheet '{ws.title}'.")


def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())


def main():
    wb = openpyxl.load_workbook(io.BytesIO(load_bytes()))

    # ---- documents
    ws = wb[DOC_SHEET]
    hr, H = find_header(ws, ["Country", "Document Name"])
    col = lambda name: next((i for n, i in H.items() if n.lower().startswith(name)), None)
    cC, cD, cN, cT, cI, cL = col("country"), col("date"), col("document name"), col("type"), col("input"), col("link")
    docs = []
    for row in ws.iter_rows(min_row=hr + 1):
        g = lambda i: txt(row[i].value) if i is not None and i < len(row) else ""
        if not g(cN) or not g(cC):
            continue
        link = ""
        if cL is not None and cL < len(row):
            cell = row[cL]
            link = (cell.hyperlink.target if cell.hyperlink and cell.hyperlink.target else "") or txt(cell.value)
        docs.append({"c": g(cC), "d": g(cD) or "No date", "n": g(cN), "t": g(cT), "in": g(cI).upper() == "Y",
                     "u": link if link.startswith("http") else ""})

    # ---- standards
    ws = wb[DB_SHEET]
    hr, H = find_header(ws, ["Country", "Standard", "Activity"])
    k = lambda name: next((i for n, i in H.items() if n.lower().startswith(name)), None)
    cols = {"c": k("country"), "dt": k("date"), "ty": k("type of document"), "a": k("activity"), "dm": k("dimension"),
            "s": k("standard"), "dom": k("inee domain"), "ist": k("inee standard"), "h": k("hnrp")}
    S = []
    for row in ws.iter_rows(min_row=hr + 1):
        g = lambda key: txt(row[cols[key]].value) if cols[key] is not None and cols[key] < len(row) else ""
        if not g("s"):
            continue
        x = {key: g(key) for key in cols}
        if x["dt"].lower() == "no date" or not x["dt"]:
            x["dt"] = "No date"
        if x["h"].lower() in ("none", "n/a"):
            x["h"] = ""
        # link each standard to its source document
        same_c = [i for i, d in enumerate(docs) if d["c"].strip() == x["c"]]
        cand = [i for i in same_c if norm(docs[i]["t"]) == norm(x["ty"])]
        if len(cand) > 1:
            cand = [i for i in cand if docs[i]["in"]] or cand
        if not cand:
            cand = [i for i in same_c if docs[i]["in"]]
            words = [w for w in re.findall(r"[A-Za-z]{3,}", x["ty"]) if w.lower() not in ("and", "the", "for", "document", "guidance")]
            best = [i for i in cand if any(w.lower() in docs[i]["n"].lower() for w in words)]
            cand = best or cand
        x["doc"] = cand[0] if cand else None
        S.append(x)

    if len(S) < 50:
        sys.exit(f"Only {len(S)} standards found: the sheet layout may have changed. data.json NOT updated.")
    payload = {"updated": datetime.date.today().isoformat(), "standards": S, "docs": docs}
    new = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    strip = lambda s: re.sub(r'"updated":"[^"]*"', "", s)
    if strip(new) == strip(old):
        print("No change in the database.")
        return
    open(OUT, "w", encoding="utf-8").write(new)
    print(f"data.json updated: {len(S)} standards, {len(docs)} documents, {len(set(x['c'] for x in S))} countries.")


if __name__ == "__main__":
    main()
