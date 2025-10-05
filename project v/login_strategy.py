from abc import ABC, abstractmethod
import pandas as pd
from admin import Admin
from instructor import Instructor
from student import Student
from data.Databaseoperations import DataOperationsORM

data = DataOperationsORM()


class LoginStrategy(ABC):
    @abstractmethod
    def login(self, username, password, additional_info=None):
        raise NotImplementedError


class AdminLoginStrategy(LoginStrategy):
    def login(self, username, password, additional_info=None):
        check, columns = data.read("Admin")
        for c in check:
            if username == c.user_name and password == c.password:
                return Admin()
        raise ValueError("Incorrect Admin login data")


class InstructorLoginStrategy(LoginStrategy):
    def login(self, username, password, additional_info=None):
        rows, cols = data.read("Instructor")
        for row in rows:
            row = tuple(row)
            if username == row[5] and password == row[3]:
                return Instructor(row[0])  # Assuming row[0] is the Instructor ID
        raise ValueError("Incorrect Instructor login data")


class StudentLoginStrategy(LoginStrategy):
    def login(
        self, instructor_name, student_id, student_password, additional_info=None
    ):
        rows, cols = data.read("Instructor")
        for row in rows:
            row = tuple(row)
            if instructor_name == row[1]:  # Check for Instructor Name
                student_file = pd.read_excel(row[6])
                student_file["ID"] = student_file["ID"].apply(
                    lambda x: str(int(x)) if pd.notna(x) else ""
                )
                if student_id in student_file["ID"].values:
                    if (
                        student_file.loc[
                            student_file["ID"] == student_id, "Entered"
                        ].values[0]
                        == 0
                    ):
                        if student_password == row[10]:  # Check for Student Password
                            return Student(
                                instructor_info=row,
                                student_id=student_id,
                                student_file=student_file,
                            )
                        else:
                            raise ValueError("Incorrect Student password")
                    else:
                        raise ValueError("Student has already entered the exam")
        raise ValueError("Incorrect Instructor name or Student ID")


class LoginContext:
    def __init__(self, strategy: LoginStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: LoginStrategy):
        self._strategy = strategy

    def login(self, username, password, additional_info=None):
        return self._strategy.login(username, password, additional_info)
