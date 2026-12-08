print("1. celsius to fahrenheit")
print("2. fahrenheit to celsius")

choice + input("choose an option (1 or 2): ")

if choice == "1":
   celsius = float(input("enter temperature in celsius: "))
fahrenhiet = (celsius * 9/5) + 32 
print(f"{celsius}°c is equal to {fahrenheit:.2f}°f")
elif choice == "2":
fahrenhiet = float(input("enter temperature in fahenhiet: "))
celsius = (fahrenhiet - 32) * 5/9
print(f"{fahrenheit}°f is equal to {celsius:2f}°c")
else:
print("invalid choice. please enter 1 or 2.")
