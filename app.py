from flask import Flask, render_template

app = Flask(__name__)

#Esta será la ruta index (de la página principal)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/math')
def math():
    return render_template('math.html')

if __name__ == '__main__':
    #Ejecuta Flask con la configuración predeterminada, la cual es:
    # localhost (127.0.0.1) No permite conexiones externas
    # Puerto 5000
    #app.run()

    #Lo cambiamos para permitir conexiones internas desde la IP dinámica y con un puerto personalizado.
    app.run(host='0.0.0.0', port=5147)