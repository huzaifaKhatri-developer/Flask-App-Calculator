from flask import Flask, render_template, request, url_for
import numexpr as ne

app = Flask(__name__)

@app.route("/", methods=["POST", "GET"])
def home():
    expression = ""

    if request.method == "POST":
        expression = request.form.get("expression", "")

        if "calculate" in request.form:
            try:
                expression = str(ne.evaluate(expression))
            except:
                expression = "Error"

        elif "clear" in request.form:
            expression = ""

        elif "button" in request.form:
            value = request.form.get("button")
            if value.isdigit():
                if expression == "0":
                    expression = value
                elif (len(expression) >= 2 and expression[-1] == "0" and expression[-2] in "+-*/"):
                    expression = expression[:-1] + value
                else:
                    expression+=value
            else:
                expression+=value
            
    
    return render_template("calculator.html", expression=expression)

if __name__ == "__main__":
    app.run(debug=True)