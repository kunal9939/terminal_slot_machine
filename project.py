import random
import sys
import csv
from cryptography.fernet import Fernet
import os
 
symbols = ["🎰", "💎", "👑", "🚀", "💥", "🎉", "🔥", "💰", "🏆", "🌟", "✨", "😊", "👍", "🍀", "🔹"]
small_win = {"✨", "😊", "👍", "🍀", "🔹"}
big_win = {"🎉", "🔥", "💰", "🏆", "🌟"}
jackpot = {"🎰", "💎", "👑", "🚀", "💥"}
data_file = "credentials.csv"


def get_key():
    if not os.path.exists("key.txt"):
        key = Fernet.generate_key()
        with open("key.txt", "wb") as file:
            file.write(key)
            return Fernet(key)
        
    with open("key.txt", "rb") as key_file:
        key = key_file.read()
    return Fernet(key)


def check_username(username, users):
    return users.get(username)


def user_login():
    key_instance = get_key()

    try:
        with open(data_file, "r", newline='') as file:
            users = {row["username"] : row for row in csv.DictReader(file) if row.get("username")}
    except FileNotFoundError:
        print("No users registered yet!")
        return None, None


    for i in range(1, 4):
        username = input("\nEnter username: ")
        password = input("Enter password: ")

        row = check_username(username, users)
        if row:
            encoded_pass = row["password"].encode()
            decrypted_pass = key_instance.decrypt(encoded_pass).decode()

            if decrypted_pass == password:
                print("LogIn succesfull!!")
                return int(row["balance"]), username
        
        print(f"Wrong login credentials!!! {3 - i} attempts remaining!")
    print("\nLogin failed!!!!")
    return None, None



def user_register():
    key_instance = get_key()
    fieldname = ["username", "password", "balance"]

    users = {}
    if os.path.exists(data_file):
        with open(data_file, "r", newline='') as file:
            users = {row["username"] : row for row in csv.DictReader(file) if row.get("username")}

    for i in range(1, 4):
        username = input("\nEnter Username : ")
        password1 = input("Enter Password: ")
        password2 = input("Enter password again: ")
        
        if check_username(username, users):
            print(f"Username already exists! try another one! {3 - i} attempts reamaining!")
            continue
            
        if password1 != password2:
            print(f"Password did not match! try again! {3 - i} attempts reamaining!")
            continue
    
        encoded_pass = password1.encode()
        encrypted_pass = key_instance.encrypt(encoded_pass).decode()

        data = {
            "username" : username,
            "password" : encrypted_pass,
            "balance" : "0"
        }

        new_file = not os.path.exists(data_file)

        with open(data_file, "a", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldname)
            if new_file:
                writer.writeheader()
            writer.writerow(data)

        print("You registered successfully!")
        return 
    
    print("Too many failed attempts!!!")    
    return 



def forgot_password():
    key_instance = get_key()
    fieldname = ["username", "password", "balance"]

    users = {}
    if os.path.exists(data_file):
        with open(data_file, "r", newline='') as file:
            users = {row["username"] : row for row in csv.DictReader(file) if row.get("username")}

    if not users:
        print("No users registered yet! Please register!")
        return 
    
    for i in range(1, 4):
        username = input("\nEnter Username : ")
    
        if not check_username(username, users):
            print(f"Username not found! try again! {3 - i} attempts reamaining!")
            continue
            
        password1 = input("Enter Password: ")
        password2 = input("Enter password again: ")

        if password1 != password2:
            print(f"Password did not match! try again! {3 - i} attempts reamaining!")
            continue
    
        encoded_pass = password1.encode()
        encrypted_pass = key_instance.encrypt(encoded_pass).decode()
        
        users[username]["password"] = encrypted_pass

        with open(data_file, "w", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldname)
            writer.writeheader()
            writer.writerows(users.values())

        print("Password changed successfully!")
        return 
    
    print("Too many failed attempts!!!")    
    return 



def win_amount(s1, s2, s3):
    win_amt = 0
    if s1 == s2 == s3:
        if s1 in small_win:
            win_amt = 200
        elif s1 in big_win:
            win_amt = 500
        else:
            win_amt = 1000
    return win_amt



def one_line_play(balance):
    bet_amt = 100
    balance -= bet_amt

    print(f"\nYour bet ₹ {bet_amt}")
    s1 = random.choice(symbols)
    s2 = random.choice(symbols)
    s3 = random.choice(symbols)

    win_amt = win_amount(s1, s2, s3)

    if win_amt >= bet_amt:
        print(f"{s1} {s2} {s3}\nYou win ₹ {win_amt} 😊.")
        balance += win_amt
    else:
        print(f"{s1} {s2} {s3}\nYou lose ₹ {bet_amt} 😢.")
        
    return balance



def two_line_play(balance):
    bet_amt = 200
    balance -= bet_amt

    print(f"\nYour bet ₹ {bet_amt}")
    s1 = random.choice(symbols)
    s2 = random.choice(symbols)
    s3 = random.choice(symbols)
    s4 = random.choice(symbols)
    s5 = random.choice(symbols)
    s6 = random.choice(symbols)

    win_amt = win_amount(s1, s2, s3) + win_amount(s4, s5, s6)

    if win_amt >= bet_amt:
        print(f"{s1} {s2} {s3}\n{s4} {s5} {s6}\nYou win ₹ {win_amt} 😊.")
        balance += win_amt
    elif 0 < win_amt < bet_amt:
        print(f"{s1} {s2} {s3}\n{s4} {s5} {s6}\nYou win ₹ {win_amt} 😊 and you lose {bet_amt - win_amt} 😢.")
        balance += win_amt
    else:
        print(f"{s1} {s2} {s3}\n{s4} {s5} {s6}\nYou lose ₹ {bet_amt} 😢.")

    return balance



def three_line_play(balance):
    bet_amt = 300
    balance -= bet_amt

    print(f"\nYour bet ₹ {bet_amt}")
    s1 = random.choice(symbols)
    s2 = random.choice(symbols)
    s3 = random.choice(symbols)
    s4 = random.choice(symbols)
    s5 = random.choice(symbols)
    s6 = random.choice(symbols)
    s7 = random.choice(symbols)
    s8 = random.choice(symbols)
    s9 = random.choice(symbols)

    win_amt = win_amount(s1, s2, s3) + win_amount(s4, s5, s6) + win_amount(s7, s8, s9)

    if win_amt >= bet_amt:
        print(f"{s1} {s2} {s3}\n{s4} {s5} {s6}\n{s7} {s8} {s9}\nYou win ₹ {win_amt} 😊.")
        balance += win_amt
    elif 0 < win_amt < bet_amt:
        print(f"{s1} {s2} {s3}\n{s4} {s5} {s6}\n{s7} {s8} {s9}\nYou win ₹ {win_amt} but lost {bet_amt - win_amt} 😢.")
        balance += win_amt
    else:
        print(f"{s1} {s2} {s3}\n{s4} {s5} {s6}\n{s7} {s8} {s9}\nYou lose ₹ {bet_amt} 😢.")

    return balance



# def cashout(username):
#     fieldname = ["username", "password", "balance"]
#     with open(data_file, "r") as file:
#         users = {row["username"]: row for row in csv.DictReader(file) if row.get("username")}

#     bal = users[username]["balance"]
#     users[username]["balance"] = "0"

#     with open(data_file, "w", newline='') as file:
#         writer = csv.DictWriter(file, fieldnames=fieldname)
#         writer.writeheader()
#         writer.writerows(users.values())

#     print(f"\nYour cashed out amount is ₹ {bal} 💵.")
#     return



def save_balance(balance, username):
    fieldname = ["username", "password", "balance"]
    with open(data_file, "r") as file:
        users = {row["username"]: row for row in csv.DictReader(file) if row.get("username")}

    users[username]["balance"] = str(balance)

    with open(data_file, "w", newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldname)
        writer.writeheader()
        writer.writerows(users.values())
    return



def load_balance(balance):
    while True:
        try:
            choice2 = int(input("\n1. Add balance\n2. Back\nChoose one => "))

            match(choice2):
                case 1:
                    try:
                        amount = int(input("Enter amount: "))
                        balance += amount
                        print("Amount added succesfully 😊.")
                        return balance
                    except ValueError:
                        print("Invalid input! Please enter a numeric amount. ❌")
                    continue
                case 2:
                    return balance
                case _:
                    print("Choose correct option!!!")
                    continue
            
        except ValueError:
                print("Invalid input! Please enter a numeric input. ❌")



def play_game(balance, username):
    while True:
        try:
            choice3 = int(input("\n1. Play in 1 line\n2. Play in 2 line\n3. Play in 3 line\n4. Cashout\n5. Load balance\n6. View balance\n7. Logout\n8. Quit\nChoose one => "))

            match(choice3):
                case 1:
                    if balance < 100:
                        print("Insufficient balance for a 1-line bet 💵!")
                    else:
                        balance = one_line_play(balance)
                case 2:
                    if balance < 200:
                        print("Insufficient balance for a 2-line bet 💵!")
                    else:
                        balance = two_line_play(balance)    
                case 3:
                    if balance < 300:
                        print("Insufficient balance for a 3-line bet 💵!")
                    else:
                        balance = three_line_play(balance)
                case 4:
                    print(f"\nYour cashed out amount is ₹ {balance} 💵.")
                    save_balance(0, username)
                    balance = 0
                case 5:
                    balance = load_balance(balance)
                case 6:
                    print(f"Your current balance is ₹ {balance} 💵.")
                case 7:
                    save_balance(balance, username)
                    return
                case 8:
                    save_balance(balance, username)
                    print("\nSee you again 👋😊.")
                    sys.exit()
                case _:
                    print("Choose the correct option!!!")

        except ValueError:
            print("Invalid input! Please enter a numeric input. ❌")



def main():
    print("\nWelcome to slot machine 😊.")
        
    while True:
        try:
            choice1 = int(input("\n1. Login\n2. Register\n3. Forgot password\n4. Quit\nChoose one => "))

            match(choice1):
                case 1:
                    balance, username = user_login()
                    if not username:
                        continue
                    play_game(balance, username)
                case 2:
                    user_register()
                case 3:
                    forgot_password()
                case 4:
                    print("\nSee you again 👋😊.")
                    sys.exit()
                case _:
                    print("Choose the correct option!!!.")
                
        except ValueError:
            print("Invalid input! Please enter a numeric input. ❌")



if __name__ == "__main__":
    main()

                   