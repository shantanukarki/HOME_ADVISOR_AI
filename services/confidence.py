import numpy as np


class ConfidenceEstimator:

    @staticmethod
    def calculate(model, input_df):

        predictions = []

        for tree in model.estimators_:
            predictions.append(tree.predict(input_df)[0])

        predictions = np.array(predictions)

        mean_prediction = np.mean(predictions)

        std_prediction = np.std(predictions)

        confidence = max(
            0,
            100 - (std_prediction / mean_prediction) * 100
        )

        confidence = min(confidence, 99.9)

        lower = np.percentile(predictions, 10)

        upper = np.percentile(predictions, 90)

        return {

            "confidence": round(confidence, 2),

            "lower_price": round(lower, 2),

            "upper_price": round(upper, 2)

        }