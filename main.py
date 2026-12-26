ROWS = 5
COLS = 9


class UniversityTimeTable:

    def __init__(self):
        self.table = [
            [[] for _ in range(COLS)]
            for _ in range(ROWS)
        ]

    def set_value(self, row, col, value):
        if 0 <= row < ROWS and 0 <= col < COLS:
            self.table[row][col].append(value)
        else:
            raise IndexError("Row or column index out of bounds.")

    def get_value(self, row, col):
        if 0 <= row < ROWS and 0 <= col < COLS:
            return self.table[row][col]
        else:
            raise IndexError("Row or column index out of bounds.")

    def display_table(self):

        days = ["Sunday", "Monday", "Tuesday",
                "Wednesday", "Thursday"]

        print("-" * 91)
        print("Time".center(15), end="|")

        for day in days:
            print(day.center(14), end="|")

        print()
        print("-" * 91)

        for col in range(COLS):

            time = f"{8 + col:02}:30-{9 + col:02}:30"

            print(time.center(15), end="|")

            for row in range(ROWS):

                cell = self.table[row][col]

                if len(cell) == 0:
                    value = "-"
                else:
                    value = ", ".join(str(item) for item in cell)

                print(value.center(14), end="|")

            print()
            print("-" * 91)


class Person:

    def __init__(self, person_id, name, role, availability,
                courses, preferences=None):

        self.person_id = person_id
        self.name = name
        self.role = role
        self.availability = availability
        self.courses = courses

        if preferences is None:
            self.preferences = {}
        else:
            self.preferences = preferences

    def display(self):
        print("ID:", self.person_id)
        print("Name:", self.name)
        print("Role:", self.role)
        print("Availability:", self.availability)
        print("Courses:", self.courses)
        print("Preferences:", self.preferences)

    def __str__(self):
        return self.name


class Room:

    def __init__(self, room_id, room_type, availability):
        self.room_id = room_id
        self.room_type = room_type
        self.availability = availability

    def display(self):
        print("Room ID:", self.room_id)
        print("Type:", self.room_type)
        print("Availability:", self.availability)

    def __str__(self):
        return str(self.room_id)


class Course:

    def __init__(self, course_id, name, year, specialization):
        self.course_id = course_id
        self.name = name
        self.year = year
        self.specialization = specialization

    def display(self):
        print("Course ID:", self.course_id)
        print("Name:", self.name)
        print("Year:", self.year)
        print("Specialization:", self.specialization)

    def __str__(self):
        return self.name


class Session:

    def __init__(self, session_id, course, instructor,
                session_type, duration, group=None):

        self.session_id = session_id
        self.course = course
        self.instructor = instructor
        self.session_type = session_type
        self.duration = duration
        self.group = group
        self.room = None
        self.day = None
        self.time_slot = None

    def display(self):
        print("Session ID:", self.session_id)
        print("Course:", self.course)
        print("Instructor:", self.instructor)
        print("Session Type:", self.session_type)
        print("Duration:", self.duration)
        print("Group:", self.group)
        print("Room:", self.room)
        print("Day:", self.day)
        print("Time Slot:", self.time_slot)

    def __str__(self):
        return self.course.name


if __name__ == "__main__":

    table = UniversityTimeTable()

    course1 = Course(1, "Intelligent Search", 4, "AI")

    doctor1 = Person(
        1, "Ahmad", "Doctor",
        {0: [0, 1, 2, 3], 2: [2, 3, 4, 5]},
        [course1],
        {0: [0, 1]}
    )

    assistant1 = Person(
        2, "Omar", "Assistant",
        {0: [2, 3, 4, 5, 6], 1: [0, 1, 2, 3, 4]},
        [course1]
    )

    room1 = Room(
        1, "Hall",
        {0: [0, 1, 2, 3], 2: [2, 3, 4, 5]}
    )

    room2 = Room(
        2, "Lab",
        {0: [2, 3, 4, 5, 6], 1: [0, 1, 2, 3, 4]}
    )

    session1 = Session(1, course1, doctor1, "Theory", 2)

    session2 = Session(2, course1, assistant1, "Practical", 3, 1)

    session3 = Session(3, course1, assistant1, "Practical", 3, 2)

    persons = [doctor1, assistant1]
    rooms = [room1, room2]
    courses = [course1]
    sessions = [session1, session2, session3]

    for session in sessions:
        session.display()
        print("--------------------")

    table.display_table()