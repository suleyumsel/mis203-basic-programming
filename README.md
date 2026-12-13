# MIS203 Basic Programming
week01:
**Name:** Şule Yümsel  
**Student Number:** 2304109012
**Department:** Management Information Systems  
**Course Name:** MIS203 Basic Programming
AI Tool Used: ChatGPT

Prompt Used: Can you write the required Python code for this assignment?

What did you change?: I changed the title to "My Student Profile".
## Week 03
Artificial Intelligence Tool Used: ChatGPT
Prompt Used: Can you write the Python code required for this assignment?
What did I change?: I added comments to explain the code.  "Score =""""" input("Enter score:"))" and I changed the code to "score = float(input("Enter score:"))" as "score = int(input("Enter score:")". 
What does the break command do in your program?: It stops the loop when the user presses the q key.


## Week 03 Ticket
**AI Tool Used:** ChatGPT
**Prompt Used:** Can you help me create the ticket_office.py program step by step for this assignment and explain the code to me?
**What did you change?**  
During testing, I noticed that the ticket result was only printed for Standard tickets because the print statement had the wrong indentation. I fixed the indentation so the result is printed for every ticket type.
**Tests:**
1. Sule — Age: 22, Day: weekday, Student: yes → 140.00 TRY (Student)
2. Can — Age: 5, Day: weekend, Student: no → 0.00 TRY (Free)
3. Sultan — Age: 65, Day: weekday, Student: no → 100.00 TRY (Senior) — boundary age test
**Why does the order of the rules matter?**  
The order matters because a customer can match more than one rule. For example, a 10-year-old student should get the Child discount before the Student discount.



## Week 08 – Campus Cafe Order Desk
AI Tool Used:ChatGPT
Prompt Used (translated and clarified):** Help me develop a campus cafe order management system in Python according to the assignment requirements. And explain. 
I customized the menu by changing some products, prices and product codes. I also tested the program with different inputs.
**Tests:**
1. Discount test: A subtotal of 299 TRY received no discount, while 300 TRY received a 30 TRY discount.
2. Invalid category test: The program skipped a product with an invalid category.
3. Missing file test: The program displayed an error message without crashing when menu.txt was missing.
**Why three files?**
The main.py file manages user input and commands. The cafe.py file contains the product and order classes, and storage.py manages file operations. Separating the code into three files makes it easier to understand, maintain and update.
