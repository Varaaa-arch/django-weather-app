# SkyCast: Django Weather Dashboard

![Python Version](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Django Version](https://img.shields.io/badge/Django-Latest-092E20?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-563D7C?logo=bootstrap&logoColor=white)
![API](https://img.shields.io/badge/OpenWeatherMap-API-orange)

A lightweight and responsive web application engineered to deliver real-time meteorological data. Built on top of the Django framework, this project demonstrates seamless third-party API integration, robust error handling, and clean frontend implementation.

> **View Live Demo:** [Link to your deployed app, e.g., Heroku/Render/Vercel]

---

## 📸 Application Interface

*[Replace this text with a screenshot or a GIF of your application in action. Example: `![Dashboard View](docs/screenshot.png)`]*

---

## 🎯 Technical Highlights

This project was built with a focus on maintainability and best practices:
* **Separation of Concerns:** Clean MVC (Model-View-Template in Django) architecture.
* **Resilient API Consumption:** Graceful error handling for timeout issues and invalid city queries to prevent server crashes.
* **Environment Security:** Sensitive credentials (API keys, Secret Keys) are strictly isolated using `.env` variables.
* **Mobile-First Approach:** Fully responsive UI utilizing Bootstrap 5 grid system.

---

## ⚙️ Technology Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Backend** | Python, Django | Core logic, routing, and server-side rendering |
| **Frontend** | HTML5, CSS3, Bootstrap 5 | User interface and responsive layout |
| **Data Source** | OpenWeatherMap API | External REST API for weather metrics |
| **Environment** | python-dotenv | Configuration management |

---

## 💻 Local Development Setup

To run this project locally on your machine, follow these configurations:

### 1. Repository Setup
```bash
git clone [https://github.com/](https://github.com/)[Username]/[Repo-Name].git
cd [Repo-Name]

### 2. Virtual Environment Initialization
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Dependency Installation
```bash
pip install -r requirements.txt
```
### 4. Environtment Configuration
> Create a .env file in the root directory. Do not commit this file to version control.

```bash
Create a .env file in the root directory. Do not commit this file to version control.
```
### 5. Execution
```bash
python manage.py runserver
```
Navigate to http://127.0.0.1:8000/ in your browser.

---

## What I Learned

- Building this project reinforced several key software engineering concepts:
- Parsing and mapping complex JSON responses from a third-party REST API into usable Python dictionaries.
- Managing context variables to dynamically render HTML templates in Django.
- Implementing secure practices by keeping API keys out of the public source code.

