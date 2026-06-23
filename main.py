import json # javascript object notation
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database,"r") as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exists.")
    except Exception as err:
        print(f"An exception occured as {err}.")

    @classmethod
    def __update(cls):
        with open(cls.database,"w") as fs:
            fs.write(json.dumps(cls.data,indent=4))

    @classmethod
    def __accountNoGenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)
    

    def Createaccount(self):
        info = {
            "name" : input("Tell your name : "),
            "age" : int(input("Tell your age : ")),
            "email" : input("Tell your email : "),
            "pin" : int(input("Tell your 4 digit pin : ")),
            "accountNo" : Bank.__accountNoGenerate(),
            "balance" : 0
        }
        if(info["age"] < 18 or len(str(info["pin"])) != 4):
            print("Sorry you cannot create your account.")
        else:
            print("Account has been created successfully.")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Please note down your account number.")
            Bank.data.append(info)
            Bank.__update()

    def Depositmoney(self):
        accnumber = input("Please tell your account no : ")
        pin = int(input("Please tell your pin : "))
        userdata = [i for i in Bank.data if i["accountNo"] == accnumber and i["pin"] == pin]

        if not userdata:
            print("Sorry no data found.")
        else:
            amount = int(input("How much amount you want to deposit : "))
            if amount > 100000 or amount <= 0:
                print("Can't deposit...")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print(f"{amount} deposited successfully to your account number {userdata[0]['accountNo']}")


    def Withdrawmoney(self):
        accnumber = input("Please tell your account no : ")
        pin = int(input("Please tell your pin : "))
        userdata = [i for i in Bank.data if i["accountNo"] == accnumber and i["pin"] == pin]

        if not userdata:
            print("Sorry no data found.")
        else:
            amount = int(input("How much amount you want to withdraw : "))
            if amount <= 0:
                print("Invalid amount...")
            elif amount > userdata[0]['balance']:
                print("Can't withdraw more than balance...")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print(f"{amount} withdrawn successfully from your account number {userdata[0]['accountNo']}")

    def Showdetails(self):
        accnumber = input("Please tell your account no : ")
        pin = int(input("Please tell your pin : "))
        userdata = [i for i in Bank.data if i["accountNo"] == accnumber and i["pin"] == pin]
        if not userdata:
            print("Sorry no data found.")
        else:
            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}")


    def Updatedetails(self):
        accnumber = input("Please tell your account no : ")
        pin = int(input("Please tell your pin : "))
        userdata = [i for i in Bank.data if i["accountNo"] == accnumber and i["pin"] == pin]
        if not userdata:
            print("Sorry no data found.")
        else:
            print("NOTE : You can only change your name, email and pin.")
            newdata = {
                "name" : input("Enter the new name or press enter to skip : "),
                "email" : input("Enter the new email or press enter to skip : "),
                "pin" : input("Enter the new pin or press enter to skip : ")
            }
            if newdata["name"] == "":
                newdata["name"] = userdata[0]["name"]
            if newdata["email"] == "":
                newdata["email"] = userdata[0]["email"]
            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]["pin"]

            newdata["age"] = userdata[0]["age"]
            newdata["accountNo"] = userdata[0]["accountNo"]
            newdata["balance"] = userdata[0]["balance"]
            while(len((newdata["pin"])) != 4):
                print("Your pin must have atleast 4 digits.")
                newdata["pin"] = userdata[0]["pin"]
                newdata["pin"] = input("Enter the new pin or press enter to skip : ")
            if type(newdata["pin"]) != int:
                newdata["pin"] = int(newdata["pin"])

            for i in newdata:
                if(newdata[i] == userdata[0][i]):
                    continue
                else:
                    userdata[0][i] = newdata[i]
            Bank.__update()
            print("Details updated successfully.")

    def Delete(self):
        accnumber = input("Please tell your account no : ")
        pin = int(input("Please tell your pin : "))
        userdata = [i for i in Bank.data if i["accountNo"] == accnumber and i["pin"] == pin]
        if not userdata:
            print("Sorry no data found.")
        else:
            check = input("Press y if you actually want to delete or press n :")
            if check == 'n' or check == 'N':
                print("Account not deleted")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account deleted successfully.")
                Bank.__update()


print("Press 1 for creating an account")
print("Press 2 for depositing money in the bank")
print("Press 3 for withdrawing money from the bank")
print("Press 4 for details")
print("Press 5 for updating the details")
print("Press 6 for deleting your bank account")

check = int(input("Tell your response : "))
user = Bank()
if check == 1:
    user.Createaccount()

if check == 2:
    user.Depositmoney()

if check == 3:
    user.Withdrawmoney()

if check == 4:
    user.Showdetails()

if check == 5:
    user.Updatedetails()

if check == 6:
    user.Delete()