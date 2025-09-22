
import datetime
import random

class Student:
    def __init__(self, name: str, surname: str, pesel):
        self.name = name
        self.surname = surname
        self.pesel = pesel
        self.grades = []
        self.attendance = {}

    def add_Grade(self, number, discription):
        grade = Grade(number, discription)
        self.grades.append(grade)


    def edit_Grade(self, index, new_number, new_discription ):
        if index < 0 or index >= len(self.grades):
            raise IndexError("Podany indeks oceny jest poza zakresem listy ocen") #1
        if new_number not in Grade.allowed_grades:
            raise ValueError(f"Nieprawidłowa ocena: {new_number}. Dozwolone oceny to: {Grade.allowed_grades}.") #2
        if new_discription not in Grade.allowed_descriptions:
            raise ValueError(f"Nieprawidłowy opis oceny: '{new_discription}'. Dozwolone opisy to: {Grade.allowed_descriptions}.") #3
        self.grades[index] = Grade(new_number, new_discription)


    def grade_average(self) -> float:
        if not self.grades:
            return 0.0
        return sum(grade.number for grade in self.grades) / len(self.grades)

    def is_at_risk(self) -> bool:
        absences = sum(1 for type in self.attendance.values() if type == "nieobecny")
        if absences > 2:
            return True

        late = sum(1 for type in self.attendance.values() if type == "spóźniony")
        total_attendance = len(self.attendance)
        if total_attendance > 0 and (late / total_attendance) >= 0.5:
            return True

        if self.grade_average() < 3.0:
            return True

        return False


    def add_Attendance(self, date, type):
        try:
            datetime.datetime.strptime(date, "%d-%m-%Y")
        except ValueError:
            raise ValueError("Nie prawidłowy format daty") #4

        allowed_type = ["obecny", "nieobecny", "usprawiedliwiony", "spóźniony"]
        if type not in allowed_type:
            raise ValueError(f"Nie prawidłowy typ, możliwe typy to: {allowed_type}") #5

        self.attendance[date] = type

class Grade:
    allowed_descriptions = ["praca domowa", "kartkówka", "sprawdzian"]
    allowed_grades = [1, 2, 3, 4, 5, 6]


    def __init__(self, number, description):
        if number not in self.allowed_grades:
            raise ValueError("Ocena musi być od 1 do 6") #6
        if description not in self.allowed_descriptions:
            raise ValueError(f"Opis musi być jednym z: {', '.join(self.allowed_descriptions)}") #7

        self.number = number
        self.description = description


class School_Group:
    def __init__(self, group_name):
        self.group_name = group_name
        self.students = []


    def add_Student(self, name, surname, pesel):

        if not pesel.isdigit or len(pesel) != 11:
            raise ValueError("Pesel musi składać się z 11 CYFR") #8

        if any(student.pesel == pesel for student in self.students):
            raise ValueError(f"Uczeń z peselem: {pesel} nie istnieje") #9

        new_student = Student(name, surname, pesel)
        self.students.append(new_student)

    def remove_Student(self, pesel):
        for i, student in enumerate(self.students):
            if str(student.pesel) == str(pesel):
                del self.students[i]
                return
        raise ValueError(f"Nie znaleziono ucznia o peselu: {pesel}") #10

    def edit_Student(self, pesel, new_name, new_surname):
        for student in self.students:
            if str(student.pesel) == str(pesel):
                student.name = new_name
                student.surname = new_surname
                return
        raise ValueError(f"Nie znaleziono ucznia o peselu: {pesel}")



class Teacher:
    def __init__(self, name, surname, subject_name):
        self.name = name
        self.surname = surname
        self.subject_name = subject_name
        self.login = self.generate_login()
        self.password = self.generate_password()
        print('Twoj login to:', self.login)
        print('Twoje hasło to: ', self.password)


    def generate_login(self) -> str:
        return f'{self.name}{self.surname[0]}{random.randint(10, 99)}'

    def generate_password(self)-> str:
        ch = list(self.name + self.surname)
        shuffled = ''.join(random.sample(ch, min(len(ch), 6)))
        numer = random.randint(100, 999)
        return shuffled + str(numer)

    def check_password(self, password) -> bool:
        return self.password == password


