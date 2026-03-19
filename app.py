from flask import Flask, jsonify
import os
from bs4 import BeautifulSoup

app = Flask(__name__)

HTML_FOLDER = "html_files"

@app.route("/")
def get_metadata():
    result = []

    # 👉 folder-ல இருக்கும் files loop
    for file in os.listdir(HTML_FOLDER):

        # 👉 only html files
        if file.endswith(".html"):

            path = os.path.join(HTML_FOLDER, file)

            # 👉 file open
            with open(path, "r", encoding="utf-8") as f:
                soup = BeautifulSoup(f, "html.parser")

                # 👉 title extract
                title = soup.title.string if soup.title else "No Title"

                # 👉 result store
                result.append({
                    "file_name": file,
                    "title": title
                })

    # 👉 output return
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)