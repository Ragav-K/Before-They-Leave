"""Build a portable Tableau workbook with a grouped Hyper extract."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
import re
import pandas as pd
from tableauhyperapi import (HyperProcess, Telemetry, Connection, CreateMode,
                             TableDefinition, TableName, SqlType, Inserter)

out = Path("tableau")
out.mkdir(exist_ok=True)
temp = Path(".tableau-temp")
temp.mkdir(exist_ok=True)
dims = ["Contract", "Tenure", "Payment", "Service", "Price"]
nums = ["Customers", "Churned", "Charges", "Exposure"]
types = ["string"]*5 + ["integer"]*2 + ["real"]*2
fields = dims + nums


def prepare():
    d = pd.read_csv("data/processed/Customers.csv")
    assert d.customer_id.is_unique and d.customer_id.notna().all()
    assert d.churn_flag.eq(d.churn.eq("Yes").astype(int)).all()
    d["exposed"] = d.monthly_charges * d.churn_flag
    keys = ["contract", "tenure_band", "payment_method", "service_mix", "charge_band"]
    f = d.groupby(keys, as_index=False).agg(
        n=("customer_id", "size"), k=("churn_flag", "sum"),
        total=("monthly_charges", "sum"), exposure=("exposed", "sum")).round(2)
    f.columns = fields
    f.Service = f.Service.str.replace("No / Support: No internet service", "No internet", regex=False)
    f.Payment = f.Payment.replace({"Bank transfer (automatic)":"Auto bank","Credit card (automatic)":"Auto card"})
    f.Service = f.Service.str.replace(" / Support: ", " / help ", regex=False)
    f.Price = f.Price.replace({"<35":"01   Under 35", "35-<70":"02   35 to <70",
                               "70-<90":"03   70 to <90", "90+":"04   90+"})
    assert f.Customers.sum() == len(d)
    return f


def extract(f, path):
    sqltypes = [SqlType.text()]*5 + [SqlType.big_int()]*2 + [SqlType.double()]*2
    table = TableDefinition(TableName("Extract", "Extract"), [
        TableDefinition.Column(k,t) for k,t in zip(fields, sqltypes)])
    with HyperProcess(Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU,
                      parameters={"log_dir":str(temp.resolve())}) as proc:
        with Connection(proc.endpoint,str(path.resolve()),CreateMode.CREATE_AND_REPLACE) as db:
            db.catalog.create_schema("Extract")
            db.catalog.create_table(table)
            with Inserter(db,table) as ins:
                ins.add_rows(f.itertuples(index=False,name=None))
                ins.execute()
            rows = db.execute_list_query('SELECT * FROM "Extract"."Extract"')
            assert sorted(map(tuple,rows)) == sorted(f.itertuples(index=False,name=None))
            print(len(rows), "Hyper rows verified")


calc = {"Rate": "SUM([Churned])/SUM([Customers])",
        "Mean": "SUM([Charges])/SUM([Customers])",
        "Pilot": "SUM([Exposure])*0.05",
        "Priority": "IF SUM([Customers]) >= 100 AND SUM([Churned])/SUM([Customers]) > 1869/7043 THEN SUM([Exposure]) END"}
formats = {"Rate":"p0.00%","Customers":"n#,##0","Churned":"n#,##0"}
columns = ""
raw = ""
for i,(k,t) in enumerate(zip(fields+list(calc),types+["real"]*len(calc))):
    role, kind = ("dimension","nominal") if k in dims else ("measure","quantitative")
    if k in fields:
        raw += f'<column datatype="{t}" name="{k}" ordinal="{i}"/>'
    fmt = "" if k in dims else f' default-format="{formats.get(k,"n#,##0.00")}"'
    formula = f'<calculation class="tableau" formula="{escape(calc[k])}"/>' if k in calc else ""
    columns += f'<column datatype="{t}" name="[{k}]" role="{role}" type="{kind}"{fmt}>{formula}</column>'


def ref(k):
    agg = "none" if k in dims else "usr" if k in calc else "sum"
    return f'[{agg}:{k}:{"nk" if k in dims else "qk"}]'


def sheet(name, keys, metric):
    instances = ""
    for k in keys+[metric]:
        deriv = "None" if k in dims else "User" if k in calc else "Sum"
        kind = "nominal" if k in dims else "quantitative"
        instances += f'<column-instance column="[{k}]" derivation="{deriv}" name="{ref(k)}" pivot="key" type="{kind}"/>'
    rows = " / ".join("[telco]."+ref(k) for k in keys)
    if len(keys)>1:
        rows = "("+rows+")"
    col = "[telco]."+ref(metric)
    mark = "Bar" if keys else "Text"
    color = "#00766e" if metric in ("Rate","Customers","Churned") else "#1a4868"
    return f"""<worksheet name="{name}">
<layout-options><title><formatted-text><run bold="true" fontcolor="#17354b" fontsize="13">{name}</run></formatted-text></title></layout-options>
<table><view><datasources><datasource caption="Telco" name="telco"/></datasources>
<datasource-dependencies datasource="telco">{columns}{instances}</datasource-dependencies>
<aggregation value="true"/></view><style/><panes><pane selection-relaxation-option="selection-relaxation-allow">
<view><breakdown value="auto"/></view><mark class="{mark}"/>
<encodings><text column="{col}"/></encodings>
<style><style-rule element="mark"><format attr="color" value="{color}"/><format attr="mark-labels-show" value="true"/>
<format attr="font-size" value="{10 if keys else 21}"/></style-rule></style>
</pane></panes><rows>{rows}</rows><cols>{col if keys else ""}</cols></table></worksheet>"""


pages = {
"01 Executive overview":[("Customers",[],"Customers"),("Churned",[],"Churned"),("Churn rate",[],"Rate"),("Exposure proxy",[],"Exposure"),
    ("Select a contract to filter  /  Customers",["Contract"],"Customers"),("Churn by tenure in months",["Tenure"],"Rate"),
    ("Monthly exposure by contract",["Contract"],"Exposure"),("Churn by contract",["Contract"],"Rate")],
"02 Churn comparisons":[("Select a payment method  /  Churn",["Payment"],"Rate"),("Monthly charge band",["Price"],"Rate"),
    ("Internet and support",["Service"],"Rate"),("Tenure and contract",["Tenure","Contract"],"Rate")],
"03 Monthly exposure":[("Select tenure  /  Exposure",["Tenure"],"Exposure"),("Exposure by charge band",["Price"],"Exposure"),
    ("Exposure by payment",["Payment"],"Exposure"),("Mean charge by service",["Service"],"Mean")],
"04 Retention opportunities":[("Priority exposure  |  100+ above baseline",["Contract","Tenure"],"Priority"),
    ("Select a group  /  Account count",["Contract","Tenure"],"Customers"),("Scenario at 5 percent of exposure",["Contract","Tenure"],"Pilot")]
}


def workbook():
    sheets = ""
    dashboards = ""
    windows = ""
    actions = ""
    for page, specs in pages.items():
        zones = ""
        views = ""
        for j,(name,keys,metric) in enumerate(specs):
            sheets += sheet(name,keys,metric)
            windows += f'<window class="worksheet" name="{name}"><cards/><viewpoint><zoom type="entire-view"/></viewpoint></window>'
            views += f'<viewpoint name="{name}"><zoom type="entire-view"/></viewpoint>'
            if len(specs)==8 and j<4:
                x,y,w,h = j*25000,0,25000,19500
            elif len(specs)==3:
                x,y,w,h = j*33333,0,33333,100000
            else:
                offset = 20000 if len(specs)==8 else 0
                h = (100000-offset)//2
                x,y,w = j%2*50000,offset+j%4//2*h,50000
            zones += f'<zone h="{h-1200}" id="{j+1}" name="{name}" w="{w-1200}" x="{x+600}" y="{y+600}"/>'
        dashboards += f'<dashboard name="{page}"><style/><size maxheight="850" maxwidth="1550" minheight="850" minwidth="1550"/><zones>{zones}</zones></dashboard>'
        windows += f'<window class="dashboard" name="{page}"><viewpoints>{views}</viewpoints><active id="1"/></window>'
        source = specs[4 if len(specs)==8 else 1 if len(specs)==3 else 0][0]

        actions += f"""<action caption="Filter {page}" name="[Filter{page[:2]}]">
<activation auto-clear="true" type="on-select"/><source dashboard="{page}" type="sheet" worksheet="{source}"/>
<command command="tsc:tsl-filter"><param name="target" value="{page}"/>
<param name="special-fields" value="all"/><param name="exclude" value="{source}"/></command></action>"""
    return f"""<?xml version="1.0" encoding="utf-8"?>
<workbook source-build="2018.1.0 (20181.18.0404.1305)" original-version="18.1" version="18.1" xmlns:user="http://www.tableausoftware.com/xml/user">
<preferences/><datasources><datasource caption="Telco" inline="true" name="telco" version="18.1">
<connection class="federated"><named-connections><named-connection caption="Groups" name="textscan.groups"><connection class="textscan" directory="Data" filename="groups.csv" password="" server=""/></named-connection></named-connections>
<relation connection="textscan.groups" name="groups.csv" table="[groups#csv]" type="table"><columns character-set="UTF-8" header="yes" locale="en_US" separator=",">{raw}</columns></relation></connection>
{columns}<extract count="-1" units="records" enabled="true"><connection class="hyper" dbname="Data/Telco.hyper" schema="Extract" tablename="Extract" server="" username="">
<relation name="Extract" table="[Extract].[Extract]" type="table"/></connection></extract></datasource></datasources>
<actions>{actions}</actions><worksheets>{sheets}</worksheets><dashboards>{dashboards}</dashboards><windows>{''.join(sorted(re.findall(r'<window .*?</window>', windows), key=lambda x: 'class="worksheet"' in x))}</windows></workbook>"""


if __name__ == "__main__":
    f = prepare()
    path = temp/"Telco.hyper"
    extract(f,path)
    xml = workbook()
    ET.fromstring(xml)
    with ZipFile(out/"Before-They-Leave.twbx","w",ZIP_DEFLATED) as z:
        z.writestr("Churn.twb",xml)
        z.writestr("Data/groups.csv",f.to_csv(index=False))
        z.write(path,"Data/Telco.hyper")



