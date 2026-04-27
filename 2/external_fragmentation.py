# External Fragmentation Simulation

# Memory blocks (sizes in KB)
memory_blocks = [100, 500, 200, 300, 600]

# Processes (sizes in KB)
processes = [212, 417, 112, 426]

# First Fit allocation
allocation = [-1] * len(processes)

for i in range(len(processes)):
    for j in range(len(memory_blocks)):
        if memory_blocks[j] >= processes[i]:
            allocation[i] = j
            memory_blocks[j] -= processes[i]
            break

print("\nProcess No.\tProcess Size\tBlock No.")
for i in range(len(processes)):
    if allocation[i] != -1:
        print(f"{i+1}\t\t{processes[i]}\t\t{allocation[i]+1}")
    else:
        print(f"{i+1}\t\t{processes[i]}\t\tNot Allocated")

print("\nRemaining block sizes:", memory_blocks)
