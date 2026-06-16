# Get user details
first_name = input("First Name: ")
last_name = input("Last Name: ")
state = input("State: ")
lga = input("LGA: ")
course = input("Course: ")

# Combine data into one simple line
user_data = first_name + " " + last_name + ", " + state + ", " + lga + ", " + course + "\n"

# Open, write, and close the file simply
file = open("names.txt", "a")
file.write(user_data)
file.close()

print("Data saved!")

# Open and read the file simply
file = open("names.txt", "r")
print(file.read())
file.close()
