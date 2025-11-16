# src/data/ingest.py
import pandas as pd
from pathlib import Path
from ..config import INDIAN_NUTR_PATH, RECIPES_PATH

def load_nutrition(path=INDIAN_NUTR_PATH):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Put the CSV in data/raw/")
    df = pd.read_csv(path)
    return df

def load_recipes(path=RECIPES_PATH, nrows=None):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Put the CSV in data/raw/")
    df = pd.read_csv(path, low_memory=False, nrows=nrows)
    return df
