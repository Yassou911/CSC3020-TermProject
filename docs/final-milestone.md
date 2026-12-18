# Final milestone — Weather Dashboard

Use these sections as the five Confluence pages and final reflection. Confirm all links and add actual screenshots from your deployment before submission.

## Project Summary

The Weather Dashboard is a responsive web prototype that gives users an accessible overview of weather in a selected city. Its intended audience is students, commuters, and anyone who wants to check conditions without navigating a complicated website. The prototype provides current temperature, apparent temperature, humidity, wind speed, a five-day forecast, Fahrenheit/Celsius switching, and a simple forecast advisory. It supports an offline demonstration with fictional data, plus an optional live forecast through Open-Meteo. Its outcome is a working proof of concept, not an official severe-weather warning system.

**Repository:** https://github.com/Yassou911/CSC3020-TermProject

## Technical Implementation

The frontend uses HTML, CSS, and vanilla JavaScript. JavaScript handles city selection, unit conversion, forecast rendering, cached responses, and user-visible errors. The Python 3.11 standard-library HTTP server serves the static dashboard; the Dockerfile packages it as a non-root container listening on port 8000. No API key or external Python dependency is required. Open-Meteo is contacted only when Live mode is selected. Demo mode uses clearly marked sample data.

Workflow: source code in GitHub → Python/JavaScript tests → Docker image build → dashboard served locally or deployed as a static GitHub Pages site. Confluence documents the development decisions and links back to the repository. The GitHub Actions workflow is configured to run the tests and build the image; check its run status in GitHub before claiming success.

Architecture:
```text
User browser → Weather Dashboard (HTML/CSS/JS)
                     ├─ Demo dataset (offline)
                     └─ HTTPS → Open-Meteo forecast API
GitHub → automated tests → Docker build
GitHub ↔ Confluence project documentation
```

The local HTTP smoke test and Node-based interaction test passed. The latter uses mocked live API responses; an actual live API call and Docker build must still be verified in the deployment environment.

## Scalability, Performance, and Security Plan

- **Scalability:** The frontend is static and the Python server does not store user sessions. A future deployment could distribute static files through a CDN and scale a production API proxy horizontally behind a load balancer. A shared cache and rate limiter would help manage traffic.
- **Performance:** Demo mode works without external requests. Live data is cached per city for five minutes in the current browser session. The application requests only necessary forecast fields, cancels obsolete requests, and times out an unresponsive API after eight seconds. Future load testing should assess latency and throughput under concurrent usage.
- **Security:** External calls use HTTPS, city selections are restricted to known locations, dynamic values are inserted using textContent rather than raw HTML, API data receives basic validation, and no credentials are stored in the client or repository. The Docker container uses a non-root user. A production release should add a strict Content Security Policy, dependency and image scanning, TLS enforcement, monitoring, and rate limiting. These are plans, not completed production controls.
- **Reliability:** When the API is unavailable, the dashboard clearly labels fictional fallback data and shows an error message. Its advisory is illustrative and is not an official emergency alert.

## AI and Automation Usage

The earlier milestone explored GitHub Copilot for code completion and Gemini for reviewing JSON parsing and drafting sprint user stories, as documented in the existing README. The final prototype also used ChatGPT assistance to implement the interface, simplify the live/fallback workflow, prepare tests, and draft documentation. The original weather_ai_helper.py remains as a prior milestone artifact; the browser implementation uses its own validated parsing logic. AI-assisted suggestions must be tested and reviewed; the project does not send personal user information to an AI model. GitHub Actions is configured to run an HTTP smoke test, JavaScript behavior tests, and a Docker build. Verify the workflow status before reporting its outcome.

## Future Enhancements

1. Add global city search and an optional geolocation feature with clear consent.
2. Integrate official weather-alert feeds with source links, alert severity, and timestamps, replacing the illustrative forecast indicators.
3. Add accessibility testing, a production-grade server, observability, API caching and rate limits, and performance benchmarks.
4. Add saved locations and preferences with privacy controls.

## Final Reflection (draft — personalize before submitting)

During this project, I learned how different modern development tools can work together to turn an idea into a functioning prototype. GitHub was useful because it provided a central place to organize the project files, track changes, and connect my documentation to the application. Docker helped me understand how an application can run in a consistent environment instead of depending on the setup of one computer. Confluence was useful for explaining the project decisions and keeping the milestones organized.

One major technical challenge was designing a weather dashboard that remains usable when an external weather API is unavailable. The final design includes a demo mode, a clearly labeled fallback, and error handling. This makes it possible to demonstrate the interface without presenting incorrect information as live weather. AI-assisted development helped generate and review ideas, but the project still needed testing and human review to confirm that the code behaved as intended.

I also learned that modern development is about more than writing code. Automation, documentation, deployment, performance, and security are important parts of a complete workflow. If this project became a production system, I would add official weather alerts, a more scalable hosting setup, stronger monitoring, and better protection against excessive API requests. I would also improve accessibility and allow users to search for more locations. Overall, the project helped me understand how a prototype can be developed into a system that is easier to maintain, test, and expand.
