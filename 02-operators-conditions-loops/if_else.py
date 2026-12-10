# If - Else with the help of a Login system:
email = "ali@gmail.com"
password = "12345"

user_email = input("Email: ")
user_password = input("Password: ")

if user_email == email and user_password == password:
    print("Welcome to the app!")
# one last chance to the user using elif if email is right:
elif user_email == email and user_password != password:
    user_password = input("Enter password again: ")
    # Nested If-Else:
    if user_password == password:
        # Welcome user:
        print("Welcome, Finally!!")
    else:
        # tell the user that he can't login now
        print("Sorry, you failed!")

else:
    print("The credencials are wrong.")