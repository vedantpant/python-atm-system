# ATM System – Python OOP Project

## Overview
This project implements a console-based ATM system in Python using
object-oriented design principles. The focus is on clean architecture,
testability, and separation of concerns rather than UI.

## Key Concepts Used
- Encapsulation (protected account balance)
- Inheritance and Polymorphism (SavingsAccount, CurrentAccount)
- Abstraction (BankAccount abstract base class)
- Composition (ATM uses Account and Repository)
- Custom domain exceptions
- Unit testing with pytest
- Mocking dependencies for isolated tests

## Architecture
- `BankAccount` defines the account contract
- Concrete accounts implement withdrawal rules
- `ATM` orchestrates operations and persistence
- Persistence is abstracted via a repository interface
- File-based repository stores balances in JSON

## How to Run
```bash
pip install -r requirements.txt
python main.py

pytest -v


If you can **talk through this README**, you will not freeze in interviews.

---

## 4️⃣ How to Explain This Project in an Interview (2-minute script)

Memorize this flow—not word-for-word, but the structure.

### 🗣️ Your answer:

> I built a Python ATM system focusing on object-oriented design and testability.  
> I started by modeling accounts using abstraction to enforce a common contract.  
> Different account types implement their own withdrawal rules using polymorphism.  
> I used composition to keep the ATM logic separate from account logic and persistence.  
> Persistence is abstracted via a repository so it can be swapped from file storage to a database without changing business rules.  
> The system is fully unit tested using pytest, and I mock dependencies to isolate behavior.

That answer alone puts you above average.

---

## 5️⃣ Common Follow-up Questions (and how to answer)

### ❓ Why use abstraction here?
> To enforce a withdrawal contract and prevent incomplete implementations.

### ❓ Why not store balance directly in ATM?
> Because ATM orchestrates behavior; account owns state.

### ❓ Why mock in ATM tests?
> To test coordination without re-testing business logic.

### ❓ How would you scale this?
> Add DB-backed repository, user authentication, and transaction history.

Say these calmly. Don’t rush.

---

## 6️⃣ What You’ve Actually Achieved (be honest)

You are now comfortable with:
- Python fundamentals
- Real OOP (not textbook)
- Designing for change
- Testing and mocking
- Debugging structural issues
- Explaining code like an engineer

That’s **not beginner level**.

---

## 7️⃣ Where You Go NEXT (your choice)

You now have two excellent paths:

### 🔥 Path 1 — Continue Python Depth
- Advanced data structures
- Iterators & generators
- Decorators
- Error-handling patterns

### 🚀 Path 2 — Career-aligned Move
- API testing with Python
- Automation framework design
- Backend system design questions
- Mock interview questions

### 🧠 Path 3 — DSA for Interviews
- Arrays, hashing
- Sliding window
- Two pointers
- Interview problem solving

---

### Tell me **one number**:
1️⃣ Advanced Python  
2️⃣ API / Automation path  
3️⃣ DSA interview prep  

You’ve earned the right to choose.

