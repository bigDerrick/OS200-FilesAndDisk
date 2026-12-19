import tkinter as tk
from tkinter import messagebox, filedialog

from modules.disk_scheduling import DiskScheduling
from modules.data_loader import DataLoader
from algorithms.comparison import Comparison
from interface.disk_chart import DiskChart


class DiskSchedulingUI:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)
        self.window.title("Disk Scheduling Simulator")
        self.window.geometry("1000x750")
        self.window.configure(bg="#121826")

        self.background = "#121826"
        self.card_background = "#1E293B"
        self.accent = "#3B82F6"
        self.text_color = "#F8FAFC"
        self.secondary_text = "#94A3B8"

        self.disk = DiskScheduling()
        self.comparison = Comparison()

        self.create_interface()

    def create_interface(self):

        main = tk.Frame(
            self.window,
            bg=self.background,
            padx=30,
            pady=25
        )
        main.pack(fill="both", expand=True)

        tk.Label(
            main,
            text="DISK SCHEDULING SIMULATOR",
            font=("Arial", 22, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Explore how operating systems organise disk requests.",
            font=("Arial", 11),
            fg=self.secondary_text,
            bg=self.background
        ).pack(anchor="w", pady=(5, 20))

        input_frame = tk.Frame(
            main,
            bg=self.card_background,
            padx=20,
            pady=20
        )
        input_frame.pack(fill="x")

        # Disk requests

        tk.Label(
            input_frame,
            text="Disk Requests (comma separated)",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=0, sticky="w", padx=10)

        self.requests_entry = tk.Entry(
            input_frame,
            font=("Arial", 11),
            width=30
        )
        self.requests_entry.grid(row=1, column=0, padx=10, pady=8)

        self.requests_entry.insert(
            0, "82, 170, 43, 140, 24, 16, 190"
        )

        # Initial head position

        tk.Label(
            input_frame,
            text="Initial Head Position",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=1, sticky="w", padx=10)

        self.head_entry = tk.Entry(
            input_frame,
            font=("Arial", 11),
            width=12
        )
        self.head_entry.grid(row=1, column=1, padx=10, pady=8)
        self.head_entry.insert(0, "50")

        # Disk size

        tk.Label(
            input_frame,
            text="Disk Size",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=2, sticky="w", padx=10)

        self.disk_size_entry = tk.Entry(
            input_frame,
            font=("Arial", 11),
            width=12
        )
        self.disk_size_entry.grid(row=1, column=2, padx=10, pady=8)
        self.disk_size_entry.insert(0, "200")

        # Load file button

        tk.Button(
            input_frame,
            text="LOAD CSV / JSON FILE",
            font=("Arial", 10, "bold"),
            bg="#7C3AED",
            fg="white",
            relief="flat",
            padx=15,
            pady=12,
            cursor="hand2",
            command=self.load_input_file
        ).grid(row=2, column=2, padx=10, pady=10)

        # Algorithm selection

        tk.Label(
            input_frame,
            text="Scheduling Algorithm",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=3, column=0, sticky="w", padx=10, pady=(15, 0))

        self.algorithm_var = tk.StringVar(value="FCFS")

        algorithm_menu = tk.OptionMenu(
            input_frame,
            self.algorithm_var,
            "FCFS", "SSTF", "SCAN", "C-SCAN", "LOOK"
        )

        algorithm_menu.config(
            bg="#334155",
            fg=self.text_color,
            relief="flat",
            highlightthickness=0
        )

        algorithm_menu.grid(
            row=4, column=0, padx=10, pady=8, sticky="w"
        )

        # Direction selection

        tk.Label(
            input_frame,
            text="Head Direction",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=3, column=1, sticky="w", padx=10, pady=(15, 0))

        self.direction_var = tk.StringVar(value="right")

        direction_menu = tk.OptionMenu(
            input_frame,
            self.direction_var,
            "right", "left"
        )

        direction_menu.config(
            bg="#334155",
            fg=self.text_color,
            relief="flat",
            highlightthickness=0
        )

        direction_menu.grid(
            row=4, column=1, padx=10, pady=8, sticky="w"
        )

        # Run simulation

        tk.Button(
            input_frame,
            text="RUN SIMULATION",
            font=("Arial", 10, "bold"),
            bg=self.accent,
            fg="white",
            relief="flat",
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.run_simulation
        ).grid(row=4, column=2, padx=10, pady=8)

        # Compare algorithms

        tk.Button(
            input_frame,
            text="COMPARE ALL ALGORITHMS",
            font=("Arial", 10, "bold"),
            bg="#059669",
            fg="white",
            relief="flat",
            padx=15,
            pady=12,
            cursor="hand2",
            command=self.compare_algorithms
        ).grid(row=5, column=0, columnspan=3, pady=15)

        # Results section

        tk.Label(
            main,
            text="SIMULATION RESULTS",
            font=("Arial", 13, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w", pady=(20, 10))

        self.output = tk.Text(
            main,
            height=15,
            bg=self.card_background,
            fg=self.text_color,
            font=("Consolas", 11),
            relief="flat",
            padx=15,
            pady=15
        )

        self.output.pack(fill="both", expand=True)

        self.output.insert(
            tk.END,
            "Ready. Enter disk requests or load a CSV/JSON file."
        )

    def load_input_file(self):

        file_path = filedialog.askopenfilename(
            title="Select Disk Scheduling Input File",
            filetypes=[
                ("Supported Files", "*.csv *.json"),
                ("CSV Files", "*.csv"),
                ("JSON Files", "*.json")
            ]
        )

        if not file_path:
            return

        try:

            if file_path.lower().endswith(".csv"):

                requests = DataLoader.load_csv_requests(file_path)

                self.requests_entry.delete(0, tk.END)
                self.requests_entry.insert(
                    0, ", ".join(str(value) for value in requests)
                )

                self.output.delete("1.0", tk.END)

                self.output.insert(
                    tk.END,
                    "CSV FILE LOADED SUCCESSFULLY\n"
                )

                self.output.insert(
                    tk.END,
                    f"\nLoaded requests: {requests}\n"
                )

            elif file_path.lower().endswith(".json"):

                data = DataLoader.load_json_config(file_path)

                self.requests_entry.delete(0, tk.END)
                self.requests_entry.insert(
                    0,
                    ", ".join(
                        str(value) for value in data["requests"]
                    )
                )

                self.head_entry.delete(0, tk.END)
                self.head_entry.insert(0, str(data["head"]))

                self.disk_size_entry.delete(0, tk.END)
                self.disk_size_entry.insert(
                    0, str(data["disk_size"])
                )

                self.direction_var.set(data["direction"])

                self.output.delete("1.0", tk.END)

                self.output.insert(
                    tk.END,
                    "JSON FILE LOADED SUCCESSFULLY\n"
                )

                self.output.insert(
                    tk.END,
                    f"\nInitial Head: {data['head']}\n"
                )

                self.output.insert(
                    tk.END,
                    f"Disk Size: {data['disk_size']}\n"
                )

                self.output.insert(
                    tk.END,
                    f"Direction: {data['direction']}\n"
                )

                self.output.insert(
                    tk.END,
                    f"Requests: {data['requests']}\n"
                )

            messagebox.showinfo(
                "File Loaded",
                "Input file loaded successfully."
            )

        except (ValueError, KeyError, TypeError) as error:

            messagebox.showerror(
                "Invalid File Data",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "File Loading Error",
                str(error)
            )

    def get_inputs(self):

        requests_text = self.requests_entry.get().strip()

        if not requests_text:
            raise ValueError("Enter at least one disk request.")

        try:

            requests = [
                int(value.strip())
                for value in requests_text.split(",")
            ]

            head = int(self.head_entry.get())
            disk_size = int(self.disk_size_entry.get())

        except ValueError:
            raise ValueError(
                "Requests, head position and disk size must be integers."
            )

        if disk_size <= 0:
            raise ValueError("Disk size must be positive.")

        if not 0 <= head < disk_size:
            raise ValueError(
                "Head position must be within the disk range."
            )

        if any(
            request < 0 or request >= disk_size
            for request in requests
        ):
            raise ValueError(
                "Every request must be within the disk range."
            )

        return requests, head, disk_size

    def run_simulation(self):

        try:

            requests, head, disk_size = self.get_inputs()

            algorithm = self.algorithm_var.get()
            direction = self.direction_var.get()

            if algorithm == "FCFS":
                result = self.disk.fcfs(requests, head)

            elif algorithm == "SSTF":
                result = self.disk.sstf(requests, head)

            elif algorithm == "SCAN":
                result = self.disk.scan(
                    requests, head, disk_size, direction
                )

            elif algorithm == "C-SCAN":
                result = self.disk.c_scan(
                    requests, head, disk_size, direction
                )

            else:
                result = self.disk.look(
                    requests, head, direction
                )

            self.output.delete("1.0", tk.END)

            self.output.insert(
                tk.END,
                "DISK SCHEDULING RESULTS\n"
            )

            self.output.insert(tk.END, "=" * 55 + "\n\n")

            self.output.insert(
                tk.END,
                f"Algorithm: {result['algorithm']}\n"
            )

            self.output.insert(
                tk.END,
                f"Initial Head Position: {head}\n"
            )

            self.output.insert(
                tk.END,
                f"Disk Size: {disk_size}\n"
            )

            self.output.insert(
                tk.END,
                f"Direction: {direction}\n\n"
            )

            self.output.insert(
                tk.END,
                "HEAD MOVEMENT PATH\n"
            )

            self.output.insert(
                tk.END,
                " -> ".join(
                    str(position)
                    for position in result["head_path"]
                )
            )

            self.output.insert(
                tk.END,
                f"\n\nTotal Head Movement: "
                f"{result['total_movement']} cylinders\n"
            )

        except ValueError as error:

            messagebox.showerror("Invalid Input", str(error))

        except Exception as error:

            messagebox.showerror("Simulation Error", str(error))

    def compare_algorithms(self):

        try:

            requests, head, disk_size = self.get_inputs()

            direction = self.direction_var.get()

            results = self.comparison.compare_disk_scheduling(
                requests,
                head,
                disk_size,
                direction
            )

            self.output.delete("1.0", tk.END)

            self.output.insert(
                tk.END,
                "ALGORITHM PERFORMANCE COMPARISON\n"
            )

            self.output.insert(
                tk.END,
                "=" * 55 + "\n\n"
            )

            for result in results:

                self.output.insert(
                    tk.END,
                    f"{result['algorithm']}: "
                    f"{result['total_movement']} cylinders\n"
                )

            best = min(
                results,
                key=lambda item: item["total_movement"]
            )

            self.output.insert(
                tk.END,
                f"\nLowest head movement: {best['algorithm']}\n"
            )

            DiskChart(self.window, results)

        except ValueError as error:

            messagebox.showerror("Invalid Input", str(error))

        except Exception as error:

            messagebox.showerror("Comparison Error", str(error))