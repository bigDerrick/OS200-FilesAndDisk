# OS200 Files and Disk Management Simulator

## 1. Project Overview

The OS200 Files and Disk Management Simulator is a Python-based application designed to demonstrate how operating systems manage files, disk requests, buffering and caching.

The application provides a graphical dashboard where users can run simulations, change parameters, observe algorithm execution and compare performance.

## 2. Developer and Module Ownership

**Developer:** Derrick Katey  
**Index Number:** 22402001276  
**GitHub Username:** bigDerrick

**Module Ownership:**

The entire project was developed by Derrick Katey.

Responsibilities included:

- File Allocation: Contiguous, Linked and Indexed Allocation.
- Disk Scheduling: FCFS, SSTF, SCAN, C-SCAN and LOOK.
- Buffering and Caching.
- Graphical User Interface and Dashboard.
- Algorithm Comparison and Visualization.
- CSV and JSON Data Loading.
- Unit Testing and Project Integration.

## 3. Project Modules

### A. File Allocation

Demonstrates three file allocation methods:

- Contiguous Allocation
- Linked Allocation
- Indexed Allocation

Users can allocate files and view how disk blocks are assigned.

### B. Disk Scheduling

Implements five disk scheduling algorithms:

- First Come First Served (FCFS)
- Shortest Seek Time First (SSTF)
- SCAN
- Circular SCAN (C-SCAN)
- LOOK

The simulator displays disk head movement, total head movement and performance comparisons.

### C. Buffering and Caching

Demonstrates how operating systems temporarily store and retrieve data.

Features include:

- Adding data to a buffer.
- Processing buffered data.
- Storing data in a cache.
- Accessing cached data.
- Tracking cache hits and misses.
- Calculating hit and miss ratios.

## 4. Technologies Used

- Python 3
- Tkinter for the graphical interface.
- Matplotlib, where used for visualization.
- CSV for input data.
- JSON for configuration and input data.
- Unittest for software testing.

## 5. Project Structure

```text
OS200-FilesAndDisk/
│
├── main.py
├── modules/
│   ├── file_allocation.py
│   ├── disk_scheduling.py
│   ├── buffering_caching.py
│   └── data_loader.py
│
├── interface/
│   ├── dashboard.py
│   ├── file_allocation_ui.py
│   ├── disk_scheduling_ui.py
│   ├── buffering_caching_ui.py
│   └── disk_chart.py
│
├── algorithms/
│   └── comparison.py
│
├── data/
│   ├── disk_requests.csv
│   ├── disk_requests.json
│   └── disk_requests_edge.json
│
├── tests/
│   ├── test_file_allocation.py
│   ├── test_disk_scheduling.py
│   ├── test_buffering_caching.py
│   ├── test_comparison.py
│   └── test_data_loader.py
│
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
└── .gitignore
```

## 6. Installation

1. Install Python 3.
2. Download or clone the project repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

## 7. Running the Application

From the project directory, execute:

```bash
py main.py
```

The graphical dashboard will open and provide access to the three main modules.

## 8. Input Files

The application supports CSV and JSON input formats.

Sample files are provided in the `data/` directory:

- `disk_requests.csv`
- `disk_requests.json`
- `disk_requests_edge.json`

These files allow users to test normal and edge-case disk scheduling scenarios.

## 9. Running Unit Tests

To run all unit tests, execute:

```bash
py -m unittest discover -s tests -v
```

The tests cover:

- File allocation.
- Disk scheduling.
- Buffering and caching.
- Algorithm comparison.
- Data loading.

The project has successfully passed 21 unit tests.

## 10. Main Features

- Graphical dashboard.
- Three operating system simulation modules.
- Five disk scheduling algorithms.
- Step-by-step disk head movement visualization.
- Disk scheduling performance comparison.
- CSV and JSON input support.
- Buffer and cache management.
- Automated unit testing.

## 11. Project Purpose

The project provides a practical way to understand operating system file management and disk operations through interactive simulations and visual demonstrations.

It allows users to explore how different algorithms work, observe their