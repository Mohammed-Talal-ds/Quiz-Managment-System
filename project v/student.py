import customtkinter as ctk
from tkinter import messagebox
import pandas as pd
import requests
from data.Databaseoperations import DataOperationsORM

class Student(ctk.CTk):
    data = DataOperationsORM()

    def __init__(self, instructor_info, student_id, student_file):
        # self.student_entered()
        self.instructor_info = instructor_info
        self.instructor_name = instructor_info[1]
        self.question_number = instructor_info[8]
        self.quiz_file = instructor_info[7]
        self.is_random = instructor_info[9]
        self.file_path = instructor_info[6]
        self.student_id = student_id
        self.student_file = student_file
        self.current_question_index = 0
        self.correct_answers = 0
        self.wrong_answers = 0
        super().__init__()
        self.quiz_data = self.get_api_data()
        self.student_entered()
        self.user_answers = [None] * len(self.quiz_data["questions"])
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.title = "Student page"
        self.geometry("1024x720")
        self.fon = ctk.CTkFont(weight="bold", size=15)
        self.Instructor_name_label = ctk.CTkLabel(
            self, text=f"Instructor:{self.instructor_name}", padx=20, font=self.fon
        )
        self.Instructor_name_label.grid(row=0, column=0, sticky="w", padx=10, pady=20)
        self.student_info = self.get_student_info()
        self.student_name = self.student_info[2]
        self.student_name_label = ctk.CTkLabel(
            self, text=f"Student:{self.student_name}", font=self.fon
        )
        self.student_name_label.grid(row=0, column=1, sticky="")
        self.answered_number_label = ctk.CTkLabel(self, text="1", font=self.fon)
        self.answered_number_label.grid(row=0, column=2, sticky="e", padx=45, pady=20)
        self.question_number_label = ctk.CTkLabel(
            self, text=f"/{self.question_number}", font=self.fon
        )
        self.question_number_label.grid(row=0, column=2, sticky="e", padx=10, pady=20)
        self.question_label = ctk.CTkLabel(self, text="Question1", font=("Arial", 16))
        self.question_label.grid(row=1, column=1, sticky="")
        self.radio_var = ctk.IntVar(value=-1)  # For tracking the selected radio button
        self.radio_buttons = []
        for i in range(3):
            rb = ctk.CTkRadioButton(self, text="", variable=self.radio_var, value=i)
            rb.grid(row=i + 2, column=0, padx=20,pady=10, sticky="w")
            self.radio_buttons.append(rb)
        self.back_button = ctk.CTkButton(self, text="Back", command=self.prev_question)
        self.back_button.grid(row=6, column=0, padx=10, sticky="w")
        self.next_button = ctk.CTkButton(self, text="Next", command=self.next_question)
        self.next_button.grid(row=6, column=2, padx=10, sticky="e")
        self.quiz_data = self.get_api_data()
        self.done_button = ctk.CTkButton(self, text="Done",fg_color='red', command=self.show_result)
        self.display_question()

    def get_student_info(self):
        student_info = self.student_file[self.student_file["ID"] == self.student_id]
        return student_info.values.tolist()[0]

    def get_api_data(self):
        url = "http://127.0.0.1:5000"
        files = {"file": open(self.quiz_file, "rb")}

        data = {"number": self.question_number, "is_random": self.is_random}
        response = requests.post(url, files=files, data=data)
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 400:
            messagebox.showerror("", f"{response.json().get('error')}")
        elif response.status_code == 500:
            messagebox.showerror("", f"{response.json().get('error')}")

    def display_question(self):
        self.answered_number_label.configure(text=f"{self.current_question_index+1}")
        self.question_label.configure(
            text=self.quiz_data["questions"][self.current_question_index]
        )
        choices = self.quiz_data["choices"][self.current_question_index]

        for i, choice in enumerate(choices):
            self.radio_buttons[i].configure(text=choice)

        if self.user_answers[self.current_question_index] in choices:
            selected_index = choices.index(
                self.user_answers[self.current_question_index]
            )
            self.radio_var.set(selected_index)
        else:
            self.radio_var.set(-1)

    def save_answer(self):
        self.selected_choice_index = self.radio_var.get()
        if self.selected_choice_index != -1:
            self.user_answers[self.current_question_index] = self.quiz_data["choices"][
                self.current_question_index
            ][self.selected_choice_index]

    def prev_question(self):
        self.save_answer()
        if self.current_question_index > 0:
            self.answered_number_label.configure(
                text=f"{self.current_question_index-1}"
            )
            self.current_question_index -= 1
            self.done_button.grid_forget()
            self.display_question()

    def next_question(self):
        self.save_answer()
        if self.current_question_index < len(self.quiz_data["questions"]) - 1:
            self.answered_number_label.configure(
                text=f"{self.current_question_index+1}"
            )
            self.current_question_index += 1
            self.display_question()
        if self.current_question_index == len(self.quiz_data["questions"]) - 1:
            self.done_button.grid(row=6, column=1, sticky="")
            self.display_question()
    def show_result(self):
        self.save_answer()
        self.correct_answers = sum(
            [
                1
                for i in range(len(self.quiz_data["answers"]))
                if self.quiz_data["answers"][i] == self.user_answers[i]
            ]
        )
        self.wrong_answers = len(self.quiz_data["answers"]) - self.correct_answers
        # self.result_label.config(
        #     text=f"Correct Answers: {self.correct_answer} / {len(self.quiz_data['questions'])}"
        # )
        for widget in self.winfo_children():
            widget.grid_forget()
        self.fram = ctk.CTkFrame(self, corner_radius=10)
        self.student_label = ctk.CTkLabel(self.fram,text=f"Student Name:{self.student_name}", font=("Arial", 16,"bold"))
        self.fram.grid(row=0, column=1, pady=50,padx=20, sticky="nsew")
        self.student_label.grid(row=0, column=0, sticky="",pady=7)
        self.correct_answer_label = ctk.CTkLabel(self.fram,text=f"Correct Answer:{self.correct_answers}", font=("Arial", 16,"bold"), text_color="green")
        self.correct_answer_label.grid(row=1, column=0, sticky="",pady=7)
        self.wrong_answer_label = ctk.CTkLabel(
            self.fram,
            text=f"Wrong Answer:{self.wrong_answers}",
            font=("Arial", 16, "bold"),
            text_color="red"
        )
        self.wrong_answer_label.grid(row=2, column=0, sticky="",pady=7)
        self.grad = ctk.CTkLabel(self.fram,text=f"Your grade:{self.correct_answers}/{len(self.quiz_data["answers"])}",font=("Arial", 16,"bold"))
        self.grad.grid(row=3, column=0, sticky="",pady=7)
        # self.exit_button = ctk.CTkButton(self.fram,text=f"Exit" , fg_color="red", command=self.destroy)
        # self.exit_button.grid(row=4, column=1,sticky="", pady=7)
        self.regist_grade()


    def regist_grade(self):
        df = pd.read_excel(self.file_path)
        df["ID"] = df["ID"].apply(
                        lambda x: str(int(x)) if pd.notna(x) else ""
                    )
        df.loc[df['ID'] == self.student_id, 'grad'] = self.correct_answers
        df.to_excel(self.file_path, index=False)

    def student_entered(self):
        df = pd.read_excel(self.file_path)
        df["ID"] = df["ID"].apply(
                        lambda x: str(int(x)) if pd.notna(x) else ""
                    )
        df.loc[df['ID'] == self.student_id, 'Entered'] = 1
        df.to_excel(self.file_path, index=False)