from flask import Flask, render_template, request, send_file
import os
import zipfile

app = Flask(__name__)
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)


# -------- Placeholder mashup pipeline --------
def create_dummy_result(singer, n, duration):
    # Replace with real implementation using yt_dlp / pydub etc.
    result_path = os.path.join(OUTPUT_DIR, "mashup.mp3")
    with open(result_path, "w") as f:
        f.write(f"Fake mashup for {singer}, videos={n}, duration={duration}")
    return result_path


def zip_result(file_path):
    zip_path = os.path.join(OUTPUT_DIR, "result.zip")
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(file_path, arcname=os.path.basename(file_path))
    return zip_path
# ---------------------------------------------


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        singer = request.form.get("singer")
        n = request.form.get("videos")
        duration = request.form.get("duration")
        email = request.form.get("email")

        if not singer or not n or not duration or not email:
            return "Missing input.", 400

        try:
            n = int(n)
            duration = int(duration)
        except ValueError:
            return "Videos and duration must be integers.", 400

        try:
            result = create_dummy_result(singer, n, duration)
            zip_path = zip_result(result)
            return send_file(zip_path, as_attachment=True)
        except Exception as e:
            return str(e), 500

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)