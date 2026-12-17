from zipfile import ZipFile
from hashlib import sha256
import pandas as pd
from .config import ROOT


def read_archive():
    archive = ROOT / "archive.zip"
    with ZipFile(archive) as z:
        name, = [n for n in z.namelist() if n.lower().endswith(".csv")]
        content = z.read(name)
    raw = ROOT / "data/raw" / name.split("/")[-1]
    raw.parent.mkdir(parents=True, exist_ok=True)
    raw.write_bytes(content)
    df = pd.read_csv(raw, dtype="string", keep_default_na=False)
    print(raw.name, df.shape, df.columns.tolist())
    print(df.apply(lambda x: x.str.strip().eq("").sum()))
    print("Duplicate rows", df.duplicated().sum())
    return df, sha256(content).hexdigest()
