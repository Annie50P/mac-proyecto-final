# Interfaz/app.py
import os, sys, json
import tkinter as tk
from tkinter import messagebox, ttk
RAIZ = os.path.dirname(os.path.dirname(__file__))
if RAIZ not in sys.path:
    sys.path.append(RAIZ)

from Interfaz.state import set_usuario_actual, get_usuario_actual, ruta_usuarios_json
from Interfaz.menu import construir_menu
from Interfaz.tab_registro import mostrar_registro_diario
from ui import tema
from ui.tema import Boton, Entrada, Etiqueta, fuente

# --- Usuarios predeterminados ---
USUARIOS_PREDETERMINADOS = {
    "andres": {"contrasena": "1234", "nombre": "Andres", "apellido": "Gómez", "email": "andres@mail.com", "edad": 35, "genero": "Masculino"},
    "ana":    {"contrasena": "5678", "nombre": "Ana",    "apellido": "Martínez", "email": "ana.martinez@corp.com", "edad": 42, "genero": "Femenino"},
}

def cargar_usuarios():
    ruta = ruta_usuarios_json()
    if os.path.exists(ruta):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return USUARIOS_PREDETERMINADOS.copy()
    return USUARIOS_PREDETERMINADOS.copy()

def guardar_usuarios(usuarios: dict):
    ruta = ruta_usuarios_json()
    try:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(usuarios, f, indent=4, ensure_ascii=False)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo guardar usuarios: {e}")

USUARIOS = cargar_usuarios()

# ---------- Ventanas ----------
def abrir_ventana_principal():
    ventana = tk.Tk()
    ventana.title("MAC - Panel Principal")
    tema.configurar_estilos(ventana)
    ventana.geometry("1280x800")
    try:
        ventana.state("zoomed")  # Windows y macOS
    except tk.TclError:
        try:
            ventana.attributes("-zoomed", True)  # Linux
        except tk.TclError:
            pass

    encabezado = tk.Frame(ventana, height=60, bg=tema.PRIMARIO_OSCURO)
    encabezado.pack(side="top", fill="x")
    encabezado.pack_propagate(False)
    marca = tk.Frame(encabezado, bg=tema.PRIMARIO_OSCURO)
    marca.pack(side="left", padx=24)
    tk.Label(marca, text="MAC", font=fuente(18, "bold"), bg=tema.PRIMARIO_OSCURO,
             fg="white").pack(side="left", pady=14)
    tk.Label(marca, text="Motor de Análisis de Correlación", font=fuente(12),
             bg=tema.PRIMARIO_OSCURO, fg="#D9C8D6").pack(side="left", padx=12)

    cont_usuario = tk.Frame(encabezado, bg=tema.PRIMARIO_OSCURO)
    cont_usuario.pack(side="right", padx=20)
    tk.Label(cont_usuario, text=f"● {get_usuario_actual()}", font=fuente(12),
             bg=tema.PRIMARIO_OSCURO, fg="white").pack(side="left", padx=12)
    Boton(cont_usuario, text="Cerrar sesión", variante="fantasma", font=fuente(11, "bold"),
          command=lambda: (ventana.destroy(), abrir_ventana_login())).pack(side="left")

    menu_lateral = tk.Frame(ventana, width=240, bg=tema.SUPERFICIE)
    menu_lateral.pack(side="left", fill="y")
    menu_lateral.pack_propagate(False)
    tk.Frame(ventana, width=1, bg=tema.BORDE).pack(side="left", fill="y")
    panel_derecho = tk.Frame(ventana, bg="white")
    panel_derecho.pack(side="right", expand=True, fill="both")

    construir_menu(panel_derecho, menu_lateral)
    from Interfaz.tab_resumen import mostrar_resumen
    mostrar_resumen(panel_derecho)
    ventana.mainloop()


def mostrar_formulario_registro(contenedor, al_volver):
    """Registro de cuenta dentro del panel derecho del login (misma ventana)."""
    for w in contenedor.winfo_children():
        w.destroy()

    tk.Label(contenedor, text="Crea tu cuenta", font=fuente(24, "bold"),
             bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w")
    tk.Label(contenedor, text="Completa tus datos para empezar a registrar tus síntomas.",
             font=fuente(12), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(anchor="w", pady=(2, 10))

    marco = tk.Frame(contenedor, bg=tema.SUPERFICIE)
    marco.pack(fill="x")
    marco.columnconfigure(0, weight=1, uniform="c")
    marco.columnconfigure(1, weight=1, uniform="c")

    entradas = {}
    campos = ["Nombre de usuario", "Contraseña", "Nombre", "Apellido", "Email", "Edad", "Género"]
    claves = ["usuario", "contrasena", "nombre", "apellido", "email", "edad", "genero"]
    pos = {"usuario": (0, 0, 1), "contrasena": (0, 1, 1), "nombre": (2, 0, 1), "apellido": (2, 1, 1),
           "email": (4, 0, 2), "edad": (6, 0, 1), "genero": (6, 1, 1)}
    genero_var = tk.StringVar(value="-- Seleccionar --")

    for et, key in zip(campos, claves):
        fila, col, span = pos[key]
        pad = 0 if span == 2 else ((0, 6) if col == 0 else (6, 0))
        Etiqueta(marco, et).grid(row=fila, column=col, columnspan=span, sticky="w", padx=pad, pady=(8, 4))
        if key == "genero":
            entrada = ttk.Combobox(marco, textvariable=genero_var, values=["Femenino", "Masculino", "Otro"],
                                   state="readonly", font=fuente(12))
        else:
            entrada = Entrada(marco, show="•" if key == "contrasena" else "")
        entrada.grid(row=fila + 1, column=col, columnspan=span, sticky="ew", padx=pad, ipady=6)
        entradas[key] = entrada
    entradas["usuario"].focus_set()

    def guardar():
        datos = {k: entradas[k].get().strip() for k in claves if k != "genero"}
        datos["genero"] = genero_var.get()
        try:
            if any(not v for v in datos.values()) or datos['genero'] == "-- Seleccionar --":
                raise ValueError("Por favor, complete todos los campos.")
            if datos['usuario'] in USUARIOS:
                raise ValueError("El nombre de usuario ya existe.")
            if "@" not in datos['email'] or "." not in datos['email']:
                raise ValueError("Email inválido.")
            datos['edad'] = int(datos['edad'])
            usuario = datos.pop("usuario")
            USUARIOS[usuario] = datos
            guardar_usuarios(USUARIOS)
            messagebox.showinfo("Registro Exitoso", f"Usuario '{usuario}' registrado. Ya puedes iniciar sesión.",
                                parent=contenedor)
            al_volver(usuario, datos["contrasena"])
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=contenedor)

    Boton(contenedor, text="Crear cuenta", command=guardar).pack(fill="x", pady=(22, 10))
    Boton(contenedor, text="← Ya tengo cuenta, iniciar sesión", variante="enlace",
          command=lambda: al_volver("", "")).pack()


def abrir_ventana_login():
    ventana = tk.Tk()
    ventana.title("MAC - Iniciar sesión")
    tema.configurar_estilos(ventana)
    ventana.geometry("980x640")
    ventana.resizable(False, False)

    izq = tk.Frame(ventana, width=440, height=640, bg=tema.PRIMARIO_OSCURO)
    izq.pack(side="left", fill="both")
    izq.pack_propagate(False)
    bloque = tk.Frame(izq, bg=tema.PRIMARIO_OSCURO)
    bloque.place(relx=0.12, rely=0.5, anchor="w")
    tk.Label(bloque, text="MAC", font=fuente(44, "bold"), bg=tema.PRIMARIO_OSCURO, fg="white").pack(anchor="w")
    tk.Label(bloque, text="Motor de Análisis de Correlación\npara Artritis Reumatoide", font=fuente(16),
             bg=tema.PRIMARIO_OSCURO, fg="#E9DDE7", justify="left").pack(anchor="w", pady=(4, 28))
    for linea in ("Registra tus síntomas en menos de un minuto",
                  "Recibe retroalimentación al instante",
                  "Descubre qué factores influyen en tu dolor"):
        fila = tk.Frame(bloque, bg=tema.PRIMARIO_OSCURO)
        fila.pack(anchor="w", pady=5)
        tk.Label(fila, text="●", font=fuente(10), bg=tema.PRIMARIO_OSCURO, fg=tema.ACENTO).pack(side="left")
        tk.Label(fila, text=linea, font=fuente(12), bg=tema.PRIMARIO_OSCURO, fg="#E9DDE7").pack(side="left", padx=10)
    tk.Label(bloque, text="No diagnostica ni receta: muestra asociaciones.\nCorrelación ≠ causalidad.",
             font=fuente(11), bg=tema.PRIMARIO_OSCURO, fg="#B9A5B6", justify="left").pack(anchor="w", pady=(34, 0))

    der = tk.Frame(ventana, width=540, height=640, bg=tema.SUPERFICIE)
    der.pack(side="right", fill="both")
    der.pack_propagate(False)
    cont = tk.Frame(der, bg=tema.SUPERFICIE)
    cont.place(relx=0.5, rely=0.5, anchor="center", width=400)

    def mostrar_login(usuario="andres", contrasena="1234"):
        ventana.unbind("<Return>")
        for w in cont.winfo_children():
            w.destroy()
        tk.Label(cont, text="Bienvenida de nuevo", font=fuente(24, "bold"),
                 bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w")
        tk.Label(cont, text="Inicia sesión para continuar con tu registro.", font=fuente(12),
                 bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(anchor="w", pady=(2, 24))

        Etiqueta(cont, "Usuario o email").pack(anchor="w", pady=(0, 6))
        entry_usuario = Entrada(cont)
        entry_usuario.pack(fill="x", ipady=8)
        entry_usuario.insert(0, usuario)
        Etiqueta(cont, "Contraseña").pack(anchor="w", pady=(16, 6))
        entry_contrasena = Entrada(cont, show="•")
        entry_contrasena.pack(fill="x", ipady=8)
        entry_contrasena.insert(0, contrasena)

        def verificar():
            u = entry_usuario.get().strip()
            c = entry_contrasena.get().strip()
            if u in USUARIOS and USUARIOS[u]["contrasena"] == c:
                set_usuario_actual(u)
                ventana.destroy()
                abrir_ventana_principal()
            else:
                messagebox.showerror("Error", "Usuario o contraseña incorrectos", parent=ventana)

        Boton(cont, text="Ingresar", command=verificar).pack(fill="x", pady=(26, 12))
        ventana.bind("<Return>", lambda _e: verificar())
        Boton(cont, text="¿No tienes cuenta? Regístrate aquí", variante="enlace",
              command=lambda: (ventana.unbind("<Return>"),
                               mostrar_formulario_registro(cont, mostrar_login))).pack()

    mostrar_login()
    ventana.mainloop()


if __name__ == "__main__":
    abrir_ventana_login()
