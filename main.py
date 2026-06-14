import json
import random
import string
from pathlib import Path #to access the json file



class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                try:
                    data = json.load(fs)
                except json.JSONDecodeError:
                    data = []
        else:
            print("no such file exist ")
    except Exception as err:
        print(f"an exception occured as {err}")

    @staticmethod
    def update():
        with open(Bank.database,"w") as fs:
            fs.write(json.dumps(Bank.data))
    @classmethod
    def __createaccount(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=10)
        spchar = random.choices("~!@#$%^&*()", k=1)
        id = num 
        random.shuffle(id)  # randomly shuffle the list
        return "".join(id)



    def Createaccount(self):
        info = {
            "name": input("Enter your name:-"),
            "age": int(input("Enter your age:-")),
            "email": (input("Enter your Email id:-")),
            "pin": int(input("Enter your pin:-")),
            "accountno": Bank.__createaccount(),
            "balance": 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("Account has created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Note down your account number")
            Bank.data.append(info)
            Bank.update()

    def Depositmoney(self):
        accnumber = input("Enter your account number:-")
        pin = int(input("Enter your pin"))
        # find account
        for acct in Bank.data:
            if acct.get("accountno") == accnumber and acct.get("pin") == pin:
                amount = float(input("Enter amount to deposit:-"))
                if amount <= 0:
                    print("Invalid amount")
                    return
                acct["balance"] = acct.get("balance", 0) + amount
                Bank.update()
                print(f"Deposited {amount}. New balance: {acct['balance']}")
                return
        print("Account not found or invalid pin")

    def Withdrawmoney(self):
        accnumber = input("Enter your account number:-")
        pin = int(input("Enter your pin"))
        for acct in Bank.data:
            if acct.get("accountno") == accnumber and acct.get("pin") == pin:
                amount = float(input("Enter amount to withdraw:-"))
                if amount <= 0:
                    print("Invalid amount")
                    return
                if acct.get("balance", 0) < amount:
                    print("Insufficient balance")
                    return
                acct["balance"] = acct.get("balance", 0) - amount
                Bank.update()
                print(f"Withdrew {amount}. New balance: {acct['balance']}")
                return
        print("Account not found or invalid pin")

    def ShowDetails(self):
        accnumber = input("Enter your account number:-")
        pin = int(input("Enter your pin:-"))
        for acct in Bank.data:
            if acct.get("accountno") == accnumber and acct.get("pin") == pin:
                print("Account details:")
                print(f"Name: {acct.get('name')}")
                print(f"Age: {acct.get('age')}")
                print(f"Email: {acct.get('email')}")
                print(f"Account No: {acct.get('accountno')}")
                print(f"Balance: {acct.get('balance')}")
                return
        print("Account not found or invalid pin")

    def updatingdetail(self):
        accnumber = input("Enter your account number:-")
        pin = int(input("Enter your pin:-"))
        for acct in Bank.data:
            if acct.get("accountno") == accnumber and acct.get("pin") == pin:
                print("What would you like to update? Options: name, email, age, pin, all")
                choice = input("Enter choice (comma-separated for multiple): ").lower()
                choices = [c.strip() for c in choice.split(",") if c.strip()]
                print("Leave blank to keep current value.")
                if "name" in choices or "all" in choices:
                    name = input(f"Enter new name ({acct.get('name')}):-")
                    if name.strip():
                        acct["name"] = name
                if "email" in choices or "all" in choices:
                    email = input(f"Enter new email ({acct.get('email')}):-")
                    if email.strip():
                        acct["email"] = email
                if "age" in choices or "all" in choices:
                    new_age = input(f"Enter new age ({acct.get('age')}):-")
                    if new_age.strip():
                        if new_age.isdigit() and int(new_age) >= 18:
                            acct["age"] = int(new_age)
                        else:
                            print("Invalid age; keeping old age.")
                if "pin" in choices or "all" in choices:
                    new_pin = input("Enter new 4-digit pin:-")
                    if new_pin.strip():
                        if new_pin.isdigit() and len(new_pin) == 4:
                            acct["pin"] = int(new_pin)
                        else:
                            print("Invalid new pin, keeping old pin.")
                Bank.update()
                print("Details updated.")
                return
        print("Account not found or invalid pin")

    def Deletingaccount(self):
        accnumber = input("Enter your account number:-")
        pin = int(input("Enter your pin:-"))
        for index, acct in enumerate(Bank.data):
            if acct.get("accountno") == accnumber and acct.get("pin") == pin:
                confirm = input("Are you sure you want to delete this account? (yes/no):-")
                if confirm.lower() == "yes":
                    Bank.data.pop(index)
                    Bank.update()
                    print("Account deleted.")
                else:
                    print("Account not deleted.")
                return
        print("Account not found or invalid pin")


if __name__ == "__main__":
    user = Bank()
    print("press 1 for Creating an account")
    print("press 2 for Depositting the money in the bank")
    print("press 3 for Withdrawing the money")
    print("press 4 for Details ")
    print("press 5 for Updating the details ")
    print("press 6 for Deleting your account")

    check = int(input("tell your response :-"))

    if check == 1:
        user.Createaccount()
    if check == 2:
        user.Depositmoney()
    if check == 3:
        user.Withdrawmoney()
    if check == 4:
        user.ShowDetails()
    if check == 5:
        user.updatingdetail()
    if check == 6:
        user.Deletingaccount()
          