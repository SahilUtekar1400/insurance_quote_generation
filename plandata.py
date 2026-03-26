class PlanInfo:

    def __init__(self,product_name,min_entry_age,max_entry_age,max_maturity_age,pay_type,plan_options,plan_type):

        self.p_name = product_name
        self.min_age = min_entry_age
        self.max_age = max_entry_age
        self.maturity_age = max_maturity_age
        self.paytype = pay_type
        self.plan_op = plan_options
        self.plan_type = plan_type

    def eligibility_checker(self,age,policy_term):

        #Validating the age restriction.
        if self.min_age > age or self.max_age < age:
            return True
        
        #Checking the maturity time.
        if self.maturity_age < age + policy_term:
            return True
        
        