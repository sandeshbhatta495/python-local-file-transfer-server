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
    <h1>Local File Transfer</h1>
    <p>Phone to Ubuntu Laptop</p>

    <input type="file" id="file">
    <br><br>
    <button onclick="upload()">Upload File</button>
    <p id="status"></p>

    <script>
    async function upload() {
        const file = document.getElementById("file").files[0];
        const status = document.getElementById("status");

        if (!file) {
            status.textContent = "Select a file first.";
            return;
        }

        status.textContent = "Uploading...";

        try {
            const response = await fetch(
                "/upload?name=" + encodeURIComponent(file.name),
                { method: "POST", body: file }
            );

            status.textContent = await response.text();
        } catch (error) {
            status.textContent = "Transfer failed.";
        }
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

        try:
            size = int(self.headers["Content-Length"])

            if size < 0:
                self.send_error(400)
                return

            with destination.open("xb") as output:
                remaining = size

                while remaining > 0:
                    chunk = self.rfile.read(
                        min(1024 * 1024, remaining)
                    )

                    if not chunk:
                        raise ConnectionError("Incomplete upload")

                    output.write(chunk)
                    remaining -= len(chunk)

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Upload successful!")

        except FileExistsError:
            self.send_error(409, "File already exists")

        except Exception as error:
            self.send_error(500, str(error))


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), FileHandler)
    print("Server running on port 8000")
    server.serve_forever()
