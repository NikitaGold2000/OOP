

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses= []
        self.courses_in_progress = []
        self.grades = {}
    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def __str__(self):
            return (
                f'1. Имя: {self.name}\n2. Фамилия: {self.surname}\n3. Средняя оценка за домашние задания: {sum(self.grades) / len(self.grades)}\n'
                f'4. Курсы в процессе изучения: {self.courses_in_progress}\n'
                f'5. Завершенные курсы: {self.finished_courses}\n'
                f'6. Курсы в процессе изучения: {self.courses_in_progress}\n'
                f'7. Завершенные курсы: {self.finished_courses}\n'
            )

    def average(self):
        if not self.grades:
             return 0.0
        return sum(self.grades) / len(self.grades)
        

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() < other.average()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() > other.average()
    
    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    def __str__(self):
        return f'1. Имя: {self.name}\n2. Фамилия: {self.surname}\n3. Средняя оценка за лекции: {sum(self.grades) / len(self.grades)}'
    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
            
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average() < other.average()
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average() > other.average()
        
class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f'1. Имя: {self.name}\n2. Фамилия: {self.surname}'

    def rate_hw(self, student, course, grade):
            if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                return 'Ошибка'
    

best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']


reviewer = Reviewer('Пётр', 'Петров')
reviewer.courses_attached += ['Python', 'C++']
print(reviewer.courses_attached )


print(best_student.grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) 
print(isinstance(reviewer, Mentor)) 
print(lecturer.courses_attached)    
print(reviewer.courses_attached) 



lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')
 
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']
 
print(student.rate_lecture(lecturer, 'Python', 7))   # None
print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка
 
print(lecturer.grades)  # {'Python': [7]}

some_reviewer = Reviewer('Some', 'Buddy')
print(some_reviewer)

some_lecture = Lecturer('Some' , 'Buddy')
print(some_lecture)