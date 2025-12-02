##################### Normal Starting Project ######################

# 1. Update the birthdays.csv with your friends & family's details. 
# HINT: Make sure one of the entries matches today's date for testing purposes. e.g.
#name,email,year,month,day
#YourName,your_own@email.com,today_year,today_month,today_day

# 2. Check if today matches a birthday in the birthdays.csv
# HINT 1: Create a tuple from today's month and day using datetime. e.g.
# today = (today_month, today_day)

# HINT 2: Use pandas to read the birthdays.csv

# HINT 3: Use dictionary comprehension to create a dictionary from birthday.csv that is formated like this:
# birthdays_dict = {
#     (birthday_month, birthday_day): data_row
# }
#Dictionary comprehension template for pandas DataFrame looks like this:
# new_dict = {new_key: new_value for (index, data_row) in data.iterrows()}
#e.g. if the birthdays.csv looked like this:
# name,email,year,month,day
# Angela,angela@email.com,1995,12,24
#Then the birthdays_dict should look like this:
# birthdays_dict = {
#     (12, 24): Angela,angela@email.com,1995,12,24
# }

#HINT 4: Then you could compare and see if today's month/day tuple matches one of the keys in birthday_dict like this:
# if (today_month, today_day) in birthdays_dict:

# 3. If there is a match, pick a random letter (letter_1.txt/letter_2.txt/letter_3.txt) from letter_templates and replace the [NAME] with the person's actual name from birthdays.csv
# HINT 1: Think about the relative file path to open each letter. 
# HINT 2: Use the random module to get a number between 1-3 to pick a randome letter.
# HINT 3: Use the replace() method to replace [NAME] with the actual name. https://www.w3schools.com/python/ref_string_replace.asp

# 4. Send the letter generated in step 3 to that person's email address.
# HINT 1: Gmail(smtp.gmail.com), Yahoo(smtp.mail.yahoo.com), Hotmail(smtp.live.com), Outlook(smtp-mail.outlook.com)
# HINT 2: Remember to call .starttls()
# HINT 3: Remember to login to your email service with email/password. Make sure your security setting is set to allow less secure apps.
# HINT 4: The message should have the Subject: Happy Birthday then after \n\n The Message Bfrom




from datetime import datetime
import pandas
import random
import smtplib

today = datetime.now()
today_tuple = (today.month,today.day)

print(today_tuple)

data = pandas.read_csv("birthdays.csv")
birthdays_dict = {( data_row["month"],data_row["day"]) : data_row for (index,data_row) in data.iterrows() }

# personalized_content = None
# birthdays_person = None

if today_tuple in birthdays_dict:
    birthdays_person = birthdays_dict[today_tuple]

    print(birthdays_person)

    letter_file_name = f"letter_templates/letter_{random.randint(1,3)}.txt"
    with open ( letter_file_name) as letter_file:
        contents = letter_file.read()
        personalized_content = contents.replace("[name]",birthdays_person["name"])

email = "mudassar.ibrahim2022@gmail.com"
password = "wlqa sfbb tcyw lrts"

try:
 connection = smtplib.SMTP("smtp.gmail.com",587)
 connection.starttls()
 connection.login(user=email,password=password)

 subject = "happy birthday"
 message = f"subject:{subject}\n\n{personalized_content}"

 connection.sendmail(from_addr=email,to_addrs=birthdays_person["email"],msg=message)
 print("done")
except Exception as e:
 print("today is not birthday")
 print(e)
finally:
 connection.quit()



# from datetime import date
# import pandas
# import random
# import smtplib

# # Get today's date
# today = date.today()
# today_tuple = (today.month, today.day)

# # Read the birthdays CSV
# data = pandas.read_csv("birthdays.csv")
# birthdays_dict = {
#     (data_row["month"], data_row["day"]): data_row
#     for (index, data_row) in data.iterrows()
# }

# # Check if today's date matches a birthday
# if today_tuple in birthdays_dict:
#     birthday_person = birthdays_dict[today_tuple]

#     # Select and personalize a random birthday letter
#     letter_file_name = f"letter_templates/letter_{random.randint(1, 3)}.txt"
#     with open(letter_file_name) as letter_file:
#         contents = letter_file.read()
#         personalized_content = contents.replace("[name]", birthday_person["name"])

#     # Email credentials
#     email = "mudassar.ibrahim2022@gmail.com"
#     password = "wlqa sfbb tcyw lrts"

#     # Try sending the email
#     try:
#         connection = smtplib.SMTP("smtp.gmail.com", 587)
#         connection.starttls()
#         connection.login(user=email, password=password)

#         subject = "Happy Birthday!"
#         message = f"Subject: {subject}\n\n{personalized_content}"

#         connection.sendmail(
#             from_addr=email, 
#             to_addrs=birthday_person["email"], 
#             msg=message
#         )
#         print(f"Email sent successfully to {birthday_person['name']}!")
#     except Exception as e:
#         print(f"An error occurred: {e}")
#     finally:
#         connection.quit()
# else:
#     print("No birthdays today.")
