def sstf(requests, head):
    total_seek = 0
    sequence = []

    while requests:
        closest = min(requests, key=lambda x: abs(x - head))
        total_seek += abs(closest - head)
        sequence.append(closest)
        head = closest
        requests.remove(closest)

    print("\nSeek Sequence:")
    print(" -> ".join(map(str, sequence)))

    print("\nTotal Seek Time:", total_seek)
    print("Average Seek Time:", round(total_seek / len(sequence), 2))


requests = list(map(int, input("Enter disk requests: ").split()))
head = int(input("Enter initial head position: "))

sstf(requests, head)