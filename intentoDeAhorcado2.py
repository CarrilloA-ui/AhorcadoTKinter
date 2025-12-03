import tkinter as tk
from tkinter import messagebox
from random import choice
#
#Listas de palabras
palabrasListFaciles = [
"casa","lobo","pato","tren","rosa","silla","mesa","gato","perro","pizza","coco","bebe","nene","papa",
"año","rio","llave","uva","vela","valla"
]
palabrasListMedianas = [
"jardin","espejo","ventana","caminar","feliz","triste","montaña","teclado","amistad","viaje","libro",
"musica","pelicula","puerta","cocina","trabajo","escuela","familia","ciudad","naturaleza"
]
palabrasListDificiles = [
"caleidoscopio","electroencefalografia","paralelepipedo","otorrinolaringologo","desoxirribonucleico",
"antropomorfismo","fotosintesis","cristalografia","termodinamica","espectrofotometro","hidrodinamica",
"neurociencia","biodegradable","metamorfosis","cromosoma","ecosistema","biodiversidad","astrofisica","paleontologia","hipocampo"
]
#
vidas = 5
puntaje = 0
palabraSecreta = " "
palabraSeleccionada = []
letrasIngresadas = []
dificultadSeleccionada = None #
#
#para crear una ventana principal
ventanaMain = tk.Tk()
ventanaMain.title("Juego del Ahorcado")
ventanaMain.geometry("600x500")
#ventanaMain.mainloop()
#
#Widgets
labelDePalabra = None
labelDeLetrasInput = None
labelVidas = None
labelPuntaje = None
entradaLetra = None
#
#Función para refrescar todos los elementos visuales
def actualizarInterfaz():
    labelDePalabra.config(text=" ".join(palabraSeleccionada))
    labelVidas.config(text=f"Vidas: {vidas}")
    labelPuntaje.config(text=f"Puntaje: {puntaje}")
    #
    labelDeLetrasInput.config(text=f"Letrasusadas: { ', '.join(letrasIngresadas)}")
#
#de   falta una cosa que limpie la ventana
def limpiarVentana():
    for widget in ventanaMain.winfo_children():
        widget.destroy()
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
#le puse una funcion para dar puntaje distinto dependiendo la dificultad
def obtPuntajeDificultad(palabra):
    if palabra in palabrasListFaciles:
        return 50
    elif palabra in palabrasListMedianas:
        return 100
    elif palabra in palabrasListDificiles:
        return 500
    #
    return 0
#
#Funcion para procesar letras
def procesarLetra():
    global vidas, puntaje
    #
    letra = entradaLetra.get().lower()
    entradaLetra.delete(0, tk.END)
    if len(letra) == 1:
        if letra in letrasIngresadas:
            messagebox.showwarning("Alto","Ya ingresaste esta letra.")
            return
        letrasIngresadas.append(letra)
        #
        if letra in palabraSecreta:
            for i in range(len(palabraSecreta)):
                if palabraSecreta[i] == letra:
                    palabraSeleccionada[i] = letra
        else:
            vidas -= 1
        #
    elif len(letra) == len(palabraSecreta):
        if letra == palabraSecreta:
            for i in range(len(palabraSecreta)):
                palabraSeleccionada[i] = palabraSecreta[i]
        else:
            vidas -= 1
    #
    else:
        messagebox.showwarning("Entrada inválida", "Ingresa una letra o la palabra completa")
    actualizarInterfaz()
    veriFinJuego()
#
#Función para preguntar por un reinico del juego
def preguntarReinicio():
    global vidas, puntaje
    respuesta = messagebox.askyesno("¿Quieres jugar otra vez?", f"Puntaje actual: \n{puntaje}")
    if respuesta:
        inicializaJuego(dificultadSeleccionada) 
    else:
        ventanaMain.destroy()
#Funcion para verificar fin del juego
def veriFinJuego():
    global vidas, puntaje
    if "_" not in palabraSeleccionada:
        #para cuando gane
        messagebox.showinfo("¡Ganaste!", f"Adivinaste: {palabraSecreta}!")
        puntaje += obtPuntajeDificultad(palabraSecreta)
        preguntarReinicio()
    elif vidas <=0:
        #para cuando pierde
        messagebox.showerror("¡Ups!", f"te qudaste sin vidas... La palabra era: {palabraSecreta}")
        preguntarReinicio()
#funcion para setear la dificultad
#
#-Funcion de menu
def menuDificultad():
    limpiarVentana()
    tk.Label(ventanaMain, text="AHORCADO", font=("Arial", 28)).pack(pady=20)
    tk.Label(ventanaMain, text="Selecciona la dificultad: ", font=("Arial", 18)).pack(pady=10)
    #limpiarVentana()
    def setDificultad(lista):
        global dificultadSeleccionada
        dificultadSeleccionada = lista
        interfaz()
        inicializaJuego(lista)
    #Botones
    tk.Button(ventanaMain, text="Facíl", bg="blue", font=("Arial", 14),fg="white",
              command=lambda: setDificultad(palabrasListFaciles)).pack(pady=5)
    tk.Button(ventanaMain, text="Media", bg="yellow", font=("Arial", 14),
              command=lambda: setDificultad(palabrasListMedianas)).pack(pady=5)
    tk.Button(ventanaMain, text="Difícil", bg="red", font=("Arial", 14),
              command=lambda: setDificultad(palabrasListDificiles)).pack(pady=5)
#--------------------------------------------------------------------------------------------------
#Función para la interfaz
def interfaz():
    global labelDePalabra, labelVidas, labelPuntaje, labelDeLetrasInput, entradaLetra
    limpiarVentana()
    # Titulo
    tk.Label(ventanaMain, text="Ahorcado", font=("Arial", 20)).pack(pady=10)
    # palabra secreta
    labelDePalabra = tk.Label(ventanaMain, text="", font=("Times New Roman", 25))
    labelDePalabra.pack(pady=10)
    #informacion de vidas
    labelVidas = tk.Label(ventanaMain, text=f"Vidas: {vidas}", font=("Arial", 14))
    labelVidas.pack()
    #Letras usadas
    labelDeLetrasInput = tk.Label(ventanaMain, text="Letras usadas:", font=("Arial", 12))
    labelDeLetrasInput.pack(pady=20)
    #entrada
    entradaLetra = tk.Entry(ventanaMain, font=("Arial", 16))
    entradaLetra.pack()
    #boton
    tk.Button(ventanaMain, text="Ingresar", font=("Arial", 12), command=procesarLetra).pack(pady=10)
    #boton que te regresa al menú
    tk.Button(ventanaMain, text="Elegir dificultad", font=("Arial",12), command=menuDificultad).pack(pady=10)
    # Iformacion de puntaje
    labelPuntaje = tk.Label(ventanaMain, text=f"Puntaje: {puntaje}", font=("Arial", 12))
    labelPuntaje.pack()
#--------------------------------------------------------------------------------------------------
#Función principal
def principal():
    menuDificultad() #inicia con menú
    ventanaMain.mainloop()
#
principal()    