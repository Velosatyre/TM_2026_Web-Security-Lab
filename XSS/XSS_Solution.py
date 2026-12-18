"""
La solution ici est tout d'abord d'encoder le message reçu.
Quand le navigateur web reçoit la page html, le message sera interprété comme du texte et non comme du code html ou JavaScript.
"""

import urllib,os
from http.server import BaseHTTPRequestHandler, HTTPServer


PORT = int(os.environ.get("PORT", "8080"))
HOST = os.environ.get("HOST", "0.0.0.0")

class WebServer(BaseHTTPRequestHandler):
    """
    - do_GET filtre le message reçu, les caractères spéciaux sont encodés
      pour éviter l'affichage de code HTML ou JavaScript.
    """

    def do_GET(self):
        html_page = """
        <body>
        <form>
            <label for="message">Message</label><br>
            <input type="text" id="message" name="message">
        </form>
        """

        parsed = urllib.parse.urlparse(self.path)
        query = dict(urllib.parse.parse_qsl(parsed.query))

        try:
            try:
                message = query["message"]
                # This converts < to &lt;, > to &gt;, & to &amp;, " to &quot;, ' to &#x27;
                escaped_message = html.escape(message)
                with open("message.txt", "a") as f:
                    f.write(escaped_message+"\n")
            except:
                pass
            for line in open("message.txt"):
                html += "<h1>"+line+"</h1>"
        except:

            pass

        self.send_response(200)
        self.end_headers()

        html_page += "</body>"
        self.wfile.write(html_page.encode())


Server = HTTPServer((HOST, PORT), WebServer)
Server.serve_forever()
