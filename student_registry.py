class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age

    def __str__(self):
        return f"ID: {self.student_id} - Name: {self.name} - Age: {self.age}"


class StudentRegistry:
    def __init__(self):
        self.students = []  

    def add_student(self, student):
       
        for s in self.students:
            if s.student_id == student.student_id:
                print("El estudiante ya esta registrado.")
                return

        self.students.append(student)
        print("Estudiante agregado correctamente.")

    def remove_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                print("Estudiante eliminado.")
                return

        print("Estudiante no encontrado.")

    def find_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                print("Datos del estudiante:")
                print(s)
                return

        print("Estudiante no encontrado.")

    def list_students(self):
        if not self.students:
            print("No hay estudiantes registrados.")
            return

        print("Lista de estudiantes:")
        for s in self.students:
            print(s)