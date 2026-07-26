from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent

REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

class ReportGenerator:

    @staticmethod
    def generate(result):

        filename = REPORT_DIR / (
            f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )

        doc = SimpleDocTemplate(str(filename))

        styles = getSampleStyleSheet()

        story = []

        story.append(
            Paragraph(
                "<b>HomeAdvisor AI Property Valuation Report</b>",
                styles["Title"]
            )
        )

        story.append(Spacer(1,20))

        story.append(
            Paragraph(
                f"Predicted Price : ${result['predicted_price']:,.2f}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Confidence : {result['confidence']:.2f} %",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Investment Score : {result['investment_score']}/10",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Investment Grade : {result['investment_grade']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Risk : {result['risk']['level']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Recommendation : {result['recommendation']['action']}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1,20))

        story.append(
            Paragraph(
                "<b>AI Reasons</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                f"Reason : {result['recommendation']['reason']}",
                styles["Normal"]
            )
        )


        story.append(Spacer(1,20))

        story.append(

            Paragraph(

                "<b>Top AI Factors</b>",

                styles["Heading2"]

            )

        )

        for feature,importance in result["top_features"]:

            story.append(

                Paragraph(

                    f"{feature} : {importance:.3f}",

                    styles["Normal"]

                )

            )

        doc.build(story)

        return filename