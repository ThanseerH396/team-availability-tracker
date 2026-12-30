# Team Availability Tracker

A responsive web application that allows users to monitor and manage team members' availability using a simple dashboard.

## Features

- Displays 6 sample team members.
- Shows the total number of available members.
- Green cards indicate available members.
- Grey cards indicate unavailable members.
- Availability can be changed using toggle switches.
- Saves availability changes in an SQLite database.
- Uses GET and PATCH API endpoints.
- Updates the interface only after server confirmation.
- Reverts failed updates.
- Responsive design for desktop and mobile devices.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- GitHub
- PythonAnywhere

## Project Structure

```text
team-availability-tracker/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ThanseerH396/team-availability-tracker.git
```

### 2. Open the project folder

```bash
cd team-availability-tracker
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open the website

Visit:

```text
http://127.0.0.1:5000
```

The SQLite database and sample team members are created automatically when the application starts.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/members` | Retrieves all team members |
| PATCH | `/members/<id>` | Updates a member's availability |

## Screenshots

### Desktop View

![Desktop View](screenshots/desktop.png)

### Mobile View

![Mobile View](screenshots/mobile.png)

## Database

The project uses SQLite to store team member information, including their names, roles and availability status.

## Author

Thanseer H396
