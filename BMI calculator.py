weight=float(input("Enter your weight (K.G) : "))
height=float(input("Enter your height (M) :"))
bmi=weight/(height*height)
if bmi <18.5:
    print(f"your Bmi {bmi :.2f} Under weight")
elif bmi<=24.9:
    print(f" your Bmi {bmi :.2f}  Normal weight")
elif bmi <=29.9:
    print(f"Your Bmi is {bmi:.2f} Overweight")
else:
    print("Oebse")

    