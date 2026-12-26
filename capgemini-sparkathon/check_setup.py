"""Shows the tools installed on this computer."""
import platform, shutil, subprocess, sys

print("Python:", sys.version.split()[0])
print("System:", platform.system(), platform.release())
for tool in ("git", "jupyter"):
    if shutil.which(tool):
        out = subprocess.run([tool, "--version"], capture_output=True, text=True).stdout
        print(f"{tool}: {out.splitlines()[0] if out else 'installed'}")
    else:
        print(f"{tool}: NOT FOUND (install it)")
