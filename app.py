from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Proyecto CI/CD - Landing Page</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', sans-serif; }
        body { background-color: #0f172a; color: #f8fafc; line-height: 1.6; }
        header { display: flex; justify-content: space-between; align-items: center; padding: 1.5rem 10%; background-color: #1e293b; border-bottom: 1px solid #334155; }
        .logo { font-size: 1.5rem; font-weight: bold; color: #38bdf8; }
        nav a { color: #cbd5e1; text-decoration: none; margin-left: 1.5rem; }
        .hero { text-align: center; padding: 6rem 10%; background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); }
        .hero h1 { font-size: 3rem; margin-bottom: 1rem; color: #ffffff; }
        .hero p { font-size: 1.2rem; color: #94a3b8; max-width: 650px; margin: 0 auto 2rem; }
        .btn { display: inline-block; background-color: #38bdf8; color: #0f172a; padding: 0.85rem 2rem; border-radius: 8px; font-weight: bold; text-decoration: none; }
        .features { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 2rem; padding: 4rem 10%; }
        .card { background-color: #1e293b; padding: 2rem; border-radius: 12px; border: 1px solid #334155; text-align: center; }
        .card h3 { color: #38bdf8; margin-bottom: 0.75rem; }
        footer { text-align: center; padding: 2rem; background-color: #1e293b; color: #64748b; border-top: 1px solid #334155; margin-top: 2rem; }
    </style>
</head>
<body>
    <header>
        <div class="logo">DevOps Flask</div>
        <nav>
            <a href="#inicio">Inicio</a>
            <a href="#caracteristicas">Características</a>
        </nav>
    </header>
    <section class="hero" id="inicio">
        <h1>Despliegue Rápido con Flask y CI/CD</h1>
        <p>Aplicación web en Python lista para contenedores e integración continua.</p>
        <a href="#caracteristicas" class="btn">Explorar Proyecto</a>
    </section>
    <section class="features" id="caracteristicas">
        <div class="card"><h3>Un Solo Archivo</h3><p>Lógica del servidor y diseño HTML/CSS integrados.</p></div>
        <div class="card"><h3>Listo para CI/CD</h3><p>Estructura limpia para pipelines automatizados.</p></div>
        <div class="card"><h3>Puerto 5000 Activo</h3><p>Configurado para entorno local o Docker.</p></div>
    </section>
    <footer><p>Ejecutándose en Flask &bull; Puerto 5000</p></footer>
</body>
</html>
'''

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
