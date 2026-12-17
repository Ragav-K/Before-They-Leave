"""Integration checks for the optional public presentation layer."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import re
import subprocess
import pytest
import pandas as pd

book = Path("tableau/Before-They-Leave.twbx")


def test_links():
    for p in [Path("README.md"), Path("AGENTS.md"), *[m for d in ("docs","reports","tableau","powerbi")
                                                     for m in Path(d).rglob("*.md")]]:
        for link in re.findall(r'\]\(([^)]+)\)', p.read_text(encoding="utf8")):
            if not link.startswith(("https://", "#")):
                assert not Path(link).is_absolute()
                assert (p.parent / link.split("#")[0]).exists(), (p, link)


def test_git():
    for file in ["my-learning/probe", ".env", "archive.zip", "data/processed/Customers.csv"]:
        subprocess.run(["git","check-ignore","-q",file],check=True)
    assert not subprocess.check_output(["git","ls-files","--","my-learning"])


@pytest.mark.skipif(not book.exists(), reason="Build the local package first")
def test_tableau():
    with ZipFile(book) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == {"Data/groups.csv","Data/Telco.hyper","Churn.twb"}
        xml = z.read("Churn.twb").decode()
        assert not any(x in xml.lower() for x in ["onedrive","users/","users\\","customer_id","postgres"])
        tree = ET.fromstring(xml)
        sheets = {s.get("name") for s in tree.findall("./worksheets/worksheet")}
        dashboards = tree.findall("./dashboards/dashboard")
        assert len(sheets) == 19 and len(dashboards) == 4
        assert sheets == {s.get("name") for s in tree.findall(".//zone")}
        assert len(tree.findall("./actions/action")) == 4
        for a in tree.findall("./actions/action"):
            assert a.find("source").get("worksheet") in sheets
            assert a.find("command/param[@name='target']").get("value") in {d.get("name") for d in dashboards}
        f = pd.read_csv(z.open("Data/groups.csv"))
        assert list(f) == "Contract Tenure Payment Service Price Customers Churned Charges Exposure".split()
        assert not f.duplicated(list(f)[:5]).any()
        assert len(f)==415 and (f.Customers==1).sum()==76
        assert round(f.Charges.sum(),2)==456116.60
        assert (f.Customers.sum(), f.Churned.sum(), round(f.Exposure.sum(),2)) == (7043,1869,139130.85)
        m = f[f.Contract=="Month-to-month"]
        assert round(m.Churned.sum()/m.Customers.sum()*100,2)==42.71
        assert round(m.Exposure.sum(),2)==120847.10
        x = m[m.Tenure=="0-12"]
        assert (x.Customers.sum(),x.Churned.sum(),round(x.Exposure.sum(),2))==(1994,1024,68301.45)
        e = x[x.Payment=="Electronic check"]
        assert round(100*e.Churned.sum()/e.Customers.sum(),2)==63.10
        assert round(f[(f.Payment=="Electronic check") & (f.Tenure=="0-12")].Exposure.sum(),2)==43959.95
        if Path("archive.zip").exists():
            raw = pd.read_csv("archive.zip")
            d = pd.read_csv("data/processed/Customers.csv")
            assert raw.customerID.is_unique and raw.customerID.equals(d.customer_id)
            assert raw.Churn.eq("Yes").astype(int).equals(d.churn_flag)
            assert raw.MonthlyCharges.equals(d.monthly_charges)
            assert len(d)==f.Customers.sum() and d.total_charges.isna().sum()==11
            if pytest.importorskip("tableauhyperapi"):
                from scripts.build_tableau import prepare
                pd.testing.assert_frame_equal(f,prepare())


def test_rendered_assets():
    fitz = pytest.importorskip("pymupdf")
    from PIL import Image
    shots = list(Path("tableau/screenshots").glob("*.jpg"))
    assert len(shots)==5
    for p in shots+[Path("reports/brief.png"),Path("assets/overview.png")]:
        with Image.open(p) as im:
            assert im.width>=1200
            im.verify()
    with Image.open("assets/dashboard-demo.gif") as im:
        assert im.n_frames==5
    with fitz.open("reports/project-portfolio.pdf") as doc:
        assert len(doc)==7 and "139,130.85" in doc[0].get_text()
        for i,page in enumerate(doc):
            assert page.get_pixmap().width==960 and "OneDrive" not in page.get_text()
            if i>=3:
                assert page.get_images()

