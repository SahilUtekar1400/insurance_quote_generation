from datetime import date

class DiscountChecking:

    def __init__(self,salaried_percentage,preferred_percentage,employee_percentage):
        self.salaried_dis = salaried_percentage
        self.preferred_dis = preferred_percentage
        self.employee_dis = employee_percentage

    def salaried_checking(self,base_premium,occupation,age):
        
        #validating the occupation to be salaried and required age
        if occupation == "Salaried" and age >= 20:
            self.salaried_dis = 5/100
            disc_premium = base_premium * self.salaried_dis
        
        else:
            self.salaried_dis = 0/100
            disc_premium = base_premium * self.salaried_dis

        return disc_premium
    
    def preferred_checking(self,base_premium,excisting_policy_no,policy_type,policy_date):

        policy_no = ['A1234','A2341','A3412','A4123','B1234','B2341','B3412','B4123']
        type = ['Motor','Health']

        #validating lifetime discount logic
        if excisting_policy_no in policy_no and policy_type in type and policy_date < date.today():
            self.preferred_dis = 5/100
            disc_premium = base_premium * self.preferred_dis
        
        else:
            self.salaried_dis = 0/100
            disc_premium = base_premium * self.preferred_dis

        return disc_premium