from flask import Flask, render_template, request, jsonify, send_file
from services.report_generator import ReportGenerator
from services.predictor import HousePricePredictor
from services.database import Database
from services.analytics import AnalyticsEngine
from services.chat_assistant import ChatAssistant
from services.auth import AuthService
from flask import session, redirect, url_for, flash
from services.login_required import login_required
from services.profile import ProfileService
from services.saved_properties import SavedPropertyService
from services.prediction_details import PredictionService
from services.export_service import ExportService
from services.activity import ActivityService
from services.notifications import NotificationService
from config import Config
from services.validators  import HouseValidator
from services.logger import AppLogger
from config import Config
import traceback
from services.password_validator import PasswordValidator
from services.email_validator import EmailValidator

print("***** APP.PY LOADED *****")



app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = app.config["SECRET_KEY"]

# app.secret_key = Config.SECRET_KEY

@app.after_request
def add_security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "DENY"

    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

    response.headers["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"

    return response

# ----------------------------
# Global Error Handler
# ----------------------------

@app.errorhandler(Exception)
def handle_exception(e):

    traceback.print_exc()

    AppLogger.error(traceback.format_exc())

    return jsonify({
        "success": False,
        "message": str(e)
    }), 500

# ------------------------------------------
# Initialize
# ------------------------------------------

AuthService.initialize()
Database.initialize()    

predictor = HousePricePredictor()


# ------------------------------------------
# Home
# ------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# ------------------------------------------
# Prediction Page
# ------------------------------------------

@app.route("/predict", methods=["GET", "POST"])
@login_required
def predict():

    if request.method == "POST":

        house_data = {
            
            "OverallQual": float(request.form["OverallQual"]),
            "GrLivArea": float(request.form["GrLivArea"]),
            "GarageCars": float(request.form["GarageCars"]),
            "GarageArea": float(request.form["GarageArea"]),
            "TotalBsmtSF": float(request.form["TotalBsmtSF"]),
            "YearBuilt": float(request.form["YearBuilt"]),
            "FullBath": float(request.form["FullBath"]),
            "TotRmsAbvGrd": float(request.form["TotRmsAbvGrd"]),
            "LotArea": float(request.form["LotArea"])

        }

        result = predictor.predict(house_data)

        prediction_id = Database.save(
            result,
            session["user"]["id"]
        )

        AppLogger.info(

            f"Prediction #{prediction_id} created by User {session['user']['id']}"

        )

        ActivityService.log(
            session["user"]["id"],
            f"Prediction #{prediction_id} Created"
        )

        return render_template(

            "result.html",

            prediction_id=prediction_id,

            prediction=result["predicted_price"],

            confidence=result["confidence"],

            lower_price=result["lower_price"],

            upper_price=result["upper_price"],

            investment_score=result["investment_score"],

            investment_grade=result["investment_grade"],

            risk=result["risk"],

            recommendation=result["recommendation"],

            market_analysis=result["market_analysis"],

            top_features=result["top_features"],

            similar_houses=result["similar_houses"]

        )

    return render_template("predict.html")

# ------------------------------------------
# Live Prediction API
# ------------------------------------------

@app.route("/api/predict", methods=["POST"])
@login_required
def api_predict():

    try:

        data = request.get_json()

        missing = HouseValidator.validate(data)

        if missing:

            return jsonify({

                "error": f"Missing fields: {missing}"

            }),400

        house_data = {

            "OverallQual": float(data["OverallQual"]),
            "GrLivArea": float(data["GrLivArea"]),
            "GarageCars": float(data["GarageCars"]),
            "GarageArea": float(data["GarageArea"]),
            "TotalBsmtSF": float(data["TotalBsmtSF"]),
            "LotArea": float(data["LotArea"]),
            "YearBuilt": float(data["YearBuilt"]),
            "FullBath": float(data["FullBath"]),
            "TotRmsAbvGrd": float(data["TotRmsAbvGrd"])

        }

        result = predictor.predict(house_data)

        prediction_id = Database.save(
            result,
            session["user"]["id"]
        )

        AppLogger.info(

            f"Prediction #{prediction_id} created by User {session['user']['id']}"

        )

        NotificationService.notify(

            session["user"]["id"],

            "Prediction Complete",

            f"Prediction #{prediction_id} generated successfully."

        )

        ActivityService.log(
            session["user"]["id"],
            f"Prediction #{prediction_id} Created"
        )

        result["prediction_id"] = prediction_id

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500


# ------------------------------------------
# Dashboard
# ------------------------------------------

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/dashboard")
@login_required
def dashboard_data():

    history = Database.recent(
        session["user"]["id"]
    )

    if not history:

        return jsonify({

            "total_predictions": 0,
            "average_price": 0,
            "average_confidence": 0,
            "average_investment": 0,
            "highest_price": 0,
            "lowest_price": 0

        })

    total = len(history)

    avg_price = sum(
        p["predicted_price"]
        for p in history
    ) / total

    avg_confidence = sum(
        p["confidence"]
        for p in history
    ) / total

    avg_investment = sum(
        p["investment_score"]
        for p in history
    ) / total

    highest = max(
        p["predicted_price"]
        for p in history
    )

    lowest = min(
        p["predicted_price"]
        for p in history
    )

    return jsonify({

        "total_predictions": total,

        "average_price": round(avg_price),

        "average_confidence": round(avg_confidence,1),

        "average_investment": round(avg_investment,1),

        "highest_price": highest,

        "lowest_price": lowest

    })



# ------------------------------------------
# About
# ------------------------------------------

@app.route("/about")
def about():
    return render_template("about.html")


# ------------------------------------------
# Prediction History API
# ------------------------------------------

@app.route("/api/history")
@login_required
def prediction_history():

    return jsonify(
        Database.recent(
            session["user"]["id"]
        )
    )

# ------------------------------------------
# Dashboard APIs
# ------------------------------------------

@app.route("/api/v1/dashboard")
def dashboard_api():

    return jsonify(
        AnalyticsEngine.dashboard_summary()
    )


@app.route("/api/v1/price-history")
def price_history_api():

    return jsonify(
        AnalyticsEngine.price_history()
    )


@app.route("/api/v1/confidence")
def confidence_api():

    return jsonify(

        AnalyticsEngine.confidence_distribution()

    )

@app.route("/report", methods=["POST"])
@login_required
def report():

    try:

        house_data = {

            "OverallQual": float(request.form["OverallQual"]),
            "GrLivArea": float(request.form["GrLivArea"]),
            "GarageCars": float(request.form["GarageCars"]),
            "GarageArea": float(request.form["GarageArea"]),
            "TotalBsmtSF": float(request.form["TotalBsmtSF"]),
            "YearBuilt": float(request.form["YearBuilt"]),
            "FullBath": float(request.form["FullBath"]),
            "TotRmsAbvGrd": float(request.form["TotRmsAbvGrd"]),
            "LotArea": float(request.form["LotArea"])

        }

        result = predictor.predict(house_data)

        pdf = ReportGenerator.generate(result)

        NotificationService.notify(

            session["user"]["id"],

            "PDF Report",

            "Your AI report has been generated."

        )

        ActivityService.log(

            session["user"]["id"],

            "PDF Report Generated"

        )

        return send_file(

            pdf,

            as_attachment=True

        )

    except Exception as e:

        return str(e)
    
@app.route("/api/what-if", methods=["POST"])
@login_required
def what_if():

    try:
        payload = request.get_json()

        original = payload["original"]
        modified = payload["modified"]

        original_result = predictor.predict(original)
        modified_result = predictor.predict(modified)

        difference = (
            modified_result["predicted_price"]
            - original_result["predicted_price"]
        )

        percentage = (
            difference
            / original_result["predicted_price"]
        ) * 100

        return jsonify({
            "original": original_result,
            "modified": modified_result,
            "difference": difference,
            "percentage": percentage
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
@app.route("/api/chat", methods=["POST"])
@login_required
def chat():

    try:

        data = request.get_json()

        question = data["question"]

        prediction = data.get("prediction")

        if prediction is None:

            return jsonify({

                "answer": "Please predict a house first before asking questions."

            })

        answer = ChatAssistant.answer(
            question,
            prediction
        )

        AppLogger.info(

            f"AI Chat used by User {session['user']['id']}"

        )

        ActivityService.log(
            session["user"]["id"],
            "AI Chat Used"
        )


        return jsonify({

            "answer": answer

        })

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500

# ------------------------------------------
# Register
# ------------------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    print("Entered register route")

    if request.method == "POST":

        print("POST request received")

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        print("Name:", name)
        print("Email:", email)

        if not EmailValidator.validate(email):
            print("Email validation FAILED")
            flash("Invalid email address.")
            return redirect(url_for("register"))

        print("Email validation PASSED")

        error = PasswordValidator.validate(password)

        if error:
            print("Password validation FAILED:", error)
            flash(error)
            return redirect(url_for("register"))

        print("Password validation PASSED")

        success = AuthService.register(name, email, password)

        print("AuthService.register returned:", success)

        if success:
            print("Registration SUCCESS")
            return redirect(url_for("login"))

        print("Registration FAILED")
        flash("Email already exists.")
        return redirect(url_for("register"))

    return render_template("register.html")


# ------------------------------------------
# Login
# ------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = AuthService.login(
            email,
            password
        )

        if user:

            session["user"] = user
            
            session.permanent = True

            session.modified = True

            AppLogger.info(

                f"{user['email']} logged in"

            )

            ActivityService.log(
                user["id"],
                "User Logged In"
            )

            NotificationService.notify(

                user["id"],

                "Login Successful",

                "Welcome back to HomeAdvisor AI."

            )

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

        return redirect(url_for("login"))

    return render_template("login.html")


# ------------------------------------------
# Logout
# ------------------------------------------

@app.route("/logout")
def logout():

    ActivityService.log(
        session["user"]["id"],
        "User Logged Out"
    )

    session.clear()

    session.modified = True

    return redirect(url_for("home"))

# PROFILE

@app.route("/api/profile")
@login_required
def profile():

    return jsonify(

        ProfileService.get_profile(

            session["user"]["id"]

        )

    )

#SAVE PROPERTY
@app.route("/api/save-property/<int:prediction_id>", methods=["POST"])
@login_required
def save_property(prediction_id):

    SavedPropertyService.save(
        session["user"]["id"],
        prediction_id
    )

    return jsonify({
        "success": True
    })


#GET SAVED PROPERTIES
@app.route("/api/saved-properties")
@login_required
def saved_properties():

    return jsonify(

        SavedPropertyService.all(

            session["user"]["id"]

        )

    )

#DELETE SAVED PROPERTY
@app.route("/api/delete-saved/<int:saved_id>", methods=["DELETE"])
@login_required
def delete_saved(saved_id):

    SavedPropertyService.delete(saved_id)

    return jsonify({

        "success": True

    })

#API
@app.route("/api/prediction/<int:prediction_id>")
@login_required
def prediction_details(prediction_id):

    prediction = PredictionService.get(

        prediction_id,

        session["user"]["id"]

    )

    if prediction is None:

        return jsonify({

            "error":"Prediction not found"

        }),404

    return jsonify(prediction)



@app.route("/api/export/json")
@login_required
def export_json():

    AppLogger.info(

        f"JSON exported by User {session['user']['id']}"

    )

    NotificationService.notify(

        session["user"]["id"],

        "JSON Export",

        "Your prediction history has been exported."

    )
 
    ActivityService.log(
        session["user"]["id"],
        "Exported JSON"
    )
    return jsonify(

        ExportService.get_predictions(

            session["user"]["id"]

        )

    )

#CSV ROUTE
@app.route("/api/export/csv")
@login_required
def export_csv():

    AppLogger.info(

        f"CSV exported by User {session['user']['id']}"

    )

    file = ExportService.export_csv(
        session["user"]["id"]
    )

    NotificationService.notify(

        session["user"]["id"],

        "CSV Export",

        "Your prediction history has been exported."

    )

    ActivityService.log(
        session["user"]["id"],
        "Exported CSV"
    )

    return send_file(
        file,
        as_attachment=True,
        download_name="predictions.csv"
    )


@app.route("/api/activity")
@login_required
def activity():

    return jsonify(

        ActivityService.history(

            session["user"]["id"]

        )

    )


@app.route("/api/notifications")
@login_required
def notifications():

    return jsonify(

        NotificationService.all(

            session["user"]["id"]

        )

    )


# ------------------------------------------
# Run
# ------------------------------------------

if __name__ == "__main__":

    app.run(

        debug=True,

        port=5001

    )