"""
name = input("Enter your name: ")
age = input("Enter your age: ")
if not age.isdigit():
    print("Please enter a valid age.")
else:
    age = int(age)
    profession = input("Enter your current profession: ")
    if profession.strip() == "":
        print("Please enter a valid profession.")
        profession = input("Enter your current profession: ")

    career_path = input("Enter your desired career path: ")
    if career_path.strip() == "":
        print("Please enter a valid career path.")
    else:
        interest_area = input("Enter your area of interest: ")
        if interest_area.strip() == "":
            print("Please enter a valid interest area.")
        else:
            print(f"My name is {name}. I am {age} years old. I work as a {profession} and aspire to become a {career_path} in the {interest_area} field.")
"""
"""
age = int(input("Enter your age: "))
experience = input("Do you have programming experience? ")
completed = input("Have you completed beginner Python? ")

# TODO: nest three if statements checking age >= 18, experience == "Yes", and completed == "Yes"
# Print "You can join the advanced course" only if all three pass
# Otherwise print a helpful message explaining what's missing

if age >= 18:
    if experience == "Yes":
        if completed == "Yes":
            print ("You can join the advanced couese")
        else:
            print ("You have to complete the Beginners Course first")
    else:
        print("You have to have programming experience")
else:
    print ("You must be at least 18")

"""
experience = input("What is your experience level? (Beginner/Intermediate/Advanced): ")


# TODO: use if/elif/else to print the right recommendation for each level    
if experience == "Beginner":
    print("We recommend starting with our beginner course.")
elif experience == "Intermediate":
    print("We recommend our intermediate course.")
elif experience == "Advanced":
    print("You can join our advanced course.")
else:
    print("Please enter a valid experience level.")Be