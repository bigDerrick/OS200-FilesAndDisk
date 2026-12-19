import tkinter as tk


class DiskChart:

    def __init__(self, parent, results):

        self.window = tk.Toplevel(parent)
        self.window.title("Disk Scheduling Performance Chart")
        self.window.geometry("850x600")
        self.window.configure(bg="#121826")

        self.results = results

        self.background = "#121826"
        self.card_background = "#1E293B"
        self.text_color = "#F8FAFC"

        self.create_chart()

    def create_chart(self):

        tk.Label(
            self.window,
            text="DISK SCHEDULING COMPARISON",
            font=("Arial", 20, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(pady=20)

        tk.Label(
            self.window,
            text="Total Disk Head Movement",
            font=("Arial", 12),
            fg="#94A3B8",
            bg=self.background
        ).pack(pady=5)

        self.canvas = tk.Canvas(
            self.window,
            width=780,
            height=420,
            bg=self.card_background,
            highlightthickness=0
        )

        self.canvas.pack(padx=20, pady=20)

        self.draw_bars()

    def draw_bars(self):

        algorithms = [
            result["algorithm"] for result in self.results
        ]

        movements = [
            result["total_movement"] for result in self.results
        ]

        if not movements:
            self.canvas.create_text(
                390, 200,
                text="No results available",
                fill="white",
                font=("Arial", 14)
            )
            return

        maximum = max(movements)
        colors = [
            "#3B82F6",
            "#10B981",
            "#F59E0B",
            "#EF4444",
            "#8B5CF6"
        ]

        chart_height = 280
        bar_width = 75
        gap = 45
        start_x = 65
        base_y = 340

        for i, movement in enumerate(movements):

            bar_height = (
                movement / maximum
            ) * chart_height

            x1 = start_x + i * (bar_width + gap)
            x2 = x1 + bar_width
            y1 = base_y - bar_height

            self.canvas.create_rectangle(
                x1, y1, x2, base_y,
                fill=colors[i % len(colors)],
                outline=""
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                y1 - 15,
                text=str(movement),
                fill="white",
                font=("Arial", 11, "bold")
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                base_y + 20,
                text=algorithms[i],
                fill="white",
                font=("Arial", 9, "bold")
            )

        self.canvas.create_line(
            40, base_y,
            750, base_y,
            fill="#94A3B8",
            width=2
        )