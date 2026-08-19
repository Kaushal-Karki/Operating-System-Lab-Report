def priority_scheduling(processes):
    processes.sort(key=lambda x: x[2])

    current_time = 0
    total_waiting = 0
    total_turnaround = 0

    print("\nProcess\tBurst\tPriority\tWaiting\tTurnaround")

    for process in processes:
        name, burst, priority = process

        waiting = current_time
        current_time += burst
        turnaround = current_time

        total_waiting += waiting
        total_turnaround += turnaround

        print(f"{name}\t{burst}\t{priority}\t\t{waiting}\t{turnaround}")

    n = len(processes)

    print("\nAverage Waiting Time:", round(total_waiting / n, 2))
    print("Average Turnaround Time:", round(total_turnaround / n, 2))


n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    burst = int(input(f"Enter burst time for P{i + 1}: "))
    priority = int(input(f"Enter priority for P{i + 1}: "))
    processes.append((f"P{i + 1}", burst, priority))

priority_scheduling(processes)