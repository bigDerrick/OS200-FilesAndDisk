from modules.file_allocation import FileAllocation

disk = FileAllocation(10)

print(disk.contiguous_allocation("FileA", 3))
print(disk.contiguous_allocation("FileB", 2))
print(disk.contiguous_allocation("FileC", 4))

print("\nDisk Layout:")
disk.display_disk()
