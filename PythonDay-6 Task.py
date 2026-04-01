#Task:1
#-------------
class User:
    def __init__(self):
        self.__user_name = None
        self.__pwd = None

    def set_user(self, user_name, pwd):
        self.__user_name = user_name
        self.__pwd = pwd

    def get_user(self):
        return self.__user_name

    def register(self):
        print(f"Registering user: {self.__user_name}")

    def login(self):
        print(f"Logging in: {self.__user_name}")

# --- Test Case ---
user1 = User()
user1.set_user("john", "secret123")
user1.register()
user1.login()

#Task:2
#--------
# Parent Class
class User:
    def register(self):
        print("User registered")

    def login(self):
        print("User logged in")

# Child Class 1
class Student(User):
    def student_greet(self):
        print("Hello Student")

# Child Class 2
class Faculty(User):
    def faculty_greet(self):
        print("Hello Faculty")

# Multilevel Child Class
class TempFaculty(Faculty):
    def tempFaculty_greet(self):
        print("Hello Temp Faculty")
# Practice: Call all methods using objects ---

print("--- Student Object ---")
s = Student()
s.register()       # Parent Method
s.login()          # Parent Method
s.student_greet()  # Own Method

print("\n--- Faculty Object ---")
f = Faculty()
f.login()          # Parent Method
f.faculty_greet()  # Own Method

print("\n--- Temp Faculty Object ---")
tf = TempFaculty()
tf.register()      # Grandparent Method
tf.faculty_greet() # Parent Method
tf.tempFaculty_greet() # Own Method

#Task-3
#--------
# Parent Class
class User:
    def greet(self):
        print("Welcome User")

# Child Class 1
class Student(User):
    def greet(self):
        print("Welcome Student")

# Child Class 2
class Faculty(User):
    def greet(self):
        print("Welcome Faculty")

#Testing the Override :-
student = Student()
faculty = Faculty()

student.greet()
faculty.greet()

#Task:4
#-------
class User:
    def register(self):
        print("registered")
        return self

    def login(self):
        print("logined")
        return self

    def greet(self):
        print("enjoy everyone")
        return self

# Example usage with method chaining:
user = User()
user.login().greet().register()

#Task:-5
#Mini Project:-
#---------------
class User:
    users_count = 0

    def __init__(self, username, email):
        self.__username = username
        self.__email = email
        self.__is_logged_in = False
        User.users_count += 1
        print(f"User {self.__username} created. Total users: {User.users_count}")

    def get_username(self):
        return self.__username

    def login(self):
        self.__is_logged_in = True
        print(f"{self.__username} logged in.")
        return self

    def register(self):
        print(f"{self.__username} registered with email {self.__email}.")
        return self

    def greet(self):
        print(f"Hello, I am a user named {self.__username}.")
        return self


# Inherit: Student
class Student(User):
    def greet(self):
        print(f"Hi, I'm a student named {self.get_username()}.")
        return self


# Inherit: Faculty
class Faculty(User):
    def greet(self):
        print(f"Hello, I'm a faculty member named {self.get_username()}.")
        return self


print("--- Initializing Users ---")
student1 = Student("adarsh", "adarsh@example.com")
faculty1 = Faculty("Dr.kl", "kl@university.edu")

print("\n--- Testing Method Chaining ---")
student1.login().greet().register()
print("-" * 20)
faculty1.login().greet().register()