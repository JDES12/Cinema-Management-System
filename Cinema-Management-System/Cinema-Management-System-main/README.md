
# CineManager - Cinema Management System

## Project Overview

CineManager is a cinema management application developed
for CSIS 2300 - Database I at Douglas College.

The application is designed to manage movies, showtimes,
customers, bookings, seat reservations, payments and reports.

## Team 8

- Flor Liliana Perez Serrano - 300438192
- Alejandro Garcia Rascon - 300386160
- Danilo Escalante Salazar - 300433273
- Ximena Duarte Aguilera - 300408524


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
- MySQL 8.0 (mysql-connector-python)
- Git and GitHub
- Visual Studio Code

## Installation

1. Clone the repository.
2. Open the project folder.
3. Create a Python virtual environment.
4. Activate the virtual environment.
5. Install the required dependencies.

    python -m pip install -r requirements.txt

6. Create the database in MySQL Workbench by running, in order:
   01_Database_Schema.sql, 02_Sample_Data.sql, 03_Database_Reports.sql

7. Open .streamlit/secrets.toml and write your MySQL password.

8. Run the application.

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

The application is connected to the CinemaManagement MySQL database.
Every page reads its data from MySQL, and every form (add, edit,
delete, booking, cancellation and payment) writes to MySQL.

## Course Information

Douglas College
CSIS 2300 - Database I
Fall 2026
Team 8
