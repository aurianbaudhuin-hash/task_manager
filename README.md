# Task Manager
This project is a web-based Task Manager built with Django. It allows users to create, view, edit, and delete tasks, as well as track task deadlines and statuses. It demonstrates full CRUD functionality, user authentication, and a personalized dashboard for each user.

## Features
- User registration, login, and logout.
- Task creation, editing, and deletion. Tasks are shared: any logged-in user can edit or reassign them.
- Tasks have a title, description, due date, status, owner, creation date, update date, and optional comments.
- Dashboard view showing the user’s tasks sorted by deadline, with overdue tasks visually highlighted.
- Status indication and overdue highlighting for tasks.
- Modern, responsive interface using Bootstrap for styling.

## Getting started
Requires Python 3.12 or later.

```bash
git clone https://github.com/aurianbaudhuin-hash/task_manager.git
cd task_manager

python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # then set DJANGO_SECRET_KEY in .env
python manage.py migrate
python manage.py runserver
```

The app is then available at http://127.0.0.1:8000/. Create an account from the sign-up page, or run `python manage.py createsuperuser` to access the admin site at `/admin/`.

## Running the tests
```bash
python manage.py test
```

## Project structure
```
.
├── .env.example
├── README.md
├── manage.py
├── requirements.txt
├── resources            # README screenshots
├── task_manager         # Project configuration
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── tasks                # Task management app
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── migrations
    ├── models.py
    ├── templates
    │   ├── registration
    │   │   ├── login.html
    │   │   └── signup.html
    │   └── tasks
    │       ├── base.html
    │       ├── dashboard.html
    │       ├── delete_task.html
    │       ├── task_form.html
    │       └── task_list.html
    ├── tests.py
    ├── urls.py
    └── views.py
```

## Technologies
- Python 3
- Django 6
- SQLite3 database
- Bootstrap 5 for front-end styling
- HTML templates with Django template language

## Pictures
Here are some visuals of the pages featured in this app:
- General tasks list:
![tasks list](resources/task_list.png)
- Personal dashboard:
![dashboard](resources/dashboard.png)
- Task creation form:
![task creation](resources/create_task.png)
- Task deletion:
![task deletion](resources/delete_task.png)

## Possible improvements
Since this is a demo aimed at demonstrating knowledge of the Django framework, many features could be added or improved:
- Exposing task priorities in the interface, and adding tags
- Creating support for multiple teams
- More complex profiles, supporting workplace hierarchy
- Integrate drag-and-drop task ordering
- Implement email reminders
- Add charts and productivity metrics
- Add messaging options, or multiple comments on every task
