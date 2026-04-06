# ===== EXERCICE 1 =====
import pandas as pd

df = pd.read_csv('data.csv')  # Load your data file
print(f"\n--- Patients par sexe et diagnostic ---")
print(df.groupby(["sexe", "diagnostic"]).size())