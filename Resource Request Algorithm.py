n = int(input("Enter number of processes: "))
m = int(input("Enter number of resources: "))

allocation = []
maximum = []

print("Enter Allocation Matrix:")
for i in range(n):
    allocation.append(list(map(int, input(f"P{i}: ").split())))

print("Enter Maximum Matrix:")
for i in range(n):
    maximum.append(list(map(int, input(f"P{i}: ").split())))

available = list(map(int, input("Enter Available Resources: ").split()))

need = []

for i in range(n):
    need.append([
        maximum[i][j] - allocation[i][j]
        for j in range(m)
    ])

p = int(input("Enter process number requesting resources: "))
request = list(map(int, input("Enter resource request: ").split()))

if any(request[j] > need[p][j] for j in range(m)):
    print("Error: Process has exceeded its maximum claim.")
elif any(request[j] > available[j] for j in range(m)):
    print("Resources are not available.")
else:
    for j in range(m):
        available[j] -= request[j]
        allocation[p][j] += request[j]
        need[p][j] -= request[j]

    work = available[:]
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:
        found = False

        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += allocation[i][j]

                finish[i] = True
                safe_sequence.append(i)
                found = True

        if not found:
            break

    if len(safe_sequence) == n:
        print("Request can be granted.")
        print("System is in a SAFE state.")
        print("Safe Sequence:", end=" ")

        for i in safe_sequence:
            print(f"P{i}", end=" ")
    else:
        print("Request cannot be granted.")
        print("System would be in an UNSAFE state.")