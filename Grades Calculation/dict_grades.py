names={
    "jenny":71,
    "james":86,
    "jessica":91,
    "ash":90,
}

grades={}
for key in names:
    if names[key] >90:
        grades[key]="Outstanding"
    elif names[key]>80:
        grades[key]="Exceeds Expectations"
    elif names[key]>70:
        grades[key]="Acceptable"
    else:
        grades[key]="Fail"
print(grades)