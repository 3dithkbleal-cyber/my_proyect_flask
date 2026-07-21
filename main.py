from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    # Página principal con el menú de accesos
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        try:
            edad = int(request.form.get('edad'))
            cantidad = int(request.form.get('cantidad'))
        except (ValueError, TypeError):
            edad = 0
            cantidad = 0

        # Lógica de cálculo de compras
        precio_por_tarro = 9000
        total_sin_descuento = cantidad * precio_por_tarro
        
        # Determinar porcentaje de descuento según la edad
        if 18 <= edad <= 30:
            porcentaje_descuento = 0.15
        elif edad > 30:
            porcentaje_descuento = 0.25
        else:
            porcentaje_descuento = 0.0

        descuento = total_sin_descuento * porcentaje_descuento
        total_a_pagar = total_sin_descuento - descuento

        resultado = {
            'nombre': nombre,
            'total_sin_descuento': total_sin_descuento,
            'descuento': descuento,
            'total_a_pagar': total_a_pagar
        }

    return render_template('ejercicio1.html', resultado=resultado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        contrasena = request.form.get('contrasena')

        # Usuarios registrados previamente
        usuarios = {
            "juan": {"contrasena": "admin", "rol": "administrador"},
            "pepe": {"contrasena": "user", "rol": "usuario"}
        }

        if nombre in usuarios and usuarios[nombre]["contrasena"] == contrasena:
            rol = usuarios[nombre]["rol"]
            mensaje = f"Bienvenido {rol} {nombre}"
        else:
            mensaje = "Usuario o contraseña incorrectos"

        resultado = {
            'mensaje': mensaje
        }

    return render_template('ejercicio2.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)