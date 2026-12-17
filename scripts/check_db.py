"""Exercise the entire load and query suite on a disposable loopback cluster."""
import os
import secrets
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    data = str(base / "cluster")
    env = dict(os.environ, PGUSER="tester", PGPASSWORD=secrets.token_hex(24),
               PGDATABASE="postgres", PGHOST="127.0.0.1", PGPORT="55483", TEST_DB="1")
    pw = base / "pw"
    pw.write_text(env["PGPASSWORD"])
    subprocess.run(["initdb", "-D", data, "-U", "tester", "-A", "scram-sha-256",
                    "--pwfile", str(pw), "--locale=C", "-E", "UTF8"], check=True)
    ctl = ["pg_ctl", "-D", data]
    subprocess.run(ctl + ["-l", str(base / "server.log"), "-o", "-h 127.0.0.1 -p 55483", "start"], check=True)
    try:
        subprocess.run([sys.executable, "-m", "src.database"], env=env, check=True)
        if Path("tests/test_core.py").exists():
            subprocess.run([sys.executable, "-m", "pytest", "-q"], env=env, check=True)
    finally:
        subprocess.run(ctl + ["stop", "-m", "fast"], check=True)
