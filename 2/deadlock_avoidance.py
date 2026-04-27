# bankers_algorithm.py

def is_safe(processes, available, max_need, allocation):
    n = len(processes)
    m = len(available)

    # Calculate need matrix
    need = [[max_need[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    finish = [False] * n
    safe_sequence = []
    work = available[:]

    while len(safe_sequence) < n:
        found = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                # Allocate resources
                for j in range(m):
                    work[j] += allocation[i][j]
                safe_sequence.append(processes[i])
                finish[i] = True
                found = True
        if not found:
            return False, []
    return True, safe_sequence


processes = ['P1', 'P2', 'P3']
available = [3, 3, 2]  # Available resources
max_need = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2]
]
allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2]
]

safe, sequence = is_safe(processes, available, max_need, allocation)
if safe:
    print("System is in a safe state.")
    print("Safe sequence:", " -> ".join(sequence))
else:
    print("System is NOT in a safe state (Deadlock possible).")
