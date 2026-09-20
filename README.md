# SMS Spam Detection

> Django-based SMS classification application using machine learning / BERT models.

## Project Overview

This project provides a web application that classifies SMS messages as **Spam** or **Ham**.

The application includes prediction history, report generation, Django administration, and a responsive dark-themed interface.

## Features

- 📩 SMS spam / ham classification
- 🤖 Machine-learning / BERT-based prediction workflow
- 🧾 Prediction history storage
- 📄 PDF report generation for recent scan history
- ⚙️ Django Admin for database management
- 📱 Responsive dashboard and user interface
- 🗃️ SQLite-backed local development setup

## Technology Stack

- **Python**
- **Django**
- **Machine Learning / BERT**
- **SQLite**
- **HTML / CSS / JavaScript**

## Project Layout

```text
sms_spam_detection/
├── Project_Setup/
│   ├── README.md
│   ├── project_info.md
│   ├── setup_guide.md
│   ├── installed_packages.txt
│   └── requirements.txt
└── spamproject/
    ├── manage.py
    └── Django project source
```

## Setup

See the detailed instructions in:

- [Project Setup Guide](Project_Setup/setup_guide.md)
- [Project Information](Project_Setup/project_info.md)

Typical Django startup flow:

```bash
cd spamproject
python manage.py migrate
python manage.py runserver
```

## Engineering Focus

This repository demonstrates the integration of a machine-learning classification workflow into a Django web application, together with persistence, reporting, administration, and responsive UI concerns.

---

**Repository:** [VasiharanB/sms_spam_detection](https://github.com/VasiharanB/sms_spam_detection)
