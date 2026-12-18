import pandas as pd
import json
from pathlib import Path
from flask import Flask, render_template, request, jsonify

# ============================================================
# QUESTION 5: FLASK API FOR CRUNCHBASE COMPANIES
# ============================================================

# Initialize Flask application
app = Flask(__name__)

# Read the original Crunchbase dataset
# Locate the CSV file in the current working directory
csv_file = Path.cwd() / "crunchbase_odm_orgs.csv"

# Read the dataset
df = pd.read_csv(csv_file)

# Remove records with missing company names
df = df.dropna(subset=["name"]).copy()


# ============================================================
# FUNCTION: SEARCH COMPANIES BY CITY
# ============================================================

def find_companies(city):

    # Filter companies by city (case-insensitive)
    matching_companies = df[
        df["city"].fillna("").str.casefold() == city.casefold()
    ]

    # Convert matching records into JSON-compatible objects
    companies = json.loads(
        matching_companies.to_json(orient="records")
    )

    return companies


# ============================================================
# ROUTE 1: WEBPAGE WITH CITY SEARCH FORM
# ============================================================

@app.route("/", methods=["GET", "POST"])
def search_companies():

    city = ""
    companies = None

    if request.method == "POST":

        # Get the city entered by the user
        city = request.form.get("city", "").strip()

        if city:
            companies = find_companies(city)

    # Display the webpage and search results
    return render_template(
        "search.html",
        city=city,
        companies=companies
    )


# ============================================================
# ROUTE 2: JSON API
# ============================================================

@app.route("/api/companies", methods=["GET"])
def companies_api():

    # Get the city from the URL
    city = request.args.get("city", "").strip()

    if not city:
        return jsonify({
            "error": "Please provide a city parameter."
        }), 400

    # Find matching companies
    companies = find_companies(city)

    # Return results as JSON
    return jsonify({
        "city": city,
        "count": len(companies),
        "companies": companies
    })


# ============================================================
# START FLASK APPLICATION
# ============================================================

if __name__ == "__main__":
#    app.run(debug=False)
    app.run(host="0.0.0.0", port=5011)