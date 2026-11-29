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

GitHub Actions downloads the official NOAA AWC METAR and TAF bulk caches during each deployment and on a twice-hourly schedule. The published static JSON snapshot loads in the browser without a CORS proxy. Scheduled runs can be delayed or disabled by GitHub after repository inactivity; snapshot timestamps and individual observation ages remain visible. Reports older than 90 minutes are incomplete. If snapshots are unavailable, use the official JSON links and **Analyze pasted reports**.

Run `python3 scripts/update-weather.py` before local preview to download a snapshot. The generated JSON file is ignored by Git and included only in the Pages deployment artifact.

## Free AI briefing

After loading reports, enter your own OpenRouter API key and select **Generate free AI briefing**. The application uses only `openrouter/free`, with no fallback to paid models. Free usage is rate limited and provider availability varies. The key is sent to OpenRouter over HTTPS only for the requested briefing and is never written to local storage or the repository. Reports and optional altitude/departure details are sent to OpenRouter and its selected provider.

The AI explains supplied observations and TAFs. It does not independently fetch route icing, freezing levels, cloud tops, PIREPs, or winds aloft. These gaps must remain explicit in its briefing. An API key is required to test real AI responses.

## Interpretation

Educational screening only. Ratings use illustrative thresholds from the supplied file, not FAA minimums. Observations older than 90 minutes or with missing required fields are incomplete. Endpoint observations do not assess route conditions or establish flight safety. Obtain a complete briefing and review aircraft limitations and instructor-approved personal minimums.

## Deploy

GitHub Pages uses the GitHub Actions workflow in `.github/workflows/pages.yml`. Every push to `main` and each scheduled refresh publishes `index.html`, `styles.css`, `app.js`, and the generated weather snapshot. In **Settings → Pages**, the build source is **GitHub Actions**.
