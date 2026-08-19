# SJF (Non-Preemptive) Scheduling Algorithm

n = int(input("Enter the number of processes: "))

process = []

for i in range(n):
    bt = int(input(f"Enter Burst Time of P{i+1}: "))
    process.append([i + 1, bt])

# Sort processes by Burst Time
process.sort(key=lambda x: x[1])

waiting_time = [0] * n
turnaround_time = [0] * n

# Calculate Waiting Time
for i in range(1, n):
    waiting_time[i] = waiting_time[i - 1] + process[i - 1][1]

# Calculate Turnaround Time
for i in range(n):
    turnaround_time[i] = waiting_time[i] + process[i][1]

# Display Result
print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")

for i in range(n):
    print(f"P{process[i][0]}\t{process[i][1]}\t\t"
          f"{waiting_time[i]}\t\t{turnaround_time[i]}")

avg_wt = sum(waiting_time) / n
avg_tat = sum(turnaround_time) / n

print("\nAverage Waiting Time =", round(avg_wt, 2))
print("Average Turnaround Time =", round(avg_tat, 2))