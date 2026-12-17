# SkyCast — Python Weather Forecast

A responsive weather forecast website with a Python serverless API, designed for deployment on Vercel. It does **not** use Streamlit.

## Features
- Search weather by city
- Current temperature, feels-like temperature, humidity, wind speed and conditions
- Five-day daily summary based on OpenWeather's 3-hour forecast data
- Responsive interface
- API key kept on the server (not exposed in browser code)
- Helpful errors for missing keys, invalid cities and provider/network errors

## Project structure
```text
weather_forecast_vercel/
├── api/
│   └── weather.py
├── index.html
├── styles.css
├── app.js
├── vercel.json
├── requirements.txt
└── README.md
```

## 1. Get an OpenWeather API key
Create an account at https://openweathermap.org/api and obtain an API key. The current weather and 5-day forecast endpoints are used. A new key may take a little time to become active.

## 2. Test locally (optional)
Install the Vercel CLI and run:
```bash
npm install -g vercel
vercel dev
```
Set the environment variable for local Vercel development:
```bash
vercel env add OPENWEATHER_API_KEY
```
Or create a `.env` file for local use:
```env
OPENWEATHER_API_KEY=your_actual_api_key
```
Do not commit `.env` or share your API key.

## 3. Deploy to Vercel
1. Extract this ZIP.
2. Push the project folder to a GitHub repository.
3. In Vercel, choose **Add New → Project** and import that repository.
4. Keep the framework preset as **Other**. No build command is needed; the site is static HTML/CSS/JS plus a Python function in `api/`.
5. In **Project Settings → Environment Variables**, add:
   - Name: `OPENWEATHER_API_KEY`
   - Value: your OpenWeather API key
   - Select the environments you want (Production, Preview, Development).
6. Deploy (or redeploy after adding the variable).

The app will be available at your Vercel project URL. The frontend calls `/api/weather?city=Puducherry`; the Python function calls OpenWeather securely.

## Notes
- The API key must be configured in Vercel; never paste it into `app.js` or `index.html`.
- If you add or change environment variables, redeploy the project.
- This project uses OpenWeather's free/current API availability and limits; check your account plan and endpoint access.
