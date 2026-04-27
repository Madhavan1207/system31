# srt.py

processes = [
    ('P1', 5),
    ('P2', 8),
    ('P3', 12)
]

def srt(processes):
    print("\n--- Shortest Remaining Time (SRT) ---")
    remaining = {pid: burst for pid, burst in processes}
    time = 0
    turnaround_times = {}
    waiting_times = {}

    while remaining:
        # Pick process with shortest remaining time
        pid = min(remaining, key=remaining.get)
        remaining[pid] -= 1
        time += 1
        if remaining[pid] == 0:
            turnaround_times[pid] = time
            burst = dict(processes)[pid]
            waiting_times[pid] = turnaround_times[pid] - burst
            del remaining[pid]

    for pid, burst in processes:
        print(f"{pid}: Waiting Time = {waiting_times[pid]}, Turnaround Time = {turnaround_times[pid]}")

    n = len(processes)
    print(f"Average Waiting Time = {sum(waiting_times.values())/n:.2f}")
    print(f"Average Turnaround Time = {sum(turnaround_times.values())/n:.2f}")

# Run SRT
srt(processes)
