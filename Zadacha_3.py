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
        return round(total_grades/total_count, 1) if total_count > 0 else 0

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
            if course not in student.grades:
                student.grades[course] = grade
                return None
            else:
                student.grades[course] += [grade]
                return None
        else:
            return 'Ошибка'
    def __str__(self):
        return (f"Имя:{self.name}\n"
                f"Фамилия: {self.surname}")


lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Сергей', 'Сергеев')
reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Алексей', 'Алексеев')
student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Иван', 'Иванов', 'М')

student1.courses_in_process += ['Python', 'Java']
student1.finished_courses += ['Введение в программирование']
student1.grades['Python'] = [9, 8, 10]
student1.grades['Java'] = [7, 9]

student2.courses_in_process += ['Python']
student2.finished_courses += ['Основы программирования']
student2.grades['Python'] = [6, 7, 5]

lecturer1.courses_attached += ['Python', 'C++']
lecturer1.grades['Python'] = [9, 10, 8]
lecturer2.courses_attached += ['Java']
lecturer2.grades['Java'] = [7, 8, 6]

reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Java']

# Тестируем __str__
print("=== ТЕСТ __str__ ===")
print(reviewer1)
print()
print(lecturer1)
print()
print(student1)
print()

# Тестируем операторы сравнения
print("=== ТЕСТ СРАВНЕНИЙ ===")
print(f"Студент 1 > Студент 2: {student1 > student2}")
print(f"Лектор 1 > Лектор 2: {lecturer1 > lecturer2}")