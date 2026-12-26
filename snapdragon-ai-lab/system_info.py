"""Records basic hardware, OS and file details of your computer."""
import os, platform, shutil

disk = shutil.disk_usage(os.getcwd())
info = f"""OS: {platform.system()} {platform.release()}
Machine: {platform.machine()}
Processor: {platform.processor() or 'not reported'}
Logical CPU cores: {os.cpu_count()}
Disk total / free (GB): {disk.total / 1e9:.1f} / {disk.free / 1e9:.1f}
Files here: {', '.join(sorted(os.listdir()))}
"""
print(info)
with open("system_info.txt", "w") as f:
    f.write(info)
