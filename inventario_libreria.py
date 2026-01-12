import numpy
import math
from datetime import datetime
#para histograma


def vender_libros(libro,cantidad,ventas):
    venta=libro['precio']*cantidad
    ventas.append({'venta':venta,'cantidad':cantidad,'fecha':datetime.now(),'nombre':libro['nombre']})
    libro['existencia'] -= cantidad
    print(f"\nVenta de {cantidad},  unidades del libro {libro['nombre']} venta registrada, total {venta}")
def buscar_libros(libros,nombre):
    for libro in libros:
        if libro['nombre']==nombre:
            return libro
    return None
def mostrar_mas_vendido(ventas):
    if not ventas:
        print("— No hay ventas registradas para generar el histograma. —")
        return
def leer_lista_libros(libros): #procedimiento 
    #print(libros)#opcion 1
    #list(map(lambda libro:print(libro), libros))#opcion 2 
    for libro in libros:# opcion 3
        print (libro)
    #   print('[' + ','. join(map(str, libros))+']')#opcion 4
    #  print('[\n'+',\n'.join(map(str,libros))+'\n]')#opcion 5

def descontar_libro_vendido(libros,nombre):
    x=0
    for libro in libros:
        if libro['nombre']==nombre:
            libros.pop(x)
            break
        x=x+1
libros=[{'nombre':'harry potter','precio':10000,'existencia':10},{'nombre':'pokemon','precio':11000,'existencia':10},{'nombre':'lili','precio':5000,'existencia':20},
        {'nombre':'la galaxia','precio':15000,'existencia':10},{'nombre':'zapato','precio':3000,'existencia':10},{'nombre':'robot','precio':14000,'existencia':20}]
cantidad=0
ventas=[]


print('Bienvenido, al sistema registrese')
while True:
    while True:
        try:
            opcion = int(input("para ingresar al menu digite 1 inventario: , 2 ventas:"))  
        except ValueError:
            print("Error: Debe ingresar un número entero.")
            continue
        break

    if opcion == 2:
        while True:
            nombre=input('ingrese el nombre del libro: ')
            libro=buscar_libros(libros,nombre)
            if libro is not None:
                break
            print('libro no encontrado')
        while True:
            try:
                cantidad=int(input('ingrese una cantidad, solo numeros enteros: ')) 
                if cantidad<=0:
                    print('el numero debe ser mayor a 0')
                    continue
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue # Vuelve al menú
            
            break
        
        vender_libros(libro,cantidad,ventas) # Llama a la función de la Opción 2, argumento valor entrante.
        
    elif opcion == 1:
        while True:
            try:
                menu_inventario=int(input('ingrese 1 para pedir el listado de libros existentes, ingrese 2 para ver libros,' \
                'ingrese 3 para ver libros mas vendidos, solo numeros enteros: ')) 
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue # Vuelve al menú
            break

        if menu_inventario==1:
            leer_lista_libros(libros)
        elif menu_inventario==2:
            nombre=input('ingrese el nombre del libro: ')
            libro_encontrado = buscar_libros(libros,nombre)
            if libro_encontrado is not None:
                print(libro_encontrado['existencia'])
        elif menu_inventario==3:
            histograma={}
            for venta in ventas:
                if venta['nombre'] in histograma:
                    histograma[venta['nombre']]+=venta['cantidad']
                else:
                    histograma[venta['nombre']] =venta['cantidad']
            cantidad_max=0
            libro_masvendido=None
            for nombre in histograma:
                if histograma[nombre]>cantidad_max:#buscar maximos.
                    libro_masvendido=nombre
                    cantidad_max=histograma[nombre]
            print(libro_masvendido)
        
            
    else:
            # Validación que pedía el problema
        print("\nError: Opción no válida. Por favor, ingrese solo 1, 2 ")
            
        # Pequeña pausa para que el usuario lea el resultado antes de volver al menú
        input("\nPresione Enter para continuar...")
        
    def verificar_inventario(existencia, ventas):
        if ventas > existencia:
            # Aquí, se invoca una excepción 
            raise ValueError("La cantidad vendida excede la existencia.")
            # La ejecución SALTA  a un bloque 'except'
            

        try:
            #nueva_existencia = verificar_inventario(existencia_actual, ventas_solicitadas)
            inventario_final = verificar_inventario(existencia,ventas) 
            print(f"La nueva existencia es: {existencia}")
        except ValueError as m:

            print(f"Error: {m}") 
        return existencia - ventas
    def cargar_archivo(ruta):
        try:
            # Intenta abrir un archivo que no existe
            archivo = open(ruta, 'r')
        except FileNotFoundError:
            # 1. La función registra el problema
            print("ALERTA: No se encontró el archivo de libros.")
            # 2. Y luego lanza el error de nuevo (raise) para que la función principal lo capture
            raise # Transfiere la alarma


    favoritos_gente = {"Chocolate", "Fresa", "Pistacho", "Menta"}
    mi_stock = {"Chocolate", "Vainilla", "Fresa", "Limon"}

# INNER JOIN (Intersección): Lo que está en AMBOS lados
# Se usa el símbolo & (ampersand) o .intersection()
    coincidencias = favoritos_gente & mi_stock

    print(coincidencias)
# Resultado: {'Chocolate', 'Fresa'}