from flask import Flask, jsonify, request
import json
import yaml
from dicttoxml import dicttoxml
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXPORT_FOLDER = os.path.join(BASE_DIR, "DOCENTES")

# Crear carpeta si no existe
if not os.path.exists(EXPORT_FOLDER):
    os.makedirs(EXPORT_FOLDER)

app = Flask(__name__)

# --- Base de datos temporal en memoria ---
docentes = []

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Registro de Docentes</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background: #f3f3f3;
                    margin: 0;
                    padding: 0;
                    text-align: center;
                }
                .container {
                    margin: 50px auto;
                    background: white;
                    width: 60%;
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0px 0px 15px rgba(0,0,0,0.2);
                }
                h1 {
                    color: #2c3e50;
                }
                p {
                    font-size: 18px;
                    color: #34495e;
                }
                a.button {
                    display: inline-block;
                    margin: 10px;
                    padding: 12px 20px;
                    background: #3498db;
                    color: white;
                    text-decoration: none;
                    border-radius: 8px;
                    font-size: 16px;
                }
                a.button:hover {
                    background: #2980b9;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📚 Registro de Docentes</h1>
                <p>Bienvenido. Selecciona una acción:</p>

                <a class="button" href="/docente">Registrar docente</a>
                <a class="button" href="/docentes">Listar docentes</a>
                <br><br>
                <h3>Exportar datos</h3>
                <a class="button" href="/exportar/json">Exportar JSON</a>
                <a class="button" href="/exportar/xml">Exportar XML</a>
                <a class="button" href="/exportar/yaml">Exportar YAML</a>
            </div>
        </body>
    </html>
    """

# --- Registrar docente ---
@app.route("/docente", methods=["GET", "POST"])
def registrar_docente():
    if request.method == "POST":
        data = request.get_json() if request.is_json else request.form  

        docente = {
            "nombre": data.get("nombre"),
            "num_empleado": data.get("num_empleado"),
            "carrera": data.get("carrera")
        }
        docentes.append(docente)
        return jsonify({"mensaje": "Docente registrado", "total": len(docentes)}), 201
    else:
        return '''
        <h2>Registrar Docente</h2>
        <form method="POST" action="/docente">
            Nombre: <input type="text" name="nombre"><br>
            Número de empleado: <input type="text" name="num_empleado"><br>
            Carrera: <input type="text" name="carrera"><br>
            <button type="submit">Registrar</button>
        </form>
        '''

# --- Listar todos los docentes ---
@app.route("/docentes", methods=["GET"])
def listar_docentes():
    return jsonify(docentes), 200


# --- Exportar JSON a archivo ---
@app.route("/exportar/json", methods=["GET"])
def exportar_json():
    archivo = os.path.join(EXPORT_FOLDER, "docentes.json")
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(docentes, f, ensure_ascii=False, indent=4)

    return jsonify({"mensaje": f"Archivo JSON guardado en {archivo}"}), 200


# --- Exportar YAML a archivo ---
@app.route("/exportar/yaml", methods=["GET"])
def exportar_yaml():
    archivo = os.path.join(EXPORT_FOLDER, "docentes.yaml")
    with open(archivo, "w", encoding="utf-8") as f:
        yaml.dump(docentes, f, allow_unicode=True)

    return jsonify({"mensaje": f"Archivo YAML guardado en {archivo}"}), 200


# --- Exportar XML a archivo ---
@app.route("/exportar/xml", methods=["GET"])
def exportar_xml():
    archivo = os.path.join(EXPORT_FOLDER, "docentes.xml")
    xml_data = dicttoxml(docentes, custom_root="docentes", attr_type=False)

    with open(archivo, "wb") as f:
        f.write(xml_data)

    return jsonify({"mensaje": f"Archivo XML guardado en {archivo}"}), 200


if __name__ == "__main__":
    app.run(debug=True)
