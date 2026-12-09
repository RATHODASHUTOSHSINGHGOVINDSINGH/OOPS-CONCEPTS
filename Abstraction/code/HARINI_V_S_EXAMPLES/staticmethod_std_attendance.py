class Student:
    @staticmethod
    def check_eligibility(attendance):

        if attendance >= 75:
            print("Eligible for examination")

        else:
            print("Not eligible for examination")

Student.check_eligibility(85)
Student.check_eligibility(60)