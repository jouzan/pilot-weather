# Flight Weather Portal

A static aviation weather portal for student pilots, based on the supplied `pilot-weather.html`.

**Website:** https://jouzan.github.io/pilot-weather/

Enter departure and arrival ICAO identifiers to request current METAR and TAF reports from NOAA Aviation Weather Center. Includes a weather source directory, endpoint observation screening, route review links, and manual JSON fallback.

## Run locally

```sh
python3 -m http.server 8081
```

Open http://localhost:8081. No dependencies or build step are required.

## Data access

The site requests NOAA reports directly from the browser. Availability and cross-origin restrictions may prevent automatic requests. If blocked, open the official JSON links, copy the response, and use **Analyze pasted reports**. There is no proxy, API key, or backend.

## Interpretation

Educational screening only. Ratings use illustrative thresholds from the supplied file, not FAA minimums. Observations older than 90 minutes or with missing required fields are incomplete. Endpoint observations do not assess route conditions or establish flight safety. Obtain a complete briefing and review aircraft limitations and instructor-approved personal minimums.

## Deploy

GitHub Pages uses the GitHub Actions workflow in `.github/workflows/pages.yml`. Every push to `main` publishes `index.html`, `styles.css`, and `app.js`. In **Settings → Pages**, the build source is **GitHub Actions**.
