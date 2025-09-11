from flask import Flask, render_template

app = Flask(__name__)

# Ruta para mostrar las mesas
@app.route('/mesas')
def mesas():
    return render_template('mesas.html')

# Ruta para mostrar la calculadora para una mesa específica
@app.route('/orden/<int:mesa>')
def orden(mesa):
    return render_template('calculadora.html', mesa=mesa)


# Ruta para mostrar las mesas
@app.route('/registrar')
def registrar():
    return render_template('registrar.html')

@app.route('/reservas')
def reservas():
    return render_template('reservas.html')

@app.route('/ordenes')
def ordenes():
    return render_template('ordenes.html')

if __name__ == '__main__':
    app.run(debug=True)
