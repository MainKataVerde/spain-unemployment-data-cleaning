import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "paro_por_municipios_2025.csv"


raw_df = pd.read_csv(RAW_FILE , encoding= "latin-1" , sep= ";" , header= 1 , dtype={"Codigo Municipio": str, "Codigo Provincia": str})

print(raw_df.dtypes)
print(raw_df[["Codigo Municipio" , "Codigo Provincia"]].head())

