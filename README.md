# Andaya Activity 3 — Connecting Django to MariaDB

**Student:** Wilma Andaya  
**Project:** Django 5.2 + PyMySQL + MariaDB  
**Database:** `bsis_01`  
**Django app:** `school`

This repository contains the Part B project for the activity. It defines a `Student` model and connects Django to MariaDB using PyMySQL.

## Requirements

- Python
- MariaDB Server 10.11 or newer
- Django 5.2
- PyMySQL

## 1. Install Python packages

Create and activate a virtual environment, then run:

```bash
pip install -r requirements.txt
```

## 2. Create the MariaDB database

Start the MariaDB service and sign in. Run:

```sql
CREATE DATABASE bsis_01 CHARACTER SET utf8mb4;
SHOW DATABASES;
```

Use the database credentials configured on your own computer. The default values in this classroom project follow the activity instructions: user `root`, password `root`, host `127.0.0.1`, port `3306`.

## 3. Apply migrations

From the folder containing `manage.py`, run:

```bash
python manage.py makemigrations school
python manage.py migrate
```

The school migration should be applied as `school.0001_initial`.

## 4. Add three student records

Open the Django shell:

```bash
python manage.py shell
```

Then create three records using the real names and student IDs of your classmates (replace the sample values):

```python
from school.models import Student

Student.objects.create(student_id="ID001", first_name="First", last_name="Classmate", course="BSIS", year_level=2)
Student.objects.create(student_id="ID002", first_name="Second", last_name="Classmate", course="BSIS", year_level=2)
Student.objects.create(student_id="ID003", first_name="Third", last_name="Classmate", course="BSIS", year_level=2)

Student.objects.count()
Student.objects.all()
```

The count should be `3` after you successfully create three records.

## 5. Verify the MariaDB tables and records

```sql
USE bsis_01;
SHOW TABLES;
SELECT * FROM school_student;
```

## 6. Screenshots

Save your own screenshots from the actual MariaDB and Django commands in the `screenshots/` folder. Use the filenames listed in [screenshots/README.md](screenshots/README.md).

**Important:** Screenshots are not fabricated or copied. Complete the commands on your computer and add genuine screenshots that show your own results.

## Database configuration

The project defaults to the activity's local settings. You can override them with environment variables:

- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`

Do not commit real passwords or secret keys to a public repository.
