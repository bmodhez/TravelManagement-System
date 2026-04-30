# 🌍 Travel Booking App

A modern, full-stack web application built with Django that allows users to search, filter, and book travel options including flights, trains, and buses.

## ✨ Features

- **User Authentication**: Secure user registration, login, and logout functionalities.
- **Search & Filtering**: Easily browse travel options and filter by type (Flight/Train/Bus), source, destination, and date.
- **Interactive Booking System**:
  - View detailed route and pricing information.
  - Dynamically check seat availability before booking.
  - Automatic calculation of total trip costs.
- **Booking Management**: 
  - Dedicated "My Bookings" dashboard.
  - Users can view their booking history and securely cancel active reservations.
  - Dynamic seat restoration upon cancellation.
- **Responsive UI**: A polished, mobile-ready interface powered by Bootstrap 5, complete with beautiful animations, rounded components, and clean typography.

## 🛠️ Tech Stack

- **Backend**: Python, Django
- **Frontend**: HTML5, CSS3, Bootstrap 5, Bootstrap Icons
- **Database**: SQLite (default Django configuration)

## 📸 Screenshots

*(Replace these placeholders with actual screenshots of your application)*

| Homepage & Search Filters | Booking Dashboard |
|:---:|:---:|
| ![Homepage Placeholder](docs/homepage.png) | ![Dashboard Placeholder](docs/dashboard.png) |

| Booking Form | User Authentication |
|:---:|:---:|
| ![Form Placeholder](docs/booking_form.png) | ![Auth Placeholder](docs/login.png) |

## 🚀 Setup & Installation

Follow these steps to get the project up and running on your local machine.

### Prerequisites
- Python 3.8+
- `pip` (Python package installer)

### Step-by-Step Instructions

1. **Clone the repository** (or navigate to the project folder):
   ```bash
   cd travel_project
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - **Windows (Command Prompt / PowerShell)**:
     ```bash
     .\venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install Django**:
   ```bash
   pip install django
   ```

5. **Apply database migrations**:
   Ensure the SQLite database is properly set up with the required schemas.
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

## 💻 Running the Application

Once everything is set up, you can start the local development server:

```bash
python manage.py runserver
```

Open your web browser and navigate to: `http://127.0.0.1:8000/`

## 🔑 Admin Access

Django provides a powerful built-in admin dashboard to manage users, travel options, and active bookings.

1. **Create a superuser account**:
   ```bash
   python manage.py createsuperuser
   ```
   *Follow the prompts to set your username, email, and password.*

2. **Access the Admin Panel**:
   - Ensure the development server is running (`python manage.py runserver`).
   - Go to: `http://127.0.0.1:8000/admin/`
   - Log in with your newly created superuser credentials.
   
> **Pro Tip**: From the admin panel, you can immediately start populating the database with `TravelOption` records (Flights, Trains, Buses) so they appear on the homepage for your users!
