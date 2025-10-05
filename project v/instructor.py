import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import pandas as pd
from data.Databaseoperations import DataOperationsORM


class Instructor(ctk.CTk):
    data = DataOperationsORM()

    def __init__(self, id):
        self.ID = id
        super().__init__()
        self.title = "Instructor page"
        self.geometry("1024x720")
        self.configure(padx=50)
        self.fon = ctk.CTkFont(weight="bold", size=30)
        self.head = ctk.CTkLabel(
            self, text="Instructor Management", font=self.fon, justify="center"
        )
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=5)
        self.rowconfigure(3, weight=5)
        self.head.grid(column=0, row=0, sticky="ns")
        self.student_file_button = ctk.CTkButton(
            self, text="Import Student file", command=self.load_file
        )
        self.quiz_file_button = ctk.CTkButton(
            self, text="Import Quiz file", command=self.load_quiz_file
        )
        self.quiz_file_button.grid(column=0, row=3, pady=20, sticky="wn")
        self.random_switch = ctk.CTkSwitch(self, text="random")
        self.random_switch.grid(column=0, row=3, pady=20, sticky="n")
        self.question_number_entry = ctk.CTkEntry(
            self, placeholder_text="Number of Questions"
        )
        self.question_number_entry.grid(column=0, row=3, pady=20, sticky="ne")
        self.save_button = ctk.CTkButton(self, text="Save", command=self.save_button)
        self.save_button.grid(column=0, row=3, pady=75, sticky="ne")
        self.student_file_button.grid(column=0, row=1, pady=10, sticky="wn")
        self.student_password = ctk.CTkEntry(self, placeholder_text="Student Password")
        self.student_password.grid(column=0, row=1, pady=10, sticky="")
        self.frame = ctk.CTkFrame(self)
        self.frame.grid(column=0, row=2, sticky="nsew")
        self.style = ttk.Style(self.frame)
        self.frame.tk.call("source", "forest-dark.tcl")
        self.style.theme_use("forest-dark")
        self.style.configure("Treeview", padding=[1, 15])
        self.scrollv = ttk.Scrollbar(self.frame)
        self.scrollv.pack(side="right", fill="y")
        self.scrollh = ttk.Scrollbar(self.frame, orient="horizontal")
        self.scrollh.pack(side="bottom", fill="x")
        self.tree = ttk.Treeview(
            self.frame,
            show="headings",
            xscrollcommand=self.scrollh.set,
            yscrollcommand=self.scrollv.set,
        )
        self.tree.pack(fill="both", expand=True)
        try:
            file_path = str(self.data.return_student_file("student_file", self.ID))
            if file_path.endswith(".csv"):
                df = pd.read_csv(file_path)
            else:
                df = pd.read_excel(file_path)
            self.display_data(df)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read file\n{e}")

    def save_button(self):
        if self.question_number_entry.get().isdigit():
            self.data.get_random_qnumber(
                self.ID, self.random_switch.get(), self.question_number_entry.get()
            )
        else:
            messagebox.showinfo("", "number of question have to be filled")
            return

        if self.student_password.get() != "":
            self.data.get_student_password(self.ID, self.student_password.get())
        else:
            messagebox.showerror("", "Student password has to be filled")
            return
        messagebox.showinfo("", "Changes saved successfully")
        self.question_number_entry.delete(0, tk.END)
        self.student_password.delete(0, tk.END)

    def display_data(self, df):
        for i in self.tree.get_children():
            self.tree.delete(i)

        self.tree["columns"] = list(df.columns)
        self.tree["show"] = "headings"

        for column in self.tree["columns"]:
            self.tree.heading(column, text=column, anchor="center")
            self.tree.column(column, anchor="center")

        for index, row in df.iterrows():
            self.tree.insert("", "end", values=list(row))

    def load_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx")]
        )
        if not file_path:
            return
        try:
            if file_path.endswith(".csv"):
                df = pd.read_csv(file_path)
            else:
                df = pd.read_excel(file_path)
            df["grad"] = 0
            df["Entered"] = 0
            df.to_excel(file_path, index=False)
            self.data.get_student_file("student_file", self.ID, file_path)
            self.display_data(df)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read file\n{e}")
        else:
            messagebox.showinfo("", "Uploaded Successfully")

    def load_quiz_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx")]
        )
        if not file_path:
            return
        try:
            if file_path.endswith(".csv"):
                df = pd.read_csv(file_path)
            else:
                df = pd.read_excel(file_path)
            self.data.get_student_file("quiz_file", self.ID, file_path)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read file\n{e}")
        else:
            messagebox.showinfo("", "Uploaded Successfully")

