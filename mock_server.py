#!/usr/bin/env python3
"""
Mock Red Pitaya backend server for testing the MultiChannel Analyzer UI
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
from socketserver import ThreadingMixIn
import json
import threading
import time
import numpy as np

class ThreadedHTTPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True

class MockRedPitayaHandler(BaseHTTPRequestHandler):
    # Shared state
    histogram_data = np.random.randint(0, 100, 16384).tolist()
    app_running = False
    
    def do_GET(self):
        """Handle GET requests"""
        print(f"GET request: {self.path}")
        
        # Start application
        if '/bazaar' in self.path and 'start=multichannelanalyser' in self.path:
            self.app_running = True
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = json.dumps({'status': 'OK'})
            self.wfile.write(response.encode())
        
        # Stop application
        elif '/bazaar' in self.path and 'stop=multichannelanalyser' in self.path:
            self.app_running = False
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = json.dumps({'status': 'OK'})
            self.wfile.write(response.encode())
        
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        """Handle POST requests for WebSocket upgrade"""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        print(f"POST request: {self.path}")
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        response = json.dumps({'status': 'OK'})
        self.wfile.write(response.encode())
    
    def log_message(self, format, *args):
        """Suppress default logging"""
        pass

def start_mock_server(port=9000):
    """Start the mock server"""
    server = ThreadedHTTPServer(('localhost', port), MockRedPitayaHandler)
    print(f"Mock Red Pitaya server running on http://localhost:{port}")
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server

if __name__ == '__main__':
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 9000
    server = start_mock_server(port)
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down mock server...")
        server.shutdown()
