import customtkinter as ctk
from tkinter import messagebox
from login_strategy import (
    AdminLoginStrategy,
    InstructorLoginStrategy,
    StudentLoginStrategy,
    LoginStrategy,
    LoginContext
)
from admin import Admin


class Login(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title = "Login page"
        self.geometry("1024x720")
        self.configure(padx=50, pady=20)
        self.grid_columnconfigure(0, weight=2)
        self.grid_columnconfigure(1, weight=3)
        self.grid_columnconfigure(2, weight=2)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=1)

        self.current_value = "Admin"
        self.context = LoginContext(AdminLoginStrategy())

        self.setup_ui()

    def setup_ui(self):
        self.switch = ctk.CTkSwitch(self, text="Mode", command=self.switch_button)
        self.switch.grid(row=0, column=0, sticky="nw", padx=10, pady=5)

        self.fon = ctk.CTkFont(weight="bold", size=30)
        self.head = ctk.CTkLabel(
            self, text="Admin Management", font=self.fon, justify="center"
        )
        self.head.grid(row=0, column=1, padx=10, pady=5)

        self.headmember = ctk.CTkSegmentedButton(
            self,
            values=["Admin", "Instructor", "Student"],
            height=30,
            width=40,
            command=self.segment_button,
        )
        self.headmember.set("Admin")
        self.headmember.grid(row=0, column=2, sticky="ne")

        self.loginframe = ctk.CTkFrame(self, corner_radius=10)
        self.loginframe.grid_columnconfigure(0, weight=1)
        self.loginframe.grid_rowconfigure(0, weight=1)
        self.loginframe.grid_rowconfigure(1, weight=1)
        self.loginframe.grid_rowconfigure(2, weight=1)
        self.loginframe.grid_rowconfigure(3, weight=1)
        self.loginframe.grid_rowconfigure(4, weight=7)

        self.loginframe.grid(row=1, column=1, padx=10, pady=5, sticky="nsew")

        self.loginlabel = ctk.CTkLabel(self.loginframe, text="Login", font=self.fon)
        self.loginlabel.grid(row=0, column=0, sticky="ew")

        self.loginusername = ctk.CTkEntry(
            self.loginframe, placeholder_text="User Name", height=40, width=270
        )
        self.loginusername.grid(row=1, column=0, padx=10, pady=5)

        self.loginpassword = ctk.CTkEntry(
            self.loginframe, placeholder_text="Password", height=40, width=270
        )
        self.loginpassword.grid(row=2, column=0, padx=10, pady=5)

        self.student_password = None

        self.loginbutton = ctk.CTkButton(
            self.loginframe,
            text="Login",
            font=("Arial", 20, "bold"),
            width=135,
            height=40,
            command=self.login_button,
        )
        self.loginbutton.grid(row=3, column=0, padx=10, pady=5)

    def segment_button(self, value):
        self.current_value = value
        self.head.configure(text=f"{value} Management")

        # Adjust fields for Student role
        if value == "Student":
            self.context.set_strategy(StudentLoginStrategy())

            # Modify existing fields for the Student role
            self.loginusername.configure(placeholder_text="Instructor Name")
            self.loginpassword.configure(placeholder_text="Student ID")

            # Add a new entry for the student password
            if not self.student_password:
                self.student_password = ctk.CTkEntry(
                    self.loginframe,
                    placeholder_text="Student Password",
                    height=40,
                    width=270,
                )
                self.student_password.grid(row=3, column=0, padx=10, pady=5)

            # Move login button down
            self.loginbutton.grid(row=4, column=0, padx=10, pady=5)

        else:
            # Revert the changes for other roles
            self.context.set_strategy(
                AdminLoginStrategy() if value == "Admin" else InstructorLoginStrategy()
            )
            self.loginusername.configure(placeholder_text="User Name")
            self.loginpassword.configure(placeholder_text="Password")

            if self.student_password:
                self.student_password.grid_forget()
                self.student_password = None

            # Move login button back up
            self.loginbutton.grid(row=3, column=0, padx=10, pady=5)

    def login_button(self):
        username = self.loginusername.get()
        password = self.loginpassword.get()

        try:
            if self.current_value == "Student":
                additional_info = (
                    self.student_password.get() if self.student_password else None
                )
                new_window = self.context.login(username, password, additional_info)
            else:
                new_window = self.context.login(username, password)

            self.destroy()
            new_window.mainloop()

        except ValueError as e:
            messagebox.showerror("", str(e))

    def switch_button(self):
        if self.switch.get():
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")
