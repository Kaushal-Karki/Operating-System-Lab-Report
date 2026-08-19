def lru(pages, frames):
    memory = []
    page_faults = 0

    print("\nPage\tFrames\t\tStatus")

    for page in pages:
        if page in memory:
            memory.remove(page)
            memory.append(page)
            status = "Hit"
        else:
            page_faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)

            status = "Page Fault"

        print(f"{page}\t{memory}\t\t{status}")

    print("\nTotal Page Faults:", page_faults)
    print("Total Page Hits:", len(pages) - page_faults)


pages = list(map(int, input("Enter page reference string: ").split()))
frames = int(input("Enter number of frames: "))

lru(pages, frames)