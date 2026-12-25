# devdash — Live Terminal System & Git Monitor

A lightweight, real-time terminal dashboard built in Python with `Rich` and `psutil` that displays system health, active listening local ports, and current Git repository status in one screen.

![devdash terminal demo](./assets/demo.png)

## Features

- **System Health Panel:** Live CPU load, RAM usage (GB & percentage), disk usage, and battery charge status.
- **Listening Local Ports:** Automatically detects active local TCP listening ports (`lsof`) along with process names and PIDs.
- **Git Workspace Status:** Displays the active repository folder, current branch, uncommitted file count, and latest commit hash.
- **Flicker-Free Live Updates:** Uses `Rich.Live` with alternate screen buffering for smooth 1-second terminal refreshes.

## Tech Stack

- **Language:** Python 3
- **Terminal UI:** [Rich](https://github.com)
- **System Metrics:** [psutil](https://github.com)

## Project Structure

```text
devdash/
├── devdash.py        # Main live terminal layout and refresh loop
├── collectors.py     # Modular system, port, and Git data collectors
├── requirements.txt  # Python dependencies
├── .gitignore        # Excludes virtual environment and cache files
├── assets/
│   └── demo.png      # Terminal screenshot
└── README.md         # Documentation
```

## Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd devdash
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Run the dashboard:
   ```bash
   python devdash.py
   ```
   Press `Ctrl + C` to exit cleanly.

## What I Learned

- Structuring a Python CLI tool cleanly by separating data collection (`collectors.py`) from terminal presentation (`devdash.py`).
- Building responsive terminal grid layouts with `rich.layout.Layout` and live-updating screens.
- Safely executing subprocess commands (`git`, `lsof`) and handling missing repositories or permission edge cases.
