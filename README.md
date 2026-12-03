# TICKET MASTER

A simple command-line transit ticket booking application written in Python. It calculates ticket fares across six stations based on passenger gender, age category, and the number of stops traveled, then outputs a formatted ticket with the current date and time.

## Features

- **Interactive CLI**: Runs in a continuous loop for booking multiple tickets.
- **Timestamped Tickets**: Uses Python's `datetime` module to print the current date and time on each ticket.
- **Distance-Based Fare**: Calculates fare at `10 RS` per station stop between the entry and exit stations.
- **Concession & Free Travel Rules**:
  - **Female passengers**: Free travel (`0 RS`).
  - **Male passengers (Age 1–5)**: Free travel.
  - **Male passengers (Age 60–100)**: 50% Senior Citizen discount.
  - **Male passengers (Age 7–59)**: Standard fare (`10 RS` per stop).

## Stations

1. Vajarahalli
2. Konanakunte Cross
3. Banashankari
4. Jayanagar
5. Chickpete
6. Majastic

## Requirements

- Python 3.x (uses only the built-in `datetime` module)

## Usage

Run the script from your terminal:

```bash
python TICKET_MASTER.py
```

Follow the on-screen prompts to select your gender, enter your age (if applicable), and choose your entry and exit station numbers (`1` to `6`).
