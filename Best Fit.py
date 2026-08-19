def best_fit(blocks, processes):
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        best = -1

        for j in range(len(blocks)):
            if blocks[j] >= processes[i]:
                if best == -1 or blocks[j] < blocks[best]:
                    best = j

        if best != -1:
            allocation[i] = best
            blocks[best] -= processes[i]

    print("\nProcess\tSize\tBlock")

    for i in range(len(processes)):
        if allocation[i] != -1:
            print(f"P{i + 1}\t{processes[i]}\tB{allocation[i] + 1}")
        else:
            print(f"P{i + 1}\t{processes[i]}\tNot Allocated")


n = int(input("Enter number of memory blocks: "))
blocks = list(map(int, input("Enter block sizes: ").split()))

m = int(input("Enter number of processes: "))
processes = list(map(int, input("Enter process sizes: ").split()))

best_fit(blocks, processes)