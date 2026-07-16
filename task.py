# from datetime import date


# dob = input("Enter your date of birth (DD-MM-YYYY): ")


# day,month,year = map(int, dob.split("-"))

# today = date.today()


# age = today.year - year

# if (today.month, today.day) < (month, day):
#     age -= 1

# print("Age:", age, "years")



# dob = input("Enter your DOB (YYYY-MM-DD): ")
# birth_date = datetime.strptime(dob, "%Y-%m-%d")
# current_date = datetime.today()
# time_difference = current_date - birth_date
# days = time_difference.days
# print("Total days lived:", days, "days")



#age 

# from datetime import date, datetime
# dob = input("Enter your DOB (YYYY-MM-DD): ")
# def calculate_age(dob):
   
#     year,month,day = map(int, dob.split("-"))
#     today = date.today()
#     age = today.year - year
#     if (today.month, today.day) < (month, day):
#         age -= 1
#     return age
# a=calculate_age(dob)
# print("Age:", a, "years")



# #days lived

from datetime import datetime


# dob = input("Enter your DOB (YYYY-MM-DD): ")
# def calculate_days_lived(dob):
#     birth_date = datetime.strptime(dob, "%Y-%m-%d")
#     current_date = datetime.today()
#     time_difference = current_date - birth_date
#     days = time_difference.days
#     return days
# d=calculate_days_lived(dob)
# print("Total days lived:", d, "days")


event = input("Enter your event date (YYYY-MM-DD): ")
def calculate_days_until_event(event):
    event_date = datetime.strptime(event, "%Y-%m-%d")
    current_date = datetime.today()
    time_difference = event_date - current_date
    days_until_event = time_difference.days
    return days_until_event
print("Total days until event:", calculate_days_until_event(event), "days")
print("total hours until event:", calculate_days_until_event(event)*24, "hours" )
print("total minutes until event:", calculate_days_until_event(event)*24*60, "minutes" )
