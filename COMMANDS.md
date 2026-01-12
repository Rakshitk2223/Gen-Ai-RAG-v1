# IndeIT Support - Commands Reference

## First-Time Setup

### Linux / Mac
```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
echo "GOOGLE_API_KEY=your_key_here" > .env
python ingest.py
streamlit run app.py
```

### Windows
```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
echo GOOGLE_API_KEY=your_key_here > .env
python ingest.py
streamlit run app.py
```

---

## Quick Commands (After Setup)

| Task                  | Linux / Mac                  | Windows                     |
|-----------------------|------------------------------|-----------------------------|
| Activate venv         | `source .venv/bin/activate`  | `.venv\Scripts\activate`    |
| Run ingestion         | `python ingest.py`           | `python ingest.py`          |
| Start app             | `streamlit run app.py`       | `streamlit run app.py`      |
| Stop app              | `Ctrl+C`                     | `Ctrl+C`                    |

---

## Notes

- Run `python ingest.py` whenever you add new documents to `data/policies/`
- Supported file formats: `.pdf`, `.txt`, `.md`
- The app runs at: http://localhost:8501
