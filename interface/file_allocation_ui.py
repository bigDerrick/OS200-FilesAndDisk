import tkinter as tk
from tkinter import messagebox

from modules.file_allocation import FileAllocation


class FileAllocationUI:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)
        self.window.title("File Allocation Simulator")
        self.window.geometry("900x650")
        self.window.configure(bg="#121826")

        self.background = "#121826"
        self.card_background = "#1E293B"
        self.accent = "#3B82F6"
        self.text_color = "#F8FAFC"
        self.secondary_text = "#94A3B8"

        self.disk_size = 10
        self.allocation = FileAllocation(self.disk_size)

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
            text="FILE ALLOCATION SIMULATOR",
            font=("Arial", 22, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            main,
            text="Explore how files are allocated to disk blocks.",
            font=("Arial", 11),
            fg=self.secondary_text,
            bg=self.background
        ).pack(anchor="w", pady=(0, 25))

        input_frame = tk.Frame(
            main,
            bg=self.card_background,
            padx=20,
            pady=20
        )
        input_frame.pack(fill="x")

        tk.Label(
            input_frame,
            text="File Name",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=0, sticky="w", padx=10)

        self.filename_entry = tk.Entry(
            input_frame,
            font=("Arial", 11),
            width=20
        )
        self.filename_entry.grid(row=1, column=0, padx=10, pady=8)

        tk.Label(
            input_frame,
            text="File Size (Blocks)",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=1, sticky="w", padx=10)

        self.size_entry = tk.Entry(
            input_frame,
            font=("Arial", 11),
            width=15
        )
        self.size_entry.grid(row=1, column=1, padx=10, pady=8)

        tk.Label(
            input_frame,
            text="Allocation Method",
            fg=self.text_color,
            bg=self.card_background
        ).grid(row=0, column=2, sticky="w", padx=10)

        self.method_var = tk.StringVar(value="Contiguous")

        method_menu = tk.OptionMenu(
            input_frame,
            self.method_var,
            "Contiguous",
            "Linked",
            "Indexed"
        )
        method_menu.config(
            bg="#334155",
            fg=self.text_color,
            relief="flat",
            highlightthickness=0
        )
        method_menu.grid(row=1, column=2, padx=10, pady=8)

        tk.Button(
            input_frame,
            text="ALLOCATE FILE",
            bg=self.accent,
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.allocate_file
        ).grid(row=1, column=3, padx=10)

        # Disk display
        tk.Label(
            main,
            text="DISK BLOCKS",
            font=("Arial", 13, "bold"),
            fg=self.text_color,
            bg=self.background
        ).pack(anchor="w", pady=(25, 10))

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

        self.display_disk()

    def allocate_file(self):

        filename = self.filename_entry.get().strip()
        size_text = self.size_entry.get().strip()
        method = self.method_var.get()

        if not filename or not size_text:
            messagebox.showwarning(
                "Missing Information",
                "Enter both the filename and file size."
            )
            return

        try:
            size = int(size_text)
            if size <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Size",
                "File size must be a positive whole number."
            )
            return

        try:
            if method == "Contiguous":
                result = self.allocation.contiguous_allocation(
                    filename, size
                )

            elif method == "Linked":
                result = self.allocation.linked_allocation(
                    filename, size
                )

            else:
                result = self.allocation.indexed_allocation(
                    filename, size
                )

            if result is False:
                messagebox.showerror(
                    "Allocation Failed",
                    "There is not enough suitable disk space."
                )
                return

            messagebox.showinfo(
                "Success",
                f"{filename} allocated successfully."
            )

            self.display_disk()

            self.filename_entry.delete(0, tk.END)
            self.size_entry.delete(0, tk.END)

        except Exception as error:
            messagebox.showerror(
                "Allocation Error",
                str(error)
            )

    def display_disk(self):

        self.output.delete("1.0", tk.END)

        self.output.insert(
            tk.END,
            f"DISK SIZE: {self.disk_size} BLOCKS\n\n"
        )

        for index, block in enumerate(self.allocation.disk):

            if block is None:
                description = "Empty"

            elif isinstance(block, dict):
                description = str(block)

            else:
                description = str(block)

            self.output.insert(
                tk.END,
                f"Block {index:<3} | {description}\n"
            )