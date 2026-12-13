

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

    def average(self):
        all_grades = [g for course in self.grades.values() for g in course]
        if not self.grades:
                return 0.0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
            return (
                f'1. Имя: {self.name}\n2. Фамилия: {self.surname}\n3. Средняя оценка за домашние задания: {self.average()}\n'
                f'4. Курсы в процессе изучения: {self.courses_in_progress}\n'
                f'5. Завершенные курсы: {self.finished_courses}\n'
                f'6. Курсы в процессе изучения: {self.courses_in_progress}\n'
                f'7. Завершенные курсы: {self.finished_courses}\n'
            )

    
        

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() < other.average()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() > other.average()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average() == other.average()
    
    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [int(grade)]
            else:
                lecturer.grades[course] = [int(grade)]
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
        return f'1. Имя: {self.name}\n2. Фамилия: {self.surname}\n3. Средняя оценка за лекции: {self.average()}'
    def average(self):
        all_grades = [g for course in self.grades.values() for g in course]
        if not self.grades:
            return 0.0
        return sum(all_grades) / len(all_grades)
            
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average() < other.average()
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average() > other.average()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average() == other.average()
        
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
    



# ---------- Проверка ----------
print('--- 1. rate_hw: штатный путь ---')
st = Student('A', 'B', 'М')
st.courses_in_progress += ['Python']
rev = Reviewer('Some', 'Buddy')
rev.courses_attached += ['Python']
print(rev.rate_hw(st, 'Python', 9))      # None
print(st.grades)                         # {'Python': [9]}

print('--- 2. rate_lecture: штатный путь ---')
lec = Lecturer('Ivan', 'Ivanov')
lec.courses_attached += ['Python']
st2 = Student('C', 'D', 'Ж')
st2.courses_in_progress += ['Python']
print(st2.rate_lecture(lec, 'Python', 7))  # None
print(lec.grades)                           # {'Python': [7]}

print('--- 3. rate_hw: ошибочные пути ---')
print(rev.rate_hw(st, 'Java', 9))         # Ошибка — нет у ревьюера
print(rev.rate_hw(lec, 'Python', 9))      # Ошибка — не Student

print('--- 4. rate_lecture: ошибочные пути ---')
print(st2.rate_lecture(lec, 'Java', 8))   # Ошибка — нет у лектора
print(st2.rate_lecture(rev, 'Python', 6)) # Ошибка — не Lecturer

print('--- 5. average() ---')
print(st.average())                       # 9.0
print(lec.average())                      # 7.0
print(Student('X', 'Y', 'Ж').average())   # 0.0 — пустой словарь не падает

print('--- 6. __str__ на непустых ---')
print(rev)
print(lec)
print(st)

print('--- 7. Сравнение студентов ---')
s1 = Student('A', 'B', 'М'); s1.grades = {'Python': [10]}
s2 = Student('C', 'D', 'Ж'); s2.grades = {'Python': [7, 7]}
print(s1 > s2)    # True
print(s1 < s2)    # False
print(s1 == s2)   # False
print(s1 == s1)   # True

print('--- 8. Сравнение лекторов ---')
l1 = Lecturer('I', 'I'); l1.grades = {'Python': [10, 9]}
l2 = Lecturer('P', 'P'); l2.grades = {'Python': [8]}
print(l1 > l2)    # True
print(l1 < l2)    # False
print(l1 == l2)   # False

print('--- 9. Сравнение студент vs лектор ---')
print(s1.__lt__(l1))   # NotImplemented

print('--- 10. isinstance ---')
print(isinstance(lec, Mentor))     # True
print(isinstance(rev, Mentor))     # True
print(isinstance(rev, Lecturer))   # False