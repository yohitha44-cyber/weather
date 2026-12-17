const form = document.getElementById("search-form");
const input = document.getElementById("city-input");
const button = document.getElementById("search-button");
const message = document.getElementById("message");
const weatherSection = document.getElementById("weather");

function iconUrl(code) {
  return `https://openweathermap.org/img/wn/${code}@2x.png`;
}
function dayName(dateString, index) {
  if (index === 0) return "Today";
  return new Date(`${dateString}T12:00:00`).toLocaleDateString(undefined, { weekday: "short" });
}
function prettyDate(dateString) {
  return new Date(`${dateString}T12:00:00`).toLocaleDateString(undefined, { month: "short", day: "numeric" });
}
function showError(text) {
  message.textContent = text;
  message.className = "message error";
  weatherSection.classList.add("hidden");
}
function render(data) {
  document.getElementById("location").textContent = `${data.city}, ${data.country}`;
  document.getElementById("condition").textContent = data.description;
  document.getElementById("weather-icon").src = iconUrl(data.icon);
  document.getElementById("temperature").textContent = `${Math.round(data.temperature)}°`;
  document.getElementById("feels-like").textContent = `${Math.round(data.feels_like)}°C`;
  document.getElementById("humidity").textContent = `${data.humidity}%`;
  document.getElementById("wind").textContent = `${data.wind_speed} m/s`;
  document.getElementById("condition-short").textContent = data.description;

  const forecast = document.getElementById("forecast");
  forecast.innerHTML = "";
  data.forecast.forEach((day, index) => {
    const card = document.createElement("article");
    card.className = "day-card";
    const name = document.createElement("div");
    name.className = "day-name";
    name.textContent = dayName(day.date, index);
    const date = document.createElement("div");
    date.className = "day-date";
    date.textContent = prettyDate(day.date);
    const icon = document.createElement("img");
    icon.className = "day-icon";
    icon.src = iconUrl(day.icon);
    icon.alt = day.description;
    const condition = document.createElement("div");
    condition.className = "day-condition";
    condition.textContent = day.description;
    const temps = document.createElement("div");
    temps.className = "day-temps";
    const high = document.createElement("strong");
    high.textContent = `${Math.round(day.max)}°`;
    const low = document.createElement("span");
    low.textContent = `${Math.round(day.min)}°`;
    temps.append(high, low);
    card.append(name, date, icon, condition, temps);
    forecast.append(card);
  });
  weatherSection.classList.remove("hidden");
  message.textContent = "Here’s the latest forecast.";
  message.className = "message";
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const city = input.value.trim();
  if (!city) return;
  button.disabled = true;
  button.textContent = "Loading…";
  message.textContent = "Fetching weather data…";
  message.className = "message";
  try {
    const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    render(data);
  } catch (error) {
    showError(error.message || "Could not load weather. Please try again.");
  } finally {
    button.disabled = false;
    button.innerHTML = 'Search <span>→</span>';
  }
});

// Load a useful example on first visit.
input.value = "Puducherry";
form.requestSubmit();
