number=int(input("enter the number: "))
first_digit=number%10
number=int(number/10)
second_digit=number%10
print(first_digit+second_digit)

#second method using str object notation
number=input("enter two digit number")
first_digit=int(number[0])
second_digit=int(number[1])
print(first_digit+second_digit)


