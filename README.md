# 🎰 Terminal Slot Machine Casino

#### Video Demo:  [https://youtu.be/Tl_8xLLa_Lc?feature=shared]

---

##  Description

This project is a full-featured **Terminal Slot Machine Casino** developed using **Python**, focused on enabling users to simulate a gambling experience with virtual currency.

The application supports:

* User registration
* Secure login
* Password encryption
* Persistent balance tracking
* Changing password

The interface is completely **command-line based**, using structured menus and strong input validation to guide users through gameplay and account management.

This game was designed with a focus on:

*  Security
*  State management
*  Flexible gameplay

Whether you want to quickly test your luck or manage a long-term virtual bankroll across sessions, this application supports both.

---

##  Features

*  User authentication (Register, Login, Forgot Password)
*  Secure password storage using the `cryptography` library
*  Add and track virtual balances across sessions
*  Slot machine gameplay with dynamic betting:

  * 1-line play (₹100 bet)
  * 2-line play (₹200 bet)
  * 3-line play (₹300 bet)
*  Win calculation system:

  * Small Win
  * Big Win
  * Jackpot
*  Input validation to prevent crashes
*  Cashout functionality to reset balances

---

##  Technologies Used

* **Language:** Python 3
* **Data Storage:** CSV (Comma Separated Values)
* **Encryption:** `cryptography.fernet`
* **Standard Libraries:**

  * `random`
  * `sys`
  * `csv`
  * `os`
* **Testing Framework:**

  * `pytest`
  * `unittest.mock`

---

##  Project Structure and File Description

```
project/
├── __pycache__/                   
├── project.py                     
├── test_project.py                
├── requirements.txt               
├── credentials.csv                
├── key.txt                        
└── README.md
```

---

##  Database Schema (CSV Structure)

Instead of a traditional SQL database, this application uses a lightweight CSV file (`credentials.csv`) as the database.

```
username,password,balance
string,encrypted_byte_string,integer
```

>  **Note:** The password field stores a Fernet-encrypted token, not plain text, ensuring user security.

---

##  Design Decisions and Validations

###  Routing & Logic (`project.py`)

* Used **Python 3.10+ `match/case` statements** for clean and readable menu navigation
* Implemented `while True` loops to keep the program running until the user exits
* Separated:

  * Game logic → `win_amount`
  * UI logic → `play_game`

---

###  File Handling & Security

```python
def get_key():
    if not os.path.exists("key.txt"):
        key = Fernet.generate_key()
        with open("key.txt", "wb") as file:
            file.write(key)
            return Fernet(key)
        
    with open("key.txt", "rb") as key_file:
        key = key_file.read()
    return Fernet(key)
```

* Uses **Fernet encryption** for secure password handling
* Automatically generates a key file if it does not exist

---

###  Input Validation

* Extensive use of `try/except ValueError`
* Prevents crashes due to invalid input
* Displays `"Invalid input!"` and prompts the user again

---

###  Performance Optimization

* CSV data is loaded into a dictionary:

```python
users = {row["username"]: row ...}
```

* Enables **O(1) lookup time**
* Avoids repeated file reads and improves efficiency

---

##  Potential Improvements

*  Add an admin dashboard to track total system balance

---

##  Final Thoughts

This project began as a simple idea using Python’s `random` library but evolved into a comprehensive application featuring:

* File handling
* Data encryption
* Persistent storage
* Structured gameplay

The decision to use CSV keeps the application lightweight while still demonstrating real-world development concepts.

Every function was designed with **user experience in mind**, ensuring:

* No negative balance betting
* Clear error messages
* Smooth login and gameplay flow

---

##  Credits

Developed and designed by **Kunal Kumar**
As a personal and educational project for **CS50P**

---

##  License

This project is provided for:

* Personal use
* Educational purposes
* Non-commercial use
