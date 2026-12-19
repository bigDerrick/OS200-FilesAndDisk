from modules.disk_scheduling import DiskScheduling


class Comparison:

    def __init__(self):
        self.results = []

    # Store comparison results
    def add_result(self, algorithm, metric, value):
        self.results.append({
            "algorithm": algorithm,
            "metric": metric,
            "value": value
        })

    # Clear previous results
    def clear_results(self):
        self.results = []

    # Display comparison table
    def display_results(self):
        if not self.results:
            print("No comparison results available.")
            return

        print("\n==============================================")
        print("             PERFORMANCE COMPARISON")
        print("==============================================")

        print(f"{'Algorithm':<15} {'Metric':<25} {'Value':<10}")
        print("-" * 50)

        for result in self.results:
            print(
                f"{result['algorithm']:<15} "
                f"{result['metric']:<25} "
                f"{result['value']:<10}"
            )

        print("-" * 50)

    # Compare all disk scheduling algorithms
    def compare_disk_scheduling(
        self, requests, head, disk_size, direction="right"
    ):

        self.clear_results()

        disk = DiskScheduling()

        results = [
            disk.fcfs(requests, head),
            disk.sstf(requests, head),
            disk.scan(requests, head, disk_size, direction),
            disk.c_scan(requests, head, disk_size, direction),
            disk.look(requests, head, direction)
        ]

        for result in results:
            self.add_result(
                result["algorithm"],
                "Total Head Movement",
                result["total_movement"]
            )

        return results