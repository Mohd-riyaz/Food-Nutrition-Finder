# src/config.py
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_RAW = os.path.join(BASE_DIR, "data", "raw")
DATA_PROCESSED = os.path.join(BASE_DIR, "data", "processed")

# Expected filenames (place your downloads here)
INDIAN_NUTR_PATH = os.path.join(DATA_RAW, "indian_nutrition.csv")
RECIPES_PATH = os.path.join(DATA_RAW, "RAW_recipes.csv")
