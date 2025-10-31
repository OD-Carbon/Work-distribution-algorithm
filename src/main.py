def distribute_work_balanced(region_map, worker_count):
    regions = list(region_map.items())
    total_count = sum(count for _, count in regions)
    target = total_count / worker_count
    distribution = [[] for _ in range(worker_count)]
    worker_idx = 0
    region_idx = 0
    region_remaining = regions[region_idx][1]
    while worker_idx < worker_count:
        assigned = 0
        while assigned < target and region_idx < len(regions):
            assign_count = min(target - assigned, region_remaining)
            distribution[worker_idx].append((regions[region_idx][0], int(assign_count)))
            assigned += assign_count
            region_remaining -= assign_count
            if region_remaining == 0:
                region_idx += 1
                if region_idx < len(regions):
                    region_remaining = regions[region_idx][1]
        worker_idx += 1
    # If any region records remain, assign them to the last worker
    if region_idx < len(regions) and region_remaining > 0:
        distribution[-1].append((regions[region_idx][0], int(region_remaining)))
        for idx in range(region_idx+1, len(regions)):
            distribution[-1].append((regions[idx][0], regions[idx][1]))
    return distribution

def main():
    region_map = {
        '1': 10000,
        '2': 15,
        '3': 800,
        '4': 121,
        '5': 20,
        '6': 7000,
        '7': 9,
        '8': 14000,
        '9': 11,
        'A': 600,
        'B': 13,
        'C': 16
    }
    worker_count = 30  # Example worker count
    
    balanced_distribution = distribute_work_balanced(region_map, worker_count)
    print("\nBalanced Distribution:")
    for i, worker_regions in enumerate(balanced_distribution):
        total_worker_count = sum(r[1] for r in worker_regions)
        print(f"Worker {i+1} (Total Count: {total_worker_count}) ->", end=" ")
        print(" -> ".join([f"Region: {r[0]}, Count: {r[1]}" for r in worker_regions]))
    
    print("Hello from work-distribution-algorithm!")

if __name__ == "__main__":
    main()
