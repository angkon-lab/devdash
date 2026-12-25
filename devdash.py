import time
from rich.console import Console
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from collectors import get_system_stats, get_active_ports, get_git_status

console = Console()


def build_system_panel():
    stats = get_system_stats()
    table = Table(show_header=False, box=None, expand=True)
    table.add_column("Metric", style="bold cyan")
    table.add_column("Value", justify="right")

    table.add_row("CPU Load", f"{stats['cpu']}%")
    table.add_row(
        "Memory (RAM)",
        f"{stats['ram_used_gb']} / {stats['ram_total_gb']} GB ({stats['ram_pct']}%)",
    )
    table.add_row("Disk Usage", f"{stats['disk_pct']}%")

    if stats["battery_pct"] is not None:
        status = "Charging" if stats["plugged_in"] else "On Battery"
        table.add_row("Battery", f"{stats['battery_pct']}% ({status})")

    return Panel(table, title="[bold green]System Health[/]", border_style="green")


def build_ports_panel():
    ports = get_active_ports()
    table = Table(expand=True, box=None)
    table.add_column("Port", style="bold yellow")
    table.add_column("Process", style="white")
    table.add_column("PID", justify="right", style="dim")

    if not ports:
        table.add_row("-", "No active listening ports (or run with sudo)", "-")
    else:
        for port, name, pid in ports:
            table.add_row(str(port), name, str(pid))

    return Panel(table, title="[bold yellow]Listening Local Ports[/]", border_style="yellow")


def build_git_panel():
    git = get_git_status()
    if not git["is_repo"]:
        content = f"[dim]Folder:[/] {git['folder']}\n[yellow]Not inside a Git repository[/]"
    else:
        status_text = (
            "[green]Clean working tree[/]"
            if git["dirty_count"] == 0
            else f"[bold red]{git['dirty_count']} uncommitted file(s)[/]"
        )
        content = (
            f"[bold cyan]Repo:[/] {git['folder']}   "
            f"[bold magenta]Branch:[/] {git['branch']}\n"
            f"[bold cyan]Status:[/] {status_text}\n"
            f"[bold cyan]Last Commit:[/] {git['last_commit']}"
        )
    return Panel(content, title="[bold magenta]Git Workspace[/]", border_style="magenta")


def render_dashboard():
    layout = Layout()
    layout.split_column(
        Layout(name="top", size=8),
        Layout(name="bottom", size=11),
    )
    layout["top"].split_row(
        Layout(build_system_panel()),
        Layout(build_ports_panel()),
    )
    layout["bottom"].update(build_git_panel())
    return layout


def main():
    try:
        with Live(render_dashboard(), refresh_per_second=1, screen=True) as live:
            while True:
                time.sleep(1)
                live.update(render_dashboard())
    except KeyboardInterrupt:
        console.print("\n[bold cyan]Exited devdash.[/]")


if __name__ == "__main__":
    main()
