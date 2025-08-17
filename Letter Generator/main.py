n = open(file="./input/names/invited_names.txt", mode="r")
f = open(file="./input/letters/starting_letter.txt", mode="r")
data = f.read()
content = data
for name in n:
    new_name = name.replace("\n", "")
    data = content.replace("[name]", name)
    letter = open(file="./output/redytosend/letter_for_"+new_name+".txt", mode="w")
    letter.write(data)
    letter.close()
    print(data)
f.close()
n.close()


