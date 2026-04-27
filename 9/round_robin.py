# round_robin.py

processes = [
    ('P1', 5),
    ('P2', 8),
    ('P3', 12)
]

def round_robin(processes, quantum):
    print("\n--- Round Robin Scheduling ---")
    remaining = {pid: burst for pid, burst in processes}
    time = 0
    waiting_times = {}
    turnaround_times = {}
    queue = [pid for pid, _ in processes]

    while queue:
        pid = queue.pop(0)
        if remaining[pid] > quantum:
            time += quantum
            remaining[pid] -= quantum
            queue.append(pid)
        else:
            time += remaining[pid]
            remaining[pid] = 0
            turnaround_times[pid] = time
            waiting_times[pid] = turnaround_times[pid] - dict(processes)[pid]

    for pid, burst in processes:
        print(f"{pid}: Waiting Time = {waiting_times[pid]}, Turnaround Time = {turnaround_times[pid]}")

    n = len(processes)
    print(f"Average Waiting Time = {sum(waiting_times.values())/n:.2f}")
    print(f"Average Turnaround Time = {sum(turnaround_times.values())/n:.2f}")

# Run Round Robin with quantum = 4
round_robin(processes, quantum=4)
