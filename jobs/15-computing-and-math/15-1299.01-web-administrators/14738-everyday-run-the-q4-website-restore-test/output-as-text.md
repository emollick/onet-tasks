# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## backup.ini

[Open the file](output/backup.ini) · INI file, 1 KB

```
; nightly backup of ptweb, read by backup.py on web01

[job]
name = ptweb
root = /srv/ptweb
work = /var/backups/ptweb

[files]
; folders under root. data/ is covered by the dumps below.
; documents/ holds the condition reports (documents/condition, moved from static/reports by CHG-26-070).
include =
    app
    templates
    static
    content
    conf
    documents

[databases]
catalogue = data/catalogue.db
registrations = data/registrations.db

[skip_data]
; sign-in sessions only, people just sign in again
registrations = web_sessions

[offsite]
remote = b2-offsite:pt-web-backups
keep_daily = 14
keep_weekly = 8
keep_monthly = 12
```

## restore.py

[Open the file](output/restore.py) · Python code, 3 KB

```
#!/usr/bin/env python3
"""Rebuild ptweb from one backup set.

    restore.py SET.tar TARGET_DIR            test copy: mode=test, mail off
    restore.py SET.tar /srv/ptweb --live     the real thing, on a new web server

TARGET_DIR must be empty or not exist yet.

2025-01-21  CM  first version
2026-06-08  CM  web01 paths
2026-09-14  CM  test copies no longer send mail (action from the September test)
2026-12-11      every database in the set is loaded, not just the first; search index
                rebuilt; warns if the set has no condition reports (Q4 restore test)
"""
import argparse
import configparser
import gzip
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path


def restore(backup, target, live=False):
    if target.exists() and any(target.iterdir()):
        sys.exit(f"{target} is not empty")
    target.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        with tarfile.open(backup) as tar:
            tar.extractall(tmp, filter="data")

        with tarfile.open(tmp / "files.tar.gz") as tar:
            tar.extractall(target, filter="data")
        print("site files unpacked")

        ini = target / "conf" / "site.ini"
        cfg = configparser.ConfigParser()
        cfg.read(ini, encoding="utf-8")

        # db-<name>.sql.gz goes to the file site.ini gives as <name>_db
        dumps = sorted(tmp.glob("db-*.sql.gz"))
        if not dumps:
            sys.exit("no database dumps in this set")
        for dump in dumps:
            name = dump.name[len("db-"):-len(".sql.gz")]
            dest = target / cfg["paths"][f"{name}_db"]
            dest.parent.mkdir(parents=True, exist_ok=True)
            con = sqlite3.connect(dest)
            with gzip.open(dump, "rt", encoding="utf-8") as f:
                con.executescript(f.read())
            con.close()
            print(f"database loaded: {name}")

    cfg["paths"]["root"] = str(target.resolve())
    if not live:
        cfg["site"]["mode"] = "test"
        cfg["mail"]["enabled"] = "no"
    with open(ini, "w", encoding="utf-8") as f:
        cfg.write(f)
    print(f"site.ini set for {target}")

    # search.db is not in the set, it is built from the catalogue once site.ini points here.
    # Sets from before September 24, 2026 have no search_db setting and no reindex command.
    if "search_db" in cfg["paths"]:
        subprocess.run([sys.executable, "-B", str(target / "app" / "manage.py"), "reindex"], check=True)

    docs = cfg["paths"].get("documents", "static/reports")
    if not (target / docs).is_dir():
        print(f"WARNING {docs}: not in this set, condition reports will be missing")
    print("Restore complete.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("backup", type=Path)
    ap.add_argument("target", type=Path)
    ap.add_argument("--live", action="store_true")
    a = ap.parse_args()
    restore(a.backup, a.target, a.live)
```

## WEB-RP-03F Restore test record 2026-Q4.docx

[Open the file](output/WEB-RP-03F%20Restore%20test%20record%202026-Q4.docx) · Word document, 40 KB

| **Quarter**                      | Q4 2026                                                                                                                             | **Date of test**        | Friday, December 11, 2026                                                   |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|-------------------------|-----------------------------------------------------------------------------|
| **Backup set used**              | ptweb-20261211-0200.tar                                                                                                             | **Tested by**           | Ama, Web Administrator                                                      |
| **Tested on (computer, Python)** | Own computer (Linux), Python 3.13.18                                                                                                | **Plan revision**       | 4                                                                           |
| **Overall result**               | Fail. The condition reports are not in the backup, so C5, C6 and C8 stay open. The other checks pass, two of them after correction. | **Retest by (if Fail)** | December 18, 2026. Planned for Monday, December 14, before the Holiday sale |

#### Checks

[TABLE]

#### Times

|                                            | **Start**  | **End**    | **Minutes** |
|--------------------------------------------|------------|------------|-------------|
| First run                                  | 6:34:50 am | 6:34:52 am | 1           |
| Second run                                 | 6:35:39 am | 6:35:41 am | 1           |
| Standing allowances (plan section 7)       |            |            | 110         |
| Time to restore, clean run plus allowances |            |            | 111         |

#### Problems found

[TABLE]

#### Changes needed to the plan or other documents

[TABLE]

#### Sign-off

|             | **Name**                                | **Signature** | **Date** |
|-------------|-----------------------------------------|---------------|----------|
| Tested by   | Ama, Web Administrator                  |               |          |
| Reviewed by | Lorraine Mensah, Director of Operations |               |          |
