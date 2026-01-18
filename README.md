# Personal Expense Tracker

A comprehensive web application built with Python and Django to help users manage their personal finances. It provides a clean and intuitive interface for tracking income, expenses, debts, and loans, all tied to a secure user authentication system.

## Features

-   **Full User Authentication**:
    -   Secure user registration and login system.
    -   Password visibility toggle on login and registration forms for better UX.
    -   Welcome pop-up notification on successful login.
    -   Users must log in after registration to confirm their credentials.

-   **Interactive Dashboard**:
    -   At-a-glance summary of Total Balance, Total Income, and Total Expenses.
    -   A unified list of all financial records sorted by filter.
    -   Dynamic "Add Record" form that changes fields based on the record type selected (Income, Expense).

-   **Transaction Management (Income & Expense)**:
    -   Add, Edit, and Delete income and expense records.
    -   Specify payment methods, including Cash, Card, Bank, bKash, Rocket, and Nagad.
    -   Dynamically link bank transactions to user-registered bank accounts.

-   **Debt & Loan Management**:
    -   A dedicated page to track money owed to others (Payable) and money owed to the user (Receivable).
    -   Add, Edit, and Delete debt/loan records.
    -   Mark records as "Paid" or "Received" to move them from the active list.
    -   Visual alerts (blinking red text) for due dates that are near or past.
    -   Professional dropdown menus for record actions (Settle, Edit, Delete).

-   **Financial Profile Management**:
    -   Users can add, edit, and delete their personal bank accounts.

-   **Advanced Filtering and Searching**:
    -   Filter transactions by date range, amount range, description, and payment method.
    -   Filter debts and loans by person's name, due date range, and record type.
    -   Collapsible filter menus for a clean UI.

-   **Professional UI/UX**:
    -   Clean, modern, and responsive design using Bootstrap 5.
    -   Custom-styled forms for a professional look and feel.
    -   Consistent navigation with a branded navbar and a sticky footer.

## Technology Stack

-   **Backend**: Python, Django
-   **Frontend**: HTML, CSS, JavaScript, Bootstrap 5, Bootstrap Icons

## Prerequisites & Setup

Before you begin, ensure you have Python (version 3.10 or higher) and `pip` installed on your system

-    git clone https://github.com/Sb-Amio/PersonalWallet

-    python -m virtualenv venv
-    venv\Scripts\activate

-    python manage.py makemigrations
-    python manage.py migrate

-    python manage.py runserver
