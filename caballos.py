import tkinter as tk
from tkinter import ttk
import threading
import time
import random

class carreracaballos:
    def __init__(self, root):
        self.root = root
        self.root.title("CARRERA DE BUSES")
        self.root.geometry("450x300")
        self.root.resizable(False, False)

        self.nombres_caballos = ["BUS 1","BUS 2","BUS 3","BUS 4"]
        self.barra=[]
        self.etiquetas_porcentaje=[]
        self.carrera_activa=False

        self.crear_interfaz()

    def crear_interfaz(self):
        #crear las 4 filas de caballos
        for nombre in self.nombres_caballos:
            frame = tk.Frame(self.root)
            frame.pack(pady=10, padx=15, fill=tk.X)

            #nombre del caballo
            lbl_nombre= tk.Label(frame, text=nombre, width=8, anchor="w")
            lbl_nombre.pack(side=tk.LEFT)

            # Barra de progreso
            pb = ttk.Progressbar(frame, orient="horizontal", length=250, mode="determinate", maximum=100)
            pb.pack(side=tk.LEFT, padx=10)
            self.barra.append(pb)

            # Etiqueta para mostrar el porcentaje
            lbl_pct = tk.Label(frame, text="0%", width=4)
            lbl_pct.pack(side=tk.LEFT)
            self.etiquetas_porcentaje.append(lbl_pct)

        # Etiqueta del ganador
        self.lbl_ganador = tk.Label(self.root, text="El ganador es: ", font=("Arial", 11, "bold"))
        self.lbl_ganador.pack(pady=15)

        # Botón de Iniciar
        self.btn_iniciar = tk.Button(self.root, text="Iniciar", command=self.iniciar_carrera, width=30)
        self.btn_iniciar.pack()

    def hilo_caballo(self, id_caballo):
        """ funcion que ejecutara cada hilo. """
        progreso = 0
        nombre= self.nombres_caballos[id_caballo]

        while progreso < 100 and self.carrera_activa:
            #avance aleatorio entre 1 y 15
            avance=random.randint(1, 15)
            progreso += avance 

            if progreso > 100:
                progreso = 100

            #mandar a actualizar la interfaz en el hilo principal
            self.root.after(0, self.actualizar_ui, id_caballo, progreso, nombre)

            #pausar aleatoria para simular la velocidad del caballo
            time.sleep(random.uniform(0.1, 0.4))

    def actualizar_ui(self, id_caballo, progreso,nombre):
        """actualizar las barras y verificar si hay un ganador de forma segura."""
        if not self.carrera_activa:
            return #si alguien ya gano, ignorar el resto de actualizaciones
        
        #actualizar barra y texto
        self.barra[id_caballo]['value'] = progreso
        self.etiquetas_porcentaje[id_caballo].config(text=f"{progreso}%")

        #comprobar si llego a la meta
        if progreso >= 100:
            self.carrera_activa = False #detiene a los demas hilos
            self.lbl_ganador.config(text=f"el ganador es: {nombre}")
            self.btn_iniciar.config(state=tk.NORMAL)#reactiva el boton 
    
    def iniciar_carrera(self):
        """prepara y lanza los hilos de la carrera."""
        self.carrera_activa=True
        self.btn_iniciar.config(state=tk.DISABLED)
        self.lbl_ganador.config(text="el ganador es: ")

        #reiniciar barras y porcentajes
        for i in range(4):
            self.barra[i]['value'] = 0
            self.etiquetas_porcentaje[i].config(text="0%")

        #crear y arrancar los 4 hilos 
        for i in range(4):
            hilo= threading.Thread(target=self.hilo_caballo, args=(i,))
            hilo.daemon= True #permite que el hilo muera si cierras la ventana
            hilo.start()

if __name__=="__main__":
    ventana=tk.Tk()
    app=carreracaballos(ventana)
    ventana.mainloop()        

    

