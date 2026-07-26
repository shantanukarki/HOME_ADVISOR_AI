class ChatAssistant:
    """
    HomeAdvisor AI Chat Assistant

    Provides rule-based answers using the prediction output.
    """

    @staticmethod
    def answer(question, prediction):
        question = question.lower().strip()

        # -----------------------------
        # PRICE
        # -----------------------------
        if any(word in question for word in ["price", "cost", "value"]):

            if "why" in question or "high" in question or "low" in question:

                return ChatAssistant.explain_price(prediction)

            if "range" in question or "estimate" in question:

                return (
                    f"The estimated price range is "
                    f"${prediction['lower_price']:,.2f} "
                    f"to ${prediction['upper_price']:,.2f}. "
                    "This range represents the uncertainty around the prediction."
                )

            return (
                f"The predicted property price is "
                f"${prediction['predicted_price']:,.2f}."
            )

        # -----------------------------
        # CONFIDENCE
        # -----------------------------
        if any(word in question for word in ["confidence", "trust", "accurate", "accuracy"]):

            return ChatAssistant.explain_confidence(prediction)

        # -----------------------------
        # INVESTMENT
        # -----------------------------
        if any(word in question for word in ["investment", "invest", "buy"]):

            return ChatAssistant.explain_investment(prediction)

        # -----------------------------
        # INVESTMENT GRADE
        # -----------------------------
        if "grade" in question:

            return ChatAssistant.explain_grade(prediction)

        # -----------------------------
        # RISK
        # -----------------------------
        if "risk" in question:

            return ChatAssistant.explain_risk(prediction)

        # -----------------------------
        # MARKET ANALYSIS
        # -----------------------------
        if any(word in question for word in ["market", "average", "overpriced", "underpriced"]):

            return ChatAssistant.explain_market(prediction)

        # -----------------------------
        # RECOMMENDATION
        # -----------------------------
        if any(word in question for word in ["recommend", "recommendation", "should", "sell"]):

            return ChatAssistant.explain_recommendation(prediction)

        # -----------------------------
        # FEATURE IMPORTANCE
        # -----------------------------
        if any(word in question for word in ["feature", "important", "factor", "affected", "influence"]):

            return ChatAssistant.explain_features(prediction)

        # -----------------------------
        # SIMILAR HOUSES
        # -----------------------------
        if "similar" in question:

            return ChatAssistant.explain_similar(prediction)

        # -----------------------------
        # IMPROVE VALUE
        # -----------------------------
        if any(word in question for word in ["improve", "increase", "renovate", "upgrade"]):

            return (
                "You can potentially increase the property's value by improving "
                "overall construction quality, increasing living area, finishing "
                "the basement, renovating bathrooms and kitchen, or expanding "
                "garage capacity where practical."
            )

        # -----------------------------
        # SUMMARY
        # -----------------------------
        if any(word in question for word in ["summary", "summarize", "overview", "explain"]):

            return ChatAssistant.summary(prediction)

        # -----------------------------
        # GREETINGS
        # -----------------------------
        if any(word in question for word in ["hello", "hi", "hey"]):

            return (
                "Hello! I'm HomeAdvisor AI. Ask me anything about this property's "
                "price prediction, investment potential, market analysis, risk, "
                "or recommendations."
            )

        # -----------------------------
        # DEFAULT
        # -----------------------------
        return (
            "I can help explain:\n\n"
            "• Predicted Price\n"
            "• Confidence Score\n"
            "• Investment Score\n"
            "• Investment Grade\n"
            "• Market Analysis\n"
            "• Risk Level\n"
            "• Recommendation\n"
            "• Top Features\n"
            "• Similar Houses\n"
            "• Ways to Improve Property Value\n\n"
            "Try asking:\n"
            "- Why is the price high?\n"
            "- Can I trust this prediction?\n"
            "- Is this a good investment?\n"
            "- Explain the market analysis.\n"
            "- Which features affected the prediction?\n"
            "- How can I increase the property's value?"
        )

    # ==========================================================
    # Helper Functions
    # ==========================================================

    @staticmethod
    def explain_price(prediction):

        features = prediction.get("top_features", [])

        if features:

            names = ", ".join(feature[0] for feature in features[:3])

            return (
                f"The predicted price is mainly influenced by {names}. "
                "These features had the greatest impact on the machine learning model."
            )

        return (
            "The model evaluates multiple property characteristics before "
            "estimating the house price."
        )

    @staticmethod
    def explain_confidence(prediction):

        confidence = prediction["confidence"]

        if confidence >= 90:
            level = "very high"

        elif confidence >= 75:
            level = "high"

        elif confidence >= 60:
            level = "moderate"

        else:
            level = "limited"

        return (
            f"The model has {confidence:.1f}% confidence in this prediction. "
            f"This represents {level} confidence based on similar properties "
            "seen during model training."
        )

    @staticmethod
    def explain_investment(prediction):

        return (
            f"This property has an investment score of "
            f"{prediction['investment_score']}/10, "
            f"an investment grade of {prediction['investment_grade']}, "
            f"and a {prediction['risk']['level']} risk level. "
            f"The overall recommendation is "
            f"{prediction['recommendation']['action']}."
        )

    @staticmethod
    def explain_grade(prediction):

        grade = prediction["investment_grade"]

        meanings = {
            "A": "Excellent investment opportunity.",
            "B": "Very good investment with minor risks.",
            "C": "Average investment opportunity.",
            "D": "Below-average investment.",
            "E": "High-risk investment."
        }

        return (
            f"This property received Investment Grade {grade}. "
            f"{meanings.get(grade,'Investment grade unavailable.')}"
        )

    @staticmethod
    def explain_risk(prediction):

        return (
            f"The investment risk is {prediction['risk']['level']}. "
            f"{prediction['risk'].get('message','')}"
        )

    @staticmethod
    def explain_market(prediction):

        market = prediction.get("market_analysis", {})

        return (
            f"{market.get('message','Market analysis unavailable.')}\n\n"
            f"Market Average: ${market.get('market_average',0):,.2f}\n"
            f"Difference: ${market.get('difference',0):,.2f}"
        )

    @staticmethod
    def explain_recommendation(prediction):

        recommendation = prediction["recommendation"]

        return (
            f"Recommendation: {recommendation['action']}.\n\n"
            f"Reason: {recommendation['reason']}"
        )

    @staticmethod
    def explain_features(prediction):

        features = prediction.get("top_features", [])

        if not features:
            return "Feature importance information is unavailable."

        text = "The most influential features are:\n\n"

        for i, feature in enumerate(features[:5], start=1):

            text += f"{i}. {feature[0]}\n"

        return text

    @staticmethod
    def explain_similar(prediction):

        houses = prediction.get("similar_houses", [])

        if not houses:
            return "No similar houses were found."

        return (
            f"I found {len(houses)} similar properties. "
            "They were used as reference points while evaluating this property's value."
        )

    @staticmethod
    def summary(prediction):

        return (
            f"Prediction Summary\n\n"
            f"Price: ${prediction['predicted_price']:,.2f}\n"
            f"Confidence: {prediction['confidence']:.1f}%\n"
            f"Investment Score: {prediction['investment_score']}/10\n"
            f"Investment Grade: {prediction['investment_grade']}\n"
            f"Risk Level: {prediction['risk']['level']}\n"
            f"Recommendation: {prediction['recommendation']['action']}"
        )