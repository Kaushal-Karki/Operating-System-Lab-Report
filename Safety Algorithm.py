n = int(input("Enter number of processes: "))
m = int(input("Enter number of resources: "))

allocation = []
maximum = []
available = list(map(int, input("Enter available resources: ").split()))

print("Enter Allocation Matrix:")
for i in range(n):
    allocation.append(list(map(int, input(f"P{i}: ").split())))

print("Enter Maximum Matrix:")
for i in range(n):
    maximum.append(list(map(int, input(f"P{i}: ").split())))

need = []

for i in range(n):
    row = []
    for j in range(m):
        row.append(maximum[i][j] - allocation[i][j])
    need.append(row)

finish = [False] * n
work = available[:]
safe_sequence = []

while len(safe_sequence) < n:
    found = False

    for i in range(n):
        if not finish[i]:
            possible = True

            for j in range(m):
                if need[i][j] > work[j]:
                    possible = False
                    break

            if possible:
                for j in range(m):
                    work[j] += allocation[i][j]

                finish[i] = True
                safe_sequence.append(i)
                found = True

    if not found:
        break

if len(safe_sequence) == n:
    print("\nSystem is in a SAFE state.")
    print("Safe Sequence:", end=" ")

    for i in safe_sequence:
        print(f"P{i}", end=" ")
else:
    print("\nSystem is in an UNSAFE state.")