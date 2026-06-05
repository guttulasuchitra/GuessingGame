# 🎯 Guessing Game Challenge

A Python-based number guessing game built as part of my Python learning journey at Uzvis Services.

## 📌 Project Overview

This is an interactive console-based game where the computer randomly selects a number between 1 and 100, and the player attempts to guess it.

The game provides intelligent hints such as:

* WARM!
* COLD!
* WARMER!
* COLDER!

to help the player get closer to the correct number.

## 🚀 Features

* Random number generation
* User input handling
* Input validation (1–100 range)
* Warm/Cold hint system
* Warmer/Colder comparison logic
* Guess tracking
* Unlimited attempts until the correct answer is found

## 🛠️ Technologies Used

* Python
* Random Module
* Conditional Statements (if-else)
* While Loops
* Lists
* Functions

## 📖 How It Works

1. The computer generates a random number between 1 and 100.
2. The user enters a guess.
3. The game checks whether the guess is:

   * Out of bounds
   * Warm or Cold (first guess)
   * Warmer or Colder (subsequent guesses)
4. The game continues until the correct number is guessed.
5. The total number of attempts is displayed.

## 💡 Learning Outcomes

Through this project, I gained practical experience with:

* Python fundamentals
* Problem-solving techniques
* Control flow statements
* Data structures (Lists)
* User interaction in console applications
* Building logic-based applications

## ▶️ Run the Project

```bash
python guessing_game.py
```

## 📷 Sample Output

```text
Welcome to the Guessing Game!

Enter your guess: 25
COLD!

Enter your guess: 40
WARMER!

Enter your guess: 50
Correct! You got it in 3 guesses.
```

## 👩‍💻 Author

**Suchitra G**

Python Learner | Aspiring Software Developer

Built as part of my learning journey with Uzvis Services.
