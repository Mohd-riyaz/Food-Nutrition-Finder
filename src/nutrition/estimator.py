# src/nutrition/estimator.py
import json
import re
import pandas as pd
from ..matching.parser import parse_ingredient_line, qty_unit_to_grams
from ..matching.matcher import match_ingredient

def prep_nut_df(nut_df, name_col='food_name'):
    df = nut_df.copy()
    df['name_norm'] = df[name_col].astype(str).str.lower().str.strip()
    return df

def compute_recipe_nutrition(ingredient_lines, nut_df):
    """
    ingredient_lines: list of strings OR a single string (commas or newlines)
    nut_df: prepared nutrition df with 'name_norm' and nutrient columns per 100g
    """
    if isinstance(ingredient_lines, str):
        # try parse simple list splits
        if ingredient_lines.startswith('['):
            try:
                ingredient_lines = json.loads(ingredient_lines.replace("'", '"'))
            except:
                ingredient_lines = re.split(r'\n|,', ingredient_lines)
        else:
            ingredient_lines = re.split(r'\n|,', ingredient_lines)
    names = nut_df['name_norm'].tolist()
    nutrient_cols = [c for c in nut_df.columns if c not in ['name_norm']]
    totals = {c:0.0 for c in nutrient_cols}

    for raw in ingredient_lines:
        if not raw or str(raw).strip()=='':
            continue
        qty, unit, ing_text = parse_ingredient_line(str(raw))
        grams = qty_unit_to_grams(qty, unit, ing_text)
        match, score = match_ingredient(ing_text, names)
        if match is None:
            # skip if no match
            continue
        row = nut_df[nut_df['name_norm']==match].iloc[0]
        factor = grams/100.0
        for c in nutrient_cols:
            try:
                totals[c] += float(row[c]) * factor
            except:
                totals[c] += 0.0
    return totals
