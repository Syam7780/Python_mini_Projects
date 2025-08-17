import random
import datetime as dt
import smtplib
import pandas as pd

data = pd.read_csv("./birthdays.csv")
print("")
dit = {
    (key.month, key.day): [key.email, key["name"] ] for index, key in data.iterrows()
}

now = dt.datetime.now()
today = (now.month, now.day)


def choose_letter():
    letter = random.choice(["letter_1", "letter_2", "letter_3"])
    with open(f"./{letter}.txt", "r") as file:
        msg = file.read()
        msg = msg.replace("[NAME]", dit[today][1])
        return msg


def send_mail(content):
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user="magnet4791@gmail.com", password="jcoofoklblquygpc")
        connection.sendmail(from_addr="magnet4791@gmail.com", to_addrs="bhattulabhattula1@gmail.com",
                            msg=f"Subject:Happy Birthday\n\n{content}")


if today in dit:
    msg = choose_letter()
    send_mail(msg)






