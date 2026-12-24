from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import shutil

UPLOAD_DIR = Path(__file__).parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Local File Transfer</title>
</head>
<body style="font-family:Arial; padding:25px">
    <h1>Local File Transfer V2</h1>
    <p>Phone to Ubuntu Laptop</p>

    <input type="file" id="file">
    <br><br>
    <button onclick="upload()">Upload File</button>

    <br><br>
    <progress id="progress" value="0" max="100"
              style="width:100%"></progress>

    <p id="status">Ready</p>

    <script>
    function upload() {
        const file = document.getElementById("file").files[0];
        const status = document.getElementById("status");
        const progress = document.getElementById("progress");

        if (!file) {
            status.textContent = "Select a file first.";
            return;
        }

        const xhr = new XMLHttpRequest();
        const start = Date.now();

        xhr.open("POST", "/upload?name=" + encodeURIComponent(file.name));

        xhr.upload.onprogress = function(event) {
            if (event.lengthComputable) {
                const percent = event.loaded / event.total * 100;
                const seconds = (Date.now() - start) / 1000;
                const speed = event.loaded / Math.max(seconds, 0.001) / 1048576;

                progress.value = percent;
                status.textContent =
                    percent.toFixed(1) + "% | " +
                    speed.toFixed(2) + " MB/s";
            }
        };

        xhr.onload = function() {
            status.textContent = xhr.responseText;
        };

        xhr.onerror = function() {
            status.textContent = "Connection failed.";
        };

        xhr.send(file);
    }
    </script>
</body>
</html>
"""


class FileHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(PAGE.encode())

    def do_POST(self):
        query = parse_qs(urlparse(self.path).query)
        filename = Path(query.get("name", ["file"])[0]).name

        if filename in ("", ".", ".."):
            self.send_error(400)
            return

        destination = UPLOAD_DIR / filename
        temporary = UPLOAD_DIR / (filename + ".part")

        try:
            size = int(self.headers["Content-Length"])

            if size < 0:
                self.send_error(400)
                return

            if destination.exists():
                self.send_error(409, "File already exists")
                return

            with temporary.open("wb") as output:
                remaining = size

                while remaining > 0:
                    chunk = self.rfile.read(
                        min(1024 * 1024, remaining)
                    )

                    if not chunk:
                        raise ConnectionError("Incomplete upload")

                    output.write(chunk)
                    remaining -= len(chunk)

            temporary.rename(destination)

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Upload successful!")

        except Exception as error:
            temporary.unlink(missing_ok=True)
            self.send_error(500, str(error))


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), FileHandler)
    print("Local File Transfer V2 running on port 8000")
    server.serve_forever()
