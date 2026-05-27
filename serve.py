import http.server
import os

os.chdir('/Users/vitoria.vaccari/Desktop/Jueguito')

handler = http.server.SimpleHTTPRequestHandler
with http.server.HTTPServer(('', 3456), handler) as srv:
    srv.serve_forever()
