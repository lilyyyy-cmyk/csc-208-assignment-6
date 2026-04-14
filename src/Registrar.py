from Student import Student
from Course import Course

class Registrar:
    def __init__(self):
        # Store students by ID and courses by code
        self.students = {}  # sid -> Student
        self.courses = {}   # course_code -> Course


    # --- dictionary implementation ---
    def create_student(self, sid, name):
        """Create and add a student if ID not already used."""
        if sid in self.students:
            raise ValueError(f"Student ID {sid} already exists.")
        student = Student(sid, name)
        self.students[sid] = student
        return student
    
    def student_exists(self, sid):
        if sid in self.students:
            return True
        return False

    def remove_student(self, sid):
        """Remove student and drop them from any courses."""
        if sid not in self.students:
            return False
        student = self.students.pop(sid)
        # Remove student from any enrolled courses
        for course in student.get_courses():
            course.drop_student(student)
        return True

    # --- Course Management ---
    def create_course(self, code, title, capacity):
        """Create and add a course if code not already used."""
        if code in self.courses:
            raise ValueError(f"Course code {code} already exists.")
        course = Course(code, title, capacity)
        self.courses[code] = course
        return course

    def remove_course(self, code):
        """Remove course and drop all students from it."""
        if code not in self.courses:
            return False
        course = self.courses.pop(code)
        # Remove all students from course
        for student in course.get_students():
            student.drop_course(course)
        return True

    # --- Enrollment Management ---
    def enroll(self, sid, course_code):
        """Enroll a student in a course by ID and code."""
        if sid not in self.students:
            raise ValueError(f"Student ID {sid} does not exist.")
        if course_code not in self.courses:
            raise ValueError(f"Course code {course_code} does not exist.")

        student = self.students[sid]
        course = self.courses[course_code]

        success = course.enroll_student(student)
        if success:
            student.enroll_course(course)
        return success

    def drop(self, sid, course_code):
        """Drop a student from a course by ID and code."""
        if sid not in self.students:
            raise ValueError(f"Student ID {sid} does not exist.")
        if course_code not in self.courses:
            raise ValueError(f"Course code {course_code} does not exist.")

        student = self.students[sid]
        course = self.courses[course_code]

        success = course.drop_student(student)
        if success:
            student.drop_course(course)
        return success

    # --- Getters ---
    def get_students(self):
        """Return a copy of the list of all Student objects."""
        return list(self.students.values())

    def get_courses(self):
        """Return a copy of the list of all Course objects."""
        return list(self.courses.values())
