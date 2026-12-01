import math
import random
import datetime

 # from math import sqrt, pow, pi

print(math.sqrt(16))

print(math.pow(2, 3))

print (math.pi)

courses = ["Python", "Java", "C++", "JavaScript"]
choice = random.choice(courses)
print(choice in courses)

date = datetime.datetime.now()
print(date, date.year, date.month, date.day, date.hour, date.minute, date.second) 
print (f"Course completed at {date.strftime('%Y-%m-%d %H:%M:%S')}")
print (random.randint(1, 100))
