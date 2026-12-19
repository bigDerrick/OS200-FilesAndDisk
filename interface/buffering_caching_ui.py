import tkinter as tk
from tkinter import messagebox

from modules.buffering_caching import BufferingCaching


class BufferingCachingUI:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)
        self.window.title("Buffering and Caching Simulator")
        self.window.geometry("1000x700")
        self.window.configure(bg="#121826")

        self.background = "#121826"
        self.card_background = "#1E293B"
        self.accent = "#3B82F6"
        self.text_color = "#F8FAFC"
        self.secondary_text = "#94A3B8"

        self.simulator = BufferingCaching()

        self.create_interface()

    def create_interface(self):

        main = tk.Frame(
            self.window,
            bg=self.background,
            padx=30,
            pady=25
        )
        main.pack(fill="both", expand=True)

        # Heading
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
        ).pack(anchor="w", pady=(5, 25))

        # Buffer section
        buffer_frame = tk.LabelFrame(
            main,
            text="BUFFER MANAGEMENT",
            font=("Arial", 12, "bold"),
            fg=self.text_color,
            bg=self.card_background,
            padx=15,
            pady=15
        )
        buffer_frame.pack(fill="x", pady=(0, 15))

        self.buffer_entry = tk.Entry(
            buffer_frame,
            font=("Arial", 11),
            width=30
        )
        self.buffer_entry.grid(
            row=0, column=0, padx=10, pady=10
        )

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

        # Cache section
        cache_frame = tk.LabelFrame(
            main,
            text="CACHE MANAGEMENT",
            font=("Arial", 12, "bold"),
            fg=self.text_color,
            bg=self.card_background,
            padx=15,
            pady=15
        )
        cache_frame.pack(fill="x", pady=(0, 15))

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
        self.key_entry.grid(
            row=1, column=0, padx=10, pady=8
        )

        self.data_entry = tk.Entry(
            cache_frame,
            font=("Arial", 11),
            width=18
        )
        self.data_entry.grid(
            row=1, column=1, padx=10, pady=8
        )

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

        # Statistics
        stats_frame = tk.Frame(
            main,
            bg=self.card_background,
            padx=15,
            pady=15
        )
        stats_frame.pack(fill="x", pady=(0, 15))

        tk.Label(
            stats_frame,
            text="CACHE PERFORMANCE",
            font=("Arial", 12, "bold"),
            fg=self.text_color,
            bg=self.card_background
        ).pack(anchor="w")

        self.stats_label = tk.Label(
            stats_frame,
            text="Hits: 0    Misses: 0    Hit Ratio: 0%    Miss Ratio: 0%",
            font=("Arial", 11),
            fg="#60A5FA",
            bg=self.card_background
        )
        self.stats_label.pack(anchor="w", pady=(10, 0))

        # Output
        tk.Label(
            main,
            text="SIMULATION OUTPUT",
            font=("Arial", 13, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w", pady=(10, 8))

        self.output = tk.Text(
            main,
            height=12,
            bg=self.card_background,
            fg=self.text_color,
            font=("Consolas", 11),
            relief="flat",
            padx=15,
            pady=15
        )
        self.output.pack(fill="both", expand=True)

        self.refresh_display()

    # Add data to buffer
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

        self.show_message(result)

    # Process buffer
    def process_buffer(self):

        result = self.simulator.process_buffer()

        self.show_message(result)

    # Store data in cache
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

        self.show_message(result)

    # Access cache
    def access_cache(self):

        key = self.key_entry.get().strip()

        if not key:
            messagebox.showwarning(
                "Missing Key",
                "Enter a cache key to access."
            )
            return

        result = self.simulator.access_cache(key)

        self.show_message(result)

    # Display messages
    def show_message(self, message):

        self.output.insert(tk.END, message + "\n")

        self.refresh_display()

    # Refresh output and statistics
    def refresh_display(self):

        self.output.delete("1.0", tk.END)

        self.output.insert(
            tk.END,
            "BUFFER CONTENTS\n"
        )

        self.output.insert(
            tk.END,
            str(self.simulator.buffer) + "\n\n"
        )

        self.output.insert(
            tk.END,
            "CACHE CONTENTS\n"
        )

        for key, value in self.simulator.cache.items():
            self.output.insert(
                tk.END,
                f"{key}: {value}\n"
            )

        self.output.insert(
            tk.END,
            "\n"
        )

        self.stats_label.config(
            text=(
                f"Hits: {self.simulator.cache_hits}    "
                f"Misses: {self.simulator.cache_misses}    "
                f"Hit Ratio: {self.simulator.hit_ratio() * 100:.1f}%    "
                f"Miss Ratio: {self.simulator.miss_ratio() * 100:.1f}%"
            )
        )