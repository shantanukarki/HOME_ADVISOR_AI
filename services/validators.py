class HouseValidator:

    REQUIRED_FIELDS = [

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

    @staticmethod
    def validate(data):

        missing = [

            field

            for field in HouseValidator.REQUIRED_FIELDS

            if field not in data

        ]

        return missing