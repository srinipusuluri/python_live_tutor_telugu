"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 198: B8. pathlib, f-strings

✅ మంచి పద్ధతి: files, folders తో పని చేయడానికి pathlib.Path వాడండి (ఇది Windows, macOS, Linux అన్నింటిలోనూ పని చేస్తుంది), text తయారు చేయడానికి f-strings వాడండి.

❌ ఇలా చేయకండి: + , '/' తో paths ను చేత్తో అతికించకండి; strings కోసం పాత % formatting, + తో పొడవైన గొలుసులు వద్దు.

Run చేయడానికి:  python A8_B8_pathlib_and_f_strings.py

ఆశించిన output (Expected output):
    reports/2026/sales_summary.csv
    name: sales_summary.csv
    stem: sales_summary
    suffix: .csv
    parent: reports/2026
    renamed: reports/2026/sales_summary.txt
    exists: True
    Total: 1,234,567.89 | Rate: 7.2% | Name: 'sales_summary'
"""

from pathlib import Path

folder = Path("reports") / "2026"
file_path = folder / "sales_summary.csv"

print(file_path)
print("name:", file_path.name)
print("stem:", file_path.stem)
print("suffix:", file_path.suffix)
print("parent:", file_path.parent)
print("renamed:", file_path.with_suffix(".txt"))

folder.mkdir(parents=True, exist_ok=True)
file_path.write_text("region,total\nNorth,1200\n", encoding="utf-8")
print("exists:", file_path.exists())

total = 1234567.891
rate = 0.0725
print(f"Total: {total:,.2f} | Rate: {rate:.1%} | Name: {file_path.stem!r}")
