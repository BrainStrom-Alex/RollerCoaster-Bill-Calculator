print("Welcome to rollercoaster ride!")
height = int(input("Please Enter your height in cm? "))
bill = int

if height>= 120:
    print("You can ride on the rollercoaster.")
    age = int(input("Please Enter your age: "))

    if age <= 12:
        print("Child ticket is $5.")
        bill = 5
    elif age <= 18:
        print("Youth ticket is $7.")
        bill = 7
    else:
        print("Adult ticket is $9.")
        bill = 9
    picture = input("Do you want to click pictures on rollercoaster. Type y for Yes and n for No: ")
    if picture == "y":
        t_bill = bill+3
        print(f"Your total bill is ${t_bill}")
        print("Enjoy the ride!")
    if picture == "n":
        print(f"Your bill is ${bill}")
        print("Enjoy the ride!")

else:
    print("Sorry,")
    print("You cannot ride on the rollercoaster.")
    print("Get taller to ride on it.")
    print("Thank You")
