import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
from data.Databaseoperations import DataOperationsORM


class Admin(ctk.CTk):
    data = DataOperationsORM()
    datad, column = data.read("Admin")

    def __init__(self):
        super().__init__()
        self.current_value = "Admin"
        self.title = "Admin Management"
        self.geometry("1000x720")
        self.configure(pady=20)
        self.maxsize(width=1000, height=720)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=3)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=20)
        self.grid_rowconfigure(2, weight=1)
        self.fon = ctk.CTkFont(weight="bold", size=30)
        self.select = ctk.CTkSegmentedButton(
            self,
            values=["Admin", "Instructor"],
            height=30,
            width=40,
            command=self.segment_value,
        )
        self.select.set("Admin")
        self.select.grid(row=0, column=0, sticky="we")
        self.head = ctk.CTkLabel(self, text="Admins", font=self.fon)
        self.head.grid(row=0, column=1)
        self.fram = ctk.CTkFrame(self, corner_radius=30)
        self.fram.grid(row=1, column=0, sticky="nswe")
        self.fram.columnconfigure(0, weight=1)
        self.fram.columnconfigure(1, weight=1)
        self.fram.grid_rowconfigure(0, weight=1)
        self.fram.grid_rowconfigure(1, weight=1)
        self.fram.grid_rowconfigure(2, weight=1)
        self.fram.grid_rowconfigure(3, weight=1)
        self.fram.grid_rowconfigure(4, weight=1)
        self.fram.grid_rowconfigure(5, weight=1)
        self.fram.grid_rowconfigure(6, weight=3)
        self.framt = ctk.CTkFrame(self)
        self.framt.grid(row=1, column=1, sticky="nswe", padx=20, columnspan=2)
        self.name = ctk.CTkEntry(self.fram, placeholder_text="name", height=50)
        self.name.grid(row=0, column=0, padx=20, sticky="we", columnspan=2)
        self.phone_number = ctk.CTkEntry(
            self.fram, placeholder_text="Phone_number", height=50
        )
        self.phone_number.grid(row=1, column=0, padx=20, sticky="ew", columnspan=2)

        self.user_name = ctk.CTkEntry(
            self.fram, placeholder_text="user name", height=50
        )
        self.user_name.grid(row=2, column=0, padx=20, sticky="ew", columnspan=2)

        self.password = ctk.CTkEntry(self.fram, placeholder_text="password", height=50)
        self.password.grid(row=3, column=0, padx=20, sticky="ew", columnspan=2)

        self.insert = ctk.CTkButton(
            self.fram,
            text="Insert",
            font=("Arial", 20, "bold"),
            height=50,
            command=self.insert,
        )
        self.insert.grid(row=4, column=0, padx=20, sticky="ew")

        self.update = ctk.CTkButton(
            self.fram,
            text="Update",
            font=("Arial", 20, "bold"),
            height=50,
            command=self.update_data,
        )
        self.update.grid(row=4, column=1, padx=20, sticky="ew")

        self.delete = ctk.CTkButton(
            self.fram,
            text="Delete",
            fg_color="red",
            font=("Arial", 20, "bold"),
            height=50,
            command=self.delete_date,
        )

        self.delete.grid(row=5, column=0, padx=50, sticky="ew", columnspan=2)
        self.style = ttk.Style(self.framt)
        self.framt.tk.call("source", "forest-dark.tcl")
        self.style.theme_use("forest-dark")
        self.style.configure("Treeview", padding=[1, 15])
        self.scrollv = ttk.Scrollbar(self.framt)
        self.scrollv.pack(side="right", fill="y")
        self.scrollh = ttk.Scrollbar(self.framt, orient="horizontal")
        self.scrollh.pack(side="bottom", fill="x")

        self.table = ttk.Treeview(
            self.framt,
            show="headings",
            xscrollcommand=self.scrollh.set,
            yscrollcommand=self.scrollv.set,
            columns=self.column,
            height=30,
        )
        self.table.pack(fill="both", expand=True)
        self.scrollv.config(command=self.table.yview)
        self.scrollh.config(command=self.table.xview_scroll)
        self.refresh("Admin")

    def segment_value(self, value):
        self.current_value = value
        self.head.configure(text=value)
        self.datad, self.columsed = self.data.read(self.current_value)
        self.table.configure(columns=self.columsed)
        self.refresh(self.current_value)

    def refresh(self, table):
        for data in self.table.get_children():
            self.table.delete(data)
        data, columns = self.data.read(table)
        for col in columns:
            if col == "ID" or col == "name":
                self.table.column("ID", width=50)
                self.table.column("name", width=100)
            self.table.heading(col, text=col)
            self.table.column(col, anchor="center", stretch=True)
        for row in data:
            row = tuple(row)
            self.table.insert("", tk.END, values=row)

    def update_data(self):
        if (
            self.name.get() == ""
            or self.phone_number.get() == ""
            or self.password.get() == ""
            or self.user_name.get() == ""
        ):
            messagebox.showerror("", "All entries must be fill")
            return
        if len(self.password.get()) < 8:
            messagebox.showerror("", "password length must be eight or more")
            return
        if len(self.phone_number.get()) != 9 or not (self.phone_number.get().isdigit()):
            messagebox.showerror(
                "", "phone number length must be 9 and all have to be numbers"
            )
            return
        selecteditem = self.table.selection()[0]
        selectedID = self.table.item(selecteditem)["values"][0]
        self.data.update(
            self.current_value,
            int(selectedID),
            self.name.get(),
            self.phone_number.get(),
            self.password.get(),
            self.user_name.get(),
        )
        self.refresh(self.current_value)
        messagebox.showinfo("", "Updated Successfully")
        self.name.delete(0, ctk.END)
        self.phone_number.delete(0, ctk.END)
        self.password.delete(0, ctk.END)
        self.user_name.delete(0, ctk.END)

    def delete_date(self):
        selecteditem = self.table.selection()[0]
        selectedID = self.table.item(selecteditem)["values"][0]
        self.data.delete(self.current_value, selectedID)
        self.refresh(self.current_value)
        messagebox.showinfo("", "Deleted Successfully")

    def insert(self):
        if (
            self.name.get() == ""
            or self.phone_number.get() == ""
            or self.password.get() == ""
            or self.user_name.get() == ""
        ):
            messagebox.showerror("", "All entries must be fill")
            return
        if len(self.password.get()) < 8:
            messagebox.showerror("", "password length must be eight or more")
            return
        if len(self.phone_number.get()) != 9 or not (self.phone_number.get().isdigit()):
            messagebox.showerror(
                "", "phone number length must be 9 and all have to be numbers"
            )
            return
        values = self.data.add(
            self.current_value,
            self.name.get(),
            self.phone_number.get(),
            self.password.get(),
            self.user_name.get(),
        )
        self.table.insert("", tk.END, values=values)
        self.refresh(self.current_value)
        messagebox.showinfo("", "Inserted Successfully")
        self.name.delete(0, ctk.END)
        self.phone_number.delete(0, ctk.END)
        self.password.delete(0, ctk.END)
        self.user_name.delete(0, ctk.END)
