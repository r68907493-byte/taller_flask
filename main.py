from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])
        promedio = (nota1 + nota2 + nota3) / 3
        estado = "APROBADO" if promedio >= 40 and asistencia >= 75 else "REPROBADO"
        return render_template('ejercicio1.html', promedio=round(promedio, 1), estado=estado)
    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # Estos nombres 'nombre1', 'nombre2', 'nombre3' deben ser iguales en el HTML
        n1 = request.form['nombre1']
        n2 = request.form['nombre2']
        n3 = request.form['nombre3']
        nombres = [n1, n2, n3]
        mas_largo = max(nombres, key=len)
        return render_template('ejercicio2.html', nombre=mas_largo, longitud=len(mas_largo))
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)