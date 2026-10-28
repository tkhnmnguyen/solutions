class Timetable:
    def __init__(self, subject):
        self.subject = subject

period1 = Timetable("physics")
print(period1.subject)
period2 = Timetable("maths")
print(period2.subject)