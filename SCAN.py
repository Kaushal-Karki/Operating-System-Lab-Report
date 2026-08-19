def scan(requests, head, disk_size, direction):
    requests.sort()
    total_seek = 0
    sequence = []

    left = [x for x in requests if x < head]
    right = [x for x in requests if x >= head]

    if direction == "right":
        for request in right:
            total_seek += abs(request - head)
            sequence.append(request)
            head = request

        if left:
            total_seek += abs((disk_size - 1) - head)
            head = disk_size - 1
            sequence.append(head)

            for request in reversed(left):
                total_seek += abs(request - head)
                sequence.append(request)
                head = request

    else:
        for request in reversed(left):
            total_seek += abs(request - head)
            sequence.append(request)
            head = request

        if right:
            total_seek += abs(head)
            head = 0
            sequence.append(head)

            for request in right:
                total_seek += abs(request - head)
                sequence.append(request)
                head = request

    print("\nSeek Sequence:")
    print(" -> ".join(map(str, sequence)))

    print("\nTotal Seek Time:", total_seek)
    print("Average Seek Time:", round(total_seek / len(requests), 2))


requests = list(map(int, input("Enter disk requests: ").split()))
head = int(input("Enter initial head position: "))
disk_size = int(input("Enter disk size: "))
direction = input("Enter direction (left/right): ").lower()

scan(requests, head, disk_size, direction)