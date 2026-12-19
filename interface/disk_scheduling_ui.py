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
        self.window.geometry("1000x850")
        self.window.minsize(900, 750)
        self.window.configure(bg="#121826")

        self.background = "#121826"
        self.card_background = "#1E293B"
        self.accent = "#3B82F6"
        self.text_color = "#F8FAFC"
        self.secondary_text = "#94A3B8"

        self.disk = DiskScheduling()
        self.comparison = Comparison()

        # Step-by-step simulation tracking
        self.simulation_path = []
        self.current_step = 0
        self.total_movement = 0
        self.current_algorithm = ""
        self.initial_head = 0
        self.current_requests = []
        self.disk_size = 200

        self.create_interface()

    def create_interface(self):

        main = tk.Frame(
            self.window,
            bg=self.background,
            padx=30,
            pady=20
        )
        main.pack(fill="both", expand=True)

        # Heading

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
        ).pack(anchor="w", pady=(5, 15))

        # Input section

        input_frame = tk.Frame(
            main,
            bg=self.card_background,
            padx=20,
            pady=15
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
        self.requests_entry.grid(
            row=1, column=0, padx=10, pady=8
        )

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
        self.head_entry.grid(
            row=1, column=1, padx=10, pady=8
        )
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
        self.disk_size_entry.grid(
            row=1, column=2, padx=10, pady=8
        )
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
        ).grid(
            row=3, column=0, sticky="w",
            padx=10, pady=(10, 0)
        )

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
        ).grid(
            row=3, column=1, sticky="w",
            padx=10, pady=(10, 0)
        )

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
        ).grid(
            row=5, column=0, columnspan=3, pady=10
        )

        # Step-by-step simulation section

        step_frame = tk.Frame(
            main,
            bg=self.card_background,
            padx=20,
            pady=15
        )
        step_frame.pack(fill="x", pady=(15, 0))

        tk.Label(
            step_frame,
            text="STEP-BY-STEP DISK HEAD MOVEMENT",
            font=("Arial", 13, "bold"),
            fg=self.text_color,
            bg=self.card_background
        ).pack(anchor="w")

        self.step_status = tk.StringVar(
            value="Run a simulation to begin."
        )

        tk.Label(
            step_frame,
            textvariable=self.step_status,
            font=("Arial", 10),
            fg=self.secondary_text,
            bg=self.card_background
        ).pack(anchor="w", pady=8)

        self.track_canvas = tk.Canvas(
            step_frame,
            height=180,
            bg="#0F172A",
            highlightthickness=0
        )
        self.track_canvas.pack(fill="x", pady=5)

        self.track_canvas.bind(
            "<Configure>",
            lambda event: self.draw_disk_track()
        )

        # Step controls

        button_frame = tk.Frame(
            step_frame,
            bg=self.card_background
        )
        button_frame.pack(anchor="w", pady=8)

        self.next_button = tk.Button(
            button_frame,
            text="NEXT STEP",
            font=("Arial", 10, "bold"),
            bg=self.accent,
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.next_step,
            state="disabled"
        )
        self.next_button.pack(side="left", padx=(0, 10))

        self.reset_button = tk.Button(
            button_frame,
            text="RESET",
            font=("Arial", 10, "bold"),
            bg="#475569",
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.reset_step_simulation,
            state="disabled"
        )
        self.reset_button.pack(side="left")

        # Results section

        tk.Label(
            main,
            text="SIMULATION RESULTS",
            font=("Arial", 13, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w", pady=(15, 8))

        self.output = tk.Text(
            main,
            height=8,
            bg=self.card_background,
            fg=self.text_color,
            font=("Consolas", 10),
            relief="flat",
            padx=15,
            pady=10
        )

        self.output.pack(fill="both", expand=True)

        self.output.insert(
            tk.END,
            "Ready. Enter disk requests or load a CSV/JSON file."
        )

    # Load CSV or JSON file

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
                    0,
                    ", ".join(str(value) for value in requests)
                )

                self.output.delete("1.0", tk.END)

                self.output.insert(
                    tk.END,
                    "CSV FILE LOADED SUCCESSFULLY\n\n"
                )

                self.output.insert(
                    tk.END,
                    f"Loaded requests: {requests}\n"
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
                    "JSON FILE LOADED SUCCESSFULLY\n\n"
                )

                self.output.insert(
                    tk.END,
                    f"Initial Head: {data['head']}\n"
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

    # Validate user inputs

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

    # Run selected disk scheduling algorithm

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

            # Prepare step-by-step simulation

            self.simulation_path = result["head_path"]
            self.current_step = 0
            self.total_movement = 0
            self.current_algorithm = result["algorithm"]
            self.initial_head = head
            self.current_requests = requests
            self.disk_size = disk_size

            self.next_button.config(state="normal")
            self.reset_button.config(state="normal")

            self.update_step_status()
            self.draw_disk_track()

            # Display complete results

            self.output.delete("1.0", tk.END)

            self.output.insert(
                tk.END,
                "DISK SCHEDULING RESULTS\n"
            )

            self.output.insert(
                tk.END,
                "=" * 55 + "\n\n"
            )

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

            self.output.insert(
                tk.END,
                "\nUse NEXT STEP to follow the movement one cylinder at a time."
            )

        except ValueError as error:

            messagebox.showerror("Invalid Input", str(error))

        except Exception as error:

            messagebox.showerror("Simulation Error", str(error))

    # Update step information

    def update_step_status(self):

        if not self.simulation_path:
            return

        current_position = self.simulation_path[self.current_step]

        self.step_status.set(
            f"Algorithm: {self.current_algorithm}   |   "
            f"Current Cylinder: {current_position}   |   "
            f"Step: {self.current_step}/"
            f"{len(self.simulation_path) - 1}   |   "
            f"Movement: {self.total_movement} cylinders"
        )

        if self.current_step >= len(self.simulation_path) - 1:

            self.next_button.config(state="disabled")

            self.step_status.set(
                f"Simulation completed!   |   "
                f"Algorithm: {self.current_algorithm}   |   "
                f"Final Cylinder: {current_position}   |   "
                f"Total Movement: {self.total_movement} cylinders"
            )

        self.draw_disk_track()

    # Move head to next step

    def next_step(self):

        if not self.simulation_path:
            return

        if self.current_step >= len(self.simulation_path) - 1:
            return

        previous_position = self.simulation_path[self.current_step]

        self.current_step += 1

        current_position = self.simulation_path[self.current_step]

        movement = abs(current_position - previous_position)

        self.total_movement += movement

        self.update_step_status()

    # Reset step-by-step simulation

    def reset_step_simulation(self):

        if not self.simulation_path:
            return

        self.current_step = 0
        self.total_movement = 0

        self.next_button.config(state="normal")

        self.update_step_status()

    # Draw visual disk track

    def draw_disk_track(self):

        if not hasattr(self, "track_canvas"):
            return

        self.track_canvas.delete("all")

        if not self.simulation_path:
            return

        width = self.track_canvas.winfo_width()

        if width < 100:
            width = 850

        left_margin = 40
        right_margin = width - 40
        track_y = 45

        usable_width = right_margin - left_margin

        # Convert cylinder number to canvas position

        def get_x(position):

            if self.disk_size <= 1:
                return left_margin

            return (
                left_margin
                + (position / (self.disk_size - 1)) * usable_width
            )

        # Draw the disk track

        self.track_canvas.create_line(
            left_margin,
            track_y,
            right_margin,
            track_y,
            fill="#64748B",
            width=4
        )

        # Draw disk boundaries

        self.track_canvas.create_text(
            left_margin,
            15,
            text="0",
            fill="white",
            font=("Arial", 9)
        )

        self.track_canvas.create_text(
            right_margin,
            15,
            text=str(self.disk_size - 1),
            fill="white",
            font=("Arial", 9)
        )

        # Draw all requested cylinders

        for request in self.current_requests:

            x = get_x(request)

            self.track_canvas.create_oval(
                x - 5,
                track_y - 5,
                x + 5,
                track_y + 5,
                fill="#F59E0B",
                outline=""
            )

        # Draw the path already travelled

        completed_positions = self.simulation_path[
            :self.current_step + 1
        ]

        for i in range(len(completed_positions) - 1):

            x1 = get_x(completed_positions[i])
            x2 = get_x(completed_positions[i + 1])

            self.track_canvas.create_line(
                x1,
                track_y,
                x2,
                track_y,
                fill="#10B981",
                width=5
            )

        # Draw the path that remains

        remaining_positions = self.simulation_path[
            self.current_step:
        ]

        for i in range(len(remaining_positions) - 1):

            x1 = get_x(remaining_positions[i])
            x2 = get_x(remaining_positions[i + 1])

            self.track_canvas.create_line(
                x1,
                track_y,
                x2,
                track_y,
                fill="#475569",
                width=3,
                dash=(5, 4)
            )

        # Highlight the current disk head position

        current_position = self.simulation_path[self.current_step]
        head_x = get_x(current_position)

        self.track_canvas.create_oval(
            head_x - 10,
            track_y - 10,
            head_x + 10,
            track_y + 10,
            fill="#3B82F6",
            outline="white",
            width=2
        )

        self.track_canvas.create_text(
            head_x,
            75,
            text=f"Head: {current_position}",
            fill="#60A5FA",
            font=("Arial", 10, "bold")
        )

        # Display movement history

        self.track_canvas.create_text(
            40,
            110,
            text="MOVEMENT HISTORY:",
            fill="#10B981",
            font=("Arial", 9, "bold"),
            anchor="w"
        )

        history = " → ".join(
            str(position)
            for position in completed_positions
        )

        self.track_canvas.create_text(
            40,
            135,
            text=history,
            fill="white",
            font=("Arial", 10),
            anchor="w"
        )

        # Display the remaining cylinders

        remaining = self.simulation_path[
            self.current_step + 1:
        ]

        self.track_canvas.create_text(
            40,
            160,
            text=f"Remaining cylinders: {remaining}",
            fill="#94A3B8",
            font=("Arial", 9),
            anchor="w"
        )

    # Compare all five algorithms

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