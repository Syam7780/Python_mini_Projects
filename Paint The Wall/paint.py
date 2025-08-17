import math
h=int(input("enter the height."))
w=int(input("enter the width."))
c=5
def paint(height,width,coverage):
    total=(height*width)/coverage
    total=math.ceil(total)
    print(f"You'll need {total} cans to paint the wall.")
paint(width=w,height=h,coverage=c)