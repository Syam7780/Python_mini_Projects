height=float(input("enter your height in meters(m): "))
weight=int(input("enter your weight in kgs(kg): "))
bmi=weight/height**2
bmi=round(bmi,2)
print("Body Mas Index is {:.2f} ".format(bmi) )

# day-3 expansion of bim calculator  using nested if/else.

if bmi <18.5: 
    print(f"your BMI is{bmi} ,you are under weight")
elif bmi < 25: # elif bmi >=18.5 and <25:
    print(f"your BMI is {bmi}, your weight is normal")
elif bmi < 30: # elif bmi >=25 and <30
    print(f"your BMI is {bmi},your are slightly over weight")
elif bmi < 35:
    print(f"your BMI is {bmi},you are  obese")
else:
    print(f"your BMI is {bmi},you are clinically obese")