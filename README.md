# Andaya Activity 3 — Django + MariaDB

This project connects a Django application to a MariaDB database named `bsis_01` and stores student records in the `school_student` table.

## Requirements
- Python 3.10+
- Django 5.2
- MariaDB Server

## Setup
1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Create the MariaDB database: `CREATE DATABASE bsis_01;`
4. Configure the database environment variables if needed: `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT`.
5. Run migrations: `python manage.py makemigrations school` then `python manage.py migrate`.
6. Add a student in the Django shell:
   `python manage.py shell`
   ```python
   from school.models import Student
   Student.objects.create(student_id="YOUR_STUDENT_ID", first_name="Wilma", last_name="Andaya", course="BSIS", year_level=2)
   ```
7. Verify records: `Student.objects.all()`.

## Screenshots
Add your own genuine screenshots from your computer in the `screenshots/` folder after completing each step. The reference repository's screenshots are not copied because they show another student's environment and records.

Expected filenames:
- `01_mariadb_running.png`
- `02_database_created.png`
- `03_migrations.png`
- `04_student_records_shell.png`
- `05_database_tables.png`
- `06_student_data.png`
