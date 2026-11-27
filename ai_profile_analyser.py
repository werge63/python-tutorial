name = input("Enter your name: ")
interests_raw = input("Enter your interests, separated by commas: ")

#  clean the name (strip spaces)
name = name.strip()

# split interests_raw into a list, stripping spaces from each interest
interests = interests_raw.split(",")
for interest in interests:
    interest = interest.strip()

# als Einzeiler:
# interests = [interest.strip() for interest in interests_raw.split(",")]

# build a profile dictionary with "name" and "interests"
profile = {"name": name, "interests": interests}

# print the profile clearly, looping through interests
print(f"Name: {profile['name']}")
print("Interests:")
for interest in profile["interests"]:
    print(f"  - {interest}")



