def round_robin(processes, quantum):
    time = 0
    remaining = [p[1] for p in processes]
    waiting = [0] * len(processes)
    turnaround = [0] * len(processes)

    while True:
        done = True

        for i in range(len(processes)):
            if remaining[i] > 0:
                done = False

                if remaining[i] > quantum:
                    time += quantum
                    remaining[i] -= quantum
                else:
                    time += remaining[i]
                    turnaround[i] = time
                    waiting[i] = turnaround[i] - processes[i][1]
                    remaining[i] = 0

        if done:
            break

    print("\nProcess\tBurst\tWaiting\tTurnaround")

    total_waiting = 0
    total_turnaround = 0

    for i in range(len(processes)):
        print(f"{processes[i][0]}\t{processes[i][1]}\t{waiting[i]}\t{turnaround[i]}")
        total_waiting += waiting[i]
        total_turnaround += turnaround[i]

    n = len(processes)

    print("\nAverage Waiting Time:", round(total_waiting / n, 2))
    print("Average Turnaround Time:", round(total_turnaround / n, 2))


n = int(input("Enter number of processes: "))
processes = []

for i in range(n):
    burst = int(input(f"Enter burst time for P{i + 1}: "))
    processes.append((f"P{i + 1}", burst))

quantum = int(input("Enter time quantum: "))

round_robin(processes, quantum)