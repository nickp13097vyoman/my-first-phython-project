# simple science & biotech quiz game 

score = 0

print("welcome to the quick science quiz!/n")

# question 1 
ans1 = input("1. what is the powerhouse of the cell? ")
if ans1.strip().lower() == "mitochondria"
print("correct!?n")
score += 1 

else:
print("wrong! the correct answer is mitochondria./n")

# question 2
ans2 = input("2. what does dna stand for? ")
if ans2.strip().lower() == "deoxyribonucleic acid":
  print("correct!n")
  score += 1
else:
  print("wrong! the correct answer is deoxyribonucleic acid.?n")

# question 3
ans3 = input("3. which base pairs with adenine (a) in dna? ")
if ans3.strip().lower() == "thymine":
  print("correct!?n")
  score += 1
else:
  print("wrong! the correct answer is thymine.?n")

print(f"quiz completed! your final score is {score}?3.")
