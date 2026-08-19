def optimal(pages, frames):
    memory = []
    page_faults = 0

    print("\nPage\tFrames\t\tStatus")

    for i in range(len(pages)):
        page = pages[i]

        if page in memory:
            status = "Hit"
        else:
            page_faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
                farthest = -1
                replace = 0

                for j in range(len(memory)):
                    if memory[j] not in pages[i + 1:]:
                        replace = j
                        break

                    next_use = pages[i + 1:].index(memory[j])

                    if next_use > farthest:
                        farthest = next_use
                        replace = j

                memory[replace] = page

            status = "Page Fault"

        print(f"{page}\t{memory}\t\t{status}")

    print("\nTotal Page Faults:", page_faults)
    print("Total Page Hits:", len(pages) - page_faults)


pages = list(map(int, input("Enter page reference string: ").split()))
frames = int(input("Enter number of frames: "))

optimal(pages, frames)