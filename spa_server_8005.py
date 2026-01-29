#!/usr/bin/env python3
import http.server
import socketserver
import os
from urllib.parse import unquote

PORT = 8005

class SPAHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP request handler with SPA routing support"""

    def do_GET(self):
        # Decode URL
        path = unquote(self.path)

        # Remove query string
        if '?' in path:
            path = path.split('?')[0]

        # Check if file exists
        full_path = self.translate_path(path)

        # If path is a file and exists, serve it
        if os.path.isfile(full_path):
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

        # If path is a directory with index-pam.html, serve it
        if os.path.isdir(full_path):
            index_path = os.path.join(full_path, 'index-pam.html')
            if os.path.isfile(index_path):
                return http.server.SimpleHTTPRequestHandler.do_GET(self)

        # For all other routes (SPA routes), serve index-pam.html
        # but only if it's not an asset request
        if not path.startswith('/assets/'):
            self.path = '/index-pam.html'
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

        # If it's an asset that doesn't exist, return 404
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        http.server.SimpleHTTPRequestHandler.end_headers(self)

with socketserver.TCPServer(("", PORT), SPAHTTPRequestHandler) as httpd:
    print(f"Serving at http://localhost:{PORT}")
    print("Press Ctrl+C to stop")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
