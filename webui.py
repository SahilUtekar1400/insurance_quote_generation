import streamlit as st
from datetime import date
from applicantdata import Applicant
from productinfo import ProductDetails
from discounts import DiscountChecking
from plandata import PlanInfo

plan_options = {
    "Single Plan" : 1,
    "Family Plan" : 2,
    "Wealth Plan" : 3
}

plantype = ['Self','Non Self']

paytype = {
    'Limited Pay': 'LP',
    'Regular Pay': 'RP',
    'Single Pay': 'SP'
}

today = date.today()

max_age = date(today.year - 19, today.month, today.day + 1)
min_age = date(today.year - 66, today.month, today.day + 1)

gender_list = {
    'Male' : 'M',
    'Female' : 'F',
    'Other' : 'O'
}

education_list = ['10th','12th','Graduate','Post Graduate','Chartered Accountant','Doctor/Dentist','Illiterate']

occupation_list = ['Salaried','Self Employed','Business']

residential_list = {
    "Resident Indian" : "RI",
    "Non-Resident Indian" : "NRI"
}

marrital_options = ['Unmarried','Married','Single Mother','Divorced']

paying_method = {
    'Annualy': "A",
    "Semi Annualy": "SA",
    "Quarterly": "Q",
    "Monthly": "M"
}

min_polterm = 5
max_polterm = 30
min_ppt = min_polterm - 1
max_ppt = max_polterm - 1

multiplier_list = [5,7,10,12,15]

st.set_page_config(page_title="Get your cover!", layout="wide")

product_name = "Life Term Supreme Cover"

st.title(product_name)

#Setting up plan details
st.subheader("Plan Details")

col1, col2 = st.columns(2)

with col1:
    plan_type = st.selectbox(label="Plan Type",options=plantype)
    plan_op = st.selectbox(label="Plan Options",options=plan_options)
    plan_no = plan_options[plan_op]

with col2:
    pay_type = st.selectbox(label='Pay Type',options=paytype)

plan = PlanInfo(product_name,18,60,85,paytype[pay_type],plan_op,plan_type)


#Setting up Customer informations
st.subheader("Customer Details")

col1, col2 = st.columns(2)

with col1:
    f_name = st.text_input("First Name")
    dob = st.date_input(label="Date of Birth",min_value=min_age,max_value=max_age)
    lifestyle = st.checkbox("Smoker")
    occupation = st.selectbox(label="Occupation",options=occupation_list)
    marital_status = st.selectbox(label="Marital Status",options=marrital_options)
    residential_status = st.selectbox(label="Residency",options=residential_list)


with col2:
    l_name = st.text_input("Last Name")
    gender = st.selectbox(label="Gender",options=gender_list)
    education = st.selectbox(label="Education",options=education_list)
    annual_income = st.number_input("Annual Income")

    if residential_list[residential_status] == 'RI':
        country_list = ['India']
    else:
        country_list = ['Argentina','Brazil','China','Russia','USA','London']

    country = st.selectbox(label="Country",options=country_list)

customer_details = Applicant(f_name,l_name,dob,gender,lifestyle,education,occupation,annual_income,residential_status,country,marital_status)
age = customer_details.age_calculation()

# setting Product Details
st.subheader("Product Details")

col1, col2 = st.columns(2)

with col1:
    premium = st.number_input("Annual Premium")
    polterm = st.selectbox(label='Policy Term',options=range(min_polterm,min(max_polterm + 1,85-age)))
    multiplier = st.selectbox(label="Base Multiplier",options=multiplier_list)
    

with col2:
    ppt = st.selectbox(label='Premium Paying Term',options=range(min_ppt,polterm))
    pay_frequency = st.selectbox(label='Payment Frequency',options=paying_method)

product_details = ProductDetails(premium,polterm,ppt,multiplier,pay_frequency,plan_no)

if plan.eligibility_checker(age,polterm):
    st.error("The product is not available")

    