from modules.file_allocation import FileAllocation

disk = FileAllocation(10)

print(disk.indexed_allocation("FileA", 3))
print(disk.indexed_allocation("FileB", 2))

print("\nDisk Layout:")
disk.display_disk()