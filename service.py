from http.server import BaseHTTPRequestHandler, HTTPServer
import json
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  data=json.dumps({"project":'gcp-batch-matcher',"status":"healthy","workflow":'rank candidates to needs using transparent feature overlap for cloud batch report transformation.'}).encode(); self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(data)
HTTPServer(("0.0.0.0",8080),Handler).serve_forever()
