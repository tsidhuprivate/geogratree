from pathlib import Path

import pandas as pd
from scipy import stats

TRAITS_CSV = Path(__file__).resolve().parents[2] / "data" / "PHYLACINE_1.2" / "Data" / "Traits" / "Trait_data.csv"
MUTATIONS_CSV = Path(__file__).resolve().parent / "felidae_melinism_mutations.csv"
EXTINCT_STATUSES = ["EP", "EX", "EW"]

traits = pd.read_csv(TRAITS_CSV)
felidae = traits[traits["Family.1.2"] == "Felidae"]
felidae = felidae[~felidae["IUCN.Status.1.2"].isin(EXTINCT_STATUSES)]

felidae = felidae.merge(pd.read_csv(MUTATIONS_CSV)[["Binomial.1.2", "melanism"]], on="Binomial.1.2")
result = stats.ttest_ind(felidae.loc[felidae["melanism"] == 1, "Mass.g"], felidae.loc[felidae["melanism"] == 0, "Mass.g"], equal_var=False)
print(result)
