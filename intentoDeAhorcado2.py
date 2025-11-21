import tkinter as tk
from tkinter import messagebox
from random import choice
#
palabrasListFaciles = []
palabrasListMedianas = []
palabrasListDificiles = []
#
vidas = 5
puntaje = 0
palabraSecreta = " "
palabraSeleccionada = []
letrasIngresadas = []
#
#para crear una ventana principal
ventanaMain = tk.Tk()
ventanaMain.title("Juego del Ahorcado")
ventanaMain.geometry("600x500")
ventanaMain.mainloop()
#
entradaLetra = tk.Entry(ventanaMain)
entradaLetra.pack()
#
labelDePalabra = None
labelDeLetrasInput = None
labelVidas = None
labelPuntaje = None
labelTitulo = None
entryIntento = None
botonLetra = None
#Función para refrescar todos los elementos visuales
def actualizarInterfaz():
    labelDePalabra.config(text=" ".join(palabraSeleccionada))
    labelVidas.config(text=f"Vidas: {vidas}")
    labelPuntaje.config(text=f"Puntaje: {puntaje}")
    #
    labelDeLetrasInput.config(texto=f"Letrasusadas: { ', '.join(letrasIngresadas)}")
#

#Funcion para reiniciar el estado de juego
def inicializaJuego(dificultadList):
    global palabraSecreta, palabraSeleccionada, letrasIngresadas, vidas
    palabraSecreta = choice(dificultadList)
    palabraSeleccionada = ["_"]*len(palabraSecreta)
    letrasIngresadas = []
    vidas = 5 #decidí mover las vidas para cada partida y que fuera más divertido
    actualizarInterfaz()
#
#Funcion para procesar letras
def procesarLetra():
    global vidas, puntaje
    letra = letrasIngresadas.get().lower()
    entradaLetra.delete(0, tk.END)
    if len(letra) == 1:
        if letra in letrasIngresadas:
            messagebox.showwarning("Alto","Ya ingresaste esta letra.")
        #
        elif letra in palabraSecreta:
            for i, in range(len(palabraSecreta)):
                if i == letra:
                    palabraSeleccionada[i] = letra
            letrasIngresadas.append(letra)
        else:
            letrasIngresadas.append(letra)
            vidas -= 1
        #
    elif len(letra) == len(palabraSecreta):
        if letra == palabraSecreta:
            palabraSeleccionada = list(palabraSecreta) #ayuda
        else:
            vidas -= 1
    #
    else:
        messagebox.showwarning("Entrada inválida", "Ingresa una letra o la palabra completa")
    actualizarInterfaz()
#
#Función para preguntar por un reinico del juego
def preguntarReinicio():
    global vidas, puntaje
    respuesta = messagebox.askyesno("¿Quieres jugar otra vez?", f"Puntaje actual: \n{puntaje}")
    if respuesta:
        
        pass #aqui falta una función para reiniciar partida
    else:
        messagebox.showinfo("¡Gracias por jugar!")
        ventanaMain.destroy()
#
#Funcion para verificar fin del juego
def veriFinJuego():
    global vidas, puntaje
    if "_" not in palabraSeleccionada:
        #para cuando gane
        messagebox.showinfo("¡Ganaste!", f"Adivinaste: {palabraSecreta}!")
        puntaje += 100
        preguntarReinicio()
    elif vidas <=0:
        #para cuando pierde
        messagebox.showerror("¡Ups!", f"te qudaste sin vidas... La palabra era: {palabraSecreta}")
        preguntarReinicio()
#
#Función para la interfaz
def interfaz():
    global labelTitulo, labelDePalabra, labelVidas, labelPuntaje, labelDeLetrasInput, entryIntento, botonLetra, vidas
    # variable = tk.Label(ventana raiz, text="texto", font=("la fuente", tamaño)) y ya luego le pongo .pack()
    #Titulo
    labelTitulo = tk.Label(ventanaMain, text="Juego del ahorcado", font=("Times New Roman", 20))
    labelTitulo.pack(pady=10)
    #palabra secreta
    labelDePalabra = tk.Label(ventanaMain, text = "", font=("Times New Roman", 25))
    labelDePalabra.pack(pady=10)
    #Información de vidas
    labelVidas = tk.Label(ventanaMain, text=f"Vidas: {vidas}", font=("Arial", 14))
    labelVidas.pack()
    #Información del puntaje
    labelPuntaje = tk.Label(ventanaMain, text=f"Puntaje: {puntaje}", font=("Arial", 14))
    labelPuntaje.pack()
    #Letras usadas
    labelDeLetrasInput = tk.Label(ventanaMain, text="Letras usadas:", font=("Arial", 12))
    labelDeLetrasInput.pack(pady=20)
    #botones
    botonLetra = tk.Button(ventanaMain, text="boton", font=("Arial",12))
    #faltan cosas
#
#Función principal
def principal():
    interfaz()
    inicializaJuego()
    ventanaMain.mainloop()
#falta que jale
principal()    