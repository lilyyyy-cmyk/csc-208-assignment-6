class Student:
    def __init__(self, sid, name):
        self.sid = sid
        self.name = name
        self.courses = []

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def enroll_course(self, course):
        if course not in self.courses:
            self.courses.append(course)

    def drop_course(self, course):
        if course in self.courses:
            self.courses.remove(course)

    def get_courses(self):
        """Return a copy of the student list to prevent direct modification."""
        return list(self.courses)
