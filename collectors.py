import os
import subprocess
import psutil


def get_system_stats():
    cpu_pct = psutil.cpu_percent(interval=None)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    battery = psutil.sensors_battery()

    return {
        "cpu": cpu_pct,
        "ram_used_gb": round(mem.used / (1024**3), 1),
        "ram_total_gb": round(mem.total / (1024**3), 1),
        "ram_pct": mem.percent,
        "disk_pct": disk.percent,
        "battery_pct": round(battery.percent) if battery else None,
        "plugged_in": battery.power_plugged if battery else None,
    }


def get_active_ports(limit=8):
    unique = {}
    try:
        output = subprocess.check_output(
            ["lsof", "-iTCP", "-sTCP:LISTEN", "-n", "-P"],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        for line in output.splitlines()[1:]:
            parts = line.split()
            if len(parts) >= 9:
                proc_name, pid, addr = parts[0], parts[1], parts[8]
                port = int(addr.split(":")[-1])
                if port not in unique:
                    unique[port] = (port, proc_name, pid)
    except Exception:
        pass

    return [unique[p] for p in sorted(unique.keys())][:limit]


def get_git_status():
    cwd = os.getcwd()
    try:
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        changes = subprocess.check_output(
            ["git", "status", "--short"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        last_commit = subprocess.check_output(
            ["git", "log", "-1", "--pretty=format:%h - %s"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return {
            "is_repo": True,
            "folder": os.path.basename(cwd),
            "branch": branch,
            "dirty_count": len(changes.splitlines()) if changes else 0,
            "last_commit": last_commit,
        }
    except subprocess.CalledProcessError:
        return {"is_repo": False, "folder": os.path.basename(cwd)}
