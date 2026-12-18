"""
La solution ici est tout d'abord d'encoder le message reçu.
Quand le navigateur web reçoit la page html, le message sera interprété comme du texte et non comme du code html ou JavaScript.
"""

import socket,urllib,html,webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

def IP():
# Source - https://stackoverflow.com/a/166589
# Posted by UnkwnTech, modified by community. See post 'Timeline' for change history
# Retrieved 2026-08-17, License - CC BY-SA 3.0
    """
    Retourne l'adresse IP locale de la machine.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    IP = s.getsockname()[0]
    s.close()
    return IP

PORT =  8080
HOST = IP()
print("adresse du serveur: " + HOST + ":" + str(PORT))

class WebServer(BaseHTTPRequestHandler):
    """
    - do_GET filtre le message reçu, les caractères spéciaux sont encodés
      pour éviter l'affichage de code HTML ou JavaScript.
    """

    def do_GET(self):
        html_page = """<!doctype html>
        <html lang="en">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Community board | XSS lab</title>
            <style>
                :root{font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#20213c;background:#f4f3fa}
                *{box-sizing:border-box}
                body{min-height:100vh;margin:0;background:radial-gradient(ellipse at 12% 0,#eae5ff 0,transparent 36%),#f7f6fb}
                header{padding:18px max(24px,calc((100vw - 1060px)/2));border-bottom:1px solid #e8e5f0;background:#fff}
                .brand{display:flex;align-items:center;gap:11px;color:#292746;font-size:15px;font-weight:800;letter-spacing:.03em}
                .brand-mark{width:34px;height:34px;display:grid;place-items:center;border-radius:11px;background:#7055d9;color:#fff;font-size:17px}
                .tag{margin-left:auto;padding:6px 10px;border-radius:99px;background:#e6f5eb;color:#287348;font-size:11px;letter-spacing:.08em;text-transform:uppercase}
                main{width:min(1060px,100%);margin:0 auto;padding:48px 24px}
                .layout{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:22px;align-items:start}
                .panel{border:1px solid #e8e5f0;border-radius:18px;background:#fff;box-shadow:0 12px 36px #302b4d0d}
                .feed{padding:26px}
                .eyebrow{margin:0 0 8px;color:#7966bb;font-size:12px;font-weight:750;letter-spacing:.13em;text-transform:uppercase}
                h1{margin:0;color:#24233d;font-size:32px;letter-spacing:-.04em}
                .subtitle{margin:9px 0 24px;color:#77768c;line-height:1.6}
                form{padding:18px;border:1px solid #ebe8f3;border-radius:14px;background:#faf9fd}
                label{display:block;margin-bottom:10px;color:#3e3d59;font-size:13px;font-weight:700}
                .compose{display:flex;gap:10px}
                input{min-width:0;flex:1;padding:12px 13px;border:1px solid #dedbea;border-radius:10px;background:#fff;color:#24233d;font:inherit;outline:none}
                input:focus{border-color:#8069e0;box-shadow:0 0 0 4px #7055d91a}
                button{padding:12px 17px;border:0;border-radius:10px;background:#7055d9;color:#fff;font:inherit;font-weight:700;cursor:pointer;transition:background .15s,transform .15s}
                button:hover{background:#5b42c2;transform:translateY(-1px)}
                .hint{display:block;margin-top:10px;color:#858399;font-size:12px;line-height:1.5}
                .post{margin-top:18px;padding:20px;border:1px solid #ebe8f3;border-radius:14px;background:#fff}
                .post-head{display:flex;align-items:center;gap:11px;margin-bottom:14px}
                .avatar{width:38px;height:38px;display:grid;place-items:center;border-radius:50%;background:#eeeafd;color:#7055d9;font-size:14px;font-weight:800}
                .author{color:#34334f;font-size:13px;font-weight:750}
                .time{display:block;margin-top:3px;color:#9290a3;font-size:11px}
                .post-content{margin:0;color:#3d3c54;font-size:15px;line-height:1.7;overflow-wrap:anywhere}
                .empty{margin-top:18px;padding:24px;border:1px dashed #d9d4e8;border-radius:14px;color:#77768c;font-size:14px;line-height:1.6;text-align:center}
                aside{padding:22px}
                h2{margin:0;color:#302f4b;font-size:15px}
                .aside-copy{margin:10px 0 0;color:#77768c;font-size:13px;line-height:1.65}
                .notice{margin-top:18px;padding:12px;border:1px solid #d1ead9;border-radius:11px;background:#f0faf3;color:#306746;font-size:12px;line-height:1.55}
                @media(max-width:760px){header{padding:16px 18px}main{padding:28px 18px}.layout{grid-template-columns:1fr}}
                @media(max-width:480px){.feed{padding:20px}h1{font-size:27px}.compose{flex-direction:column}button{width:100%}}
            </style>
        </head>
        <body>
            <header><div class="brand"><span class="brand-mark" aria-hidden="true">C</span> COMMUNITY BOARD <span class="tag">Protected XSS lab</span></div></header>
            <main>
                <div class="layout">
                    <section class="panel feed">
                        <p class="eyebrow">The conversation</p>
                        <h1>Community notes</h1>
                        <p class="subtitle">Write a short message and preview how it appears on the board.</p>
                        <form method="get" action="/">
                            <label for="message">Write a post</label>
                            <div class="compose">
                                <input type="text" id="message" name="message" placeholder="What's on your mind?">
                                <button type="submit">Preview post</button>
                            </div>
                            <span class="hint">This demo previews one message for the current request; posts are not saved or shared.</span>
                        </form>
        """

        parsed = urllib.parse.urlparse(self.path)
        query = dict(urllib.parse.parse_qsl(parsed.query))

        try:
            message = query["message"]

            # This converts < to &lt;, > to &gt;, & to &amp;, " to &quot;, ' to &#x27;
            escaped_message = html.escape(message)
            html_page += """
                        <article class="post">
                            <div class="post-head"><span class="avatar" aria-hidden="true">G</span><div><span class="author">Guest contributor</span><span class="time">Current preview</span></div></div>
                            <p class="post-content">""" + escaped_message + """</p>
                        </article>
            """

        except:
            html_page += '<div class="empty">Your post preview will appear here after you submit a message.</div>'

        self.send_response(200)
        self.end_headers()

        html_page += """
                    </section>
                    <aside class="panel">
                        <h2>About this lab</h2>
                        <p class="aside-copy">This page demonstrates safe output handling: submitted text is encoded before it is returned in the page.</p>
                        <p class="notice">The message preview is limited to this request. This demo does not store posts or provide multi-user chat.</p>
                    </aside>
                </div>
            </main>
        </body>
        </html>
        """
        self.wfile.write(html_page.encode())


Server = HTTPServer((HOST, PORT), WebServer)
# Ouvre le navigateur vers l'adresse du serveur
webbrowser.open(HOST + ":" + str(PORT))

print("server running")
Server.serve_forever()
