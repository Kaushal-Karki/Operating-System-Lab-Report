# Operating System Lab Report

This repository contains the **Operating System (OS) Lab Report** covering major algorithms related to CPU scheduling, memory partitioning, page replacement, and disk scheduling.

## 📚 Topics Covered

1. [Scheduling Algorithms](#1-scheduling-algorithms)
2. [Memory Partition Algorithms](#2-memory-partition-algorithms)
3. [Page Replacement Algorithms](#3-page-replacement-algorithms)
4. [Disk Scheduling Algorithms](#4-disk-scheduling-algorithms)

---

# 1. Scheduling Algorithms

CPU Scheduling determines which process gets access to the CPU and in what order.

## Algorithms

### 1.1 First Come First Serve (FCFS)

**Algorithm:**

1. Start.
2. Read the number of processes.
3. Enter the arrival time and burst time of each process.
4. Arrange processes according to their arrival time.
5. Execute the processes in the same order.
6. Calculate completion time.
7. Calculate turnaround time.
8. Calculate waiting time.
9. Calculate average waiting time and average turnaround time.
10. Stop.

### 1.2 Shortest Job First (SJF)

**Algorithm:**

1. Start.
2. Read the number of processes.
3. Enter arrival time and burst time.
4. Select the process with the shortest burst time among the available processes.
5. Execute the selected process.
6. Repeat until all processes are completed.
7. Calculate completion time, turnaround time, and waiting time.
8. Calculate averages.
9. Stop.

### 1.3 Round Robin (RR)

**Algorithm:**

1. Start.
2. Read the number of processes.
3. Enter burst time for each process.
4. Enter the time quantum.
5. Place all processes in the ready queue.
6. Execute each process for one time quantum.
7. If a process is not completed, place it at the end of the queue.
8. Continue until all processes are completed.
9. Calculate waiting time and turnaround time.
10. Stop.

### 1.4 Priority Scheduling

**Algorithm:**

1. Start.
2. Read the number of processes.
3. Enter burst time and priority for each process.
4. Select the process with the highest priority.
5. Execute the selected process.
6. Repeat until all processes are completed.
7. Calculate completion time.
8. Calculate turnaround time and waiting time.
9. Calculate average waiting and turnaround time.
10. Stop.

---

# 2. Memory Partition Algorithms

Memory partitioning allocates available memory to processes.

## Algorithms

### 2.1 First Fit

**Algorithm:**

1. Start.
2. Read the number of memory blocks.
3. Read the size of each memory block.
4. Read the number of processes.
5. Read the memory requirement of each process.
6. Search memory blocks from the beginning.
7. Allocate the first block that is large enough.
8. Mark the block as allocated.
9. If no suitable block is found, keep the process unallocated.
10. Display the allocation.
11. Stop.

### 2.2 Next Fit

**Algorithm:**

Steps
Start.
Read the number and sizes of memory blocks.
Read the number and sizes of processes.
Initialize the allocation array with -1.
Set last_position = 0.
For each process:
Start searching from last_position.
Check whether the current memory block has enough space.
If the block is large enough:
Allocate the process to that block.
Reduce the block's available memory by the process size.
Update last_position to the allocated block.
If the block is not large enough, move to the next block.
Continue searching circularly until all blocks have been checked.
If no suitable block is found, mark the process as Not Allocated.
Display the allocation result.
Stop.

### 2.3 Best Fit

**Algorithm:**

1. Start.
2. Read the memory block sizes.
3. Read the process sizes.
4. For each process, search all available blocks.
5. Find the smallest block that can accommodate the process.
6. Allocate the process to that block.
7. Mark the block as allocated.
8. If no suitable block exists, leave the process unallocated.
9. Display the allocation.
10. Stop.

### 2.3 Worst Fit

**Algorithm:**

1. Start.
2. Read the memory block sizes.
3. Read the process sizes.
4. For each process, search all available blocks.
5. Find the largest available block.
6. Check whether it can accommodate the process.
7. Allocate the process to that block.
8. Mark the block as allocated.
9. Repeat for all processes.
10. Display the allocation.
11. Stop.

---

# 3. Page Replacement Algorithms

Page replacement algorithms determine which page should be removed from memory when a page fault occurs and all frames are occupied.

## Algorithms

### 3.1 FIFO (First In First Out)

**Algorithm:**

1. Start.
2. Read the reference string.
3. Read the number of frames.
4. Initially, all frames are empty.
5. Check whether the requested page is already in memory.
6. If the page is present, continue.
7. If the page is absent, a page fault occurs.
8. Replace the oldest page in memory.
9. Move the replacement pointer to the next frame.
10. Repeat for all pages.
11. Count the total page faults.
12. Stop.

### 3.2 LRU (Least Recently Used)

**Algorithm:**

1. Start.
2. Read the reference string.
3. Read the number of frames.
4. Initially, all frames are empty.
5. Check whether the requested page is present.
6. If present, update its recent-use information.
7. If absent, generate a page fault.
8. If an empty frame exists, insert the page.
9. Otherwise, replace the least recently used page.
10. Repeat for all references.
11. Count total page faults.
12. Stop.

### 3.3 Optimal Page Replacement

**Algorithm:**

1. Start.
2. Read the reference string.
3. Read the number of frames.
4. Check whether the requested page is in memory.
5. If present, continue.
6. If absent, generate a page fault.
7. If an empty frame exists, insert the page.
8. Otherwise, look at future page references.
9. Find the page that will not be used for the longest time in the future.
10. Replace that page.
11. Repeat until the reference string is completed.
12. Count total page faults.
13. Stop.

---

# 4. Disk Scheduling Algorithms

Disk scheduling algorithms determine the order in which disk I/O requests are serviced.

## Algorithms

### 4.1 FCFS (First Come First Serve)

**Algorithm:**

1. Start.
2. Read the disk request queue.
3. Read the initial head position.
4. Service requests in the order they arrive.
5. Calculate the head movement between consecutive requests.
6. Add all head movements.
7. Calculate total head movement.
8. Stop.

### 4.2 SSTF (Shortest Seek Time First)

**Algorithm:**

1. Start.
2. Read the disk request queue.
3. Read the initial head position.
4. Find the request closest to the current head position.
5. Move the disk head to that request.
6. Mark the request as serviced.
7. Repeat until all requests are serviced.
8. Calculate total head movement.
9. Stop.

### 4.3 SCAN

**Algorithm:**

1. Start.
2. Read the disk request queue.
3. Read the initial head position.
4. Select the direction of head movement.
5. Service all requests in the selected direction.
6. Continue moving toward the end of the disk.
7. Reverse direction after reaching the disk end.
8. Service remaining requests.
9. Calculate total head movement.
10. Stop.

### 4.4 C-SCAN (Circular SCAN)

**Algorithm:**

1. Start.
2. Read the disk request queue.
3. Read the initial head position.
4. Select a direction.
5. Service requests while moving in that direction.
6. Move to the end of the disk.
7. Jump to the opposite end without servicing requests during the jump.
8. Continue servicing requests in the same direction.
9. Calculate total head movement.
10. Stop.

### 4.5 LOOK

**Algorithm:**

1. Start.
2. Read the disk request queue.
3. Read the initial head position.
4. Select the direction of movement.
5. Service all requests in that direction.
6. Stop at the last request in that direction instead of going to the physical end.
7. Reverse the direction.
8. Service the remaining requests.
9. Calculate total head movement.
10. Stop.

### 4.6 C-LOOK

**Algorithm:**

1. Start.
2. Read the disk request queue.
3. Read the initial head position.
4. Select the direction of movement.
5. Service all requests in that direction.
6. After reaching the last request, jump to the first request at the opposite end.
7. Continue servicing requests in the same direction.
8. Calculate total head movement.
9. Stop.

---
