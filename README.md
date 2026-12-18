# CSC3020-TermProject
# Weather Dashboard Application

## Project Overview
The Weather Dashboard is a web application designed to provide users with real-time weather metrics, multi-day forecasts, and severe weather alerts based on geographic location. This tool solves the hassle of navigating overly cluttered weather sites by delivering an intuitive, fast, and responsive summary of current conditions.

## Student Details
* **Student Name:** yasser el mahdi soualah mohammed
* **Course:** CSC3020 - Modern Technologies
* **Institution:** Madonna University

## Setup Instructions
### Run locally

From the repository root:

```bash
python docker/app.py
```

Open http://localhost:8000. Demo mode uses fictional data; Live mode requests Open-Meteo forecasts. If the request fails, the application displays a labeled demo fallback.

### Run with Docker

```bash
docker build -f docker/Dockerfile -t weather-dashboard .
docker run --rm -p 8000:8000 weather-dashboard
```

Open http://localhost:8000.

### Run tests

```bash
python tests/smoke.py
node tests/dashboard.test.js
```

GitHub Actions is configured to run these tests and build the Docker image.

## Confluence:
https://yassou39.atlassian.net/wiki/spaces/OOP/pages/65726/CSC3020+Term+Project+Milestone

## Updated Confluence:
Milestone 2: Added Docker setup. See (https://yassou39.atlassian.net/wiki/spaces/OOP/pages/edit-v2/8945665?draftShareId=af3dadcc-8d3f-4937-bdf0-54af6f57ad6d) for details.


## Milestone 3: AI-Assisted Tools and Ethics

Milestone 3 explores the integration of AI-assisted coding tools (GitHub Copilot and Gemini) into the active software development workflow.

### Deliverables & Workflows:
- **AI Tool Exploration:** Utilized GitHub Copilot for automated code completions and Gemini for optimizing API JSON parsing and generating sprint user stories.
- **Documentation & Reflection:** Documented tool effectiveness, limitations, and software engineering ethics on Confluence.
- **Tool Connectivity:** Established bidirectional cross-linking between this GitHub repository and Confluence.

- **Confluence Reflection Page:** [View Milestone 3 Confluence Documentation](https://yassou39.atlassian.net/wiki/spaces/OOP/pages/15826945/Milestone+3+AI-Assisted+Tools+and+Ethics)
- **GitHub Repository:** https://github.com/Yassou911/CSC3020-TermProject.git


## Final Prototype & Documentation

- [Published Weather Dashboard](https://yassou911.github.io/CSC3020-TermProject/) — open the interactive prototype.
- [Prototype source (index.html)](./index.html) — run with the setup steps above.
- [Final Confluence documentation and reflection](https://yassou39.atlassian.net/wiki/spaces/OOP/pages/22085633/Final+Prototype+Documentation)
- [Previous milestone documentation](https://yassou39.atlassian.net/wiki/spaces/OOP/pages/65726/CSC3020+Term+Project+Milestone)
- [Jira project board](https://yassou39.atlassian.net/jira/software/projects/CT/boards/2)
- [Confluence project space](https://yassou39.atlassian.net/wiki/spaces/OOP)
- [Final milestone documentation draft](./docs/final-milestone.md)
- [Video walkthrough outline](./docs/walkthrough.md)
- [GitHub Actions](https://github.com/Yassou911/CSC3020-TermProject/actions)

The final prototype supports four selectable cities, temperature unit switching, a five-day forecast, offline demo mode, and optional live data from [Open-Meteo](https://open-meteo.com/). Forecast notices are illustrative, not official warnings. The prototype is published through GitHub Pages from the main branch root. Add the video link once recorded.

**Validation:** The local HTTP smoke test and JavaScript interaction tests passed (live response mocked). [Dashboard CI successfully ran both tests and built the Docker image](https://github.com/Yassou911/CSC3020-TermProject/actions/runs/50201181291). The published dashboard has been demonstrated in both Demo and Live modes; the browser displayed a timestamped live forecast for Detroit.
