# OfficeCal

Simple Flask app for choosing a restaurant for team lunch.

## Setup

1. Install dependencies:
   ```bash
   pip install Flask
   ```
2. Obtain a Google Maps API key and replace `YOUR_GOOGLE_MAPS_KEY` in `app.py`.
3. Run the app:
   ```bash
   python app.py
   ```

## Usage

1. Open `http://localhost:5000`.
2. Enter the office address and list of team members.
3. A map of nearby restaurants will appear. Team members can vote for a restaurant.
