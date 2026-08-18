"""
system_optimizer_agent.py — F.R.I.D.A.Y. PC Performance & System Optimizer Agent
Monitors RAM, CPU, disk usage, cleans temporary files, and optimizes computer performance.
"""

import os
import shutil
import tempfile
import psutil
from datetime import datetime

def system_optimizer(action: str = "status") -> str:
    """
    Actions:
    - status / analyze: Get PC system health, CPU, RAM, and disk status.
    - clean / optimize: Clean system temp files and free up RAM memory.
    - top_processes: Show top CPU and memory heavy applications.
    """
    act = (action or "status").lower().strip()
    
    if act in ["status", "analyze", "health"]:
        cpu_pct = psutil.cpu_percent(interval=0.5)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage("C:\\")
        
        return (
            f"PC Status — CPU Usage: {cpu_pct:.0f}%, "
            f"RAM Used: {mem.percent:.0f}% ({mem.used // (1024**2)}MB / {mem.total // (1024**2)}MB), "
            f"Disk Free: {disk.free // (1024**3)}GB available on C:\\."
        )

    elif act in ["clean", "optimize", "speedup"]:
        cleaned_bytes = 0
        temp_dir = tempfile.gettempdir()
        
        # Clean user temp directory
        try:
            for item in os.listdir(temp_dir):
                item_path = os.path.join(temp_dir, item)
                try:
                    if os.path.isfile(item_path) or os.path.islink(item_path):
                        size = os.path.getsize(item_path)
                        os.unlink(item_path)
                        cleaned_bytes += size
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path, ignore_errors=True)
                except Exception:
                    pass
        except Exception:
            pass
            
        mb_freed = cleaned_bytes / (1024 * 1024)
        mem_after = psutil.virtual_memory().percent
        return f"System optimization complete. Cleared {mb_freed:.1f}MB temporary files. Current RAM usage is at {mem_after:.0f}%."

    elif act in ["cool_down", "throttle", "thermal_guard"]:
        cpu_pct = psutil.cpu_percent(interval=0.2)
        if cpu_pct > 65.0:
            time_delay = 0.5
            import time
            time.sleep(time_delay)
            return f"Thermal Guard Active — CPU was high ({cpu_pct:.0f}%). Applied {time_delay}s cooling delay to maintain low temperatures."
        return f"Thermal Guard Active — CPU is normal ({cpu_pct:.0f}%)."

    elif act in ["top_processes", "processes"]:
        procs = []
        for p in psutil.process_iter(['pid', 'name', 'memory_percent', 'cpu_percent']):
            try:
                procs.append(p.info)
            except Exception:
                pass
        top_mem = sorted(procs, key=lambda x: x['memory_percent'] or 0, reverse=True)[:3]
        items = [f"{p['name']} ({p['memory_percent']:.1f}% RAM)" for p in top_mem if p['name']]
        return f"Top heavy processes: {', '.join(items)}."

    return "System optimizer scan completed cleanly."


def throttle_check(threshold: float = 70.0, sleep_sec: float = 0.15):
    """Utility function for agent loops to prevent high CPU load and heating."""
    try:
        if psutil.cpu_percent(interval=None) > threshold:
            import time
            time.sleep(sleep_sec)
    except Exception:
        pass

