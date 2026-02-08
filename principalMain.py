import funcionesPrograma as funciones
archivo_bienvenida = 'bienvenida.txt'

while True :
    print('(Ingrese cero para terminar el juego)')
    while True:
        try :

            N = int(input('¿Cuantos Intentos quieres tener? : '))
            break

        except ValueError: 

            print('¡UPSS___solo se permiten números...')

    funciones.bienvenida(archivo_bienvenida)
    numeroGenerado  = funciones.generar_num4()
    cont_while = 0

    while cont_while < N :

        cont_while += 1
        numeroUsuario = funciones.leer_num_usuario()
        resultado_aciertos  = funciones.verificar_numeros(numeroGenerado,numeroUsuario)
            
        if resultado_aciertos[0] == 4 :

            print(f'- ♕  {resultado_aciertos[0]}Fijas - ♖ {resultado_aciertos[1]}Picas')
            print(f'\n***** ¡Felicitaciones! ha adivinado el número ---> {numeroGenerado} *****\n')
            break

        else:

            print(f'- ♕ {resultado_aciertos[0]}Fijas  - ♖ {resultado_aciertos[1]}Picas')

        if  cont_while == N :

            print(f'\n¡Se acabaron sus intentos! el número era : {numeroGenerado}\n')  

            break  

    if N == 0:

        print('¡Gracias por jugar!... Hasta Pronto') 
        break
    