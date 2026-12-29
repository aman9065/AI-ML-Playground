# string examples

# example 1

customer_name = "   aman kumar   "
email = "AMAN@GMAIL.COM"
phone = "9876543210"
# Your tasks:
# 1. Remove unnecessary spaces from the customer name.
# 2. Convert the name into title case.
# 3. Convert email into lowercase.
# 4. Check whether email contains @.
# 5. Check whether feedback contains "excellent" regardless of capitalization.
# 6. Extract the last four digits of the phone.
# 7. Print all information using an f-string.

# solution:

customer_name = "   aman kumar   "
email = "AMAN@GMAIL.COM"
phone = "9876543210"

# Clean customer name
clean_name = customer_name.strip().title()

# Clean email
clean_email = email.strip().lower()

# Check email format
if "@" in clean_email:
    email_status = "Valid basic format"
else:
    email_status = "Invalid email"

# Extract last four digits
last_four_digits = phone[-4:]

# Display customer information
print("Customer Information")
print("--------------------")
print(f"Name: {clean_name}")
print(f"Email: {clean_email}")
print(f"Email Status: {email_status}")
print(f"Phone Last Four Digits: {last_four_digits}")

# example 2
employee_name = "  AMAN KUMAR  "
employee_email = "AMAN@COMPANY.COM"
employee_id = "emp-2026-105"
department = "DATA ANALYTICS"
feedback = "AMAN IS A GOOD EMPLOYEE AND GOOD TEAM PLAYER"

# Your tasks:
# 1. Remove unnecessary spaces from the employee name.
# 2. Convert the employee name into title case.
# 3. Convert the email into lowercase.
# 4. Convert the employee ID into uppercase.
# 5. Convert the department into title case.
# 6. Count how many times "GOOD" appears in feedback (case-insensitive).
# 7. Check whether the employee ID starts with "EMP".

# solution:

employee_name = "  AMAN KUMAR  "
employee_email = "AMAN@COMPANY.COM"
employee_id = "emp-2026-105"
department = "DATA ANALYTICS"
feedback = "AMAN IS A GOOD EMPLOYEE AND GOOD TEAM PLAYER"


clean_employee_name=employee_name.strip().title()
clean_email=employee_email.lower()
clean_employee_id=employee_id.upper()
clean_department=department.title()
good_count=feedback.lower().count("good")
if clean_employee_id.startswith("EMP"):
    id_satus="valid"
else:
    id_satus="invalid"
print("Employee Information")
print("--------------------")    
print(f"Name: {clean_employee_name}")
print(f"Email: {clean_email}")
print(f"Employee ID: {clean_employee_id}")
print(f"Department: {clean_department}")
print(f"Feedback: {feedback}")
print(f"Count of 'GOOD' in feedback: {good_count}")
print(f"Employee ID Status: {id_satus}")

