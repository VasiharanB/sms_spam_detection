# SMS Spam Detection System

## Project Overview
A Django-based SMS Spam Detection web application that uses Machine Learning/BERT models to classify SMS messages as Spam or Ham. The project also supports report generation and stores prediction history.

## Features
- **Spam Detection**: Accurately flags unsolicited or malicious SMS messages.
- **Ham Message Detection**: Ensures legitimate messages are verified and displayed.
- **Machine Learning/BERT Model Integration**: Employs a hybrid classification pipeline combining a classic machine learning model (SVM) and a deep learning transformer model (BERT) for robust classification.
- **Prediction History**: Logs and stores all past prediction records with timestamps, confidence scores, and text details.
- **PDF Report Generation**: Allows administrators to download recent scan history reports in PDF format.
- **Django Admin**: Default admin interface for model database management.
- **Responsive UI**: A modern, premium dark-themed dashboard and interactive interface optimized for all screen sizes.

## Tech Stack
- **Python**: Core programming language.
- **Django**: Web framework powering the backend.
- **SQLite**: Lightweight database storage for predictions and feedback.
- **Machine Learning**: Standard classification using Scikit-Learn.
- **BERT**: Deep learning text classification using HuggingFace.
- **HTML / CSS / JavaScript**: Frontend styling, interactions, and Chart.js integration.
- **ReportLab**: PDF document generation engine.

## Folder Structure
```text
sms_spam_detection/
├── Project_Setup/
│   ├── installed_packages.txt
│   ├── project_info.md
│   ├── README.md
│   ├── requirements.txt
│   └── setup_guide.md
└── spamproject/
    ├── db.sqlite3
    ├── manage.py
    ├── spamapp/
    │   ├── admin.py
    │   ├── apps.py
    │   ├── bert_model.py
    │   ├── models.py
    │   ├── tests.py
    │   ├── views.py
    │   ├── migrations/
    │   │   ├── 0001_initial.py
    │   │   ├── 0002_feedback.py
    │   │   └── __init__.py
    │   ├── ml_model/
    │   │   ├── sms.tsv
    │   │   ├── spam_model.pkl
    │   │   └── train_model.py
    │   └── templates/
    │       ├── dashboard.html
    │       └── index.html
    └── spamproject/
        ├── asgi.py
        ├── settings.py
        ├── urls.py
        └── wsgi.py
```

## Installation

### Clone the repository
```bash
git clone <repository-url>
cd sms_spam_detection
```

### Install dependencies
```bash
pip install -r Project_Setup/requirements.txt
```

### Run migrations
```bash
python spamproject/manage.py migrate
```

### Run the server
```bash
python spamproject/manage.py runserver
```

### Visit
[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Required Python Version
- **Recommended**: **Python 3.10 to 3.12**.
- *System environment note*: While the current development environment uses Python 3.14.3, PyTorch (`torch`) and HuggingFace `transformers` are generally most stable on versions 3.10, 3.11, or 3.12 due to binary wheel availability.

## Project Dependencies
The required third-party libraries include:
- **Django (==6.0.5)**: Web application framework.
- **joblib (==1.5.3)**: Serializing/deserializing the SVM model.
- **reportlab (==5.0.0)**: PDF generation library.
- **transformers (==5.10.2)**: HuggingFace pipeline tool for BERT inference.
- **pandas (==3.0.2)**: Data manipulation for training.
- **scikit-learn (==1.9.0)**: Machine learning models and preprocessing pipelines.
- **torch (==2.12.0)**: PyTorch deep learning backend for transformers.
- **nltk**: Natural Language Toolkit for stopwords and lemmatization.

## Notes
- **Pretrained Classifier Weight**: The application loads a pre-trained SVM model from `spamproject/spamapp/ml_model/spam_model.pkl`. If this file is missing, you must run the training script:
  ```bash
  python spamproject/spamapp/ml_model/train_model.py
  ```
- **BERT Model Downloads**: On the first prediction request, the application will automatically download the `mrm8488/bert-tiny-finetuned-sms-spam-detection` model (~70MB) via HuggingFace Hub. Ensure you have an active internet connection.
- **NLTK Resources**: The training script `train_model.py` automatically downloads NLTK's `stopwords` and `wordnet` packages. Ensure you have internet access on first run.

## License
MIT
