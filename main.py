from modules.disk_scheduling import DiskScheduling

disk = DiskScheduling()

requests = [82, 170, 43, 140, 24, 16, 190]
head = 50
disk_size = 200

results = [
    disk.fcfs(requests, head),
    disk.sstf(requests, head),
    disk.scan(requests, head, disk_size, "right"),
    disk.c_scan(requests, head, disk_size, "right"),
    disk.look(requests, head, "right")
]

for result in results:
    print("\nAlgorithm:", result["algorithm"])
    print("Head Movement:", result["head_path"])
    print("Total Head Movement:", result["total_movement"])