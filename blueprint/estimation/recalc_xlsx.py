"""Recalculate an .xlsx in LibreOffice (headless UNO), save the computed values, and report formula errors.
Usage: python3 recalc_xlsx.py <in.xlsx> <out.xlsx>    (needs the LibreOffice 'uno' Python module)"""
import subprocess
import sys
import time

import uno
from com.sun.star.beans import PropertyValue


def pv(n, v):
    p = PropertyValue(); p.Name = n; p.Value = v; return p


import os
src, dst = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
proc = subprocess.Popen(["soffice", "--headless", "--invisible", "--norestore", "--accept=socket,host=127.0.0.1,port=2003;urp;"])
ctx = None
for _ in range(60):
    try:
        local = uno.getComponentContext()
        res = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        ctx = res.resolve("uno:socket,host=127.0.0.1,port=2003;urp;StarOffice.ComponentContext"); break
    except Exception:
        time.sleep(1)
desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
doc = desktop.loadComponentFromURL(uno.systemPathToFileUrl(src), "_blank", 0, (pv("Hidden", True),))
doc.calculateAll()
doc.storeToURL(uno.systemPathToFileUrl(dst), (pv("FilterName", "Calc MS Excel 2007 XML"),))
doc.close(True)
try:
    desktop.terminate()
except Exception:
    pass
proc.wait(timeout=60)
import openpyxl  # noqa: E402
wb = openpyxl.load_workbook(dst, data_only=True, read_only=True)
errors = 0
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if isinstance(v, str) and v.startswith("#") and v.rstrip("!?0/").upper() in ("#VALUE", "#REF", "#NAME", "#DIV", "#N/A", "#NUM", "#NULL", "#ERR"):
                errors += 1
                if errors <= 20:
                    print("ERROR", ws.title, c.coordinate, v)
            if isinstance(v, str) and v.startswith(("Err:", "#")) and errors < 1000 and v[:4] in ("Err:",):
                errors += 1; print("ERROR", ws.title, c.coordinate, v)
print("formula errors:", errors)
