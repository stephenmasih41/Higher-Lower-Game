# 🔥 Higher or Lower: Followers Edition  

**My 14th Day of the Python Bootcamp 🎓🐍**  

This project is a fun **Higher or Lower game** where you compare two famous accounts and guess **who has more followers** on social media 📱.  
You keep playing until you get one wrong, and the game will show your **final score** 🏆.  

---

## ✨ Features  
- 🎲 Randomly selects two accounts from the dataset.  
- 🆚 Compare them side by side.  
- 🤔 Guess who has more followers by typing **A** or **B**.  
- ✅ Correct guess → your score increases.  
- ❌ Wrong guess → game ends and your score is shown.  

---

## 📂 Files Used
- **`art.py`** 🎨 → Contains ASCII logos (`logo`, `vs`).  
- **`game_data.py`** 📊 → Contains account information (name, description, country, follower count).  
- **`main.py`** 🐍 → The actual game logic (the code you see below).  

---

## 🧩 How It Works  

### 1️⃣ Import Dependencies
```python
import random
from art import logo, vs
from game_data import data
```
- **`random`** 🎲 → To randomly select accounts.
- **`art`** 🎨 → For ASCII art display (logo and VS).
- **`game_data`** 📊 → The dataset with account details.
---
### 2️⃣ Random Account Picker
```python
    def random_account():
    return random.choice(data)
```
- Chooses a random account from **`game_data`**.
---
### 3️⃣ Format Account Info
```python
    def format_account(account):
        return f"{account['name']}, a {account['description']}, from {account['country']}."
```
- Converts raw data into a **readable string** ✍️.
---
### 4️⃣ Check the Answer
```python
    def check_answer(guess, a_followers, b_followers):
        if a_followers > b_followers:
            return guess == "a"
        else:
            return guess == "b"
```
- Compares follower counts between **A** and **B**.
- Returns **`True`** ✅ if guess is correct, **`False`** ❌ otherwise.
---
### 5️⃣ The Game Loop
```python
    def game():
        score = 0
        account_a = random_account()
        account_b = random_account()
        while account_a == account_b:
            account_b = random_account()
```
- Initializes the game 🎮.
- Ensures **A and B are different accounts**.
---
### 6️⃣ Gameplay
```python
    while game_in_play:
        print(logo)
        print("Compare A: " + format_account(account_a))
        print(vs)
        print("Compare B: " + format_account(account_b))
```
- Displays the logo 🖼️, account **A** and **B**, and a **VS** banner.
---
### 7️⃣ User Input & Checking
```python
    user_guess = input("Who has more followers? Type 'A' or 'B': ").lower()
    follower_count_a = account_a["follower_count"]
    follower_count_b = account_b["follower_count"]
    is_correct = check_answer(user_guess, follower_count_a, follower_count_b)
```
- Takes user’s guess (**`a`** or **`b`**).
- Checks if guess is correct ✅ or wrong ❌.
---
### 8️⃣ Updating the Game
```python
    if is_correct:
        score += 1
        print(f"You're right! Current score: {score}.")
        account_a = account_b
        account_b = random_account()
        while account_a == account_b:
            account_b = random_account()
    else:
        game_in_play = False
        print(f"Sorry, that's wrong. Final score : {score}.")
```
- ✅ Correct → score increases, new round begins.
- ❌ Wrong → game ends with final score.
---
## 🎮 Example Gameplay
```vbnet
Compare A: Cristiano Ronaldo, a footballer, from Portugal.  
🆚  
Compare B: Ariana Grande, a musician, from USA.  

Who has more followers? Type 'A' or 'B': a  

✅ You're right! Current score: 1.  

```
---
## 🏆 Conclusion
This project was built on **Day 14 of my Python Bootcamp** 💪.
I practiced:
- 🌀 Functions
- 🔁 Loops
- 📦 Imports & Modules
- 🧠 Logical thinking