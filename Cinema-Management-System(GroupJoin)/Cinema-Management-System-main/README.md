
# CineManager - Cinema Management System

## Project Overview

CineManager is a cinema management application developed
for CSIS 2300 - Database I at Douglas College.

The application is designed to manage movies, showtimes,
customers, bookings, seat reservations, payments and reports.

## Team 8

- Flor Liliana Perez Serrano
- Alejandro Garcia Rascon
- Danilo Escalante Salazar
- Ximena Duarte Aguilera

## Features

- Dynamic dashboard
- Movie management
- Showtime management
- Customer management
- Booking management
- Interactive seat selection
- Payment management
- Sales and occupancy reports
- CSV report export

## Technologies

- Python
- Streamlit
- Pandas
- MySQL (planned database integration)
- Git and GitHub
- Visual Studio Code

## Installation

1. Clone the repository.
2. Open the project folder.
3. Create a Python virtual environment.
4. Activate the virtual environment.
5. Install the required dependencies.

    python -m pip install -r requirements.txt

6. Run the application.

    python -m streamlit run frontend/app.py

## Project Structure

    Cinema-Management-System/
    ├── .streamlit/
    │   └── config.toml
    ├── frontend/
    │   ├── app.py
    │   ├── data.py
    │   ├── dashboard.py
    │   ├── movies.py
    │   ├── showtimes.py
    │   ├── customers.py
    │   ├── bookings.py
    │   ├── payments.py
    │   └── reports.py
    ├── requirements.txt
    └── README.md

## Current Status

The graphical user interface prototype is implemented.
The application currently uses temporary session data.

MySQL database integration and final testing are pending.

## Course Information

Douglas College
CSIS 2300 - Database I
Fall 2026
Team 8
