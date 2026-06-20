# Medical Assistant Backend

A Django-based REST API designed to manage user authentication, custom user profiles, and associated medical profiles. This backend provides secure authentication using JSON Web Tokens (JWT) and defines the schema for handling vital health metrics and emergency contact details.

## Tech Stack

* **Framework:** Django 6.0.x
* **API Toolkit:** Django REST Framework (DRF)
* **Authentication:** Django REST Framework SimpleJWT (JWT Authentication)
* **CORS Management:** Django CORS Headers
* **Database:** SQLite (default for development)

## Directory Structure

```
├── core/                  # Project configuration settings, URLs, and WSGI/ASGI entrypoints
├── users/                 # Custom user app (registration, authentication, profile models, and serializers)
├── medical/               # Medical profile app (vitals, allergy lists, chronic conditions, and emergency contacts)
├── manage.py              # Django management script
```

## Features and Endpoints

### Authentication & User Management

All authentication is handled via JSON Web Tokens (JWT). The following endpoints are available:

* **Register a New User**
  * **Endpoint:** `POST /api/auth/register/`
  * **Description:** Creates a new user profile and immediately returns an access and refresh JWT token.
  * **Request Body:**
    ```json
    {
      "username": "johndoe",
      "email": "johndoe@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "phone_number": "+1234567890",
      "date_of_birth": "1990-01-01",
      "gender": "male",
      "city": "New York",
      "country": "USA",
      "password": "securepassword123",
      "confirm_password": "securepassword123"
    }
    ```
  * **Response (201 Created):**
    ```json
    {
      "user": {
        "id": 1,
        "username": "johndoe",
        "email": "johndoe@example.com",
        "first_name": "John",
        "last_name": "Doe",
        "phone_number": "+1234567890",
        "date_of_birth": "1990-01-01",
        "gender": "male",
        "city": "New York",
        "country": "USA",
        "profile_picture": null
      },
      "tokens": {
        "refresh": "<refresh_token>",
        "access": "<access_token>"
      }
    }
    ```

* **Obtain JWT Tokens (Login)**
  * **Endpoint:** `POST /api/auth/login/`
  * **Description:** Authenticates user credentials and returns JWT access and refresh tokens.
  * **Request Body:**
    ```json
    {
      "username": "johndoe",
      "password": "securepassword123"
    }
    ```

* **Refresh JWT Token**
  * **Endpoint:** `POST /api/auth/token/refresh/`
  * **Description:** Receives a valid refresh token and issues a new access token.
  * **Request Body:**
    ```json
    {
      "refresh": "<refresh_token>"
    }
    ```

* **Retrieve or Update Current User Profile**
  * **Endpoint:** `GET` / `PUT` / `PATCH` `/api/auth/me/`
  * **Headers:** `Authorization: Bearer <access_token>`
  * **Description:** Retrieves or updates the authenticated user's profile details.

### Medical Profiles (Data Schema)

The `medical` application defines the `MedicalProfile` model associated with each user. It stores:
* **Vitals:** Blood group, height (cm), and weight (kg).
* **Critical Medical Information:** Comma-separated list of allergies, chronic conditions, and current medications.
* **Emergency Contact:** Contact person's name and phone number.

*Note: The medical profile APIs are prepared at the data-model level and can be enabled by mounting the corresponding routes in the URL configuration.*

## Database Schema

### Custom User Model (`users.User`)
Extends `AbstractUser` with the following additional fields:
* `phone_number` (CharField, max length 15)
* `date_of_birth` (DateField)
* `gender` (CharField, choices: male/female/other)
* `profile_picture` (ImageField)
* `city` (CharField, max length 100)
* `country` (CharField, max length 100)

### Medical Profile Model (`medical.MedicalProfile`)
* `user` (OneToOneField referencing `AUTH_USER_MODEL`)
* `blood_group` (CharField, max length 5)
* `height_cm` (FloatField)
* `weight_kg` (FloatField)
* `allergies` (TextField, comma-separated)
* `chronic_conditions` (TextField)
* `current_medications` (TextField)
* `emergency_contact_name` (CharField, max length 100)
* `emergency_contact_phone` (CharField, max length 15)
* `created_at` (DateTimeField, auto-populated)
* `updated_at` (DateTimeField, auto-populated on update)

## Installation and Setup

### Prerequisites
* Python 3.10+
* pip

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd medical-assistant
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   Ensure `django`, `djangorestframework`, `djangorestframework-simplejwt`, `django-cors-headers`, and `pillow` are installed.
   ```bash
   pip install django djangorestframework djangorestframework-simplejwt django-cors-headers pillow
   ```

4. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   The backend API will be running at `http://127.0.0.1:8000/`.
