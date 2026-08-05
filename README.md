# SkyCast - Weather App

![Python Version](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Django Version](https://img.shields.io/badge/Django-Latest-092E20?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-563D7C?logo=bootstrap&logoColor=white)
![OpenWeather](https://img.shields.io/badge/OpenWeather-008577?style=flat&logo=indonesia&logoColor=white)

**Will it rain today? Should you grab that jacket? SkyCast has the answer.**

SkyCast is a snappy, real-time weather app built with Django that tells you exactly what the sky is up to — anywhere in the world. Type in a city, get the data, and go about your day. No fluff, no nonsense, just weather.

> **Live Demo:** https://sl1nk.com/tpt3hmj

---

## See It in Action

*Drop a screenshot or GIF here to show off the goods.*
*Example: `![SkyCast Dashboard](docs/dashboard.png)`*

---

## Why SkyCast Stands Out

SkyCast was built the right way from day one — clean, resilient, and ready to scale.

- **Clean Architecture** — Django's MVT pattern keeps the codebase organized and easy to navigate. Logic stays in views, data stays in models, and templates handle the rest.
- **Crash-Proof API Calls** — Typo in the city name? Network hiccup? SkyCast handles it gracefully without blowing up the server.
- **Secrets Stay Secret** — API keys and sensitive credentials live in `.env` files and never touch the source code.
- **Looks Great Everywhere** — Built mobile-first with Bootstrap 5, so it works just as well on a phone as it does on a widescreen monitor.

---

## Under the Hood

| Layer | Technology | What It Does |
| :--- | :--- | :--- |
| **Backend** | Python, Django | Handles routing, business logic, and server-side rendering |
| **Frontend** | HTML5, CSS3, Bootstrap 5 | Responsive and clean user interface |
| **Weather Data** | OpenWeatherMap API | Fetches real-time meteorological data |
| **Config** | python-dotenv | Keeps environment variables clean and secure |

---

## Run It Locally

Get SkyCast up and running on your machine in under 5 minutes.

### 1. Clone the Repo
```bash
git clone https://github.com/[Username]/[Repo-Name].git
cd [Repo-Name]
```

### 2. Set Up a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your credentials:
```
SECRET_KEY=your_django_secret_key
OPENWEATHER_API_KEY=your_openweathermap_api_key
```

### 5. Fire It Up
```bash
python manage.py runserver
```

Open your browser and head to **http://127.0.0.1:8000/** — you're live.

---

## What This Project Taught Me

Building SkyCast was a deep dive into real-world Django development. Here's what clicked along the way:

- **Wrangling external APIs** — Fetching, parsing, and reshaping complex JSON responses from OpenWeatherMap into clean Python dictionaries.
- **Dynamic templating** — Passing context variables from views into Django templates to render live data without a page reload.
- **Security-first mindset** — Keeping API keys and secret keys out of version control by leveraging environment variables from the very start.

---

*Built with curiosity and a healthy obsession with clean code.*
