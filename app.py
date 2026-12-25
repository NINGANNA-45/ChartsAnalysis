from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("data/district wise rainfall normal.csv")

months = [
    "JAN","FEB","MAR","APR","MAY","JUN",
    "JUL","AUG","SEP","OCT","NOV","DEC"
]

@app.route("/")
def dashboard():

    states = sorted(df["STATE_UT_NAME"].unique())

    selected_state = request.args.get(
        "state",
        states[0]
    )

    state_df = df[
        df["STATE_UT_NAME"] == selected_state
    ]

    # Monthly rainfall for selected state
    month_values = [
        state_df[m].mean()
        for m in months
    ]

    # Top districts
    top_districts = (
        state_df
        .sort_values("ANNUAL", ascending=False)
        .head(10)
    )

    district_labels = (
        top_districts["DISTRICT"]
        .tolist()
    )

    district_values = (
        top_districts["ANNUAL"]
        .tolist()
    )

    # State summary
    annual_avg = round(
        state_df["ANNUAL"].mean(),
        2
    )

    district_count = len(state_df)

    wettest_district = (
        top_districts.iloc[0]["DISTRICT"]
    )

    return render_template(
        "index.html",

        states=states,
        selected_state=selected_state,

        month_labels=months,
        month_values=month_values,

        district_labels=district_labels,
        district_values=district_values,

        annual_avg=annual_avg,
        district_count=district_count,
        wettest_district=wettest_district
    )

if __name__ == "__main__":
    app.run(debug=True)