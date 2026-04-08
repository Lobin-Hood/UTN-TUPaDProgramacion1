'''Ejercicio 1 — “Caja del Kiosco”
Objetivo: Simular una compra con validaciones y cálculo de total.
Requisitos
1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while).
2. Pedir cantidad de productos a comprar (número entero positivo, validar con
.isdigit() en while).
3. Por cada producto (usar for):
o Pedir precio (entero, validar .isdigit()).
o Pedir si tiene descuento S/N (validar con while, aceptar s o n en
cualquier mayuscula/minuscula).
o Si tiene descuento: aplicar 10% al precio de ese producto.
4. Al final mostrar:
o Total sin descuentos
o Total con descuentos
o Ahorro total
o Promedio por producto (usar float y formatear con :.2f'''

while True:
    nombre = input("Ingrese el nombre del cliente: ")
    if nombre.isalpha():
        if len(nombre) > 0:
            break
        else:
            print("No puede dejar el campo 'nombre' vacío.\n")
    else:
        print("El nombre sólo debe contener letras: ingrese un nombre válido.\n")
while True:
    cantidadProductos = input("Ingrese la cantidad de productos a comprar: ")
    if cantidadProductos.isdigit():
        if int(cantidadProductos) > 0:
            cantidadProductos = int(cantidadProductos)
            break
        else:
            print("La cantidad de productos debe ser un número entero mayor o igual que cero.\n")
    else:
        print("La cantidad de productos debe ser un número entero mayor o igual que cero.\n")

Precio = [0] * cantidadProductos
Descuento = [False] * cantidadProductos
Ahorro = 0
for i in range(cantidadProductos):
    while True:
        precioProducto = input(f"Ingrese el precio del producto N°{i+1}: ")
        if precioProducto.isdigit():
            Precio[i] = int(precioProducto)
            break
        else:
            print("El precio del producto debe ser un número entero mayor o igual que cero.\n")
    while True:
        descuentoProducto = input(f"¿Tiene descuento el producto N°{i+1}? (S/N)").upper()
        if descuentoProducto == "S":
            Descuento[i] = True
            Ahorro = Ahorro + Precio[i]*0.1
            break
        elif (descuentoProducto == "N"):
            break
        else:
            print("Sólo ingresar 'S' o 'N'.\n")

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidadProductos}\n")
for i in range(cantidadProductos):
    print(f"Producto {i+1} - Precio: {Precio[i]} - Descuento: {Descuento[i]}")
print(f"\nTotal sin descuentos: ${sum(Precio):.2f}")
print(f"Total con descuentos: ${(sum(Precio)-Ahorro):.2f}")
print(f"Ahorro: ${Ahorro:.2f}")
print(f"Promedio por producto: ${((sum(Precio)-Ahorro)/cantidadProductos):.2f}")


'''Ejercicio 2 — “Acceso al Campus y Menú Seguro”
Objetivo: Login con intentos + menú de acciones con validación estricta.
Requisitos
1. Definir credenciales fijas en el código:
o usuario correcto: "alumno"
o clave correcta: "python123"
2. Permitir máximo 3 intentos para ingresar usuario y clave.
3. Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar.
4. Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir:
1. Ver estado de inscripción (mostrar “Inscripto”)
2. Cambiar clave (pedir nueva clave y confirmación; deben
coincidir)
3. Mostrar mensaje motivacional (1 frase)
4. Salir
5. Validación del menú:
o Debe ser número (.isdigit())
o Debe estar entre 1 y 4
Cambio de clave
• La nueva clave debe tener mínimo 6 caracteres (validar con len()), si no,
rechazar.'''

usuarioCorrecto = "alumno"
claveCorrecta = "python123"
intentos = 0
while (intentos < 3):
    usuario = input(f"Intento {intentos+1}/3 - Usuario: ")
    clave = input("Clave: ")
    if (usuario == usuarioCorrecto and clave == claveCorrecta):
        print("Acceso Concedido.\n")
        Opcion = 0
        while (Opcion != 4):
            print("1) Estado | 2) Cambiar clave | 3) Mensaje | 4) Salir\n")
            while True:
                Opcion = input("Opción: ")
                if Opcion.isdigit():
                    if int(Opcion) >= 1 and int(Opcion) <= 4:
                        Opcion = int(Opcion)
                        break
                    else:
                        print("Error: opción fuera de rango.\n")
                else:
                    print("Error: ingrese un número válido.\n")
            if (Opcion == 1):
                print("Estado: inscripto.")
            elif (Opcion == 2):
                while True:
                    nuevaClave = input("Nueva clave: ")
                    if len(nuevaClave) >= 6:
                        if nuevaClave == input("Confirme la nueva clave: "):
                            # claveCorrecta = nuevaClave
                            print("Clave modificada exitosamente.\n")
                            break
                        else:
                            print("Las claves ingresadas no coinciden.\n")
                    else:
                        print("Error: mínimo 6 caracteres.") 
            elif (Opcion == 3):
                print("¡Vos podés!\n")
        break
    else:
        print("Error: credenciales inválidas.")
        intentos = intentos + 1
        if (intentos == 3):
            print("Cuenta bloqueada.")
            # break


'''Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
Contexto
Hay 2 días de atención: Lunes y Martes.
Cada día tiene cupos fijos:
• Lunes: 4 turnos
• Martes: 3 turnos
Reglas
1. Pedir nombre del operador (solo letras).
2. Menú repetitivo hasta salir:
1. Reservar turno
2. Cancelar turno (por nombre)
3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema
3. Reservar:
o Elegir día (1=Lunes, 2=Martes).
o Pedir nombre del paciente (solo letras).
o Verificar que no esté repetido en ese día (comparando con las variables
ya cargadas).
o Guardar en el primer espacio libre (ej. lunes1, lunes2…).
4. Cancelar:
o Elegir día.
o Pedir nombre del paciente (solo letras).
o Si existe, cancelar y dejar el espacio vacío ("").
5. Ver agenda del día:
o Mostrar los turnos del día en orden (Turno 1..N), indicando “(libre)” si
está vacío.
6. Resumen general:
o Turnos ocupados y disponibles por día.
o Día con más turnos (o empate).'''

Lunes = 0
Lunes1 = ""
Lunes2 = ""
Lunes3 = ""
Lunes4 = ""
Martes = 0
Martes1 = ""
Martes2 = ""
Martes3 = ""
while True:
    Operador = input("Ingrese el nombre del operador: ")
    if Operador.isalpha():
        if len(Operador) > 0:
            break
        else:
            print("No puede dejar el campo 'operador' vacío.\n")
    else:
        print("El campo 'operador' sólo debe contener letras: ingrese un nombre válido.\n")
Opcion = 0
while (Opcion != 5):
    print("\n1) Reservar turno\n2) Cancelar turno\n3) Ver agenda del día\n4) Ver resumen general\n5) Cerrar Sistema\n")
    while True:
        Opcion = input("Opción: ")
        if Opcion.isdigit():
            if int(Opcion) >= 1 and int(Opcion) <= 5:
                Opcion = int(Opcion)
                break
            else:
                print("Error: opción fuera de rango.\n")
        else:
            print("Error: ingrese un número válido.\n")
    if (Opcion == 1):
        while True:
            Dia = input("Elegir día (1=Lunes 2=Martes): ")
            if Dia.isdigit():
                if int(Dia) >= 1 and int(Dia) <= 2:
                    Dia = int(Dia)
                    break
            else:
                print("Ingrese una opción válida.\n")
        while True:
            Nombre = input("Ingrese el nombre del paciente: ")
            if Nombre.isalpha():
                if len(Nombre) > 0:
                    break
                else:
                    print("No puede dejar el campo 'nombre' vacío.\n")
            else:
                print("El campo 'nombre' sólo debe contener letras: ingrese un nombre válido.\n")
        if ( (Dia == 1 and (Nombre == Lunes1 or Nombre == Lunes2 or Nombre == Lunes3 or Nombre == Lunes4)) or (Dia == 2 and (Nombre == Martes1 or Nombre == Martes2 or Nombre == Martes3)) ):
            print("El paciente ya se encuentra agendado para ese día.")
        else:
            if Dia == 1:
                if Lunes1 == "":
                    Lunes1 = Nombre
                    Lunes = Lunes + 1
                    print("Turno agendado exitosamente.")
                elif Lunes2 == "":
                    Lunes2 = Nombre
                    Lunes = Lunes + 1
                    print("Turno agendado exitosamente.")
                elif Lunes3 == "":
                    Lunes3 = Nombre
                    Lunes = Lunes + 1
                    print("Turno agendado exitosamente.")
                elif Lunes4 == "":
                    Lunes4 = Nombre
                    Lunes = Lunes + 1
                    print("Turno agendado exitosamente.")
                else:
                    print("No quedan turnos disponibles para el día seleccionado.")
            elif Dia == 2:
                if Martes1 == "":
                    Martes1 = Nombre
                    Martes = Martes + 1
                    print("Turno agendado exitosamente.")
                elif Martes2 == "":
                    Martes2 = Nombre
                    Martes = Martes + 1
                    print("Turno agendado exitosamente.")
                elif Martes3 == "":
                    Martes3 = Nombre
                    Martes = Martes + 1
                    print("Turno agendado exitosamente.")
                else:
                    print("No quedan turnos disponibles para el día seleccionado.")
    elif (Opcion == 2):
        while True:
            Dia = input("Elegir día (1=Lunes 2=Martes): ")
            if Dia.isdigit():
                if int(Dia) >= 1 and int(Dia) <= 2:
                    Dia = int(Dia)
                    break
            else:
                print("Ingrese una opción válida.\n")
        while True:
            Nombre = input("Ingrese el nombre del paciente: ")
            if Nombre.isalpha():
                if len(Nombre) > 0:
                    break
                else:
                    print("No puede dejar el campo 'nombre' vacío.\n")
            else:
                print("El campo 'nombre' sólo debe contener letras: ingrese un nombre válido.\n")
        if ( (Dia == 1 and (Nombre == Lunes1 or Nombre == Lunes2 or Nombre == Lunes3 or Nombre == Lunes4)) or (Dia == 2 and (Nombre == Martes1 or Nombre == Martes2 or Nombre == Martes3)) ):
            if Dia == 1:
                if Lunes1 == Nombre:
                    Lunes1 = ""
                elif Lunes2 == Nombre:
                    Lunes2 = ""
                elif Lunes3 == Nombre:
                    Lunes3 = ""
                else:
                    Lunes4 = ""
                Lunes = Lunes - 1
            elif Dia == 2:
                if Martes1 == Nombre:
                    Martes1 = ""
                elif Martes2 == Nombre:
                    Martes2 = ""
                else:
                    Martes3 = ""
                Martes = Martes - 1
            print("Turno cancelado exitosamente.")
        else:
            print("No hay un paciente con ese nombre agendado para ese día.")
    elif (Opcion == 3):
        print("Lunes:")
        print(Lunes1) if (Lunes1 != "") else print("(libre)")
        print(Lunes2) if (Lunes2 != "") else print("(libre)")
        print(Lunes3) if (Lunes3 != "") else print("(libre)")
        print(Lunes4) if (Lunes4 != "") else print("(libre)")
        print("Martes:")
        print(Martes1) if (Martes1 != "") else print("(libre)")
        print(Martes2) if (Martes2 != "") else print("(libre)")
        print(Martes3) if (Martes3 != "") else print("(libre)")
    elif (Opcion == 4):
        print(f"El día Lunes hay {Lunes} turno/s ocupado/s y {4-Lunes} turno/s disponible/s.")
        print(f"El día Martes hay {Martes} turno/s ocupado/s y {3-Martes} turno/s disponible/s.")
        if Lunes > Martes:
            print("El día Lunes tiene más turnos ocupados.")
        elif Lunes < Martes:
            print("El día Martes tiene más turnos ocupados.")
        else:
            print("Ambos días tienen la misma cantidad de turnos ocupados.")


'''Ejercicio 4 — “Escape Room: La Bóveda”
Historia
Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo
limitados.
Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.
Variables iniciales (NO se piden por teclado)
• energia = 100
• tiempo = 12
• cerraduras_abiertas = 0
• alarma = False
• codigo_parcial = ""
Validaciones obligatorias
• No usar try/except.
Pedir nombre del agente y validar con .isalpha() en un while.
• Validar opciones del menú y cualquier número pedido con .isdigit() en un
while.
• El juego debe funcionar con estructuras secuenciales, condicionales y
repetitivas (puede usar funciones propias del lenguaje como .lower(), len(),
formateo, etc.).
Regla anti-spam (muy importante)
Para evitar que el jugador gane eligiendo “Forzar cerradura” 3 veces seguidas al
iniciar:
✅ Si el jugador elige Forzar cerradura (opción 1) 3 veces seguidas, entonces:
• se cobra el costo normal (-20 energía, -2 tiempo),
• NO abre cerradura, y
• se activa la alarma automáticamente (alarma = True) porque “la cerradura se
trabó”.
Si el jugador elige opción 2 o 3, se corta la racha de “forzar seguidas”.
Menú de acciones (se repite mientras el juego siga)
El juego continúa mientras:
• energia > 0, tiempo > 0, cerraduras_abiertas < 3
• y no esté bloqueado por alarma.
En cada turno mostrar el estado y el siguiente menú:
1. Forzar cerradura (costo: -20 energía, -2 tiempo)
o Si la energía está por debajo de 40, hay “riesgo de alarma”:
▪ pedir un número 1-3 (validado). Si elige 3 → alarma=True.
o Si no hay alarma, abre 1 cerradura.
o Regla anti-spam: si es la 3ra vez seguida forzando, se activa alarma y
no abre.
2. Hackear panel (costo: -10 energía, -3 tiempo)
o Debe usar un for de 4 pasos mostrando progreso.
o En cada paso sumar una letra al codigo_parcial (por ejemplo “A”).
o Si len(codigo_parcial) >= 8, se abre automáticamente 1 cerradura si
todavía faltan.
3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10
energía extra)
Regla de bloqueo por alarma
• Si alarma == True y tiempo <= 3 y todavía no se abrió la bóveda, el sistema
se bloquea y se pierde.
Condiciones de fin
• Si cerraduras_abiertas == 3 → VICTORIA
• Si energia <= 0 o tiempo <= 0 → DERROTA
• Si se bloquea por alarma → DERROTA (bloqueo)'''

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
spam = 0

while True:
    nombre = input("Ingrese el nombre del agente: ")
    if nombre.isalpha():
        if len(nombre) > 0:
            break
        else:
            print("No puede dejar el campo 'nombre' vacío.\n")
    else:
        print("El nombre sólo debe contener letras: ingrese un nombre válido.\n")
print(f"¡Bienvenido, {nombre}! Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo limitados: si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.")

while energia > 0 and tiempo > 0:
    if cerraduras_abiertas >= 3:
        print("\n¡VICTORIA! Lograste abrir la bóveda.")
        break
    elif alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("\n¡DERROTA! La alarma está activada y el tiempo se acaba: el sistema se bloquea.")
        break
    print(f"\nEnergía: {energia}\nTiempo: {tiempo}\nCerraduras abiertas: {cerraduras_abiertas}\nAlarma activada: {'Sí' if alarma else 'No'}")
    while True:
        print("\n¿Qué acción realizás?\n1) Forzar cerradura (-20 energía, -2 tiempo)\n2) Hackear panel (-10 energía, -3 tiempo)")
        print("3) Descansar (+15 energía (máx 100), -1 tiempo)") if not alarma else print("3) Descansar (+5 energía (máx 100), -1 tiempo)")
        while True:
            Opcion = input("Opción: ")
            if Opcion.isdigit():
                if int(Opcion) >= 1 and int(Opcion) <= 3:
                    Opcion = int(Opcion)
                    break
                else:
                    print("Error: opción fuera de rango.\n")
            else:
                print("Error: ingrese un número válido.\n")
        if (Opcion == 1):
            energia = energia - 20
            tiempo = tiempo - 2
            spam = spam + 1
            if energia < 40:
                while True:
                    Opcion = input("Ingrese un número entre 1 y 3: ")
                    if Opcion.isdigit():
                        if int(Opcion) >= 1 and int(Opcion) <= 3:
                            Opcion = int(Opcion)
                            break
                        else:
                            print("Error: opción fuera de rango.\n")
                    else:
                        print("Error: ingrese un número válido.\n")
                if Opcion == 3:
                    alarma = True
                    print("En tu cansancio, accionás la alarma.")
            if (not alarma) and spam < 3:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("¡Lograste forzar una cerradura!")
            elif spam == 3:
                alarma = True
                print("¡Regla anti-spam!")
            break
        elif (Opcion == 2):
            spam = 0
            energia = energia - 10
            tiempo = tiempo - 3
            for i in range(4):
                codigo_parcial = codigo_parcial + "A"
                print(f"Develaste una nueva letra del código de seguridad: {codigo_parcial}")
            if len(codigo_parcial) >= 8:
                print("¡Lograste desbloquear una cerradura!")
                cerraduras_abiertas = cerraduras_abiertas + 1
            break
        elif (Opcion == 3):
            spam = 0
            energia = energia + 15 if not alarma else energia + 5
            energia = 100 if energia > 100 else energia
            tiempo = tiempo - 1
            print("Descansaste.")
            break
if energia <= 0 or tiempo <= 0:
    print("\n¡DERROTA! Te quedaste sin tiempo y/o energía.")


'''Ejercicio 5 — “Escape Room:"La Arena del Gladiador"
1. Descripción del Escenario
Vas a desarrollar un simulador de batalla por turnos en Python. El programa enfrentará a un
usuario (Gladiador) contra un oponente controlado por la computadora (Enemigo). El
objetivo es reducir los puntos de vida del oponente a cero antes de que él lo haga contigo.
Este ejercicio evalúa el uso de variables (int, float, string, boolean), estructuras de
control (if/elif/else), ciclos (while y for) y validación de datos estricta.
2. Requerimientos Técnicos
A. Tipos de Datos
Debes utilizar obligatoriamente los siguientes tipos de datos para las variables del juego:
• • String: Para el nombre del jugador.
• • Int: Para los Puntos de Vida (HP) y cantidad de pociones.
• • Float: Para el cálculo del daño (ej: un golpe crítico multiplica el ataque por 1.5).
• • Boolean: Para controlar si el juego sigue activo o quién tiene el turno.
B. Reglas de Validación (¡Importante!)
• • No está permitido usar bloques try / except.
• • Para validar texto, debes usar el método .isalpha() dentro de un ciclo while.
• • Para validar números, debes usar el método .isdigit() dentro de un ciclo
while.
3. Flujo del Programa
Paso 1: Configuración del Personaje
El programa inicia pidiendo el nombre del Gladiador.
• • Validación: El nombre solo puede contener letras. Si el usuario ingresa números,
símbolos o lo deja vacío, el programa debe decir "Error: Solo se permiten letras" y volver a
preguntar hasta que sea válido.
Paso 2: Inicialización de Estadísticas
El programa debe definir las variables iniciales (sin preguntar al usuario):
• • Vida del Gladiador: 100 (int)
• • Vida del Enemigo: 100 (int)
• • Pociones de Vida: 3 (int)
• • Daño base "Ataque Pesado": 15 (int)
• • Daño base del enemigo: 12 (int)
• • Turno Gladiador : True (booleano)
Paso 3: El Ciclo de Combate
El juego entra en un ciclo que se repite mientras ambos combatientes tengan más de 0
puntos de vida.
Turno del Jugador:
Muestra la vida actual de ambos y las pociones restantes. Luego, ofrece un menú con 3
opciones:
1. Ataque Pesado
2. Ráfaga Veloz (Requiere uso de for)
3. Curar
• Validación del Menú: El programa debe pedir la opción al usuario. 1. Verificar que lo
ingresado sea un número (.isdigit()).
2. Verificar que el número sea 1, 2 o 3.
o Si falla alguna validación, mostrar mensaje de error y volver a pedir.
Lógica de las Acciones:
Acción A: Ataque Pesado (Opción 1)
• • Calcula el daño final. Si la vida del enemigo es menor a 20 puntos, el jugador
realiza un "Golpe Crítico" multiplicando su daño base por 1.5 (resultado float).
• • Resta el daño a la vida del enemigo.
• • Muestra un mensaje: "¡Atacaste al enemigo por X puntos de daño!"
Acción B: Ráfaga Veloz (Opción 2)
• • Esta acción realiza una serie de golpes rápidos. Debes implementar un bucle for.
• • El bucle debe repetirse 3 veces (usando range).
• • Dentro del bucle, en cada repetición: 1. Resta 5 puntos de daño a la vida del enemigo.
• 2. Muestra el mensaje: " > Golpe conectado por 5 de daño".
Acción C: Curar (Opción 3)
• • Si tienes pociones (> 0): Suma 30 puntos a tu vida y resta 1 poción.
• • Si NO tienes pociones: Muestra "¡No quedan pociones!" y pierdes el turno (el
enemigo ataca igual).
Turno del Enemigo:
Justo después de tu acción, el enemigo ataca automáticamente.
• • Resta el daño base del enemigo (12) a tu vida.
• • Muestra un mensaje: "¡El enemigo te atacó por 12 puntos de daño!"
Paso 4: Fin del Juego
Cuando el ciclo termine (porque la vida de alguno llegó a 0 o menos), debes evaluar:
• • Si vida_jugador > 0: Mostrar "¡VICTORIA! [Nombre] ha ganado la batalla."
• • Si vida_jugador <= 0: Mostrar "DERROTA. Has caído en combate."'''

print("--- BIENVENIDO A LA ARENA ---")
while True:
    nombre_gladiador = input("Nombre del Gladiador: ")
    if nombre_gladiador.isalpha():
        if len(nombre_gladiador) > 0:
            break
        else:
            print("No puede dejar el campo 'nombre' vacío.\n")
    else:
        print("El nombre sólo debe contener letras: ingrese un nombre válido.\n")

vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3 
danio_base_gladiador = 15 
danio_base_enemigo = 12
turno_gladiador = True

print("\n=== INICIO DEL COMBATE ===")
while vida_gladiador > 0 and vida_enemigo > 0:
    if turno_gladiador:    
        print(f"\n{nombre_gladiador} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones_vida}")
        print("\nElige acción:\n1. Ataque Pesado\n2. Ráfaga Veloz\n3. Curar")
        while True:
            Opcion = input("Opción: ")
            if Opcion.isdigit():
                if int(Opcion) >= 1 and int(Opcion) <= 3:
                    Opcion = int(Opcion)
                    break
                else:
                    print("Error: opción fuera de rango.\n")
            else:
                print("Error: ingrese un número válido.\n")
        if (Opcion == 1):
            print(f"¡Atacaste al enemigo por {danio_base_gladiador} puntos de daño!") if vida_enemigo >= 20 else print(f"*GOLPE CRÍTICO* ¡Atacaste al enemigo por {danio_base_gladiador * 1.5} puntos de daño!")
            vida_enemigo = vida_enemigo - danio_base_gladiador if vida_enemigo >= 20 else vida_enemigo - danio_base_gladiador * 1.5
        if (Opcion == 2):
            print ("¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo = vida_enemigo - 5
                print("Golpe conectado por 5 de daño")
        if (Opcion == 3):
            if pociones_vida > 0:
                vida_gladiador = vida_gladiador + 30
                pociones_vida = pociones_vida - 1
            else:
                print("¡No quedan pociones!")
        turno_gladiador = False
    else:
        vida_gladiador = vida_gladiador - danio_base_enemigo
        print(f"\n¡El enemigo te atacó por {danio_base_enemigo} puntos de daño!")
        turno_gladiador = True
print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.") if vida_gladiador > 0 else print("DERROTA. Has caído en combate.")