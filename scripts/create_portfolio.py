"""Render an analytical brief and its GitHub cover from the audited snapshot."""
from pathlib import Path
import pandas as pd
import pymupdf as fitz
from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

Path(".tableau-temp").mkdir(exist_ok=True)
out = Path("reports")
g = pd.read_csv(out / "segments.csv")
p = pd.read_csv("data/processed/Priorities.csv")
assert (p.customers.sum(), p.churned.sum(), round(p.exposure.sum(), 2)) == (7043, 1869, 139130.85)
assert p.iloc[0].exposure == 68301.45 and p.iloc[0].customers == 1994
pdf = out / "project-portfolio.pdf"
c = Canvas(str(pdf), pagesize=(960, 540))
c.setTitle("Before They Leave | Retention analysis")
navy, teal, gray, pale = "#112E45", "#00766E", "#456076", "#E6F2F1"


def label(x, y, s, size=14, color=navy, bold=False):
    font = "Helvetica-Bold" if bold else "Helvetica"
    assert x + c.stringWidth(s, font, size) < 948, s
    c.setFont(font, size)
    c.setFillColor(HexColor(color))
    c.drawString(x, 540-y, s)


def box(x, y, w, h, color):
    c.setFillColor(HexColor(color))
    c.rect(x, 540-y-h, w, h, fill=1, stroke=0)


def start(n, section, title, subtitle):
    box(0, 0, 960, 6, teal)
    label(44, 42, "BEFORE THEY LEAVE     /     " + section, 12, teal, True)
    label(44, 91, title, 31, navy, True)
    label(44, 121, subtitle, 15, gray)
    box(44, 492, 872, 1, pale)
    label(44, 516, "IBM Telco Customer Churn     /     Fictional snapshot     /     Monthly charge units are exposure proxies", 11, gray)
    label(860, 516, f"0{n}   /   07", 11, teal, True)


def bars(key, field, title, x, width, top, scale, step=40):
    label(x, top, title, 14, navy, True)
    for i, row in enumerate(g[g.attribute == key].to_dict("records")):
        y = top + 34 + i*step
        label(x, y, row["segment"], 13, gray)
        v = row[field]
        box(x+116, y-12, width, 13, pale)
        box(x+116, y-12, width*v/scale, 13, teal)
        label(x+width+128, y, f"{v:.2%}" if field == "rate" else f"{v:,.2f}", 13, navy, True)


start(1, "EXECUTIVE BRIEF", "Where should retention work begin?",
      "First-year customers on monthly contracts account for nearly half of all exposure.")
box(44, 151, 872, 100, navy)
for i, (title, value) in enumerate([("Customers","7,043"),("Churned","1,869"),("Churn rate","26.54%"),("Monthly exposure","139,130.85")]):
    label(65+211*i, 183, title, 13, "#A2DDD3")
    label(65+211*i, 226, value, 27, "#FFFFFF", True)
bars("contract", "rate", "Churn by contract  /  scale to 50%", 44, 212, 299, .5)
label(521, 299, "PILOT AUDIENCE", 12, teal, True)
label(521, 343, "1,024 of 1,994 churned", 24, navy, True)
label(521, 376, "Among monthly customers at 0-12 months,", 15)
label(521, 399, "51.35% churned. Their charges total 68,301.45.", 15)
label(44, 464, "Test a setup check-in against usual onboarding. Measure 90-day churn and cost per retained account.", 15, teal, True)
c.showPage()
start(2, "SEGMENT COMPARISON", "Different price bands lead on churn and exposure",
      "Compare the share of accounts that left with the monthly charges attached to those accounts.")
bars("charge_band", "rate", "Churn rate  /  scale to 40%", 44, 198, 179, .4, 44)
bars("charge_band", "exposure", "Exposure  /  scale to 60,000", 488, 198, 179, 60000, 44)
box(44, 386, 872, 86, pale)
label(62, 418, "The 70 to under 90 band has the highest churn rate. The 90+ band has fewer churned accounts", 15)
label(62, 444, "but higher charges per account. Choose the measure that matches the objective of the pilot.", 15)
c.showPage()
start(3, "RETENTION OPPORTUNITIES", "How would we test the recommendation?",
      "The snapshot shows where to investigate. A controlled experiment would measure the effect of outreach.")
for i, (head, a, b) in enumerate([
    ("01   Onboarding", "Randomize new monthly accounts to a setup call or usual onboarding.",
     "A 5% reduction in the segment proxy equals 3,415.07 units before costs."),
    ("02   Support", "Fiber churn was 49.37% without support and 22.63% with support.",
     "Test an introduction to support within similar tenure and contract groups."),
    ("03   Measurement", "Track churn, contact costs and opt-outs. Compare margin after costs.",
     "Plan selection can explain some gaps. The sample contains no payment ledger.")]):
    y = 182+i*87
    label(44, y, head, 17, teal, True)
    label(275, y, a, 15)
    label(275, y+24, b, 14, gray)
box(44, 409, 872, 1, pale)
label(44, 439, "Method    /    Python and PostgreSQL   •   One row per customer   •   11 unknown totals retained", 13, navy, True)
label(44, 464, "Churn rate = churned accounts divided by all accounts in scope. The 95% Wilson interval is 25.52% to 27.58%.", 13, gray)
shots = [Image.open(path).crop((142,89,1394,780)) for path in sorted(Path("tableau/screenshots").glob("*.jpg"))]
assert len(shots) == 5
assets = Path("assets")
assets.mkdir(exist_ok=True)
shots[0].save(assets/"overview.png")
frames = [shots[i].resize((1000,552), Image.Resampling.LANCZOS) for i in [0,4,1,2,3]]
frames[0].save(assets/"dashboard-demo.gif", save_all=True, append_images=frames[1:],
               duration=[3400,4000,4000,4000,4400], loop=0, optimize=True)
titles = [
    ("Executive overview", "Select a contract to compare its churn and exposure with the full sample."),
    ("Churn comparisons", "Electronic check users show 45.29% churn. Payment failure cannot be inferred."),
    ("Monthly exposure", "Customers at 0-12 months account for 68,954.25 across all contracts."),
    ("Retention opportunities", "Nine blanks fall outside the priority screen. The 5% scenario assumes unchanged prices before costs.")]
for n,(title,takeaway) in enumerate(titles,4):
    c.showPage()
    box(0,0,960,6,teal)
    label(44,36,title,21,navy,True)
    label(724,34, "TABLEAU PUBLIC    /    0%d OF 07" % n,12,teal,True)
    c.drawImage(ImageReader(shots[n-4]),90,60,780,430,preserveAspectRatio=True)
    box(0,492,960,48,navy)
    label(44,522,takeaway,14,"#FFFFFF",True)
c.save()
with fitz.open(pdf) as doc:
    assert len(doc) == 7
    for i, page in enumerate(doc):
        assert ("IBM Telco" if i < 3 else "TABLEAU PUBLIC") in page.get_text()
        page.get_pixmap(matrix=fitz.Matrix(.6,.6)).save(f".tableau-temp/review{i}.png")
    doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(out / "brief.png")
