import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

from src.data.ingest import load_nutrition
from src.nutrition.estimator import prep_nut_df, compute_recipe_nutrition

st.title("Food Nutrition Finder")
st.markdown("Paste ingredients (one per line) or a small list, then click **Estimate**.")

ingredients_text = st.text_area("Ingredients", height=200, value="2 cups rice\n200 g chicken\n1 tsp salt")

if st.button("Estimate Nutrition"):
    try:
    
        nut = load_nutrition()
        nutp = prep_nut_df(nut, name_col=nut.columns[0])
        lines = [l.strip() for l in ingredients_text.splitlines() if l.strip()]
        totals = compute_recipe_nutrition(lines, nutp)
        if not totals:
            st.warning("No nutrients were computed — likely no matches found in the nutrition dataset.")
        else:
            totals_series = pd.Series(totals).sort_values(ascending=False)
            preferred_keys = [
                "Calories (kcal)", "calories", "Calories", "Protein (g)", "protein", "Protein",
                "Carbohydrates (g)", "carbs", "Carbohydrate", "Fats (g)", "fat", "Fat"
            ]
            existing = list(totals_series.index)
            pick = []
            lowered = {k.lower(): k for k in existing}
            for key in preferred_keys:
                lk = key.lower()
                if lk in lowered:
                    pick.append(lowered[lk])
            if not pick:
                pick = list(totals_series.index[:6])

            plot_series = totals_series.loc[pick]

            # Show numeric results as a table
            st.write("### Estimated nutrition (sum for all ingredients)")
            st.dataframe(plot_series.rename("Amount").to_frame())

            # Build a simple bar chart using matplotlib — single plot (Streamlit will render)
            fig, ax = plt.subplots(figsize=(8, 4.5))
            plot_series.plot(kind="bar", ax=ax)  # DO NOT set colors explicitly
            ax.set_ylabel("Amount (units depend on column)")  # user must interpret units
            ax.set_title("Estimated nutrient amounts (per recipe)")
            ax.tick_params(axis='x', rotation=30)
            plt.tight_layout()

            st.pyplot(fig)

            # Optional: show full totals (all nutrients) hidden by default
            with st.expander("Show full nutrient totals (raw)"):
                st.json(totals)

    except Exception as e:
        st.error(f"Error during estimation: {e}")
