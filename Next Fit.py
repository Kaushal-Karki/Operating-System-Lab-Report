def next_fit(blocks, processes):
    allocation = [-1] * len(processes)
    last_position = 0

    for i in range(len(processes)):
        count = 0
        j = last_position

        while count < len(blocks):
            if blocks[j] >= processes[i]:
                allocation[i] = j
                blocks[j] -= processes[i]
                last_position = j
                break

            j = (j + 1) % len(blocks)
            count += 1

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

next_fit(blocks, processes)