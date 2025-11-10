# Django Billing System

## Setup Instructions
```
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Access:
- http://127.0.0.1:8000 → Billing form
- http://127.0.0.1:8000/purchases → View past bills
- Email output prints to terminal.
