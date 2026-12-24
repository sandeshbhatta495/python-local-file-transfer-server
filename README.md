# Python Local File Transfer Server

A lightweight, offline file transfer server built using Python that allows Android phones to transfer files to a Linux laptop over a local Wi-Fi network.

No USB data cable, internet connection, or external Python libraries are required.

## Features

- Browser-based file uploading
- Wireless file transfer over local Wi-Fi
- Real-time upload progress
- Transfer speed monitoring
- Large file streaming
- Temporary file handling
- Duplicate file protection
- Automatic cleanup of failed uploads
- Offline operation
- No external Python dependencies

## Technologies Used

- Python 3
- HTTP Server
- HTML
- JavaScript
- Local Area Networking (LAN)

## System Architecture

```text
       Android Phone
             |
             | HTTP Upload
             |
       Local Wi-Fi Network
             |
             v
     Python HTTP Server
             |
             v
      Laptop Storage
         (uploads/)
```

## Project Structure

```text
python-local-file-transfer-server/
├── nano_server.py
├── nano_server_v1.py
├── .gitignore
├── README.md
└── uploads/
```

The `uploads/` directory is automatically created when the server starts.

## Requirements

- Python 3
- Linux laptop
- Smartphone with a web browser
- Both devices connected to the same local network

## Installation

### 1. Clone the repository

```bash
git clone git@github.com:sandeshbhatta495/python-local-file-transfer-server.git
```

### 2. Enter the project directory

```bash
cd python-local-file-transfer-server
```

### 3. Check Python installation

```bash
python3 --version
```

No additional Python packages are required.

## How to Use

### Step 1: Start the server

```bash
python3 nano_server.py
```

Expected output:

```text
Local File Transfer V2 running on port 8000
```

### Step 2: Find the laptop IP address

Open another terminal and run:

```bash
hostname -I
```

Example output:

```text
192.168.1.104
```

### Step 3: Open the server on your phone

Connect your phone and laptop to the same Wi-Fi network.

Open your mobile browser and enter:

```text
http://<LAPTOP_IP>:8000
```

Example:

```text
http://192.168.1.104:8000
```

Replace the example IP address with your laptop's actual local IP address.

### Step 4: Upload a file

1. Select a file from your phone.
2. Press the **Upload File** button.
3. Monitor the upload progress and transfer speed.
4. Wait for the success message.

### Step 5: Access uploaded files

Uploaded files are saved inside the `uploads/` directory.

```bash
ls -lh uploads/
```

### Step 6: Stop the server

Press `Ctrl + C` in the terminal running the server.

## Version History

### Version 1 — Basic File Transfer

- Basic HTTP server
- Browser-based file selection
- Direct file uploading
- Local file storage

### Version 2 — Current Version

- Live upload progress
- Transfer speed monitoring
- Large file streaming
- Temporary `.part` file handling
- Automatic cleanup of failed uploads
- Duplicate file protection

## Future Improvements

- [ ] Resume interrupted transfers
- [ ] Multiple file uploads
- [ ] Drag-and-drop interface
- [ ] QR code connection
- [ ] Password authentication
- [ ] Bidirectional file transfer
- [ ] Improved user interface
- [ ] Transfer time estimation

## Security

This project is designed for trusted local networks.

- Do not expose the server to the public internet.
- Uploaded files are excluded from Git using `.gitignore`.
- The current version does not provide authentication or HTTPS encryption.
- Stop the server after completing file transfers.


## Author

**Sandesh Bhatta**

Electronics, Communication and Information Engineering Student

- GitHub: [sandeshbhatta495](https://github.com/sandeshbhatta495)
- Portfolio: [sandeshbhatta495.com.np](https://sandeshbhatta495.com.np)

## License

License information will be added in a future release.
