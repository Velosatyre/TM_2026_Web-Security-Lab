"""
Les attaques par injection sql laissent la possibilité de récupérer des données qui ne sont pas censées être vues.
Ici il est possible de voir le résultat de la requête SQl,
Ce qui permet d'utiliser les injections utilisant UNION pour récupérer des données de la base de données.
"""

import os,urllib
from http.server import BaseHTTPRequestHandler, HTTPServer
from SQL_fetch import FETCH_SQL

PORT = int(os.environ.get("PORT", "8080"))
HOST = os.environ.get("HOST", "0.0.0.0")

BASE_DIR = os.path.dirname(__file__)
home_page = os.path.abspath(os.path.join(BASE_DIR, "login.html"))
logged_in= os.path.abspath(os.path.join(BASE_DIR, "logged_in.html"))
home_err = os.path.abspath(os.path.join(BASE_DIR, "home_err.html"))

with open('/app/log/SQL_requests.log', 'w'):
    pass

class WebServer(BaseHTTPRequestHandler):
    """
    - do_GET prend la catégorie reçue, 
      va chercher er dans la base de données tout les produits de cette catégorie et les affiche.
      Si la catégorie n'est pas dans la base de données, le serveur renvoie tous les produits.
    """

    def do_GET(self):
        query = urllib.parse.urlparse(self.path).query
        category = None

        if query.startswith("category="):
            category = query.split("category=")[1]
            category = urllib.parse.unquote(category)
        
        categories_grp = FETCH_SQL("SELECT DISTINCT category FROM products where released = TRUE ORDER BY category")
        categories = [cat[0] for cat in categories_grp]
        
        if category:
            products = FETCH_SQL("SELECT name, price FROM products where released = TRUE and category = '" + category + "'")

        else:
            products = FETCH_SQL("SELECT name, price FROM products where released = TRUE")


        html = """<!doctype html>
        <html lang="en">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Market | UNION SQL lab</title>
            <style>
                :root{font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#17233b;background:#f3f6f8}
                *{box-sizing:border-box}
                body{min-height:100vh;margin:0;background:radial-gradient(ellipse at 12% 0,#e0f3ed 0,transparent 35%),#f5f7f8}
                header{padding:20px max(24px,calc((100vw - 1120px)/2));background:#fff;border-bottom:1px solid #e7ecec}
                .brand{display:flex;align-items:center;gap:11px;color:#213b36;font-size:15px;font-weight:800;letter-spacing:.03em}
                .brand-mark{width:34px;height:34px;display:grid;place-items:center;border-radius:11px;background:#1a8063;color:#fff;font-size:17px}
                .tag{margin-left:auto;padding:6px 10px;border-radius:99px;background:#fff0d9;color:#94600b;font-size:11px;letter-spacing:.08em;text-transform:uppercase}
                main{width:min(1120px,100%);margin:0 auto;padding:52px 24px}
                .intro{display:flex;align-items:end;justify-content:space-between;gap:20px;margin-bottom:30px}
                .eyebrow{margin:0 0 9px;color:#43816e;font-size:12px;font-weight:750;letter-spacing:.13em;text-transform:uppercase}
                h1{margin:0;color:#172c29;font-size:clamp(30px,5vw,42px);letter-spacing:-.05em}
                .subtitle{margin:9px 0 0;color:#6b7c78;line-height:1.6}
                .count{padding:10px 14px;border:1px solid #e2eae7;border-radius:12px;background:#fff;color:#5a7069;font-size:13px;white-space:nowrap}
                .section-title{margin:0 0 12px;color:#344b45;font-size:13px;font-weight:700}
                .filters{display:flex;flex-wrap:wrap;gap:9px;margin-bottom:28px}
                .filter{display:inline-flex;padding:9px 14px;border:1px solid #dfe8e4;border-radius:99px;background:#fff;color:#466058;font-size:13px;font-weight:650;text-decoration:none;transition:all .15s}
                .filter:hover,.filter.active{border-color:#1a8063;background:#1a8063;color:#fff}
                .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
                .product{min-height:170px;padding:20px;border:1px solid #e5ece9;border-radius:17px;background:#fff;box-shadow:0 10px 30px #233b3210;transition:transform .15s,box-shadow .15s}
                .product:hover{transform:translateY(-2px);box-shadow:0 16px 36px #233b3217}
                .product-icon{width:42px;height:42px;display:grid;place-items:center;margin-bottom:22px;border-radius:13px;background:#edf7f3;color:#1a8063;font-size:19px}
                .product h2{margin:0;color:#263c36;font-size:16px}
                .price{margin:8px 0 0;color:#6b7c78;font-size:14px}
                .empty{padding:28px;border:1px dashed #cbd9d3;border-radius:16px;background:#fff;color:#687b74}
                @media(max-width:600px){header{padding:16px 18px}main{padding:36px 18px}.intro{align-items:start;flex-direction:column}.count{white-space:normal}}
            </style>
        </head>
        <body>
            <header><div class="brand"><span class="brand-mark" aria-hidden="true">M</span> MARKET <span class="tag">UNION SQL lab</span></div></header>
            <main>
                <section class="intro">
                    <div><p class="eyebrow">Curated for you</p><h1>Shop the collection</h1><p class="subtitle">Browse featured items by category.</p></div>
                    <div class="count">"""
        html += f"{len(products)} items"
        html += """</div>
                </section>
                <nav aria-label="Filter products">
                    <p class="section-title">Browse categories</p>
                    <div class="filters">
                        <a class="filter{}" href="/">All items</a>""".format(
                            " active" if not category else ""
                        )

        for cat in categories:
            active = " active" if category == cat else ""
            html += f'<a class="filter{active}" href="/?category={cat}">{cat}</a>'

        html += """</div>
                </nav>
                <section class="grid" aria-label="Products">"""

        for name, price in products:
            html += f"""
                    <article class="product">
                        <div class="product-icon" aria-hidden="true">✦</div>
                        <h2>{name}</h2>
                        <p class="price">CHF {price}</p>
                    </article>
                    """

        if not products:
            html += '<p class="empty">No items found in this category.</p>'

        html += """
                </section>
            </main>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()

        self.wfile.write(html.encode())

Server = HTTPServer((HOST, PORT), WebServer)

Server.serve_forever()