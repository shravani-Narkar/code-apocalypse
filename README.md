# 🧟 CODE APOCALYPSE — Survivor Registration Form

<p align="center">
  <img src="static/preview.png" width="100%">
</p>

A zombie-themed **Streamlit web application** developed for the CODE APOCALYPSE coding event. The application provides a simple and interactive registration system for individual and duo participants.

## ✨ Features

- 🧟 Individual and Duo participation
- 👤 Participant details collection
- 🧑‍🤝‍🧑 Teammate details for Duo participation
- 📧 Email format validation
- 📱 Indian 10-digit contact number validation
- 🔐 Duplicate email detection
- 💻 Preferred programming language selection
- 🎯 Coding difficulty level selection
- 📋 Event rules and physical participation confirmation
- 📊 Registration data stored in Excel
- 🎨 Zombie/apocalypse-themed user interface

## 🛠️ Technologies Used

- **Python**
- **Streamlit**
- **Pandas**
- **OpenPyXL**
- **Microsoft Excel**
- **HTML/CSS** for UI styling through Streamlit

## 📁 Project Structure

```text
Streamlit_tuto/
│
├── Techfest_form.py
├── requirements.txt
├── registration_details.xlsx
│
└── static/
    ├── Crimson_Moon_Zombie_Wasteland.png
    ├── Code Apocalypse_ Survivor Registration.png
    └── welcome_card.jpeg
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run Techfest_form.py
```

The application will open in your browser.

## 📊 Data Storage

Registration details are stored locally in:

```text
registration_details.xlsx
```

Each successful registration is added as a new row. Duo registrations store both participant and teammate information in the same record.

> **Note:** The Excel file is intended for the college fest's small-scale registration requirements.

## 🚀 Future Improvements

- Deploy the application online
- Add automated confirmation emails
- Add an admin dashboard
- Add registration analytics
- Move from Excel to a database for larger events

## 🎯 Project Purpose

The project demonstrates how **Python, Streamlit, validation, and Pandas** can be combined to build a functional event registration system with a custom themed interface.

---

### ☠️ Survive. Code. Conquer.

**CODE APOCALYPSE**
