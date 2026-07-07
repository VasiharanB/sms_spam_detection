# SMS Spam Detection System - Setup Guide

This guide provides step-by-step instructions to set up, install, run, and troubleshoot the SMS Spam Detection system on your local machine.

---

## 1. Python Installation

The system requires **Python 3.10, 3.11, or 3.12** for the best balance of compatibility with libraries like `torch` and `transformers`.

### Windows Installation:
1. Download the Python installer from [python.org](https://www.python.org/downloads/).
2. Run the installer and check the box that says **"Add python.exe to PATH"** (critical step).
3. Select **Install Now**.
4. Verify the installation by opening PowerShell or Command Prompt and running:
   ```powershell
   python --version
   ```

### macOS / Linux Installation:
- On macOS, use Homebrew:
  ```bash
  brew install python@3.11
  ```
- On Ubuntu/Debian:
  ```bash
  sudo apt update
  sudo apt install python3.11 python3.11-venv python3.11-dev
  ```

---

## 2. Virtual Environment Creation

Creating a virtual environment ensures that the project's dependencies do not conflict with other Python applications on your computer.

1. Navigate to the root directory of the cloned repository:
   ```bash
   cd sms_spam_detection
   ```
2. Create the virtual environment (named `venv`):
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - **Windows (Command Prompt)**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **Windows (PowerShell)**:
     ```powershell
     venv\Scripts\activate.ps1
     ```
   - **macOS / Linux**:
     ```bash
     source venv/bin/activate
     ```

Once activated, your terminal prompt will be prefixed with `(venv)`.

---

## 3. Installing Dependencies

Install the required third-party packages using the `requirements.txt` file located inside `Project_Setup/`:

```bash
pip install --upgrade pip
pip install -r Project_Setup/requirements.txt
```

---

## 4. Running Migrations

Django needs to set up the database tables in the SQLite database file (`db.sqlite3`):

```bash
# Navigate to the django project folder containing manage.py
cd spamproject

# Apply database migrations
python manage.py migrate
```

---

## 5. Running the Server

Start the Django local development server:

```bash
python manage.py runserver
```

Once started, open your web browser and visit:
[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 6. Common Errors & Fixes

### Error A: `ModuleNotFoundError: No module named '...'`
* **Cause**: You are either running the project outside of your virtual environment, or a package installation failed.
* **Fix**:
  1. Check if the environment is activated.
  2. Run `pip install -r Project_Setup/requirements.txt` again to verify all packages installed successfully.
  3. If a specific package failed to build, make sure you have the visual studio build tools installed (for Windows) or run `pip install` with pre-compiled binary packages.

### Error B: `FileNotFoundError: ... spam_model.pkl`
* **Cause**: The pre-trained SVM machine learning model is missing from `spamproject/spamapp/ml_model/`.
* **Fix**: Train and generate the model by running:
  ```bash
  cd spamproject/spamapp/ml_model
  python train_model.py
  ```
  This will ingest the `sms.tsv` dataset, train several classifiers, and save the best model to `spam_model.pkl`.

### Error C: PyTorch/HuggingFace Download Timeouts
* **Cause**: The HuggingFace library downloads the BERT model weights on the first run, which can time out on slower internet connections.
* **Fix**: Ensure you have a stable internet connection. If the download fails mid-way, clear the HuggingFace cache folder (typically located at `~/.cache/huggingface/hub/`) and request a scan again.

---

## 7. Rebuilding the Database

If your database becomes corrupted or if you want to wipe prediction/feedback histories completely:

1. **Stop the server** (press `Ctrl + C` in your terminal).
2. **Delete the database file**:
   - Delete `db.sqlite3` from the `spamproject/` folder.
3. **Reset migrations (Optional)**:
   - If you modified database models, delete the migration files under `spamproject/spamapp/migrations/` (e.g. `0001_initial.py`, `0002_feedback.py`), but **do not delete the `__init__.py` file**.
   - Create new migrations:
     ```bash
     python manage.py makemigrations
     ```
4. **Re-apply migrations**:
   ```bash
   python manage.py migrate
   ```
5. **Create a superuser (Optional)**:
   If you need access to the Django Admin panel:
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to enter a username, email, and password.
