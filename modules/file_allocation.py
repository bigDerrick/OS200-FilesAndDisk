class FileAllocation:
    def __init__(self, disk_size):
        self.disk_size = disk_size
        self.disk = [None] * disk_size
        self.files = {}

    def contiguous_allocation(self, filename, size):
        if filename in self.files:
            return f"File '{filename}' already exists."

        if size <= 0 or size > self.disk_size:
            return "Invalid file size."

        for start in range(self.disk_size - size + 1):
            blocks = list(range(start, start + size))

            if all(self.disk[b] is None for b in blocks):
                for block in blocks:
                    self.disk[block] = filename

                self.files[filename] = {
                    "method": "Contiguous",
                    "blocks": blocks
                }

                return f"{filename} allocated to blocks {blocks}."

        return "Not enough consecutive space."

    def linked_allocation(self, filename, size):
        if filename in self.files:
            return f"{filename} already exists."

        if size <= 0:
            return "Invalid file size."

        free_blocks = [
            i for i, block in enumerate(self.disk)
            if block is None
        ]

        if len(free_blocks) < size:
            return "Not enough free blocks."

        allocated = free_blocks[:size]

        for i, block in enumerate(allocated):
            next_block = allocated[i + 1] if i < size - 1 else None

            self.disk[block] = {
                "file": filename,
                "next": next_block
            }

        self.files[filename] = {
            "method": "Linked",
            "blocks": allocated
        }

        return f"{filename} linked across blocks {allocated}."

    def indexed_allocation(self, filename, size):
        if filename in self.files:
            return f"{filename} already exists."

        if size <= 0:
            return "Invalid file size."

        free_blocks = [
            i for i, block in enumerate(self.disk)
            if block is None
        ]

        if len(free_blocks) < size + 1:
            return "Not enough free blocks for index and data."

        index_block = free_blocks[0]
        data_blocks = free_blocks[1:size + 1]

        self.disk[index_block] = {
            "file": filename,
            "index": data_blocks
        }

        for block in data_blocks:
            self.disk[block] = filename

        self.files[filename] = {
            "method": "Indexed",
            "index_block": index_block,
            "blocks": data_blocks
        }

        return (
            f"{filename} uses index block {index_block} "
            f"and data blocks {data_blocks}."
        )

    def display_disk(self):
        for index, content in enumerate(self.disk):
            print(f"Block {index}: {content if content is not None else 'Empty'}")