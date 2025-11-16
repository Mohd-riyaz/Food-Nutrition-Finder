# src/api/app.py
from fastapi import FastAPI, HTTPException
from ..data.ingest import load_nutrition, load_recipes
from ..nutrition.estimator import prep_nut_df, compute_recipe_nutrition

app = FastAPI(title="Recipe Nutrition API")

# lazy-load data on first request
_nut_df = None

@app.on_event("startup")
def startup_event():
    global _nut_df
    if _nut_df is None:
        nut = load_nutrition()
        _nut_df = prep_nut_df(nut, name_col=nut.columns[0])

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/estimate")
def estimate(ingredients: list):
    """
    POST JSON body like: ["2 cups rice", "200 g chicken", "salt"]
    """
    global _nut_df
    if _nut_df is None:
        raise HTTPException(status_code=500, detail="Nutrition data not loaded")
    totals = compute_recipe_nutrition(ingredients, _nut_df)
    return {"estimated_nutrition": totals}
