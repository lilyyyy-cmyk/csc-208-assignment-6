from Student import Student
from Course import Course

class Registrar:
    def __init__(self):
        # Store students and courses as lists
        self.students = []   # list of Student objects
        self.courses = []    # list of Course objects


    # --- Helper Methods ---
    def _find_student(self, sid):
        """Return student with given ID, or None if not found."""
        for student in self.students:
            if student.sid == sid:
                return student
        return None

    def _find_course(self, code):
        """Return course with given code, or None if not found."""
        for course in self.courses:
            if course.code == code:
                return course
        return None


    # --- Student Management ---
    def create_student(self, sid, name):
        """Create and add a student if ID not already used."""
        if self._find_student(sid) is not None:
            raise ValueError(f"Student ID {sid} already exists.")
        student = Student(sid, name)
        self.students.append(student)
        return student
    
    def student_exists(self, sid):
        if self._find_student(sid) is not None:
            return True
        return False

    def remove_student(self, sid):
        """Remove student and drop them from any courses."""
        student = self._find_student(sid)
        if student is None:
            return False

        self.students.remove(student)

        # Remove student from any enrolled courses
        for course in student.get_courses():
            course.drop_student(student)

        return True


    # --- Course Management ---
    def create_course(self, code, title, capacity):
        """Create and add a course if code not already used."""
        if self._find_course(code) is not None:
            raise ValueError(f"Course code {code} already exists.")
        course = Course(code, title, capacity)
        self.courses.append(course)
        return course


    def remove_course(self, code):
        """Remove course and drop all students from it."""
        course = self._find_course(code)
        if course is None:
            return False

        self.courses.remove(course)

        # Remove all students from course
        for student in course.get_students():
            student.drop_course(course)

        return True


    # --- Enrollment Management ---
    def enroll(self, sid, course_code):
        """Enroll a student in a course by ID and code."""
        student = self._find_student(sid)
        if student is None:
            raise ValueError(f"Student ID {sid} does not exist.")

        course = self._find_course(course_code)
        if course is None:
            raise ValueError(f"Course code {course_code} does not exist.")

        success = course.enroll_student(student)
        if success:
            student.enroll_course(course)
        return success


    def drop(self, sid, course_code):
        """Drop a student from a course by ID and code."""
        student = self._find_student(sid)
        if student is None:
            raise ValueError(f"Student ID {sid} does not exist.")

        course = self._find_course(course_code)
        if course is None:
            raise ValueError(f"Course code {course_code} does not exist.")

        success = course.drop_student(student)
        if success:
            student.drop_course(course)
        return success


    # --- Getters ---
    def get_students(self):
        """Return a copy of the list of all Student objects."""
        return list(self.students)

    def get_courses(self):
        """Return a copy of the list of all Course objects."""
        return list(self.courses)