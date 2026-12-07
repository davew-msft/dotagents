#!/usr/bin/env python3
"""Fill a copy of the SAP PO upload template from one extracted PO (JSON).

Usage:
  python fill_po_template.py --template <template.xlsx> --po <po.json> --out <SAP-PO-Upload_<PO>.xlsx>

po.json shape (all values as printed; use null for anything not on the document):
{
  "action": "Create" | "Update",
  "action_note": "optional comment for the Action cell",
  "header": {"po_number": "...", "revision": 0, "po_date": "YYYY-MM-DD",
             "vendor_id": "...", "vendor_name": "...", "purchasing_company": "...",
             "payment_terms": "...", "currency": "USD", "freight_terms": "...",
             "ship_via": "...", "requisition_no": "...", "vendor_quote_ref": "...",
             "buyer_name": "...", "buyer_email": "...", "ship_to_name": "...",
             "ship_to_street": "...", "ship_to_city": "...", "ship_to_state": "...",
             "ship_to_postal_code": "...", "required_date": "YYYY-MM-DD"},
  "lines": [{"line_no": 1, "part_no": "...", "short_text": "...", "long_text": "...",
             "quantity": 10, "uom": "EA", "unit_price": 12.5, "delivery_date": "YYYY-MM-DD"}],
  "freight": 0, "sales_tax": 0, "printed_total": 0,
  "freight_label": "Freight", "tax_label": "Sales tax",
  "comments": [{"field": "vendor_id" | "<column letter>", "line": null | 1, "text": "..."}]
}
The copy is edited in place (never regenerated), so data validation and the
Field Guide sheet survive. Prints a JSON summary of what it wrote.
"""
import argparse
import datetime as dt
import json
import shutil
import sys

import openpyxl
from openpyxl.comments import Comment

HEADER_COLS = [
    ("A", "action"), ("B", "po_number"), ("C", "revision"), ("D", "po_date"),
    ("E", "vendor_id"), ("F", "vendor_name"), ("G", "purchasing_company"),
    ("H", "payment_terms"), ("I", "currency"), ("J", "freight_terms"),
    ("K", "ship_via"), ("L", "requisition_no"), ("M", "vendor_quote_ref"),
    ("N", "buyer_name"), ("O", "buyer_email"), ("P", "ship_to_name"),
    ("Q", "ship_to_street"), ("R", "ship_to_city"), ("S", "ship_to_state"),
    ("T", "ship_to_postal_code"),
]
LINE_COLS = [
    ("U", "line_no"), ("V", "part_no"), ("W", "short_text"), ("X", "long_text"),
    ("Y", "quantity"), ("Z", "uom"), ("AA", "unit_price"), ("AC", "delivery_date"),
]
FIELD_TO_COL = {k: c for c, k in HEADER_COLS + LINE_COLS}
REQUIRED = set("A B D E G H I P Q R S T U V W Y Z AA AC".split())
AUTHOR = "PO intake"


def date_formula(value):
    d = dt.date.fromisoformat(str(value)[:10])
    return f"=DATE({d.year},{d.month},{d.day})"


def add_comment(cell, text):
    if cell.comment and text in cell.comment.text:
        return
    body = f"{cell.comment.text}\n{text}" if cell.comment else text
    cell.comment = Comment(body, AUTHOR, width=320, height=120)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--po", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    po = json.load(open(a.po, encoding="utf-8"))
    hdr = dict(po.get("header") or {})
    hdr["action"] = po.get("action") or "Create"
    lines = po.get("lines") or []
    if not hdr.get("po_number"):
        sys.exit("po_number is required to name the workbook")
    if not lines:
        sys.exit("no PO lines to write")

    shutil.copyfile(a.template, a.out)
    wb = openpyxl.load_workbook(a.out)
    ws = wb["PO_Upload"]
    flagged = []

    # clear any old data rows from the copy
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row - 1)

    # optional future Code Mapping tab: {(type, source_code): sap_code}
    mapping = {}
    if "Code Mapping" in wb.sheetnames:
        cm = wb["Code Mapping"]
        for row in cm.iter_rows(min_row=2, values_only=True):
            if row and len(row) >= 3 and row[0] and row[1] is not None and row[2] is not None:
                mapping[(str(row[0]).strip().lower(), str(row[1]).strip())] = row[2]

    def mapped(kind, value):
        if value is None:
            return value
        return mapping.get((kind, str(value).strip()), value)

    hdr["vendor_id"] = mapped("vendor", hdr.get("vendor_id"))
    hdr["payment_terms"] = mapped("payment terms", hdr.get("payment_terms"))

    for i, ln in enumerate(lines):
        r = 2 + i
        ln = dict(ln)
        ln["uom"] = mapped("uom", ln.get("uom"))
        if not ln.get("delivery_date"):
            ln["delivery_date"] = hdr.get("required_date")
        for col, key in HEADER_COLS + LINE_COLS:
            src = hdr if (col, key) in HEADER_COLS else ln
            v = src.get(key)
            c = ws[f"{col}{r}"]
            if v is None or v == "":
                c.value = None
                if col in REQUIRED:
                    add_comment(c, "Required field not found on the PO - fill in before import.")
                    flagged.append(f"{col}{r}")
                continue
            if col in ("D", "AC"):
                c.value = date_formula(v)
                c.number_format = "yyyy-mm-dd"
            elif col == "T":
                c.value = str(v)
                c.number_format = "@"
            elif col == "W":
                s = str(v)
                if len(s) > 40:
                    s = s[:40]
                    add_comment(c, "Short text cut to 40 characters - review the wording.")
                c.value = s
            else:
                c.value = v
        ws[f"AB{r}"] = f"=Y{r}*AA{r}"
        ws[f"Y{r}"].number_format = "#,##0"
        ws[f"AA{r}"].number_format = "$#,##0.00"
        ws[f"AB{r}"].number_format = "$#,##0.00"
        ws[f"C{r}"].number_format = "0"
        ws[f"U{r}"].number_format = "0"

    last = 1 + len(lines)
    for cm in po.get("comments") or []:
        col = FIELD_TO_COL.get(cm.get("field"), cm.get("field"))
        rows = [1 + int(cm["line"])] if cm.get("line") else range(2, last + 1)
        for r in rows:
            add_comment(ws[f"{col}{r}"], cm["text"])

    t = wb["Totals Check"]
    t["A1"] = f"{hdr['po_number']} totals check"
    t["A3"] = po.get("freight_label") or "Freight"
    t["A4"] = po.get("tax_label") or "Sales tax"
    t["B2"] = f"=SUM(PO_Upload!AB2:AB{last})"
    t["B3"] = po.get("freight") or 0
    t["B4"] = po.get("sales_tax") or 0
    t["B5"] = "=SUM(B2:B4)"
    t["B6"] = po.get("printed_total")
    t["B7"] = "=B5-B6"
    if po.get("printed_total") is None:
        add_comment(t["B6"], "PO total not found on the document - totals cannot be checked.")
    for ref in ("B2", "B3", "B4", "B5", "B6", "B7"):
        t[ref].number_format = "$#,##0.00"

    wb.save(a.out)

    subtotal = sum(float(l.get("quantity") or 0) * float(l.get("unit_price") or 0) for l in lines)
    total = subtotal + float(po.get("freight") or 0) + float(po.get("sales_tax") or 0)
    printed = po.get("printed_total")
    diff = None if printed is None else round(total - float(printed), 2)
    print(json.dumps({
        "out": a.out, "po_number": hdr["po_number"], "lines": len(lines),
        "subtotal": round(subtotal, 2), "calculated_total": round(total, 2),
        "printed_total": printed, "difference": diff,
        "totals_ok": diff == 0, "blank_required_cells": flagged,
        "code_mapping_applied": bool(mapping),
    }, indent=2))


if __name__ == "__main__":
    main()
