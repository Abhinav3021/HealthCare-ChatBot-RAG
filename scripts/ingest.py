from pathlib import Path
import sys

# Ensure `app` is importable when running: python scripts/ingest.py
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.services.pinecone_service import upsert_documents

# Sample dataset (replace later with real data)
documents = [
    "Diabetes is a chronic condition that affects how your body turns food into energy.",
    "Common symptoms of diabetes include increased thirst, frequent urination, and fatigue.",
    "Hypertension is high blood pressure and can lead to heart disease.",
    "Symptoms of hypertension include headaches, shortness of breath, and nosebleeds.",
    "Fever is a temporary increase in body temperature, often due to an illness.",
    "Common causes of fever include infections, heat exhaustion, and inflammatory conditions.",
]

if __name__ == "__main__":
    upsert_documents(documents)
    print("Data successfully uploaded to Pinecone")
