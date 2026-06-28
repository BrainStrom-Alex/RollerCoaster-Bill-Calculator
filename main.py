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