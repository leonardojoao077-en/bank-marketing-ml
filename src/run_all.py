import subprocess
import sys

ficheiros = ["explore", "baseline", "logistic", "forest", "tune", "time_check", "plots", "importance", "subgroups", "errors"]

for nome in ficheiros:
    print("=====", nome, "=====", flush=True)
    subprocess.run([sys.executable, "src/" + nome + ".py"], check=True)