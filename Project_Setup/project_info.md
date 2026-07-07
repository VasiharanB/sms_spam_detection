# Project Information - SMS Spam Detection System

Detailed technical specifications and analysis of the Django project.

---

## Technical Specifications

### 1. Django Version
- **Installed**: **Django 6.0.5**
- **Created with**: **Django 6.0.3** (indicated in `settings.py` header)

### 2. Python Version
- **Recommended**: **Python 3.10 to 3.12**
- **Current Environment**: Running **Python 3.14.3** on the host machine.

### 3. Database Used
- **Type**: **SQLite** (standard relational database file)
- **Engine**: `django.db.backends.sqlite3`
- **File Location**: `spamproject/db.sqlite3`
- **Models**:
  - **`ScanHistory`**: Stores past SMS predictions.
    - `message`: Text content of the SMS.
    - `prediction`: Result category (`spam` or `ham`).
    - `confidence`: Probability percentage of the prediction.
    - `created_at`: Datetime auto-populated on entry creation.
  - **`Feedback`**: Stores correct labels provided by users when the model predicts incorrectly.
    - `message`: Text content of the message.
    - `correct_label`: Correct classification label (`spam` or `ham`).
    - `created_at`: Datetime of feedback.

---

## Project Structure & Assets

### 4. Installed Apps
The project registers the following apps in `settings.py`:
- `django.contrib.admin`
- `django.contrib.auth`
- `django.contrib.contenttypes`
- `django.contrib.sessions`
- `django.contrib.messages`
- `django.contrib.staticfiles`
- **`spamapp`** (Main custom application containing classification logic, endpoints, and templates)

### 5. URL Routes
The following endpoints are registered in `spamproject/spamproject/urls.py`:

| Pattern | View Function | Description | Name |
|---------|---------------|-------------|------|
| `admin/` | `admin.site.urls` | Django Administration Panel | - |
| `''` | `views.index` | Home / Live message scanner interface | `index` |
| `'predict/'` | `views.predict` | Handles POST request to run SVM + BERT spam scans | `predict` |
| `'dashboard/'` | `views.dashboard` | Displays metrics, charts (Chart.js), and history | `dashboard` |
| `'download-report/'` | `views.download_report` | Generates and downloads PDF of last 20 scans | `download_report` |
| `'feedback/'` | `views.feedback` | Logs correct label submission from user feedback | `feedback` |

### 6. Templates
HTML templates are stored in `spamproject/spamapp/templates/`:
- **`index.html`**: Premium dark-themed interactive landing page with a custom cursor effect, glowing orbs, sample text loading buttons, and real-time JavaScript-driven scanner verdict cards.
- **`dashboard.html`**: Threat analysis dashboard that shows scanned stats, daily activity, signal distribution (via Chart.js canvas), most frequent spam keyword tags, and a detailed recent scan list.

### 7. ML Model Locations
- **SVM Classifier Pipeline**: Located at `spamproject/spamapp/ml_model/spam_model.pkl`.
  - Trained via TF-IDF vectorization and an SVC model (`linear` kernel, probability output) using `train_model.py`.
- **BERT Deep Learning Classifier**: Fetched automatically from HuggingFace on-demand.
  - Model name: `mrm8488/bert-tiny-finetuned-sms-spam-detection`
  - Loaded via HuggingFace `transformers.pipeline("text-classification")` inside `spamproject/spamapp/bert_model.py`.

### 8. Static Files Location
- **Settings configuration**: `STATIC_URL = 'static/'`
- Since `APP_DIRS: True` is configured under `TEMPLATES` in `settings.py` and no custom directories are registered in `STATICFILES_DIRS`, Django resolves static resources from individual app subdirectories (e.g. `spamproject/spamapp/static/`).

### 9. Media Files Location
- **Configuration**: None.
- There are no media uploading structures (e.g., `MEDIA_ROOT`, `MEDIA_URL`) defined in `settings.py` because the application is fully text-based and does not accept user file uploads.

### 10. Admin Configuration
- Configured in `spamproject/spamapp/admin.py`.
- Currently, no models are explicitly registered in the admin panel. Administrators can add the models by updating `admin.py`:
  ```python
  from django.contrib import admin
  from .models import ScanHistory, Feedback

  admin.site.register(ScanHistory)
  admin.site.register(Feedback)
  ```

---

## 11. Main Application Workflow

1. **User Landing**: The user visits `http://127.0.0.1:8000/`. The frontend presents a text area to enter SMS messages, alongside pre-loaded buttons for quick testing (Spam, Phishing, Safe, Suspicious).
2. **Scanner Request**:
   - The user types/selects text and clicks "Analyze Now".
   - The frontend Javascript triggers a `fetch` POST request to the `/predict/` endpoint carrying the payload `{"message": "..."}`.
3. **Hybrid Classification Backend**:
   - The `views.predict` view intercepts the payload.
   - It runs the query against the standard ML classifier loaded from `spam_model.pkl` to produce an SVM prediction and probabilities.
   - It runs the query through the `bert_predict` utility, triggering the pre-trained HuggingFace BERT classification model to extract predictions and confidence.
   - It executes a **hybrid union logic**: If *either* the SVM or BERT model detects the input as spam, the final classification becomes `spam`. Otherwise, it is classified as `ham`.
   - The view commits a record of the scan to the SQLite database via `ScanHistory.objects.create(...)`.
   - It returns a JSON object enclosing prediction tags, probabilities, spam scores, and model-specific metrics.
4. **Interactive Result Update**: The JavaScript UI parses the JSON payload, unhides the results card, animates the progress indicator, displays warnings, and lists security signal details.
5. **Human-in-the-Loop Feedback**: If the prediction is incorrect, users can submit feedback ("Was this prediction correct?"). Clicking "Spam" or "Not Spam" issues a POST request to `/feedback/`, saving the query and correct classification to the `Feedback` table for future model tuning.
6. **Dashboard & Threat Intelligence**:
   - Navigating to `/dashboard/` provides visual graphs on signal distributions (Safe vs. Spam percentages) and daily volumes.
   - A background utility runs a word scanner over all logged spam items, filters out common stop words, and returns a list of top threat keyword tags (e.g., "FREE", "URGENT", "WIN").
7. **Report Export**: Users can download a generated PDF document listing aggregated counts and the last 20 logged scan records via `/download-report/`.
