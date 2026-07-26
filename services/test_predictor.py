from services.predictor import HousePricePredictor

predictor = HousePricePredictor()

sample_house = {

    "OverallQual": 8,

    "GrLivArea": 2200,

    "GarageCars": 2,

    "GarageArea": 500,

    "TotalBsmtSF": 1200,

    "YearBuilt": 2008,

    "FullBath": 2,

    "TotRmsAbvGrd": 8,

    "LotArea": 9000

}

result = predictor.predict(sample_house)

print("\nPrediction Result\n")

print(result)