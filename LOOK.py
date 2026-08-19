def look(requests, head, direction):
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

        for request in reversed(left):
            total_seek += abs(request - head)
            sequence.append(request)
            head = request

    else:
        for request in reversed(left):
            total_seek += abs(request - head)
            sequence.append(request)
            head = request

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
direction = input("Enter direction (left/right): ").lower()

look(requests, head, direction)