import tkinter as tk

from interface.file_allocation_ui import FileAllocationUI
from interface.disk_scheduling_ui import DiskSchedulingUI
from interface.buffering_caching_ui import BufferingCachingUI


class Dashboard:

    def __init__(self, root):
        self.root = root

        # Window configuration
        self.root.title("OS200 - Files and Disk Simulator")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)
        self.root.configure(bg="#121826")

        # Colour scheme
        self.background = "#121826"
        self.card_background = "#1E293B"
        self.accent = "#3B82F6"
        self.text_color = "#F8FAFC"
        self.secondary_text = "#94A3B8"

        # Main container
        main = tk.Frame(
            self.root,
            bg=self.background,
            padx=35,
            pady=25
        )
        main.pack(fill="both", expand=True)

        # Header
        header = tk.Frame(main, bg=self.background)
        header.pack(fill="x", pady=(10, 35))

        tk.Label(
            header,
            text="OS200",
            font=("Arial", 13, "bold"),
            fg=self.accent,
            bg=self.background
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Files and Disk Simulator",
            font=("Arial", 27, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w", pady=(8, 5))

        tk.Label(
            header,
            text="Operating Systems Concept Simulator",
            font=("Arial", 12),
            fg=self.secondary_text,
            bg=self.background
        ).pack(anchor="w")

        # Section heading
        tk.Label(
            main,
            text="SIMULATION MODULES",
            font=("Arial", 11, "bold"),
            fg=self.secondary_text,
            bg=self.background
        ).pack(anchor="w", pady=(0, 15))

        # Module cards
        cards_frame = tk.Frame(main, bg=self.background)
        cards_frame.pack(fill="both", expand=True)

        for column in range(3):
            cards_frame.grid_columnconfigure(column, weight=1)

        # File Allocation
        self.create_card(
            cards_frame,
            0,
            "01",
            "File Allocation",
            "Explore how files are stored and organised on disk.",
            "Contiguous | Linked | Indexed",
            self.open_file_allocation
        )

        # Disk Scheduling
        self.create_card(
            cards_frame,
            1,
            "02",
            "Disk Scheduling",
            "Explore how disk requests are arranged and processed.",
            "FCFS | SSTF | SCAN | C-SCAN | LOOK",
            self.open_disk_scheduling
        )

        # Buffering and Caching
        self.create_card(
            cards_frame,
            2,
            "03",
            "Buffering & Caching",
            "Explore temporary storage and faster data retrieval.",
            "Buffer | Cache | Performance",
            self.open_buffering_caching
        )

        # Footer
        footer = tk.Frame(main, bg=self.background)
        footer.pack(fill="x", pady=(20, 0))

        tk.Button(
            footer,
            text="EXIT APPLICATION",
            font=("Arial", 10, "bold"),
            bg="#334155",
            fg=self.text_color,
            activebackground="#475569",
            activeforeground=self.text_color,
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.root.destroy
        ).pack(side="right")

        # Status bar
        self.status = tk.Label(
            self.root,
            text="  System Ready",
            font=("Arial", 9),
            bg="#0B1120",
            fg="#22C55E",
            anchor="w",
            padx=15,
            pady=10
        )
        self.status.pack(side="bottom", fill="x")

    # Create module cards
    def create_card(
        self, parent, column, number,
        title, description, features, command
    ):

        card = tk.Frame(
            parent,
            bg=self.card_background,
            padx=18,
            pady=22
        )

        card.grid(
            row=0,
            column=column,
            padx=8,
            pady=5,
            sticky="nsew"
        )

        tk.Label(
            card,
            text=number,
            font=("Arial", 22, "bold"),
            fg=self.accent,
            bg=self.card_background
        ).pack(anchor="w", pady=(0, 20))

        tk.Label(
            card,
            text=title,
            font=("Arial", 16, "bold"),
            fg=self.text_color,
            bg=self.card_background,
            wraplength=230
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(
            card,
            text=description,
            font=("Arial", 10),
            fg=self.secondary_text,
            bg=self.card_background,
            wraplength=230,
            justify="left"
        ).pack(anchor="w", pady=(0, 20))

        tk.Label(
            card,
            text=features,
            font=("Arial", 9),
            fg="#60A5FA",
            bg=self.card_background,
            wraplength=230,
            justify="left"
        ).pack(anchor="w", pady=(0, 25))

        tk.Button(
            card,
            text="OPEN MODULE  →",
            font=("Arial", 10, "bold"),
            bg=self.accent,
            fg="white",
            activebackground="#2563EB",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=12,
            cursor="hand2",
            command=command
        ).pack(fill="x")

    # Open File Allocation
    def open_file_allocation(self):
        FileAllocationUI(self.root)
        self.status.config(
            text="  File Allocation module opened"
        )

    # Open Disk Scheduling
    def open_disk_scheduling(self):
        DiskSchedulingUI(self.root)
        self.status.config(
            text="  Disk Scheduling module opened"
        )

    # Open Buffering and Caching
    def open_buffering_caching(self):
        BufferingCachingUI(self.root)
        self.status.config(
            text="  Buffering and Caching module opened"
        )