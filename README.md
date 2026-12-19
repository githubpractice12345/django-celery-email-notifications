# Django Asynchronous Email Notifications using Celery, Redis & Celery Beat

## Project Overview

This project demonstrates how to integrate **Celery with Django** to handle asynchronous background tasks and scheduled task execution.

The application uses Redis as a message broker to communicate between the Django application and Celery workers.

Instead of executing time-consuming email operations directly during an HTTP request, Django delegates these tasks to Celery workers, allowing background processing without blocking the main request-response cycle.

The project also demonstrates periodic task scheduling using Celery Beat.

## Technology Stack

- **Python:** 3.10.11
- **Django:** 5.2.19
- **Celery:** 5.7.0
- **Redis:** 8.1.0
- **Docker:** Redis container
- **python-decouple:** Environment variable management

## Features Implemented

- Integrated Celery with Django.
- Configured Redis as the Celery message broker.
- Implemented asynchronous welcome email notifications.
- Implemented bulk email processing for multiple recipients.
- Configured Celery workers to execute background tasks.
- Integrated Celery Beat for periodic task scheduling.
- Used environment variables to manage sensitive configuration.
- Tested Celery worker execution using the Windows `solo` pool.

## Project Architecture

The application follows this workflow:

1. Django initiates a background task.
2. Celery sends the task message to Redis.
3. Redis acts as the message broker.
4. Celery Worker retrieves and executes the task.
5. The email notification is processed in the background.

Celery Beat is responsible for scheduling periodic tasks and publishing them to the message broker for execution by Celery workers.

## Project Structure

```text
CeleryProject/
│
├── CeleryProject/
│   ├── __init__.py
│   ├── celery.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── emailer/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tasks.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   └── emailer/
│       ├── home.html
│       └── success.html
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/githubpractice12345/django-celery-email-notifications.git

cd django-celery-email-notifications
```

### 2. Create and activate a virtual environment

```bash
python -m venv myenv
```

For Windows:

```bash
myenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure the following variables:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True

EMAIL_HOST_USER=your_email_address
EMAIL_HOST_PASSWORD=your_email_password
```

Use your own email provider's SMTP configuration in Django settings. Never commit your `.env` file to GitHub.

### 5. Start Redis

Start Redis using Docker:

```bash
docker run -d --name redis -p 6379:6379 redis:8.1
```

If you have already created the Redis container, you can start it using:

```bash
docker start redis
```

### 6. Run database migrations

```bash
python manage.py migrate
```

### 7. Start the Django development server

```bash
python manage.py runserver
```

## Running Celery

Open a separate terminal, activate the virtual environment and navigate to the project directory.

### 1. Start Celery Worker

```bash
celery -A CeleryProject worker -l info -P solo
```

The worker listens for tasks from the Redis message broker and executes them.

**Note:** The `solo` pool is used for this Windows development setup.

### 2. Start Celery Beat

Open another terminal and execute:

```bash
celery -A CeleryProject beat -l info
```

Celery Beat acts as a scheduler for periodic tasks and sends scheduled task messages to the broker.

## Screenshots

### 1. Celery Worker Execution

![Celery Worker Execution](screenshots/celery-worker.png)

### 2. Celery Beat Scheduler

![Celery Beat Scheduler](screenshots/celery-beat.png)

### 3. Email Notification

![Email Notification](screenshots/email-notification.png)

### 4. Redis Running

![Redis Running](screenshots/redis-running.png)

## Key Learnings

Through this implementation, I gained practical experience in:

- Integrating Celery with Django applications.
- Understanding asynchronous background task processing.
- Configuring Redis as a message broker.
- Understanding the interaction between Django, Redis and Celery workers.
- Implementing asynchronous and bulk email processing.
- Understanding periodic task scheduling with Celery Beat.

## Future Improvements

- Implement task retries and failure handling.
- Add task monitoring using Flower.
- Implement more periodic background jobs.
- Explore task result storage and monitoring.

---

**Author:** Anurup Biswal

**GitHub Repository:** [django-celery-email-notifications](https://github.com/githubpractice12345/django-celery-email-notifications)