# simple age calculator 

current_year = 2026
birth_year = int(input("enter your birth year (e.g., 2008): "))

if birth_year > current_year or birth_year < 1900:
  print("please enter a valid birth year.")
else:
  age = current_year - birth_year
  print(f"you are approximately {age} year old in {current_year}.")
