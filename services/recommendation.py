class RecommendationEngine:

    @staticmethod
    def generate(user_input, confidence, investment_score, risk_level):

        reasons = []

        quality = user_input["OverallQual"]

        if quality >= 8:
            reasons.append("Excellent construction quality")
        elif quality >= 6:
            reasons.append("Good construction quality")
        else:
            reasons.append("Below-average construction quality")

        year = user_input["YearBuilt"]

        if year >= 2015:
            reasons.append("Modern property")
        elif year >= 2000:
            reasons.append("Relatively modern property")
        else:
            reasons.append("Older property")

        if confidence >= 95:
            reasons.append("Very reliable AI prediction")
        elif confidence >= 85:
            reasons.append("Reliable AI prediction")
        else:
            reasons.append("Prediction confidence is moderate")

        if investment_score >= 9 and risk_level == "LOW":
            action = "BUY"

        elif investment_score >= 7:
            action = "HOLD"

        else:
            action = "AVOID"

        return {
            "action": action,
            "reason": ". ".join(reasons)
        }