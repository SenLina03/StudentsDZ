class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_process = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_process and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def get_average_grade(self):
        if not self.grades:
            return 0
        total_grades = sum(sum(grades) for grades in self.grades.values())
        total_count = sum(len(grades) for grades in self.grades.values())
        return round(total_grades / total_count, 1) if total_count > 0 else 0

    def __str__(self):
        average_grade = self.get_average_grade()
        courses_in_progress = ', '.join(self.courses_in_process) if self.courses_in_process else 'Нет'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {average_grade}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() < other.get_average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() <= other.get_average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() == other.get_average_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() != other.get_average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() > other.get_average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.get_average_grade() >= other.get_average_grade()
        return NotImplemented



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []



class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_lecture_grade(self):
        if not self.grades:
            return 0
        total_grades = sum(sum(grades) for grades in self.grades.values())
        total_count = sum(len(grades) for grades in self.grades.values())
        return round(total_grades / total_count, 1) if total_count > 0 else 0

    def __str__(self):
        average_grade = self.get_average_lecture_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {average_grade}")

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() < other.get_average_lecture_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() <= other.get_average_lecture_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() == other.get_average_lecture_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() != other.get_average_lecture_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() > other.get_average_lecture_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() >= other.get_average_lecture_grade()
        return NotImplemented



class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_process:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")

def average_student_grade_by_course(students, course):
    total_grades = 0
    total_count = 0

    for student in students:
        if course in student.grades and student.grades[course]:
            total_grades += sum(student.grades[course])
            total_count += len(student.grades[course])

    return round(total_grades / total_count, 1) if total_count > 0 else 0

def average_lecturer_grade_by_course(lecturers, course):
    total_grades = 0
    total_count = 0

    for lecturer in lecturers:
        if course in lecturer.grades and lecturer.grades[course]:
            total_grades += sum(lecturer.grades[course])
            total_count += len(lecturer.grades[course])
    return round(total_grades / total_count, 1) if total_count > 0 else 0

student1 = Student('Ольга', 'Алёхина', 'Ж')
student2 = Student('Иван', 'Иванов', 'М')

lecturer1 = Lecturer('Сергей', 'Сергеев')
lecturer2 = Lecturer('Алексей', 'Алексеев')

reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Дмитрий', 'Дмитриев')

student1.courses_in_process += ['Python', 'Java']
student1.finished_courses += ['Введение в программирование']
student1.grades['Python'] = [9, 8, 10]
student1.grades['Java'] = [7, 9]

student2.courses_in_process += ['Python', 'C++']
student2.finished_courses += ['Основы программирования']
student2.grades['Python'] = [6, 7, 5]
student2.grades['C++'] = [8, 9]


lecturer1.courses_attached += ['Python', 'Java']
lecturer1.grades['Python'] = [9, 10, 8]
lecturer1.grades['Java'] = [7, 8]


lecturer2.courses_attached += ['C++', 'Python']
lecturer2.grades['C++'] = [8, 9, 7]
lecturer2.grades['Python'] = [6, 8, 7]


reviewer1.courses_attached += ['Python', 'Java']
reviewer2.courses_attached += ['C++', 'Python']

print("=== ТЕСТИРОВАНИЕ МЕТОДОВ ===")

print("\n--- Тесты для Student ---")
print(student1)
print()
print(student2)
print()

student1.add_courses('Основы SQL')
student2.add_courses('Веб‑разработка')
print("После добавления завершённых курсов:")
print(student1)
print()

print("Оценка лектору от студента 1 (Python, 9):", student1.rate_lecture(lecturer1, 'Python', 9))
print("Оценка лектору от студента 2 (C++, 8):", student2.rate_lecture(lecturer2, 'C++', 8))

print("Ошибка (не тот курс):", student1.rate_lecture(lecturer1, 'C#', 5))
print("Ошибка (не лектор):", student1.rate_lecture(reviewer1, 'Python', 7))


print("\n--- Тесты для Reviewer ---")
print(reviewer1)
print()
print(reviewer2)
print()

print("Оценка ДЗ студенту 1 (Python, 10):", reviewer1.rate_hw(student1, 'Python', 10))
print("Оценка ДЗ студенту 2 (C++, 9):", reviewer2.rate_hw(student2, 'C++', 9))

print("Ошибка (не тот рецензент):", reviewer1.rate_hw(student1, 'C#', 8))
print("Ошибка (студент не на курсе):", reviewer1.rate_hw(student1, 'Go', 7))


print("\n--- Тесты для Lecturer ---")
print(lecturer1)
print()
print(lecturer2)
print()

print("\n--- Тесты сравнения студентов ---")
print(f"Студент 1 > Студент 2: {student1 > student2}")
print(f"Студент 1 == Студент 2: {student1 == student2}")
print(f"Студент 1 < Студент 2: {student1 < student2}")

print("\n--- Тесты сравнения лекторов ---")
print(f"Лектор 1 > Лектор 2: {lecturer1 > lecturer2}")
print(f"Лектор 1 == Лектор 2: {lecturer1 == lecturer2}")
print(f"Лектор 1 < Лектор 2: {lecturer1 < lecturer2}")

print("\n=== ТЕСТИРОВАНИЕ ФУНКЦИЙ ===\n")

students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print("Средние оценки по курсам:")
print(f"Средняя оценка студентов по Python: {average_student_grade_by_course(students, 'Python')}")
print(f"Средняя оценка студентов по Java: {average_student_grade_by_course(students, 'Java')}")
print(f"Средняя оценка студентов по C++: {average_student_grade_by_course(students, 'C++')}")


print(f"Средняя оценка лекторов по Python: {average_lecturer_grade_by_course(lecturers, 'Python')}")
print(f"Средняя оценка лекторов по Java: {average_lecturer_grade_by_course(lecturers, 'Java')}")
print(f"Средняя оценка лекторов по C++: {average_lecturer_grade_by_course(lecturers, 'C++')}")

print(f"Средняя оценка студентов по Go: {average_student_grade_by_course(students, 'Go')}")  # Должно быть 0
print(f"Средняя оценка лекторов по Go: {average_lecturer_grade_by_course(lecturers, 'Go')}")  # Должно быть 0

print("\n=== ИТОГОВЫЕ ДАННЫЕ ===")
print("Студент 1:")
print(student1)
print("\nСтудент 2:")
print(student2)
print("\nЛектор 1:")
print(lecturer1)
print("\nЛектор 2:")
print(lecturer2)