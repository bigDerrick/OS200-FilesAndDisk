# OS200 FILES AND DISK MANAGEMENT SIMULATOR

## 1. Introduction

Operating systems manage files, storage devices and data movement to ensure that computer resources are used efficiently.

This project involves developing a Files and Disk Management Simulator using Python. It demonstrates how operating systems allocate disk space, schedule disk requests, and manage buffering and caching.

The application provides a graphical interface that allows users to interact with the different modules and observe how the algorithms work.

## 2. Project Objectives

The main objectives are to:

1. Demonstrate different file allocation techniques.
2. Implement and compare disk scheduling algorithms.
3. Demonstrate buffering and caching operations.
4. Provide visual representations of disk management activities.
5. Allow users to load input data from CSV and JSON files.
6. Test the correctness of the implemented algorithms.

## 3. System Design and Implementation

The simulator is divided into three main modules.

### 3.1 File Allocation Module

This module demonstrates three file allocation techniques.

**Contiguous Allocation**

Files are stored in consecutive disk blocks. This method allows fast sequential and direct access but may suffer from external fragmentation.

**Linked Allocation**

Each file is stored in separate disk blocks connected through pointers. The blocks do not need to be physically adjacent.

**Indexed Allocation**

An index block stores the addresses of all the data blocks belonging to a file.

The module provides a visual representation of disk block allocation.

### 3.2 Disk Scheduling Module

This module implements five disk scheduling algorithms.

**First Come First Served (FCFS)**

Processes disk requests in the order they arrive.

**Shortest Seek Time First (SSTF)**

Selects the request closest to the current disk head position.

**SCAN**

The disk head moves in one direction, servicing requests along the way, reaches the disk boundary, and then reverses direction.

**C-SCAN**

The disk head services requests in one direction. After reaching the disk boundary, it returns to the opposite end before continuing.

**LOOK**

Similar to SCAN, but the disk head reverses direction after servicing the last request in that direction instead of travelling to the physical disk boundary.

The module calculates total head movement and provides step-by-step visualization of disk head movement.

### 3.3 Buffering and Caching Module

This module demonstrates two techniques used to improve data handling.

**Buffering**

Data is temporarily stored in a buffer before being processed.

**Caching**

Frequently accessed data is stored in a cache to make future access faster.

The module tracks cache hits, cache misses, hit ratios and miss ratios.

## 4. Input Data Management

The application supports CSV and JSON input files.

CSV files provide disk request data, while JSON files provide configuration information such as:

- Initial disk head position.
- Disk size.
- Head direction.
- Disk requests.

Three sample input files are included in the data directory, including an edge-case file.

## 5. Graphical User Interface

The application uses Python's Tkinter library to provide a graphical dashboard.

The dashboard gives users access to the three main simulation modules.

The interface includes input fields, algorithm selection controls, simulation buttons, result displays and visual representations.

The disk scheduling module also provides a step-by-step movement display and a performance comparison chart.

## 6. Software Testing

Python's unittest framework was used to test the application.

The tests cover:

- File allocation algorithms.
- Disk scheduling algorithms.
- Buffering and caching operations.
- Disk scheduling comparison.
- CSV and JSON data loading.

The full test suite was executed using:

`py -m unittest discover -s tests -v`

The test results showed that all 21 tests passed successfully.

## 7. Conclusion

The OS200 Files and Disk Management Simulator provides a practical demonstration of important operating system concepts.

Through the three modules, users can observe how files are allocated, how disk requests are scheduled, and how buffering and caching work.

The project also provides graphical representations and automated tests to help users understand and verify the implemented operations.
## 8. Hand-Worked Algorithm Examples

### 8.1 Disk Scheduling Calculations

The following example uses the same input for all five disk scheduling algorithms.

**Given:**

- Initial head position = 50
- Disk size = 200 cylinders (0–199)
- Requests = 82, 170, 43, 140, 24, 16, 190
- Direction = Right

Total head movement is calculated using:

Movement = |New Position - Previous Position|

#### A. FCFS

Movement sequence:

50 → 82 → 170 → 43 → 140 → 24 → 16 → 190

Calculation:

= |82 - 50| + |170 - 82| + |43 - 170| + |140 - 43| + |24 - 140| + |16 - 24| + |190 - 16|

= 32 + 88 + 127 + 97 + 116 + 8 + 174

**Total = 642 cylinders**

#### B. SSTF

The nearest request is selected at every step.

Movement sequence:

50 → 43 → 24 → 16 → 82 → 140 → 170 → 190

Calculation:

= 7 + 19 + 8 + 66 + 58 + 30 + 20

**Total = 208 cylinders**

#### C. SCAN

The head moves right, reaches the last cylinder (199), then reverses.

Movement sequence:

50 → 82 → 140 → 170 → 190 → 199 → 43 → 24 → 16

Calculation:

= 32 + 58 + 30 + 20 + 9 + 156 + 19 + 8

**Total = 332 cylinders**

#### D. C-SCAN

The head moves right, reaches cylinder 199, returns to cylinder 0, and continues moving right.

Movement sequence:

50 → 82 → 140 → 170 → 190 → 199 → 0 → 16 → 24 → 43

Calculation:

= 32 + 58 + 30 + 20 + 9 + 199 + 16 + 8 + 19

**Total = 391 cylinders**

#### E. LOOK

The head moves right until the last request in that direction, then reverses.

Movement sequence:

50 → 82 → 140 → 170 → 190 → 43 → 24 → 16

Calculation:

= 32 + 58 + 30 + 20 + 147 + 19 + 8

**Total = 314 cylinders**

### 8.2 Disk Scheduling Comparison

| Algorithm | Total Head Movement |
|---|---:|
| FCFS | 642 |
| SSTF | 208 |
| SCAN | 332 |
| C-SCAN | 391 |
| LOOK | 314 |

For this particular input, SSTF produces the lowest total head movement of 208 cylinders.

### 8.3 File Allocation Examples

Assume a disk contains 10 blocks, numbered 0 to 9.

**Contiguous Allocation**

- File A requires 3 blocks: 0, 1, 2.
- File B requires 2 blocks: 3, 4.
- File C requires 4 blocks: 5, 6, 7, 8.

Each file occupies consecutive blocks.

**Linked Allocation**

File A uses the following linked structure:

0 → 1 → 2 → NULL

File B uses:

3 → 4 → NULL

Each block points to the next block belonging to the file.

**Indexed Allocation**

File A has index block 0, which stores the addresses:

[1, 2, 3]

File B has index block 4, which stores:

[5, 6]

The index block contains the addresses of the file's data blocks.

### 8.4 Buffering and Caching Example

**Buffering**

Suppose the following data items are added to the buffer:

A, B, C

The buffer becomes:

[A, B, C]

When processing starts, A is removed first, followed by B and C.

This demonstrates First In, First Out (FIFO) processing.

**Caching**

Suppose a value called StudentRecord is stored in the cache.

- First access: Cache HIT if the record is already stored.
- Access to an unavailable record: Cache MISS.

The hit ratio is calculated as:

Hit Ratio = Cache Hits / Total Cache Requests

The miss ratio is calculated as:

Miss Ratio = Cache Misses / Total Cache Requests

For example, if there are 8 cache hits and 2 cache misses:

Hit Ratio = 8 / 10 = 0.8 = 80%

Miss Ratio = 2 / 10 = 0.2 = 20%