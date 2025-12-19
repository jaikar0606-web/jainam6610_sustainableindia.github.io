import http.server
import socketserver
import webbrowser
import threading
import os

# Set the port
PORT = 8000

# Create handler
Handler = http.server.SimpleHTTPRequestHandler

# Change to the directory containing your HTML file
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Start server in a separate thread
def start_server():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Server running at http://localhost:{PORT}/")
        httpd.serve_forever()

# Start server in background thread
server_thread = threading.Thread(target=start_server)
server_thread.daemon = True
server_thread.start()

# Open browser
webbrowser.open(f'http://localhost:{PORT}/index.html')

# Keep the main thread alive
try:
    while True:
        pass
except KeyboardInterrupt:
    print("\nServer stopped.")
