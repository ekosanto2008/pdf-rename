#!/usr/bin/env python3
"""Tkinter GUI wrapper for rename_pdfs.py

Starts a simple GUI to build command-line options and run the existing script.
"""
import os
import sys
import threading
import subprocess
import shlex
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox

SCRIPT_PATH = os.path.join(os.path.dirname(__file__), "rename_pdfs.py")

class App:
    def __init__(self, root):
        self.root = root
        root.title("PDF Rename GUI")

        frm = tk.Frame(root)
        frm.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Dir selector
        tk.Label(frm, text="Directory:").grid(row=0, column=0, sticky=tk.W)
        self.dir_var = tk.StringVar()
        tk.Entry(frm, textvariable=self.dir_var, width=50).grid(row=0, column=1, sticky=tk.W)
        tk.Button(frm, text="Browse", command=self.browse).grid(row=0, column=2, sticky=tk.W)

        # Prefix / suffix
        tk.Label(frm, text="Prefix:").grid(row=1, column=0, sticky=tk.W)
        self.prefix_var = tk.StringVar()
        tk.Entry(frm, textvariable=self.prefix_var).grid(row=1, column=1, sticky=tk.W)

        tk.Label(frm, text="Suffix:").grid(row=2, column=0, sticky=tk.W)
        self.suffix_var = tk.StringVar()
        tk.Entry(frm, textvariable=self.suffix_var).grid(row=2, column=1, sticky=tk.W)

        # Replace
        tk.Label(frm, text="Replace (old -> new):").grid(row=3, column=0, sticky=tk.W)
        self.replace_old = tk.StringVar()
        self.replace_new = tk.StringVar()
        tk.Entry(frm, textvariable=self.replace_old, width=20).grid(row=3, column=1, sticky=tk.W)
        tk.Entry(frm, textvariable=self.replace_new, width=20).grid(row=3, column=2, sticky=tk.W)

        # Enumerate
        tk.Label(frm, text="Enumerate (start, padding):").grid(row=4, column=0, sticky=tk.W)
        self.enum_start = tk.StringVar()
        self.enum_pad = tk.StringVar()
        tk.Entry(frm, textvariable=self.enum_start, width=10).grid(row=4, column=1, sticky=tk.W)
        tk.Entry(frm, textvariable=self.enum_pad, width=10).grid(row=4, column=2, sticky=tk.W)

        # Options
        self.recursive_var = tk.BooleanVar()
        self.yes_var = tk.BooleanVar()
        self.name_from_pdf_var = tk.BooleanVar()
        self.name_regex_var = tk.StringVar(value=r"Nama[:\s]+(.+)|Name[:\s]+(.+)|Peserta[:\s]+(.+)")
        tk.Checkbutton(frm, text="Recursive", variable=self.recursive_var).grid(row=5, column=0, sticky=tk.W)
        tk.Checkbutton(frm, text="Auto yes (no confirm)", variable=self.yes_var).grid(row=5, column=2, sticky=tk.W)
        tk.Checkbutton(frm, text="Name from PDF", variable=self.name_from_pdf_var).grid(row=6, column=0, sticky=tk.W)
        tk.Label(frm, text="Name regex:").grid(row=6, column=1, sticky=tk.W)
        tk.Entry(frm, textvariable=self.name_regex_var).grid(row=6, column=2, sticky=tk.W)

        # Run button
        tk.Button(frm, text="Run", command=self.on_run, width=12).grid(row=7, column=0, pady=8)
        tk.Button(frm, text="Clear Output", command=self.clear_output).grid(row=7, column=1)

        # Output
        self.output = scrolledtext.ScrolledText(frm, height=15)
        self.output.grid(row=8, column=0, columnspan=3, pady=(5,0), sticky=tk.NSEW)

        for i in range(3):
            frm.grid_columnconfigure(i, weight=1)
        frm.grid_rowconfigure(7, weight=1)

    def browse(self):
        d = filedialog.askdirectory()
        if d:
            self.dir_var.set(d)

    def build_command(self):
        if not os.path.exists(SCRIPT_PATH):
            messagebox.showerror("Error", f"rename_pdfs.py not found at {SCRIPT_PATH}")
            return None
        cmd = [sys.executable, SCRIPT_PATH, "--dir", self.dir_var.get()]
        if self.prefix_var.get():
            cmd += ["--prefix", self.prefix_var.get()]
        if self.suffix_var.get():
            cmd += ["--suffix", self.suffix_var.get()]
        if self.replace_old.get():
            cmd += ["--replace", self.replace_old.get(), self.replace_new.get()]
        if self.enum_start.get() and self.enum_pad.get():
            cmd += ["--enumerate", self.enum_start.get(), self.enum_pad.get()]
        if self.recursive_var.get():
            cmd += ["--recursive"]
        if self.yes_var.get():
            cmd += ["--yes"]
        if self.name_from_pdf_var.get():
            cmd += ["--name-from-pdf"]
            if self.name_regex_var.get():
                cmd += ["--name-regex", self.name_regex_var.get()]
        return cmd

    def on_run(self):
        cmd = self.build_command()
        if not cmd:
            return
        self.output.insert(tk.END, f"Running: {' '.join(shlex.quote(c) for c in cmd)}\n")
        self.output.see(tk.END)
        thread = threading.Thread(target=self.run_subprocess, args=(cmd,), daemon=True)
        thread.start()

    def run_subprocess(self, cmd):
        try:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
            for line in proc.stdout:
                self.output.insert(tk.END, line)
                self.output.see(tk.END)
            proc.wait()
            self.output.insert(tk.END, f"\nProcess exited with {proc.returncode}\n")
            self.output.see(tk.END)
        except Exception as e:
            self.output.insert(tk.END, f"Error running command: {e}\n")
            self.output.see(tk.END)

    def clear_output(self):
        self.output.delete('1.0', tk.END)


def main():
    root = tk.Tk()
    app = App(root)
    root.mainloop()


if __name__ == '__main__':
    main()
