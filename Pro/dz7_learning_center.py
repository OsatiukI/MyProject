import copy
import re


class ValidationError(ValueError):
    pass


class Validator:
    def __init__(self, validator, error_message):
        self.validator = validator
        self.error_message = error_message
        self.name = None

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__.get(self.name)

    def __set__(self, instance, value):
        if not self.validator(value):
            raise ValidationError(self.error_message)
        instance.__dict__[self.name] = value


age_validator = Validator(lambda age: isinstance(age, int) and not isinstance(age, bool)
                          and 1 <= age <= 120, "Возраст должен быть целым числом от 1 до 120."
)

email_validator = Validator(lambda email: isinstance(email, str) and
                            re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is not None,
                            "Неправильный формат email."
)

grade_validator = Validator(lambda grade: isinstance(grade,(int, float))
                            and not isinstance(grade, bool) and 0 <= grade <=100,
               "Средний балл должен быть числом от 0 до 100."
)

rate_validator = Validator(lambda rate: isinstance(rate, (int, float))
                           and not isinstance(rate, bool) and rate >= 0,
              "Почасовая ставка не может быть отрицательной."
)

class Person:
    age = age_validator
    email = email_validator

    def __init__(self, first_name, last_name, age, email):
        if not isinstance(first_name, str) or not first_name.strip():
            raise ValidationError("Имя должно быть непустой строкой.")
        if not isinstance(last_name, str) or not last_name.strip():
            raise ValidationError("Фамилия должна быть непустой строкой.")
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email

    def __str__(self):
        return (
            f"{self.__class__.__name__}: "
            f"{self.first_name} {self.last_name}, "
            f"возраст: {self.age}, email: {self.email}"
        )

    def __repr__(self):
        return self.__str__()


class Student(Person):
    average_grade = grade_validator

    def __init__(self, first_name, last_name, age, email,
                 group_number, courses, average_grade):
        super().__init__(first_name, last_name, age, email)
        if not isinstance(group_number, str) or not group_number.strip():
            raise ValidationError("Номер группы должен быть строкой.")
        if not isinstance(courses, list) or not all(
                isinstance(course, str) and course.strip()
                for course in courses):
            raise ValidationError("Курсы должны быть списком непустых строк.")
        self.group_number = group_number
        self.courses = courses.copy()
        self.average_grade = average_grade

    def __str__(self):
        return (
            f"{super().__str__()}, "
            f"группа: {self.group_number}, "
            f"курсв: {self.courses}, "
            f"середний бал: {self.average_grade}"
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade


    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade == other.average_grade


class Teacher(Person):
    hourly_rate = rate_validator

    def __init__(self, first_name, last_name, age, email,
                 specialization, experience, hourly_rate):
        super().__init__(first_name, last_name, age, email)
        if not isinstance(specialization, str) or not specialization.strip():
            raise ValidationError("Специализация не может быть пустой.")
        if not isinstance(experience, int) or isinstance(experience, bool) or experience < 0:
            raise ValidationError("Опыт работы должен быть неотъемлемым целым числом.")
        self.specialization = specialization
        self.experience = experience
        self.hourly_rate = hourly_rate

    def __str__(self):
        return (
            f"{super().__str__()}, "
            f"специальномсть: {self.specialization}, "
            f"опыт: {self.experience} лет, "
            f"ставка: {self.hourly_rate} грн/час"
        )

    def __lt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience

    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience == other.experience


class Administrator(Person):
    def __init__(self, first_name, last_name, age, email,
                 position, access_level):
        super().__init__(first_name, last_name, age, email)
        if not isinstance(position, str) or not position.strip():
            raise ValidationError("Должность не может быть пустой.")
        if not isinstance(access_level, int) or isinstance(access_level, bool) or access_level < 1:
            raise ValidationError("Уровень доступа должен быть целым числом от 1.")
        self.position = position
        self.access_level = access_level

    def __str__(self):
        return (
            f"{super().__str__()}, "
            f"должность: {self.position}, "
            f"уровень доства: {self.access_level}"
        )


class Prototype:
    def clone(self):
        return copy.deepcopy(self)


class LearningGroup(Prototype):
    def __init__(self, name, students=None):
        self.name = name
        self.students = students if students is not None else []

    def __str__(self):
        return f"Учебная группа: {self.name}, студентов: {len(self.students)}"


class CourseTemplate(Prototype):
    def __init__(self, name, topics=None, materials=None):
        self.name = name
        self.topics = topics if topics is not None else []
        self.materials = materials if materials is not None else []

    def __str__(self):
        return f"Шаблон курса: {self.name}, тем: {len(self.topics)}"


class StudyPlan(Prototype):
    def __init__(self, name, subjects=None, hours=None):
        self.name = name
        self.subjects = subjects if subjects is not None else []
        self.hours = hours if hours is not None else {}

    def __str__(self):
        return f"Учебный план: {self.name}, предметов: {len(self.subjects)}"



def test_validation():
    print("\n--- Тестирование валидации ---")
    try:
        student = Student(
            "Иван", "Иванов", 20, "ivan@gmail.com",
            "Python-1", ["Python", "SQL"], 90
        )
        print("Студент создан:", student)
    except ValidationError as error:
        print("Ошибка:", error)

    try:
        Person("Иван", "Иванов", 150, "ivan@gmail.com")
    except ValidationError as error:
        print("Проверка возраста:", error)
    try:
        Person("Иван", "Иванов", 20, "wrong-email")
    except ValidationError as error:
        print("Проверка email:", error)
    try:
        Student(
            "Петр", "Петров", 22, "petr@gmail.com",
            "Python-2", ["Python"], 120
        )
    except ValidationError as error:
        print("Проверка среднего балла:", error)
    try:
        Teacher(
            "Анна", "Сидорова", 30, "anna@gmail.com",
            "Python", 5, -100
        )
    except ValidationError as error:
        print("Проверка почасовой ставки:", error)


def test_comparison():
    print("\n--- Тестирование сравнения ---")
    student1 = Student(
        "Иван", "Иванов", 20, "ivan@gmail.com",
        "Python-1", ["Python"], 90
    )
    student2 = Student(
        "Петр", "Петров", 21, "petr@gmail.com",
        "Python-2", ["Python"], 75
    )
    print("Студент 1 лучше студента 2:", student1 > student2)
    teacher1 = Teacher(
        "Анна", "Сидорова", 30, "anna@gmail.com",
        "Python", 5, 500
    )
    teacher2 = Teacher(
        "Олег", "Иванов", 35, "oleg@gmail.com",
        "Java", 10, 700
    )
    print("Опыт второго преподавателя больше:", teacher2 > teacher1)


def test_prototype():
    print("\n--- Тестирование Prototype ---")
    group = LearningGroup("Python-1", ["Иван", "Петр"])
    group_copy = group.clone()
    group_copy.students.append("Анна")
    print("Оригинальная группа:", group.students)
    print("Копия группы:", group_copy.students)
    course = CourseTemplate(
        "Python",
        ["Основы", "ООП"],
        ["Книга", "Видео"]
    )
    course_copy = course.clone()
    course_copy.topics.append("Декораторы")
    print("Темы оригинала:", course.topics)
    print("Темы копии:", course_copy.topics)
    plan = StudyPlan(
        "Python-разработчик",
        ["Python", "SQL"],
        {"Python": 40, "SQL": 20}
    )
    plan_copy = plan.clone()
    plan_copy.hours["Python"] = 100
    print("Часы оригинала:", plan.hours)
    print("Часы копии:", plan_copy.hours)


if __name__ == "__main__":
    test_validation()
    test_comparison()
    test_prototype()
