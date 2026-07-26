class MarketAnalyzer:

    @staticmethod
    def analyze(predicted_price, similar_houses):

        if not similar_houses:
            return {
                "market_average": predicted_price,
                "difference": 0,
                "percentage": 0,
                "status": "UNKNOWN",
                "color": "#888888",
                "message": "No market comparison available."
            }

        market_average = sum(
            house["price"] for house in similar_houses
        ) / len(similar_houses)

        difference = predicted_price - market_average
        percentage = (difference / market_average) * 100

        if percentage <= -5:
            status = "UNDERPRICED"
            color = "#00C853"
            message = (
                "Excellent buying opportunity. "
                "The property appears undervalued."
            )

        elif percentage >= 5:
            status = "OVERPRICED"
            color = "#D50000"
            message = (
                "The asking value is above the local market average."
            )

        else:
            status = "FAIRLY PRICED"
            color = "#FFC107"
            message = (
                "The property is close to the current market average."
            )

        return {

            "market_average": round(market_average, 2),

            "difference": round(difference, 2),

            "percentage": round(percentage, 2),

            "status": status,

            "color": color,
            
            "message": message

        }