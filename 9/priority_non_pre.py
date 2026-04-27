# priority_non_preemptive.py

# Each process has: (Process ID, Burst Time, Priority)
# Lower priority number = higher priority
processes = [
    ('P1', 5, 2),
    ('P2', 8, 1),
    ('P3', 12, 3)
]

def priority_non_preemptive(processes):
    print("\n--- Priority Scheduling (Non-Preemptive) ---")
    # Sort by priority
    processes = sorted(processes, key=lambda x: x[2])
    waiting_time = 0
    total_waiting = 0
    total_turnaround = 0

    for pid, burst, prio in processes:
        turnaround = waiting_time + burst
        print(f"{pid}: Waiting Time = {waiting_time}, Turnaround Time = {turnaround}, Priority = {prio}")
        total_waiting += waiting_time
        total_turnaround += turnaround
        waiting_time += burst

    n = len(processes)
    print(f"Average Waiting Time = {total_waiting/n:.2f}")
    print(f"Average Turnaround Time = {total_turnaround/n:.2f}")

# Run Priority Non-Preemptive
priority_non_preemptive(processes)
