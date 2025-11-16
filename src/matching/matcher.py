# src/matching/matcher.py
from rapidfuzz import process, fuzz

def build_name_list(nut_df, name_col='food_name'):
    names = nut_df[name_col].astype(str).str.lower().tolist()
    return names

def match_ingredient(ing_text, names_list, score_cutoff=60):
    res = process.extractOne(ing_text, names_list, scorer=fuzz.WRatio)
    if res is None:
        return None, 0
    match, score, idx = res
    if score < score_cutoff:
        return None, score
    return match, score
