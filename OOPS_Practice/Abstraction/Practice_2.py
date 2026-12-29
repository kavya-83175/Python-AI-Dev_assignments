from abc import ABC, abstractmethod


# Step 1 – Abstract Repository
class StudentRepository(ABC):
    @abstractmethod
    def save_student(self, student):
        pass

    @abstractmethod
    def get_student(self, student_id):
        pass


# Step 2A – SQLite Implementation (In-memory list for now)
class SQLiteStudentRepository(StudentRepository):
    def __init__(self):
        self.students = []

    def save_student(self, student):
        self.students.append(student)
        print(f"[SQLite] Saved: {student}")

    def get_student(self, student_id):
        for student in self.students:
            if isinstance(student, dict):
                if student.get("id") == student_id:
                    return student
        return None


# Step 2B – MongoDB Implementation (In-memory list simulating a MongoDB collection)
class MongoDBStudentRepository(StudentRepository):
    def __init__(self):
        self.collection = []  # Simulates a MongoDB collection

    def save_student(self, student):
        self.collection.append(student)
        print(f"[MongoDB] Inserted document: {student}")

    def get_student(self, student_id):
        for student in self.collection:
            if isinstance(student, dict):
                if student.get("id") == student_id:
                    return student
        return None


# Step 3 – Service Class (Unchanged!)
class StudentService:
    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def register_student(self, student):
        self.repository.save_student(student)

    def find_student(self, student_id):
        return self.repository.get_student(student_id)

if __name__ == "__main__":
    # Using SQLite
    sqlite_repo = SQLiteStudentRepository()
    sqlite_service = StudentService(sqlite_repo)
    sqlite_service.register_student({"id": 101, "name": "Kavya"})
    print("Found in SQLite:", sqlite_service.find_student(101))

    print("-" * 40)

    # Switching to MongoDB without touching StudentService
    mongo_repo = MongoDBStudentRepository()
    mongo_service = StudentService(mongo_repo)
    mongo_service.register_student({"id": 201, "name": "Ravi"})
    print("Found in MongoDB:", mongo_service.find_student(201))


# Because Python gives every file a temporary "nametag" (__name__) that changes depending on which file you clicked Run on.
# Think of __name__ as a sticky note Python puts on each file when you press Run:

# Scenario 1: You click Run on student.py

# • Python puts the sticky note "__main__" on student.py (meaning "You are the star of the show today").
# • Python reaches if __name__ == "__main__": inside student.py.
# • It checks the sticky note: "__main__" == "__main__" is True!
# • So the test code runs.

# Scenario 2: You click Run on app.py (which imports student.py)

# • Python puts the sticky note "__main__" on app.py (because app.py is the file you ran).
# • When app.py imports student.py, Python puts the sticky note "student" on student.py (meaning "You are just a helper file today").
# • Python reads student.py from top to bottom and reaches if __name__ == "__main__":.
# • It checks student.py's sticky note: "student" == "__main__" is False!
# • So Python skips everything inside that if block and goes back to app.py.
