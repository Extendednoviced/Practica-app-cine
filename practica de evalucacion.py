import os
os.system("cls")

IVA = 0.19
DESCUENTO_NINO = 0.50 #Menores de 12 años
DESCUENTO_ADULTO_MAYOR = 0.30 #60 años o mas
DESCUENTO_MARTES = 0.20
RECARGO_FIN_SEMANA = 0.15

bandera_acceso_numericos = False
bandera_acceso_dia = False


try:
    nombre_cliente = input("Ingrese nombre del cliente: \n")
    edad = int(input("Edad del cliente: \n"))
    cantidad_entradas = int(input("Cantidad de entradas: \n"))
    precio_base = float(input("Ingrese precio base: \n"))
    dia = input("Ingrese el dia de asistencia: \n").lower()
    
    if edad > 0 and cantidad_entradas > 0 and precio_base > 0:
        bandera_acceso_numericos = True
    if dia != "miercoles" and dia != "jueves":
        bandera_acceso_dia = True
    
    if bandera_acceso_dia == True and bandera_acceso_numericos == True:
        subtotal = cantidad_entradas * precio_base
        
        if edad < 12:
            valor_descuento_edad = subtotal *DESCUENTO_NINO
            tipo_cliente = "Niñ@"
        elif edad >= 60: 
            valor_descuento_edad = subtotal * DESCUENTO_ADULTO_MAYOR
            tipo_cliente = "Adulto mayor"
        else:
            valor_descuento_edad = 0
            tipo_cliente = "Adulto"
        
        valor_provisorio = subtotal - valor_descuento_edad
        
        if dia == "martes":
            valor_dia_descuento = valor_provisorio * DESCUENTO_MARTES
            valor_provisorio2 = valor_provisorio - valor_dia_descuento
            
        elif dia == "sabado" or dia == "domingo":
            valor_dia_recargo = valor_provisorio * RECARGO_FIN_SEMANA
            valor_provisorio2 = valor_provisorio - valor_dia_recargo
            
        else:
            valor_provisorio2 = valor_provisorio
        
        valor_iva = valor_provisorio2 * IVA
        valor_final = valor_provisorio2 * valor_iva
        valor_final_redondeado = round(valor_final,2)
        
        if valor_final_redondeado <=10000:
            clasificacion = "Compra economica"
        elif valor_final_redondeado > 10000 and valor_final_redondeado <= 30000:
            clasificacion = "Compra normal"
        else:
            clasificacion = "compra alta"
        
        os.system("cls")
        print("\tResumen")
        print(f"Nombre: {nombre_cliente}")
        print(f"Edad: {edad}")
        print(f"Tipo de cliente: {tipo_cliente}")
        print(f"Total apagar: ${valor_final_redondeado}")
        print(f"Clasificacion: {clasificacion}")
    else:
        print("Uno de los datos es incorrecto")
    
    
except:
    print("Error")