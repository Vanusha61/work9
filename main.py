from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
import pandas as pd

Base = declarative_base()

class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, autoincrement=True)
    last_name = Column(String, nullable=False)
    first_name = Column(String, nullable=False)
    faculty = Column(String, nullable=False)
    course = Column(String, nullable=False)
    grade = Column(Integer, nullable=False)

class StudentDB:
    def __init__(self, db_url='sqlite:///students.db'):
        self.engine = create_engine(db_url, echo=False)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def insert_student(self, last_name, first_name, faculty, course, grade):
        session = self.Session()
        student = Student(
            last_name=last_name,
            first_name=first_name,
            faculty=faculty,
            course=course,
            grade=grade
        )
        session.add(student)
        session.commit()
        session.close()

    def select_all(self):
        session = self.Session()
        students = session.query(Student).all()
        session.close()
        return students

    def load_from_csv(self, csv_path):
        df = pd.read_csv(csv_path)
        session = self.Session()
        for _, row in df.iterrows():
            student = Student(
                last_name=row['Фамилия'],
                first_name=row['Имя'],
                faculty=row['Факультет'],
                course=row['Курс'],
                grade=int(row['Оценка'])
            )
            session.add(student)
        session.commit()
        session.close()


db = StudentDB()
db.load_from_csv('students.csv')
all_students = db.select_all()
for s in all_students:
    print(s.last_name, s.first_name, s.faculty, s.course, s.grade)
