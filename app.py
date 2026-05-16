from flask import Flask, send_from_directory, abort
import os
import zipfile
import shutil

app = Flask(__name__)

ZIP_FILE = "database/files.zip"
TEMP_FOLDER = "temp"

os.makedirs(TEMP_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return """
    <h2>Folder API Running</h2>

    Example:<br><br>

    /566855555
    """


@app.route("/<folder_name>")
def open_folder(folder_name):

    extract_path = os.path.join(TEMP_FOLDER, folder_name)

    # আগের extract delete
    if os.path.exists(extract_path):
        shutil.rmtree(extract_path)

    os.makedirs(extract_path, exist_ok=True)

    found = False

    # ZIP extract
    with zipfile.ZipFile(ZIP_FILE, 'r') as zip_ref:

        for file in zip_ref.namelist():

            if file.startswith(folder_name + "/"):
                found = True
                zip_ref.extract(file, TEMP_FOLDER)

    if not found:
        return abort(404, "Folder not found")

    # File list show
    files = os.listdir(extract_path)

    html = f"<h2>{folder_name}</h2><br>"

    for file in files:
        html += f'<a href="/download/{folder_name}/{file}">{file}</a><br><br>'

    return html


@app.route("/download/<folder>/<filename>")
def download_file(folder, filename):

    folder_path = os.path.join(TEMP_FOLDER, folder)

    return send_from_directory(
        folder_path,
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)