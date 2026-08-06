import tkinter as tk
from tkinter import ttk

def generar_tabla():
    # Borrar tablas anteriores
    for widget in frame_tablas.winfo_children():
        widget.destroy()

    n = int(combo.get())

    # sumas
    tk.Label(frame_tablas,
             text=f"Tabla de suma en Z{n}",
             font=("Arial", 12, "bold"),
             fg="navy").grid(row=0, column=0, columnspan=n+2, pady=(10,5))

    
    tk.Label(frame_tablas, text="+", bg="#BFD7ED",
             width=4).grid(row=1, column=0)

    for j in range(n):
        tk.Label(frame_tablas,
                 text=str(j),
                 bg="#BFD7ED",
                 width=4).grid(row=1, column=j+1)

    # datos
    for i in range(n):

        tk.Label(frame_tablas,
                 text=str(i),
                 bg="#BFD7ED",
                 width=4).grid(row=i+2, column=0)

        for j in range(n):

            resultado = (i + j) % n

            color = "white"

            if resultado == 0:
                color = "#C8F7C5"      

            tk.Label(frame_tablas,
                     text=str(resultado),
                     bg=color,
                     relief="solid",
                     width=4).grid(row=i+2, column=j+1)

    # multiplicaciones

    inicio = n + 4

    tk.Label(frame_tablas,
             text=f"Tabla de multiplicación en Z{n}",
             font=("Arial", 12, "bold"),
             fg="darkred").grid(row=inicio,
                                column=0,
                                columnspan=n+2,
                                pady=(20,5))

    tk.Label(frame_tablas,
             text="×",
             bg="#F9D5A7",
             width=4).grid(row=inicio+1, column=0)

    for j in range(n):
        tk.Label(frame_tablas,
                 text=str(j),
                 bg="#F9D5A7",
                 width=4).grid(row=inicio+1, column=j+1)

    for i in range(n):

        tk.Label(frame_tablas,
                 text=str(i),
                 bg="#F9D5A7",
                 width=4).grid(row=inicio+2, column=0)

        for j in range(n):

            resultado = (i * j) % n

            color = "white"

            if resultado == 1:
                color = "#FFF7AE"     

            tk.Label(frame_tablas,
                     text=str(resultado),
                     bg=color,
                     relief="solid",
                     width=4).grid(row=inicio+2,
                                   column=j+1)

# ------------------------------------------------------------------------------
# Ventana

ventana = tk.Tk()
ventana.title("Tablas de Zn")
ventana.configure(bg="white")

#  arriba

frame_superior = tk.Frame(ventana, bg="white")
frame_superior.pack(pady=10)

tk.Label(frame_superior,
         text="Seleccione Zn:",
         font=("Arial",11),
         bg="white").pack(side="left")

combo = ttk.Combobox(frame_superior,
                     values=list(range(7,51)),
                     width=5,
                     state="readonly")

combo.current(0)
combo.pack(side="left", padx=10)

ttk.Button(frame_superior,
           text="Generar",
           command=generar_tabla).pack(side="left")

# aca irán las tablas

frame_tablas = tk.Frame(ventana, bg="white")
frame_tablas.pack(padx=10, pady=10)




generar_tabla()

ventana.mainloop()