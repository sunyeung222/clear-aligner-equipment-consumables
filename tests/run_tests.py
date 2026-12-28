#!/usr/bin/env python3
import subprocess, sys
for cmd in [["python3","scripts/validate.py"],
            ["python3","tools/select.py","--route","thermoformed","--category","thermoforming"],
            ["python3","tools/select.py","--table","consumables","--route","direct_printed"]]:
    r=subprocess.run(cmd,capture_output=True,text=True)
    print("$"," ".join(cmd)); print(r.stdout)
    assert r.returncode==0, r.stderr
print("tests OK")
