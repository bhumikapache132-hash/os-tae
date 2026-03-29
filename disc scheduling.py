import random

# Generate random requests OR user input
def generate_requests(n, disk_size):
    choice = input("Do you want to enter requests manually? (y/n): ")

    if choice.lower() == 'y':
        requests = list(map(int, input(f"Enter {n} disk requests (space-separated): ").split()))
    else:
        requests = [random.randint(0, disk_size - 1) for _ in range(n)]

    return requests


# Efficiency Calculation
def response_efficiency(total_movement, num_requests):
    avg_seek = total_movement / num_requests
    efficiency = 1 / avg_seek
    return avg_seek, efficiency


# FCFS
def fcfs(requests, head):
    movement = 0
    for r in requests:
        movement += abs(head - r)
        head = r
    return movement


# SSTF
def sstf(requests, head):
    movement = 0
    reqs = requests.copy()

    while reqs:
        closest = min(reqs, key=lambda x: abs(x - head))
        movement += abs(head - closest)
        head = closest
        reqs.remove(closest)

    return movement


# SCAN
def scan(requests, head, disk_size):
    movement = 0
    left = sorted([r for r in requests if r < head], reverse=True)
    right = sorted([r for r in requests if r >= head])

    for r in right:
        movement += abs(head - r)
        head = r

    movement += abs(head - (disk_size - 1))
    head = disk_size - 1

    for r in left:
        movement += abs(head - r)
        head = r

    return movement


# C-SCAN
def cscan(requests, head, disk_size):
    movement = 0
    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])

    for r in right:
        movement += abs(head - r)
        head = r

    movement += abs(head - (disk_size - 1))
    movement += (disk_size - 1)
    head = 0

    for r in left:
        movement += abs(head - r)
        head = r

    return movement


# Simulation for one workload
def simulate_workload():
    disk_size = int(input("\nEnter disk size (e.g., 200): "))
    num_requests = int(input("Enter number of requests: "))
    head = int(input("Enter initial head position: "))

    requests = generate_requests(num_requests, disk_size)

    print("\nRequests:", requests)
    print("Initial Head:", head)

    algorithms = {
        "FCFS": fcfs,
        "SSTF": sstf,
        "SCAN": scan,
        "C-SCAN": cscan
    }

    for name, algo in algorithms.items():
        if name in ["SCAN", "C-SCAN"]:
            movement = algo(requests, head, disk_size)
        else:
            movement = algo(requests, head)

        avg_seek, efficiency = response_efficiency(movement, num_requests)

        print(f"\n{name}:")
        print("Total Head Movement:", movement)
        print("Average Seek Time:", round(avg_seek, 2))
        print("Response Efficiency:", round(efficiency, 4))


# Main
def main():
    print("===== Disk Scheduling Simulator (User Input) =====")

    while True:
        simulate_workload()

        cont = input("\nDo you want to test another workload? (y/n): ")
        if cont.lower() != 'y':
            break


main()
