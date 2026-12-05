# from flask import Flask, render_template, request
# application = Flask(__name__)


# def sgpa_to_percentage(sgpa):
#     return (sgpa - 0.75) * 10


# @application.route("/", methods=["GET", "POST"])
# def home():
#     percentage = None
#     if request.method == "POST":
#         try:
#             sgpa = float(request.form.get("sgpa", "0"))
#             percentage = round(sgpa_to_percentage(sgpa), 4)
#         except ValueError:
#             percentage = "Invalid input"
#     return render_template("index.html", total_percentage=percentage)

# if __name__ == "__main__":
#     application.run(debug=True)


from flask import Flask, render_template, request

application = Flask(__name__)


# SGPA to Percentage Conversion
def sgpa_to_percentage(sgpa):
    return (sgpa - 0.75) * 10


# Home Page
@application.route("/", methods=["GET", "POST"])
def home():

    percentage = None
    sgpa = ""

    if request.method == "POST":

        sgpa = request.form.get("sgpa", "").strip()

        try:
            sgpa_value = float(sgpa)

            # Validate SGPA
            if not 0 <= sgpa_value <= 10:
                percentage = "Invalid input"

            else:
                percentage = round(sgpa_to_percentage(sgpa_value), 4)

        except ValueError:
            percentage = "Invalid input"

    return render_template("index.html",percentage=percentage ,sgpa=sgpa)


# Run Flask Application
if __name__ == "__main__":
    application.run(debug=True)

    