from sqlalchemy import create_engine, update
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError
from Models.AdminModel import Admin
from Models.InstructorModel import Instructor


class DataOperationsORM:
    def __init__(self):
        self.engine = create_engine("mysql+pymysql://root:@localhost/quizmangement")
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def read(self, table):
        if table == "Admin":
            results = self.session.query(
                Admin.ID,
                Admin.name,
                Admin.phone_number,
                Admin.password,
                Admin.time,
                Admin.user_name,
            ).all()
        elif table == "Instructor":
            results = self.session.query(
                Instructor.ID,
                Instructor.name,
                Instructor.phone_number,
                Instructor.password,
                Instructor.time,
                Instructor.user_name,
                Instructor.student_file,
                Instructor.quiz_file,
                Instructor.question_number,
                Instructor.random,
                Instructor.student_password
            ).all()

        columns = (
            [col.name for col in Admin.__table__.columns]
            if table == "admin"
            else [col.name for col in Instructor.__table__.columns]
        )
        columns = columns[:6]
        return results, columns

    def add(self, table, name, phone_number, password, user_name):
        if table == "Admin":
            new_record = Admin(
                name=name,
                phone_number=phone_number,
                password=password,
                user_name=user_name,
            )
        elif table == "Instructor":
            new_record = Instructor(
                name=name,
                phone_number=phone_number,
                password=password,
                user_name=user_name,
            )

        self.session.add(new_record)
        try:
            self.session.commit()
        except IntegrityError:
            self.session.rollback()
            raise
        return new_record

    def update(self, table, id, name, phone_number, password, user_name):
        if table == "Admin":
            record = self.session.query(Admin).filter_by(ID=id).first()
        elif table == "Instructor":
            record = self.session.query(Instructor).filter_by(ID=id).first()

        if record:
            record.name = name
            record.phone_number = phone_number
            record.password = password
            record.user_name = user_name
            self.session.commit()

    def delete(self, table, selectedId):
        if table == "Admin":
            record = self.session.query(Admin).filter_by(ID=selectedId).first()
        elif table == "Instructor":
            record = self.session.query(Instructor).filter_by(ID=selectedId).first()

        if record:
            self.session.delete(record)
            self.session.commit()

    def return_student_file(self, file_name, id):
        instructor = self.session.query(Instructor).filter_by(ID=id).first()
        if instructor:
            return getattr(instructor, file_name)

    def get_student_file(self, file_name, id, file_path):
        instructor = self.session.query(Instructor).filter_by(ID=id).first()
        if instructor:
            setattr(instructor, file_name, file_path)
            self.session.commit()

    def get_random_qnumber(self, id, is_random, question_number):
        instructor = self.session.query(Instructor).filter_by(ID=id).first()
        if instructor:
            instructor.random = is_random
            instructor.question_number = question_number
            self.session.commit()

    def get_student_password(self, id, student_password):
        instructor = self.session.query(Instructor).filter_by(ID=id).first()
        if instructor:
            instructor.student_password = student_password
            self.session.commit()


data = DataOperationsORM()
# admin = Admin()
# admins, col = data.read("Instructor")

# re = data.return_student_file(file_name="quiz_file", id=2)
# print(re)