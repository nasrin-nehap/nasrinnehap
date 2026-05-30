class college:
    def skills(self):
        print("college class")

class school:
    def study(self):
        print("school class")

class student(college,school):
    def hardwork(self):
        print("student class")
        college.skills(self)
        school.study(self)


obj=student()
obj.skills()
obj.study()
