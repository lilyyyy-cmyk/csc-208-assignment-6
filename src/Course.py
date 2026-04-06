class Course:
    def __init__(self, code, title, capacity):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.students = []

    # --- Getters ---
    def get_code(self):
        return self.code

    def get_title(self):
        return self.title

    def get_capacity(self):
        return self.capacity

    def get_students(self):
        """Return a copy of the student list to prevent direct modification."""
        return list(self.students)

    # --- Setters ---
    def set_code(self, code):
        self.code = code

    def set_title(self, title):
        self.title = title

    def set_capacity(self, capacity):
        if capacity < len(self.students):
            raise ValueError("New capacity is less than current enrollment")
        self.capacity = capacity

    # --- Enrollment Methods ---
    def enroll_student(self, student):
        """Add a student to the course if not full and not already enrolled."""
        if student in self.students:
            return False  # Already enrolled
        if len(self.students) >= self.capacity:
            return False  # Course full
        self.students.append(student)
        return True

    def drop_student(self, student):
        """Remove a student from the course if enrolled."""
        if student in self.students:
            self.students.remove(student)
            return True
        return False  # Student not found
