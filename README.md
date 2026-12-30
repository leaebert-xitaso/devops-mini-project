# DevOps Mini-Projekt

![CI](https://github.com/leaebert-xitaso/devops-mini-project/actions/workflows/ci.yml/badge.svg)

A tiny web application I built to learn DevOps. Every change I push is automatically tested, packaged into a Docker image (CI) and then deployed, if all CI checks pass (CD). 

🌐 **Live app:** https://devops-mini-project-rj8f.onrender.com
(the first visit can take about 50 seconds while the app wakes up)

## How it works

```
I change code and push to GitHub
        │
        ▼
GitHub Actions (CI)
  1. test     → run the tests with pytest
  2. docker   → build the Docker image, start it, check /health
  3. publish  → upload the image to GitHub's image storage (ghcr.io)
        │
        ▼  only if all checks are green ✅
Render (CD)
  → builds and deploys the new version automatically
        │
        ▼
The live website shows the new version 🎉
```

## Endpoints

| Endpoint | What it does |
|---|---|
| `/` | Forwards to `/docs` |
| `/docs` | Clickable page where you can try every endpoint |
| `/health` | Returns `{"status": "ok"}` if the app is running |
| `/hello/{name}` | Says hello, for example `/hello/Lea` |
| `/fact` | Returns a random fun fact |

## Files

| File | What it does |
|---|---|
| `app.py` | The app (FastAPI) |
| `test_app.py` | Tests for the app |
| `requirements.txt` | Python packages the app needs |
| `Dockerfile` | Recipe for packaging the app into a container |
| `.github/workflows/ci.yml` | The CI pipeline that GitHub runs on every push |

## Demo: CI/CD

1. Change something in `app.py`, for example add a new fact to the list, and commit.
2. Watch the pipeline in the **Actions** tab turn green ✅.
3. Render deploys the new version by itself (trigger: "Auto-Deploy").
4. Open the live link and see the change.


