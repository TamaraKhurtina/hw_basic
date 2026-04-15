class Student(object):
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecturer(self, lecturer, course, grade):
        if isinstance(lecturer,
                      Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if 1 <= grade <= 10:
                if course in lecturer.grades:
                    lecturer.grades[course].append(grade)
                else:
                    lecturer.grades[course] = [grade]
            else:
                return 'Оценка должна быть от 1 до 10'
        else:
            return 'Ошибка: невозможно оценить лектора'

    def average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if all_grades:
            return round(sum(all_grades) / len(all_grades), 1)
        return 0

    def __str__(self):
        avg_grade = self.average_grade()
        courses_in_progress_str = ", ".join(self.courses_in_progress)
        finished_courses_str = ", ".join(self.finished_courses) if self.finished_courses else "Нет"
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.average_grade() <= other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.average_grade() >= other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_grade() == other.average_grade()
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

    def average_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if all_grades:
            return round(sum(all_grades) / len(all_grades), 1)
        return 0

    def __str__(self):
        avg_grade = self.average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade}")

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() <= other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() >= other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()
        return NotImplemented


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


#Подсчет средней оценки за домашние задания по всем студентам в рамках конкретного курса
def average_hw_grade(students_list, course_name):
    total_grades = []
    for student in students_list:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])

    if total_grades:
        return round(sum(total_grades) / len(total_grades), 1)
    return 0


#Подсчет средней оценки за лекции всех лекторов в рамках курса
def average_lecture_grade(lecturers_list, course_name):
    total_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])

    if total_grades:
        return round(sum(total_grades) / len(total_grades), 1)
    return 0

if __name__ == '__main__':
    # Создаём 2 экземпляра Student
    student1 = Student('Ольга', 'Алёхина', 'Ж')
    student1.courses_in_progress += ['Python', 'Git']
    student1.finished_courses += ['Введение в программирование']
    student1.grades['Python'] = [10, 9, 10, 8, 10]
    student1.grades['Git'] = [9, 10, 9, 10]

    student2 = Student('Никита', 'Сидоров', 'М')
    student2.courses_in_progress += ['Python', 'Java']
    student2.finished_courses += ['Основы алгоритмов']
    student2.grades['Python'] = [8, 10, 9, 8, 7]
    student2.grades['Java'] = [9, 8, 9, 10]

    # Создаём 2 экземпляра Lecturer
    lecturer1 = Lecturer('Иван', 'Иванов')
    lecturer1.courses_attached += ['Python', 'Git']
    lecturer1.grades['Python'] = [10, 9, 10, 9]
    lecturer1.grades['Git'] = [9, 8, 9]

    lecturer2 = Lecturer('Мария', 'Петрова')
    lecturer2.courses_attached += ['Python', 'Java']
    lecturer2.grades['Python'] = [8, 9, 8, 9, 8]
    lecturer2.grades['Java'] = [10, 9, 10]

    # Создаём 2 экземпляра Reviewer
    reviewer1 = Reviewer('Пётр', 'Петров')
    reviewer1.courses_attached += ['Python', 'Git']

    reviewer2 = Reviewer('Елена', 'Козлова')
    reviewer2.courses_attached += ['Python', 'Java']
    print("\n--- СТУДЕНТЫ ---")
    print(student1)
    print()
    print(student2)

    # Вывод информации о лекторах
    print("\n--- ЛЕКТОРЫ ---")
    print(lecturer1)
    print()
    print(lecturer2)

    # Вывод информации о ревьюерах
    print("\n--- ЭКСПЕРТЫ ---")
    print(reviewer1)
    print()
    print(reviewer2)