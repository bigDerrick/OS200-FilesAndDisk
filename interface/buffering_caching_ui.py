import tkinter as tk
from tkinter import messagebox

from modules.buffering_caching import BufferingCaching


class BufferingCachingUI:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)
        self.window.title("Buffering and Caching Simulator")
        self.window.geometry("1050x780")
        self.window.configure(bg="#121826")

        self.background = "#121826"
        self.card_background = "#1E293B"
        self.accent = "#3B82F6"
        self.text_color = "#F8FAFC"
        self.secondary_text = "#94A3B8"

        self.simulator = BufferingCaching()

        self.activity_log = []

        self.create_interface()

    def create_interface(self):

        main = tk.Frame(
            self.window,
            bg=self.background,
            padx=30,
            pady=20
        )
        main.pack(fill="both", expand=True)

        tk.Label(
            main,
            text="BUFFERING & CACHING SIMULATOR",
            font=("Arial", 22, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Explore temporary data storage and faster data retrieval.",
            font=("Arial", 11),
            fg=self.secondary_text,
            bg=self.background
        ).pack(anchor="w", pady=(5, 15))

        # Buffer management
        buffer_frame = tk.LabelFrame(
            main,
            text="BUFFER MANAGEMENT",
            font=("Arial", 11, "bold"),
            fg=self.text_color,
            bg=self.card_background,
            padx=15,
            pady=12
        )
        buffer_frame.pack(fill="x", pady=8)

        self.buffer_entry = tk.Entry(
            buffer_frame,
            font=("Arial", 11),
            width=25
        )
        self.buffer_entry.grid(row=0, column=0, padx=10, pady=8)

        tk.Button(
            buffer_frame,
            text="ADD TO BUFFER",
            bg=self.accent,
            fg="white",
            relief="flat",
            padx=12,
            pady=8,
            command=self.add_buffer
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            buffer_frame,
            text="PROCESS BUFFER",
            bg="#059669",
            fg="white",
            relief="flat",
            padx=12,
            pady=8,
            command=self.process_buffer
        ).grid(row=0, column=2, padx=10)

        # Buffer visualization
        self.buffer_display = tk.Frame(
            main,
            bg=self.card_background,
            padx=15,
            pady=12
        )
        self.buffer_display.pack(fill="x", pady=8)

        tk.Label(
            self.buffer_display,
            text="BUFFER CONTENTS",
            font=("Arial", 11, "bold"),
            fg=self.text_color,
            bg=self.card_background
        ).pack(anchor="w")

        self.buffer_visual = tk.Frame(
            self.buffer_display,
            bg=self.card_background
        )
        self.buffer_visual.pack(anchor="w", pady=12)

        # Cache management
        cache_frame = tk.LabelFrame(
            main,
            text="CACHE MANAGEMENT",
            font=("Arial", 11, "bold"),
            fg=self.text_color,
            bg=self.card_background,
            padx=15,
            pady=12
        )
        cache_frame.pack(fill="x", pady=8)

        tk.Label(
            cache_frame,
            text="Cache Key",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=0, padx=10, sticky="w")

        tk.Label(
            cache_frame,
            text="Data",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=1, padx=10, sticky="w")

        self.key_entry = tk.Entry(
            cache_frame,
            font=("Arial", 11),
            width=18
        )
        self.key_entry.grid(row=1, column=0, padx=10, pady=8)

        self.data_entry = tk.Entry(
            cache_frame,
            font=("Arial", 11),
            width=18
        )
        self.data_entry.grid(row=1, column=1, padx=10, pady=8)

        tk.Button(
            cache_frame,
            text="STORE IN CACHE",
            bg=self.accent,
            fg="white",
            relief="flat",
            padx=12,
            pady=8,
            command=self.add_cache
        ).grid(row=1, column=2, padx=10)

        tk.Button(
            cache_frame,
            text="ACCESS CACHE",
            bg="#059669",
            fg="white",
            relief="flat",
            padx=12,
            pady=8,
            command=self.access_cache
        ).grid(row=1, column=3, padx=10)

        # Cache visualization
        self.cache_display = tk.Frame(
            main,
            bg=self.card_background,
            padx=15,
            pady=12
        )
        self.cache_display.pack(fill="x", pady=8)

        tk.Label(
            self.cache_display,
            text="CACHE STORAGE",
            font=("Arial", 11, "bold"),
            fg=self.text_color,
            bg=self.card_background
        ).pack(anchor="w")

        self.cache_visual = tk.Frame(
            self.cache_display,
            bg=self.card_background
        )
        self.cache_visual.pack(anchor="w", pady=10)

        # Performance statistics
        stats_frame = tk.Frame(
            main,
            bg=self.card_background,
            padx=15,
            pady=12
        )
        stats_frame.pack(fill="x", pady=8)

        tk.Label(
            stats_frame,
            text="CACHE PERFORMANCE",
            font=("Arial", 12, "bold"),
            fg=self.text_color,
            bg=self.card_background
        ).pack(anchor="w")

        self.stats_label = tk.Label(
            stats_frame,
            text="Hits: 0 | Misses: 0 | Hit Ratio: 0% | Miss Ratio: 0%",
            font=("Arial", 11, "bold"),
            fg="#60A5FA",
            bg=self.card_background
        )
        self.stats_label.pack(anchor="w", pady=8)

        self.performance_canvas = tk.Canvas(
            stats_frame,
            height=25,
            bg="#334155",
            highlightthickness=0
        )
        self.performance_canvas.pack(fill="x", pady=5)

        # Activity log
        tk.Label(
            main,
            text="ACTIVITY LOG",
            font=("Arial", 12, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w", pady=(12, 5))

        self.output = tk.Text(
            main,
            height=6,
            bg=self.card_background,
            fg=self.text_color,
            font=("Consolas", 10),
            relief="flat",
            padx=12,
            pady=10
        )
        self.output.pack(fill="both", expand=True)

        self.refresh_display()

    def add_buffer(self):

        data = self.buffer_entry.get().strip()

        if not data:
            messagebox.showwarning(
                "Missing Data",
                "Enter data to add to the buffer."
            )
            return

        result = self.simulator.add_to_buffer(data)

        self.buffer_entry.delete(0, tk.END)

        self.log_activity(result)
        self.refresh_display()

    def process_buffer(self):

        result = self.simulator.process_buffer()

        self.log_activity(result)
        self.refresh_display()

    def add_cache(self):

        key = self.key_entry.get().strip()
        data = self.data_entry.get().strip()

        if not key or not data:
            messagebox.showwarning(
                "Missing Information",
                "Enter both a cache key and data."
            )
            return

        result = self.simulator.add_to_cache(key, data)

        self.key_entry.delete(0, tk.END)
        self.data_entry.delete(0, tk.END)

        self.log_activity(result)
        self.refresh_display()

    def access_cache(self):

        key = self.key_entry.get().strip()

        if not key:
            messagebox.showwarning(
                "Missing Key",
                "Enter a cache key to access."
            )
            return

        result = self.simulator.access_cache(key)

        self.log_activity(result)
        self.refresh_display()

    def log_activity(self, message):

        self.activity_log.append(message)

    def refresh_display(self):

        # Update buffer visualization
        for widget in self.buffer_visual.winfo_children():
            widget.destroy()

        if not self.simulator.buffer:

            tk.Label(
                self.buffer_visual,
                text="Buffer is empty",
                fg=self.secondary_text,
                bg=self.card_background
            ).pack(anchor="w")

        else:

            for index, item in enumerate(self.simulator.buffer):

                tk.Label(
                    self.buffer_visual,
                    text=f"{index + 1}. {item}",
                    font=("Arial", 10, "bold"),
                    fg="white",
                    bg="#3B82F6",
                    padx=12,
                    pady=10
                ).pack(side="left", padx=5)

        # Update cache visualization
        for widget in self.cache_visual.winfo_children():
            widget.destroy()

        if not self.simulator.cache:

            tk.Label(
                self.cache_visual,
                text="Cache is empty",
                fg=self.secondary_text,
                bg=self.card_background
            ).pack(anchor="w")

        else:

            for key, value in self.simulator.cache.items():

                tk.Label(
                    self.cache_visual,
                    text=f"{key}: {value}",
                    font=("Arial", 10, "bold"),
                    fg="white",
                    bg="#8B5CF6",
                    padx=12,
                    pady=10
                ).pack(side="left", padx=5)

        # Update statistics
        hits = self.simulator.cache_hits
        misses = self.simulator.cache_misses

        hit_ratio = self.simulator.hit_ratio() * 100
        miss_ratio = self.simulator.miss_ratio() * 100

        self.stats_label.config(
            text=(
                f"Hits: {hits} | Misses: {misses} | "
                f"Hit Ratio: {hit_ratio:.1f}% | "
                f"Miss Ratio: {miss_ratio:.1f}%"
            )
        )

        # Draw performance bar
        self.performance_canvas.delete("all")

        total = hits + misses

        if total > 0:

            width = self.performance_canvas.winfo_width()

            if width <= 1:
                width = 900

            hit_width = width * (hits / total)

            self.performance_canvas.create_rectangle(
                0, 0, hit_width, 25,
                fill="#059669",
                outline=""
            )

            self.performance_canvas.create_rectangle(
                hit_width, 0, width, 25,
                fill="#EF4444",
                outline=""
            )

        # Update activity log
        self.output.delete("1.0", tk.END)

        for message in self.activity_log[-20:]:

            self.output.insert(
                tk.END,
                message + "\n"
            )

        self.output.see(tk.END)