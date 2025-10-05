from flask import Flask, request, jsonify
from MCQ import MCQFacade
import pandas as pd

app = Flask(__name__)


@app.route("/", methods=["POST"])
def convert_excel_to_json():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]
    question_number = int(request.form.get("number"))
    is_random = bool(request.form.get("is_random"))

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    try:
        content = MCQFacade()
        result_json = content.process_file(file, question_number, is_random)
        return result_json, 200
    except Exception as e:
        return jsonify({"error": "Failed to connect to the server"}), 500


if __name__ == "__main__":
    app.run(debug=True)
