def average_score(grades):
    """
    Calculates the average grade across all subjects for a student or lecturer.

    :param grades: dictionary of grades (key: course name, value: list of grades)
    :return: average grade rounded to 1 decimal place; 0.0 if no grades exist
    """
    # Collect all grades from all courses into a single list
    all_grades = [grade for subject_grades in grades.values() for grade in subject_grades]
    # Return 0.0 if no grades are present
    if not all_grades:
        return 0.0
    # Return the average, rounded to 1 decimal place
    return round(sum(all_grades) / len(all_grades), 1)


def average_hw_score_by_course(students, course):
    """
    Calculates the average homework grade for all students in a specific course.

    :param students: list of students (Student objects)
    :param course: course name (string)
    :return: average grade for the course, rounded to 1 decimal place; 0.0 if there are no grades
    """
    total_grades = []
    for student in students:
        # Check if the student has grades for the given course
        if course in student.grades:
            total_grades.extend(student.grades[course])
    # Return 0.0 if no grades are found
    if not total_grades:
        return 0.0
    # Return the average grade for the course
    return round(sum(total_grades) / len(total_grades), 1)


def average_lecture_score_by_course(lecturers, course):
    """
    Calculates the average lecture rating for all lecturers in a specific course.

    :param lecturers: list of lecturers (Lecturer objects)
    :param course: course name (string)
    :return: average course rating, rounded to 1 decimal place; 0.0 if there are no ratings
    """
    total_grades = []
    for lecturer in lecturers:
        # Check if the lecturer has ratings for the given course
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])
    # Return 0.0 if no ratings are found
    if not total_grades:
        return 0.0
    # Return the average rating for the course
    return round(sum(total_grades) / len(total_grades), 1)


class Student:
    """
    A class representing a student.

    Attributes:
        name (str): student's first name
        surname (str): student's last name
        gender (str): student's gender
        finished_courses (list): list of completed courses
        courses_in_progress (list): list of courses the student is currently taking
        grades (dict): grades per course (key: course name, value: list of grades)
    """
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        """
        Allows a student to rate a lecture by a lecturer.

            :param lecturer: lecturer object (Lecturer)
            :param course: course name (must be in both student's and lecturer's course lists)
            :param grade: rating (number)
            :return: 'Error' if conditions are not met; otherwise adds the grade
        """
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        """
        Returns a string representation of the student with key information.
        """
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {average_score(self.grades)}\n'
                f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
                f'Завершенные курсы: {", ".join(self.finished_courses)}')

    def __eq__(self, other):
        """
        Compares two students by their average homework grade.
        """
        if isinstance(other, Student):
            return average_score(self.grades) == average_score(other.grades)
        return NotImplemented

    def __lt__(self, other):
        """
        Enables comparison of students: who has a lower average grade.
        """
        if isinstance(other, Student):
            return average_score(self.grades) < average_score(other.grades)
        return NotImplemented


class Mentor:
    """
    Base class for mentors (teachers).

    Attributes:
        name (str): mentor's first name
        surname (str): mentor's last name
        courses_attached (list): list of courses the mentor is attached to
    """
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    """
    Class representing a lecturer — a mentor who delivers lectures and receives ratings from students.

    Inherits from Mentor.
    Additional attribute:
        grades (dict): ratings given by students (per course)
    """
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        """
        Returns a string representation of the lecturer with average rating.
        """
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {average_score(self.grades)}')

    def __eq__(self, other):
        """
        Compares two lecturers by their average lecture rating.
        """
        if isinstance(other, Lecturer):
            return average_score(self.grades) == average_score(other.grades)
        return NotImplemented

    def __lt__(self, other):
        """
        Enables comparison of lecturers: who has a lower average rating.
        """
        if isinstance(other, Lecturer):
            return average_score(self.grades) < average_score(other.grades)
        return NotImplemented


class Reviewer(Mentor):
    """
    Class representing a reviewer — a mentor who evaluates students' homework.

    Inherits from Mentor.
    Can assign grades for homework.
    """
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        """
        Allows a reviewer to grade a student's homework.

            :param student: student object (Student)
            :param course: course name (must be in both reviewer's and student's course lists)
            :param grade: grade (number)
            :return: 'Error' if conditions are not met; otherwise adds the grade
        """
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        """
        Returns a string representation of the reviewer.
        """
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}')


student_1 = Student("Elena", "Dekho", "female")
print(student_1)
student_1.finished_courses = ["Введение в программирование"]
student_2 = Student("Sheldon", "Cooper", "male")
student_2.finished_courses = ["Введение в программирование", "Git"]
print(student_2)
student_1.courses_in_progress += ["Python", "C++", "Java", "SQL"]
student_2.courses_in_progress += ["Python", "C++", "Java", "SQL", "Django", "DevApps"]
lecturer_1 = Lecturer("Сергей", "Сергеев")
lecturer_2 = Lecturer("Максим", "Максимов")
reviewer_1 = Reviewer("Павел", "Павлов")
reviewer_2 = Reviewer("Юрий", "Юрьев")
print(isinstance(lecturer_1, Mentor))
print(isinstance(reviewer_1, Mentor))
print(lecturer_2.courses_attached)
print(reviewer_2.courses_attached)
print(reviewer_2)
lecturer_1.courses_attached += ["Python", "C++", "Java", "SQL"]
lecturer_2.courses_attached += ["C++", "Java", "SQL", "Django", "DevApps"]
print(student_1.rate_lecture(reviewer_1, "Python", 9))
print(student_2.rate_lecture(lecturer_1, "Python", 10))
print(student_1.rate_lecture(lecturer_1, "C++", 8))
print(student_2.rate_lecture(lecturer_2, "Git", 7))
print(student_1.rate_lecture(lecturer_1, "Django", 10))
print(student_2.rate_lecture(lecturer_2, "SQL", 5))
print(student_1.rate_lecture(lecturer_1, "Java", 5))
print(student_2.rate_lecture(lecturer_2, "Java", 6))
print(student_1.rate_lecture(lecturer_2, "Java", 7))
print(lecturer_1.grades)
print(lecturer_2.grades)
print(lecturer_1)
print(lecturer_2)
print(lecturer_1 > lecturer_2)
print(lecturer_1 < lecturer_2)
print(lecturer_1 == lecturer_2)
reviewer_1.courses_attached += ["Python", "C++", "Java", "SQL"]
reviewer_2.courses_attached += ["C++", "Java", "SQL", "Django", "DevApps"]
print(reviewer_1.rate_hw(student_1, "Python", 9))
print(reviewer_1.rate_hw(student_2, "Python", 6))
print(reviewer_2.rate_hw(student_1, "C++", 8))
print(reviewer_1.rate_hw(student_2, "Git", 7))
print(reviewer_2.rate_hw(student_1, "Django", 10))
print(reviewer_1.rate_hw(student_2, "SQL", 5))
print(reviewer_2.rate_hw(student_1, "Java", 5))
print(reviewer_1.rate_hw(student_2, "Java", 6))
print(reviewer_2.rate_hw(student_1, "Java", 7))
print(student_1.grades)
print(student_2.grades)
print(student_1)
print(student_2)
print(student_1 > student_2)
print(student_1 < student_2)
print(student_1 == student_2)

students = [student_1, student_2]
lecturers = [lecturer_1, lecturer_2]

print("Средняя оценка за ДЗ по курсу 'Java':", average_hw_score_by_course(students, "Java"))
print("Средняя оценка за лекции по курсу 'C++':", average_lecture_score_by_course(lecturers, "C++"))
print("Средняя оценка за ДЗ по курсу 'Python':", average_hw_score_by_course(students, "Python"))
print("Средняя оценка за лекции по курсу 'Java':", average_lecture_score_by_course(lecturers, "Java"))
print("Средняя оценка за ДЗ по курсу 'Git':", average_hw_score_by_course(students, "Git"))  # Нет оценок



