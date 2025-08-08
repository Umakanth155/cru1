from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/")
def get_live_scores():
    url = "https://www.cricbuzz.com/cricket-match/live-scores"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception as e:
        return jsonify({"error": str(e)})

    soup = BeautifulSoup(response.text, "html.parser")
    matches = soup.find_all('div', class_="cb-lv-main")

    results = []
    for match in matches:
        # Tour name
        tour_tag = match.find('h2', class_="cb-lv-grn-strip")
        tour = tour_tag.text.strip() if tour_tag else "N/A"

        # Teams
        teams = match.find_all('h3', class_="cb-lv-scr-mtch-hdr")
        teams_list = [t.text.strip().rstrip(',') for t in teams]  # Remove trailing comma

        # Score
        score_tag = match.find('div', class_="cb-scr-wll-chvrn")
        score = score_tag.text.strip() if score_tag else "N/A"

        # Append in desired order
        results.append({
            "tour": tour,
            "teams": teams_list,
            "score": score
        })

    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
