heights=input("enter students height.").split(" ")
total_heights=0
for h in heights:
    total_heights+=int(h)
len=0
for y in heights:
    len+=1
avg_height=total_heights/len
print(f"average height is {avg_height}")