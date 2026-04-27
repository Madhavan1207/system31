# priority_preemptive.py

# Each process has: (Process ID, Burst Time, Priority)
# Lower priority number = higher priority
processes = [
    ('P1', 5, 2),
    ('P2', 8, 1),
    ('P3', 12, 3)
]

def priority_preemptive(processes):
    print("\n--- Priority Scheduling (Preemptive) ---")
    remaining = {pid: burst for pid, burst, _ in processes}
    priorities = {pid: prio for pid, _, prio in processes}
    time = 0
    turnaround_times = {}
    waiting_times = {}

    while remaining:
        # Pick process with highest priority (lowest number)
        pid = min(remaining, key=lambda x: priorities[x])
        remaining[pid] -= 1
        time += 1
        if remaining[pid] == 0:
            turnaround_times[pid] = time
            burst = dict((p, b) for p, b, _ in processes)[pid]
            waiting_times[pid] = turnaround_times[pid] - burst
            del remaining[pid]

    for pid, burst, prio in processes:
        print(f"{pid}: Waiting Time = {waiting_times[pid]}, Turnaround Time = {turnaround_times[pid]}, Priority = {prio}")

    n = len(processes)
    print(f"Average Waiting Time = {sum(waiting_times.values())/n:.2f}")
    print(f"Average Turnaround Time = {sum(turnaround_times.values())/n:.2f}")

# Run Priority Preemptive
priority_preemptive(processes)
