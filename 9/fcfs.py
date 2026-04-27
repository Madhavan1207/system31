# fcfs.py

processes = [
    ('P1', 5),
    ('P2', 8),
    ('P3', 12)
]

def fcfs(processes):
    print("\n--- First-Come, First-Served (FCFS) ---")
    waiting_time = 0
    total_waiting = 0
    total_turnaround = 0

    for pid, burst in processes:
        turnaround = waiting_time + burst
        print(f"{pid}: Waiting Time = {waiting_time}, Turnaround Time = {turnaround}")
        total_waiting += waiting_time
        total_turnaround += turnaround
        waiting_time += burst

    n = len(processes)
    print(f"Average Waiting Time = {total_waiting/n:.2f}")
    print(f"Average Turnaround Time = {total_turnaround/n:.2f}")

# Run FCFS
fcfs(processes)
