import joblib
import json
from pathlib import Path
from services.similar_houses import SimilarHouseFinder
import pandas as pd
from services.confidence import ConfidenceEstimator
from services.investment import InvestmentEngine
from services.risk import RiskEngine
from services.recommendation import RecommendationEngine
from services.market_analysis import MarketAnalyzer

# -------------------------------------------------
# Paths
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "best_house_price_model.pkl"
FEATURE_PATH = BASE_DIR / "models" / "feature_names.json"
DEFAULT_PATH = BASE_DIR / "models" / "default_values.json"


# -------------------------------------------------
# Load Model
# -------------------------------------------------

model = joblib.load(MODEL_PATH)

with open(FEATURE_PATH, "r") as file:
    feature_names = json.load(file)

with open(DEFAULT_PATH, "r") as file:
    default_values = json.load(file)


# -------------------------------------------------
# Predictor Class
# -------------------------------------------------

class HousePricePredictor:

    def __init__(self):
        self.house_finder = SimilarHouseFinder()
        self.model = model
        self.feature_names = feature_names
        self.default_values = default_values

    def prepare_input(self, user_input):

        data = {}

        # Fill every feature with default value
        for feature in self.feature_names:

            data[feature] = self.default_values.get(feature, 0)

        # Replace defaults with user values
        for key, value in user_input.items():

            if key in data:
                data[key] = value

        df = pd.DataFrame([data])

        df = df.fillna(0)

        df = df[self.feature_names]

        return df

    def predict(self, user_input):

        df = self.prepare_input(user_input)

        prediction = self.model.predict(df)[0]

        confidence_data = ConfidenceEstimator.calculate(
            self.model,
            df
        )

        investment = InvestmentEngine.calculate(
            user_input,
            confidence_data["confidence"]
        )

        risk = RiskEngine.calculate(
            user_input,
            confidence_data["confidence"],
            investment["score"]
        )

        recommendation = RecommendationEngine.generate(
            user_input,
            confidence_data["confidence"],
            investment["score"],
            risk["level"]
        )

        # -----------------------------
# Feature Importance
# -----------------------------

        if hasattr(self.model, "feature_importances_"):

            importance = dict(
                zip(
                    self.feature_names,
                    self.model.feature_importances_
                )
            )

            top_features = sorted(
                importance.items(),
                key=lambda x: x[1],
                reverse=True
            )[:5]

        else:

            top_features = []

        similar = self.house_finder.find(user_input)

        market_analysis = MarketAnalyzer.analyze(
            float(prediction),
            similar
        )

        return {

            "predicted_price": round(float(prediction), 2),

            "confidence": confidence_data["confidence"],

            "lower_price": confidence_data["lower_price"],

            "upper_price": confidence_data["upper_price"],

            "investment_score": investment["score"],

            "investment_grade": investment["grade"],

            "risk": risk,

            "recommendation": recommendation,

            "top_features": top_features,

            "similar_houses": similar,

            "market_analysis": market_analysis

        }