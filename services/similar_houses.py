import pandas as pd
from pathlib import Path
from sklearn.metrics.pairwise import euclidean_distances

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET = BASE_DIR / "data" / "train.csv"


class SimilarHouseFinder:

    def __init__(self):

        self.df = pd.read_csv(DATASET)

        self.features = [

            "OverallQual",

            "GrLivArea",

            "GarageCars",

            "GarageArea",

            "TotalBsmtSF",

            "LotArea",

            "YearBuilt",

            "FullBath",

            "TotRmsAbvGrd"

        ]

    def find(self, user_input):

        X = self.df[self.features]

        user = pd.DataFrame([user_input])

        distance = euclidean_distances(user, X)[0]

        self.df["distance"] = distance

        houses = self.df.nsmallest(3, "distance")

        result = []

        for _, row in houses.iterrows():

            similarity = max(
                60,
                round(
                    100 - row["distance"] / 100
                )
            )

            result.append({

                "price": int(row["SalePrice"]),

                "similarity": similarity,

                "quality": int(row["OverallQual"]),

                "year": int(row["YearBuilt"])

            })

        return result