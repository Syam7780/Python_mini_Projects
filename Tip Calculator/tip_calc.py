print("welcome to the tip calculator.")
amt=float(input("what was the total bill.$"))
tip=int(input("what percentage tip would you like to give 10,12 or 15. "))
ppl=int(input("how many peoples to split the bill."))
pay=(tip/100)*amt + amt
e_pay=pay/ppl
print("total bill was:$",pay)
print("each person should pay:$",e_pay)