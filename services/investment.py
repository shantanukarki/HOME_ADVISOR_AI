class InvestmentEngine:

    @staticmethod
    def calculate(user_input, confidence):

        score = 0

        # -----------------------------
        # Confidence (40%)
        # -----------------------------

        score += (confidence / 100) * 4

        # -----------------------------
        # Overall Quality (25%)
        # -----------------------------

        quality = user_input["OverallQual"]

        score += (quality / 10) * 2.5

        # -----------------------------
        # Living Area (15%)
        # -----------------------------

        area = user_input["GrLivArea"]

        score += min(area / 3000, 1) * 1.5

        # -----------------------------
        # Year Built (10%)
        # -----------------------------

        year = user_input["YearBuilt"]

        year_score = max(0, min((year - 1950) / 75, 1))

        score += year_score

        # -----------------------------
        # Garage (5%)
        # -----------------------------

        garage = user_input["GarageCars"]

        score += min(garage / 3, 1) * .5

        # -----------------------------
        # Basement (5%)
        # -----------------------------

        basement = user_input["TotalBsmtSF"]

        score += min(basement / 1500, 1) * .5

        score = round(score,2)

        if score >= 9:

            grade="A+"

        elif score >=8:

            grade="A"

        elif score >=7:

            grade="B"

        elif score >=6:

            grade="C"

        else:

            grade="D"

        return {

            "score":score,

            "grade":grade

        }