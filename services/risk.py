class RiskEngine:

    @staticmethod
    def calculate(user_input, confidence, investment_score):

        risk_score = 0

        # ----------------------------------
        # Confidence Risk
        # ----------------------------------

        if confidence < 70:
            risk_score += 3

        elif confidence < 85:
            risk_score += 2

        elif confidence < 95:
            risk_score += 1

        # ----------------------------------
        # Age Risk
        # ----------------------------------

        year = user_input["YearBuilt"]

        if year < 1970:
            risk_score += 3

        elif year < 1990:
            risk_score += 2

        elif year < 2010:
            risk_score += 1

        # ----------------------------------
        # Quality Risk
        # ----------------------------------

        quality = user_input["OverallQual"]

        if quality <= 4:
            risk_score += 3

        elif quality <= 6:
            risk_score += 2

        elif quality <= 8:
            risk_score += 1

        # ----------------------------------
        # Investment Score Adjustment
        # ----------------------------------

        if investment_score >= 9:
            risk_score -= 2

        elif investment_score >= 8:
            risk_score -= 1

        risk_score = max(0, risk_score)

        # ----------------------------------
        # Final Risk Category
        # ----------------------------------

        if risk_score <= 1:

            return {

                "level": "LOW",

                "color": "#00FF99"

            }

        elif risk_score <= 3:

            return {

                "level": "MEDIUM",

                "color": "#FFD93D"

            }

        elif risk_score <= 5:

            return {

                "level": "HIGH",

                "color": "#FF8C42"

            }

        else:

            return {

                "level": "VERY HIGH",

                "color": "#FF4D4D"

            }