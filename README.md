# DevOps Mini-Projekt

A tiny web app that is tested and packaged into a Docker image automatically on every push.

```
Code → git push → GitHub Actions: run tests → build Docker image → start it and check /health
```

## Files

| File | What it does |
|---|---|
| `app.py` | The app: two small endpoints (`/health`, `/hello/{name}`) |
| `test_app.py` | Tests for the app |
| `requirements.txt` | Python packages the app needs |
| `Dockerfile` | Recipe for packaging the app into a container |
| `.github/workflows/ci.yml` | The CI pipeline that GitHub runs on every push |

## Steps (all in the browser, free)

1. **Put it on GitHub:** create a new repository on github.com, then use "Add file → Upload files" to upload all files (including the `.github` folder).
2. **Watch the pipeline:** open the **Actions** tab. You should see a green ✅ run.
3. **Break it on purpose:** edit `app.py` in the browser and change `"Hallo"` to `"Hi"`. Commit, and watch the test fail ❌ in Actions. Change it back and it turns green again. That's CI!
4. **Optional:** click "Code → Codespaces → Create codespace" to get a free cloud terminal and run:
   ```
   docker build -t mini-app .
   docker run -p 8000:8000 mini-app
   ```
   Then open the forwarded port and go to `/hello/yourname`.

## Later (with Dominik)

- Push the image to a registry
- Deploy it to Kubernetes on Hetzner
- Let ArgoCD deploy it automatically (GitOps)

## My notes

- 
