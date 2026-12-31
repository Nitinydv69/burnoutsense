# BurnoutSense

**A student depression-risk research prototype** built with Python, scikit-learn, FastAPI and Streamlit.

> **Academic-use disclaimer:** BurnoutSense is an educational prototype, not a medical or mental-health assessment tool. It must not be used for diagnosis, treatment, screening or decisions about individuals. Do not submit real or identifiable personal information.

## Overview

The project uses a Random Forest model trained on the Student Depression dataset. The training script uses the dataset's `Depression` target, so the model estimates that dataset-defined label; it does not establish a clinical burnout measure.

The repository contains:
- a Streamlit interface (`streamlit_app.py`);
- a FastAPI prediction service (`app/main.py`);
- model inference and preprocessing (`app/predictor.py`);
- serialized model artifacts in `app/`;
- the training script in `training/train.py`.

## Current deployment status

**The previous Google Cloud deployment has been shut down.** There is no active public frontend or API endpoint at present. The code is being kept deployment-ready for a future hosting decision.

## Architecture

```text
Browser
  |
  v
Streamlit frontend
  |  BURNOUTSENSE_API_URL
  v
FastAPI backend
  |
  v
Saved scikit-learn model + encoders
```

The frontend no longer depends on the retired Cloud Run URL. Configure the backend base URL using the `BURNOUTSENSE_API_URL` environment variable or Streamlit secret. The frontend appends `/predict`.

## Run locally

Python 3.11 is recommended.

### 1. Install project dependencies

Using Poetry:

```bash
poetry install
```

### 2. Start the API

```bash
poetry run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

API endpoints:
- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/docs`

### 3. Start the Streamlit frontend

In a second terminal:

```bash
BURNOUTSENSE_API_URL=http://127.0.0.1:8000 poetry run streamlit run streamlit_app.py
```

On Windows PowerShell:

```powershell
$env:BURNOUTSENSE_API_URL = "http://127.0.0.1:8000"
poetry run streamlit run streamlit_app.py
```

The frontend defaults to the local API at `http://127.0.0.1:8000` if no URL is configured.

## Future hosting notes

### Streamlit Community Cloud

- Deploy this repository with `streamlit_app.py` as the entry point.
- Add a Streamlit secret named `BURNOUTSENSE_API_URL` containing the deployed API base URL, without the `/predict` suffix.
- The API must be reachable over HTTPS from the Streamlit app.
- The root `requirements.txt` contains the frontend dependencies used by Streamlit Community Cloud.

### FastAPI container

The included `Dockerfile` runs the API on the platform-provided `PORT` (default 8080), which is suitable for container platforms such as Cloud Run. The `/health` route can be used for a basic liveness check.

Build locally:

```bash
docker build -t burnoutsense-api .
docker run --rm -p 8080:8080 burnoutsense-api
```

Then visit `http://localhost:8080/docs`.

## Model and evaluation limitations

- The target is the dataset's `Depression` field, not a validated burnout diagnosis.
- Training uses a single stratified 80/20 split and a Random Forest with 300 trees and maximum depth 15.
- The project does not currently include external validation, probability calibration, prospective evaluation or a versioned model card.
- Categorical values not seen during training are currently handled by the existing encoder fallback in `app/predictor.py`; this should be revisited before any real-world deployment.
- The displayed maximum class probability is not necessarily a calibrated confidence estimate.
- Features include highly sensitive mental-health-related information. Any future public demo should use synthetic/example inputs only and must not collect or retain user submissions.

## Repository structure

```text
.
├── app/
│   ├── main.py
│   ├── predictor.py
│   ├── model.pkl
│   ├── encoders.pkl
│   └── feature_columns.pkl
├── training/
│   └── train.py
├── streamlit_app.py
├── requirements.txt
├── Dockerfile
├── pyproject.toml
└── Readme.md
```

## Author

Nitin Yadav · University of Milan
