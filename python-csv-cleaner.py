"""CSV整形サンプル: 空白除去・重複削除・日付統一をして集計CSVを出力する。
使い方: python3 python-csv-cleaner.py input.csv output.csv
入力列: date,product,quantity,unit_price
"""
import csv, sys
from collections import defaultdict
from datetime import datetime

def parse_date(s):
    s = s.strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y.%m.%d"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"日付形式が不正です: {s}")

def main(inp, outp):
    seen, totals = set(), defaultdict(lambda: [0, 0])
    with open(inp, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            key = tuple((row[k] or "").strip() for k in ("date", "product", "quantity", "unit_price"))
            if key in seen or not key[1]:
                continue
            seen.add(key)
            date, product = parse_date(key[0]), key[1]
            qty, price = int(key[2]), int(key[3])
            totals[(date, product)][0] += qty
            totals[(date, product)][1] += qty * price
    with open(outp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "product", "total_quantity", "total_amount"])
        for (date, product), (qty, amount) in sorted(totals.items()):
            w.writerow([date, product, qty, amount])

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
