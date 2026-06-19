usuarios_list = []


# --- validadores --------------------------
# vamos a validar que el nombre se texto
# y distinto de vacio
def validar_nombre(nombre):
    if not nombre.isalpha():
        print("Error no es texto")
        return False

    if len(nombre) == 0:
        print("Error no puede ser vacio")
        return False

    return True  # --> si llega a este punto paso
    # todas las validaciones!!!


# para validar la edad, peso y estatura
def validar_num(num):
    if num > 0:
        return True
    else:
        print("Error debe ser N° mayor a cero")
        return False


def imprimir_usuario(usuario):
    print(f"""
        -----------------
        Nombre: {usuario["nombre"]}  
        Edad: {usuario["edad"]} años
        Peso: {usuario["peso"]} Kg
        Estatura: {usuario["estatura"]} m
        IMC: {usuario["imc"]}
        Clasificación: {usuario["clasificacion"]} """)


def calcular_imc(peso, estatura):
    return round(peso / estatura**2, 1)


def determinar_clasificacion(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif 18.5 <= imc < 25:
        return "Normal"
    elif 25 <= imc < 30:
        return "Sobrepeso"
    elif imc >= 30:
        return "Obesidad"


# --- transacciones --------------------------
def agregar_usuario():
    # --- pedimos los datos y validamos ------
    nombre = str(input("Ingrese nombre:")).strip()
    while not validar_nombre(nombre):
        nombre = str(input("Ingrese nombre:")).strip()
    
    while True:
        try:
            edad = int(input("Ingrese edad: "))    
            while not validar_num(edad):
                edad = int(input("Ingrese edad: "))
            
            break #--> detiene el while True
        except:
            print("Error debe ser un N°")    
      
    while True:
        try:
            peso = int(input("Ingrese peso: "))    
            while not validar_num(peso):
                peso = int(input("Ingrese peso: "))
            
            break #--> detiene el while True
        except:
            print("Error debe ser un N°")    
    
    while True:
        try:
            estatura = float(input("Ingrese estatura: "))    
            while not validar_num(estatura):
                estatura = int(input("Ingrese estatura: "))
            
            break #--> detiene el while True
        except:
            print("Error debe ser un N°")    
    
    imc = calcular_imc(peso, estatura)
    clasificacion = determinar_clasificacion(imc)        
    # --- con los datos armamos json ------
    usuario = {
        "nombre" : nombre,
        "edad" : edad,
        "peso" : peso,
        "estatura" : estatura,
        "imc" : imc,
        "clasificacion" : clasificacion
    }    
    # --- json lo agregamos a la lista ------
    usuarios_list.append(usuario)
    print(" << registro almacenado >>")
    print("..se agrego: ")
    imprimir_usuario(usuario)