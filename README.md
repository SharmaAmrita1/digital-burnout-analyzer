# 📱 Digital Burnout & Screen-Time Analyzer

A full-stack web application that analyzes users’ screen-time behavior to detect digital burnout risk, visualize results using charts, and store analysis history securely using a MySQL database.

---

## 🚀 Features

- 🔐 User Authentication (Login / Logout)
- 📊 Burnout Risk Score (Low / Medium / High)
- 📈 Graphical Visualization using Charts
- 🧠 Smart Behavior Analysis Logic
- 🗂️ User-wise History Tracking
- 🛢️ MySQL Database Integration
- 📱 Mobile Responsive UI
- 🎨 Modern & Attractive Interface

---

## 🧩 Tech Stack

**Frontend**
- HTML
- CSS
- JavaScript
- Chart.js

**Backend**
- Python
- Flask

**Database**
- MySQL

---

## ⚙️ How the Project Works

1. User logs into the system
2. User enters daily screen-time details
3. System analyzes behavior patterns
4. Burnout score and risk level are calculated
5. Results are visualized using charts
6. Analysis data is saved in MySQL
7. User can view past history anytime

---

## 🗄️ Database Schema

### Users Table
- id
- email
- password

### History Table
- id
- user_id
- screen_time
- social_time
- sleep_hours
- burnout_score
- risk_level
- created_at

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies
```bash
pip install flask mysql-connector-python
