"""
Ce type de vulnérabilité n'est pas traité dans le TM.
Ce serveur n'est qu'un bonus qui, pour manque de temps, n'a pas été intégré dans le TM.

Ce serveur donne la possibilité d'afficher du texte de la même manière que les sites
comme X(Twitter). 
La subtilité est que le texte n'est pas contrôler.
Une page html affiche le texte comme un paragraphe. 
Cela signifie qu'il est possible d'ajouter du code html ou JavaScript et il sera affiché sur le site.

Cette vulnérabilité s'appelle le Cross-Site Scripting (XSS).
"""

import urllib,os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "8080"))
HOST = os.environ.get("HOST", "0.0.0.0")

class WebServer(BaseHTTPRequestHandler):
    """
    - do_GET affiche sur la page web le message reçu.
    """

    def do_GET(self):
        html = """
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
                with open("message.txt", "a") as f:
                    f.write(message+"\n")
            except:
                pass
            for line in open("message.txt"):
                html += "<h1>"+line+"</h1>"

        except:

            pass

        self.send_response(200)
        self.end_headers()

        html += "</body>"
        self.wfile.write(html.encode())


Server = HTTPServer((HOST, PORT), WebServer)
Server.serve_forever()