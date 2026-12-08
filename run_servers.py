import subprocess, sys
from mcp_servers import PORTS

procs = [subprocess.Popen([sys.executable, "mcp_servers.py", n]) for n in PORTS]
print("5 servers started. Ctrl+C to stop.")
try:
    for p in procs:
        p.wait()
except KeyboardInterrupt:
    for p in procs:
        p.terminate()