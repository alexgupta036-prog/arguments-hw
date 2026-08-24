def greetings(name):
    print(f"WELCOME {name} NICE TO MEET YOU")
    


def reservation(want):
    want = want.strip().upper()
    if want == "YES":
        print("Ask an associate for a table")
        full = input("Are all tables full? ").strip().upper()

        if full == "YES":
            print("You may have to wait")
            while full == "YES":
                full = input("Are all tables full? ").strip().upper()
        else:
            print("You can be seated right away")
    else:
        print("No reservation needed")


        

name = input("ENTER YOUR NAME AT ONCE: ")
want = input("DO YOU WANT A RESERVATION: ").strip().upper()


greetings(name)
reservation(want)

total = int(input("Enter your total bill: "))
tip = int(input("Enter what you want to tip (no precentage): "))
tax = total//9
total_bill = total + tip + tax
print(f"Your total bill is {total_bill}")

print("")
print("="*40)
print("BILL")
print(f"Your total amount is {total_bill}") 
print(f"Your original bill was {total} and tip amount was ${tip}")
print(f"Your tax amount was {tax}")
print(f"Have a good day {name} we hope to see you again")
print("*"*40)
print("="*40)
