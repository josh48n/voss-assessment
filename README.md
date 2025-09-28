# VOSS Assessment: FX Rates (ZAR)

- `GET /api/convert?base=USD&target=ZAR` returns `{ base, target, rate }`
- Valid currencies: ZAR, USD, EUR, GBP
- Frontend at `/` allows selecting base currency and shows ZAR equivalent

## Prerequisites

- Python 3.11+
- pip, virtualenv
- Docker

## Local Setup (Linux/Mac/Windows)

1) Create and activate a virtual environment

Linux/Mac:
```
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):
```
py -m venv .venv
.venv\Scripts\Activate.ps1
```

2) Install dependencies
```
pip install -r requirements.txt
```

3) Run the app
```
uvicorn backend.app.main:app --reload
```
The app will start at http://127.0.0.1:8000

- Visit `/` for the UI.
- API endpoint example: `http://127.0.0.1:8000/api/convert?base=USD&target=ZAR`

## Running Tests

```
pytest -q
```

## Docker

1) Build the image
```
docker build -t voss-fx .
```

2) Run the container
```
docker run --rm -p 8000:8000 voss-fx
```

Open http://127.0.0.1:8000