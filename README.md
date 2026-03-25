# FinTrack Pro: Intelligent Loan Portfolio Manager

![FinTrack Pro Hero Image](hero_image.png)

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.0-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📌 Project Overview
**FinTrack Pro** is a robust, production-ready Loan Management System (LMS) designed to automate the lifecycle of lending operations. It bridges the gap between complex banking legacy systems and simple spreadsheets, providing a centralized dashboard for borrower tracking, loan approval, and real-time payment reconciliation.

Built for scalability, FinTrack Pro handles everything from simple personal loans to complex referral-based lending structures.

---

## 🚀 Key Features

### 👤 1. Advanced Borrower Profiles
- **Referral Engine**: Integrated a recursive self-referential relationship (Self-ForeignKey) to track borrower growth via referral networks.
- **Status Monitoring**: At-a-glance visibility into active vs. inactive clients.

### 💰 2. Smart Loan Lifecycle Management
- **Automated Calculations**: Dynamic computation of `Total Due`, `Total Paid`, and `Remaining Balance` using Django class properties.
- **Real-time Status Logic**: Intelligent status determination (`Active`, `Paid`, `Overdue`) based on due dates and real-time payment data.
- **Meta Ordering**: Loans are automatically sorted by most recent first for efficient administrative oversight.

### 💳 3. Secure Payment Reconciliation
- **Atomic Transactions**: Leverages `django.db.transaction.atomic` to ensure data integrity during payment processing.
- **Model-Level Validation**: Custom validation logic prevents overpayments or editing historical payment records, maintaining a strict audit trail.
- **Adjustment Support**: Built-in support for "Adjustment" and "Reversal" payment types to handle real-world financial edge cases.

---

## 🛠️ Tech Stack & Architecture

- **Backend**: Python 3.9+, Django 6.0
- **Database**: SQLite (Development) / PostgreSQL (Production ready)
- **Business Logic**:
    - **DRY Principle**: Heavy use of model properties and methods to keep business logic out of views.
    - **Validation**: Strict model-level `clean()` methods to ensure data consistency before storage.
    - **Atomic Processing**: Ensuring database consistency for every transaction.

---

## 📈 Problem Solved
Small to medium lending institutions often struggle with manual spreadsheets, leading to errors in interest calculation and missed overdue dates. **FinTrack Pro** solves this by:
1.  **Eliminating Manual Errors**: Automated interest and balance calculations.
2.  **Improving Risk Visibility**: Instant identification of overdue loans via computed properties.
3.  **Audit Security**: Preventing edits to financial payments, forcing a correction-via-adjustment workflow.

---

## 🛤️ Roadmap & Future Enhancements
*   [ ] **AI-Powered Risk Scoring**: Integration of a Scikit-learn model to predict borrower default risk.
*   [ ] **RAG-based Financial Assistant**: A chatbot to help borrowers understand their payment schedules and terms.
*   [ ] **Automated SMS/Email Notifications**: Integration with Twilio for payment reminders.
*   [ ] **Multi-currency Support**: Handling international lending scenarios.

---

## 🛠️ Installation & Setup

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/YOUR_USERNAME/loan-manager.git
    cd loan-manager
    ```

2.  **Setup Virtual Environment**:
    ```bash
    python -m venv venv
    source venv/bin/Scripts/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run Migrations**:
    ```bash
    cd loan_project
    python manage.py migrate
    ```

5.  **Start Development Server**:
    ```bash
    python manage.py runserver
    ```

---

## 🤝 Contact
Developed by **[Your name]** - [LinkedIn Profile Link]
