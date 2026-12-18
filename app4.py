from flask import Flask, render_template
import pandas as pd
import json

# Initialize the Flask application
app = Flask(__name__)


@app.route("/new-york")
def show_new_york():

    # Read the JSON file
    with open("ac_usa_companies.json", "r") as file:
        json_data = json.load(file)

    # Convert JSON into a DataFrame
    df = pd.DataFrame(json_data)

    # Filter companies located in New York City
    df_ny = df[df["city"] == "New York"]

    # Convert records into dictionaries for HTML rendering
    companies = df_ny.to_dict(orient="records")

    # Send the results to the HTML template
    return render_template(
        "new_york.html",
        records=companies
    )


if __name__ == "__main__":
    app.run(debug=False)