
class ProductDetails:
    
    def __init__(self,annual_premium,policy_term,premium_paying_term,base_multiplier,payment_frequency,product_options):
        self.annual_premium = annual_premium
        self.polterm = policy_term
        self.ppt = premium_paying_term
        self.base_multiple = base_multiplier
        self.pay_freq = payment_frequency
        self.product_op = product_options

    def premium_calculator(self,plan_option):

        if plan_option == 1:
            self.base_multiple = 10
            life_cover = self.annual_premium * self.base_multiple

        elif plan_option == 2:
            self.base_multiple = 12
            life_cover = self.annual_premium * self.base_multiple

        elif plan_option == 3:
            self.base_multiple = 15
            life_cover = self.annual_premium * self.base_multiple

        return life_cover