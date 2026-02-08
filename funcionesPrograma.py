import random

#Funcion Bienvenida.
def bienvenida(nombre_archivo):
    '''
    | Muestra el mensaje de bienvenida al jugador.
    | ---------------
    | Recibe un archivo .txt
    '''
    datos_archivo = open(nombre_archivo, 'r+')
    archivo_bvn = datos_archivo.read()

    print(archivo_bvn)

#Funcion que genera un número de 4 digitos.
def generar_num4 ():
    '''
    | Genera un número de 4 digitos, por medio la funcion anidada genera_numero4Dig.
    | ---------------------------
    | genera_numero4Dig() - genera un número de 4 digitos por medio de random (retorna una lista) y es validada su 
    | posicion 0 esto para garantizar que el digito inicial del número >= 1. Retorna la lista.
    |
    | La lista es iterada, para que cada digito sea guardado como un Str. 
    | Retorna el Str.
    '''
    def genera_numero4Dig ():

        num_4Dig = random.sample(range(10),4)
       
        while num_4Dig[0] == 0:
                
            num_4Dig  = random.sample(range(10),4)  

        return num_4Dig   
#   --------------- // --------------
    numero = ''

    numero_generado = genera_numero4Dig()

    for contador in numero_generado :

        numero  += str(contador)
        
    return numero

#Funcion que pide un numero de 4 digitos al jugador.
def leer_num_usuario ():
    '''
    | Pide un número de 4 digitos al jugador de forma Str. Es validado por la funcion anidada
    | verificar_num_4.
    | -----------------------
    | verificar_num_4(num) - recibe como argumento el número ingresado por el jugador. Valida si 4 > len(número) < 4
    | esto para garantizar que sea de 4 digitos, retorna el número.
    |
    | Por medio de dos while se itera el número, para verificar que sus digitos sean diferentes, caso contrario
    | se pide de nuevo el número al jugador. Y se valida nuevamente por  vereficar_num_4(num).
    | Retorna numero_usuario como Str.  
    '''
    def verificar_num_4(numero_usuario) :
        
        while len(numero_usuario) < 4 or len(numero_usuario) > 4  :  

            numero_usuario = input(f'El numero ingresado no tiene 4 digitos. \n Ingresalo nuevamente : ')
        
        return numero_usuario

#  ------------- // -------------

    numero_usuario = input('Ingrese un numero de 4 digitos : ')
    numero_usuario = verificar_num_4(numero_usuario) 
    
    contador1 = 0
        
    while contador1 < 4:
           
        contador2 = 0

        while contador2 < 4 :

            if numero_usuario.index(numero_usuario[contador1]) != contador2:

                if numero_usuario[contador1] == numero_usuario[contador2] : 
                    
                    numero_usuario = input('Algunos digitos estan repetidos.\n Ingrese el numero nuevamente : ')
                    numero_usuario  = verificar_num_4(numero_usuario)

                    contador1  = 0
                    contador2 = 3

            contador2 += 1 
        contador1 += 1  
     
    return numero_usuario

#Funcion que verifica el numero del usuario y ¡¡ empieza el juego !!
def verificar_numeros(num_generado, num_usuario):
    '''
    | Se encarga de validar el número generado por el programa y el número ingresado por el jugador (#picas y #fijas),
    | recibe dos argumentos Str, num_generado (return de la funcion generar_num4()) y num_usuario
    | (return de la funcion leer_num_usuario()).
    | -------------------------
    | Picas - digitos del num_usuario que estan entre los digitos de num_generado, pero en diferente posición.
    | Fijas - digitos del num_usuario que estan entre los digitos de num_generado. pero en la misma posición.
    |
    | retorna el numero_picas y el numero_fijas.
    '''
    numero_PICAS = 0
    numero_FIJAS = 0

    contador = 0

    while contador < 4 :
          
        if num_generado[contador] == num_usuario[contador] :
                     
            numero_FIJAS += 1
            numero_PICAS -= 1

        contador2 = 0

        while contador2 < 4 :
                 
            if num_generado[contador] == num_usuario[contador2] :
                     
                numero_PICAS += 1

            contador2 += 1

        contador += 1          

    return numero_FIJAS, numero_PICAS       

if __name__ == '__main__':

    print(leer_num_usuario())
    help(verificar_numeros)

    
