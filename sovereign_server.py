from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from sovereign_brain import self_correcting_agent

class SovereignAgentHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode('utf-8')) if post_data else {}
        
        goal = data.get("goal") or data.get("prompt") or "Print status OK"
        print(f"\n📩 Paperclip से नया टास्क मिला: {goal}")
        
        result_code = self_correcting_agent(goal)
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        response = {"status": "completed", "agent": "Bharat-Sovereign-Core-v1", "code": result_code}
        self.wfile.write(json.dumps(response).encode('utf-8'))

if __name__ == "__main__":
    server = HTTPServer(('0.0.0.0', 8081), SovereignAgentHandler)
    print("🚀 Bharat Sovereign AI Agent Server चालू है: http://localhost:8081")
    server.serve_forever()
