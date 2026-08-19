def fcfs(requests, head):
    total_seek = 0

    print("\nHead Movement:")

    for request in requests:
        movement = abs(request - head)
        total_seek += movement
        print(f"{head} -> {request}")
        head = request

    print("\nTotal Seek Time:", total_seek)
    print("Average Seek Time:", round(total_seek / len(requests), 2))


requests = list(map(int, input("Enter disk requests: ").split()))
head = int(input("Enter initial head position: "))

fcfs(requests, head)