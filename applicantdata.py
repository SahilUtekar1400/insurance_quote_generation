from datetime import date

class Applicant:

    def __init__(self,first_name,last_name,date_of_birth,gender,lifestyle,education,occupation,annual_income,residency,country,marital_status):
        self.fname = first_name
        self.lname = last_name
        self.dob = date_of_birth
        self.gender = gender
        self.smoker = lifestyle
        self.highest_edu = education
        self.occupation = occupation
        self.annual_inc = annual_income
        self.residenstial_status = residency
        self.country = country
        self.marital_status = marital_status

    def age_calculation(self):

        #Setting the variables
        today = date.today()
        birthdate = self.dob

        today_month = today.month
        today_day = today.day
        birth_month = birthdate.month
        birth_day = birthdate.day

        #Calculating the year difference
        year_diff = today.year - birthdate.year

        #Validating the month, and day for acurate age calculation.
        if (today_month, today_day) < (birth_month, birth_day):
            age = year_diff - 1

        else:
            age = year_diff


        return age

