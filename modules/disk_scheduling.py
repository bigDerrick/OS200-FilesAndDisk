class DiskScheduling:

    # First Come First Served (FCFS)
    def fcfs(self, requests, head):
        movement = 0
        current = head
        head_path = [head]

        for request in requests:
            movement += abs(current - request)
            current = request
            head_path.append(current)

        return {
            "algorithm": "FCFS",
            "head_path": head_path,
            "total_movement": movement
        }

    # Shortest Seek Time First (SSTF)
    def sstf(self, requests, head):
        pending = requests.copy()
        current = head
        head_path = [head]
        movement = 0

        while pending:
            closest = min(
                pending,
                key=lambda request: abs(request - current)
            )

            movement += abs(current - closest)
            current = closest
            head_path.append(current)
            pending.remove(closest)

        return {
            "algorithm": "SSTF",
            "head_path": head_path,
            "total_movement": movement
        }

    # SCAN
    def scan(self, requests, head, disk_size, direction="right"):
        left = sorted([r for r in requests if r < head])
        right = sorted([r for r in requests if r >= head])

        movement = 0
        current = head
        head_path = [head]

        if direction == "right":
            for request in right:
                movement += abs(current - request)
                current = request
                head_path.append(current)

            if current != disk_size - 1:
                movement += abs(current - (disk_size - 1))
                current = disk_size - 1
                head_path.append(current)

            for request in reversed(left):
                movement += abs(current - request)
                current = request
                head_path.append(current)

        else:
            for request in reversed(left):
                movement += abs(current - request)
                current = request
                head_path.append(current)

            if current != 0:
                movement += current
                current = 0
                head_path.append(current)

            for request in right:
                movement += abs(current - request)
                current = request
                head_path.append(current)

        return {
            "algorithm": "SCAN",
            "head_path": head_path,
            "total_movement": movement
        }