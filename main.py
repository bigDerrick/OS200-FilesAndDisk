from modules.disk_scheduling import DiskScheduling

disk = DiskScheduling()

requests = [82, 170, 43, 140, 24, 16, 190]
head = 50
disk_size = 200

# Run FCFS
fcfs_result = disk.fcfs(requests, head)

# Run SSTF
sstf_result = disk.sstf(requests, head)

# Run SCAN
scan_result = disk.scan(requests, head, disk_size, "right")

# Display results
for result in [fcfs_result, sstf_result, scan_result]:
    print("\nAlgorithm:", result["algorithm"])
    print("Head Path:", result["head_path"])
    print("Total Movement:", result["total_movement"])