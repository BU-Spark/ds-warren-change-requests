"""Write fictional Northwind Scaffold files for a demo.

Names, dates, and rates are invented. The schedule and PDFs are written to
data/demo/, which stays out of git.
"""

from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "demo"

SCHEDULE = """\
source_csv_row_number,subcontractor,position,effective_time_period_start,effective_time_period_finish,reg_rate,ot_rate,dt_rate,status,bu_approval_received
1,Northwind Scaffold,Carpenter,2026-01-01,2026-12-31,40.00,60.00,80.00,Approved,2026-01-15
2,Northwind Scaffold,Laborer,2026-01-01,2026-12-31,25.00,37.50,50.00,Approved,2026-01-15
"""


def write_labor_pdf(path, reference, date_label, rows):
    document = pymupdf.open()
    page = document.new_page(width=820, height=600)
    page.insert_text((20, 40), "Northwind Scaffold", fontsize=14, fontname="helv")
    page.insert_text((20, 58), f"Change request {reference}", fontsize=10, fontname="helv")
    page.insert_text((20, 74), "Project: Example Tower", fontsize=10, fontname="helv")
    lines = [
        (110, [(20, "LABOR")]),
        (130, list(zip(
            [20, 100, 420, 500, 580, 670, 750],
            ["DATE", "Description", "HRS", "RATE", "EXTENSION", "OH&P", "TOTAL"],
        ))),
        (150, [(20, date_label)]),
    ]
    y = 172
    for description, hours, rate, extension, total in rows:
        lines.append((y, [
            (100, description),
            (420, hours),
            (500, rate),
            (580, extension),
            (670, "0.00"),
            (750, total),
        ]))
        y += 20
    for y, cells in lines:
        for x, text in cells:
            page.insert_text((x, y), text, fontsize=9, fontname="cour")
    document.save(path)
    document.close()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "northwind_schedule.csv").write_text(SCHEDULE, encoding="utf-8")
    write_labor_pdf(
        OUT / "northwind_cr_001.pdf",
        "DEMO-001",
        "03/01/26",
        [
            ("2 Carpenters at 8 hours", "16", "40.00", "640.00", "640.00"),
            ("4 Laborers at 8 hours", "32", "30.00", "960.00", "960.00"),
        ],
    )
    write_labor_pdf(
        OUT / "northwind_cr_002.pdf",
        "DEMO-002",
        "06/15/26",
        [
            ("2 Carpenters at 8 hours", "16", "40.00", "640.00", "640.00"),
            ("3 Laborers at 8 hours", "24", "25.00", "600.00", "600.00"),
        ],
    )


if __name__ == "__main__":
    main()
