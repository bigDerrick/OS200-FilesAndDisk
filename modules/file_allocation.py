
class FileAllocation:
    def __init__(self, disk_size):
        self.disk_size = disk_size
        self.disk = [None] * disk_size
        self.files = {}

    def contiguous_allocation(self, filename, size):
        """Allocate consecutive disk blocks to a file."""

        if filename in self.files:
            return f"File '{filename}' already exists."

        if size <= 0:
            return "File size must be greater than zero."

        for start in range(self.disk_size - size + 1):
            blocks = list(range(start, start + size))

            if all(self.disk[block] is None for block in blocks):
                for block in blocks:
                    self.disk[block] = filename

                self.files[filename] = {
                    "method": "Contiguous",
                    "blocks": blocks
                }

                return f"File '{filename}' allocated to blocks {blocks}."

        return f"Not enough consecutive space for '{filename}'."

    def display_disk(self):
        """Display the current disk block layout."""

        for index, filename in enumerate(self.disk):
            print(f"Block {index}: {filename if filename else 'Empty'}")
