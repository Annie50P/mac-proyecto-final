# Interfaz/tab_perfil.py
import json
import tkinter as tk
from tkinter import messagebox
from .state import get_usuario_actual, ruta_usuarios_json
from ui import tema
from ui.tema import Boton, Entrada, fuente

def _cargar_usuarios():
    ruta = ruta_usuarios_json()
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def _guardar_usuarios(usuarios: dict):
    ruta = ruta_usuarios_json()
    try:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(usuarios, f, indent=4, ensure_ascii=False)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo guardar usuarios: {e}")

def mostrar_perfil(panel_contenedor: tk.Frame):
    for w in panel_contenedor.winfo_children():
        w.destroy()

    usuario = get_usuario_actual()
    usuarios = _cargar_usuarios()
    datos = usuarios.get(usuario, {
        "contrasena": "",
        "nombre": "",
        "apellido": "",
        "email": "",
        "edad": "",
        "genero": "",
    })

    cuerpo = tema.pagina(panel_contenedor, "Mi perfil", "Tus datos personales. Se usan solo dentro de esta app.", scroll=False)
    cont = tema.tarjeta(cuerpo)
    cabecera = tk.Frame(cont, bg=tema.SUPERFICIE); cabecera.pack(fill="x", pady=(0, 18))
    iniciales = ((datos.get("nombre", "") or usuario or "?")[:1] + (datos.get("apellido", "") or "")[:1]).upper()
    tk.Label(cabecera, text=iniciales, font=fuente(20, "bold"), bg=tema.PRIMARIO, fg="white", width=3, pady=10).pack(side="left")
    info = tk.Frame(cabecera, bg=tema.SUPERFICIE); info.pack(side="left", padx=16)
    tk.Label(info, text=f"{datos.get('nombre', '')} {datos.get('apellido', '')}".strip() or usuario,
             font=fuente(17, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w")
    tk.Label(info, text=f"@{usuario}", font=fuente(12), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE).pack(anchor="w")
    form = tk.Frame(cont, bg=tema.SUPERFICIE)
    form.pack(fill="x")

    # Vars
    nombre_var   = tk.StringVar(value=datos.get("nombre", ""))
    apellido_var = tk.StringVar(value=datos.get("apellido", ""))
    email_var    = tk.StringVar(value=datos.get("email", ""))
    edad_var     = tk.StringVar(value=str(datos.get("edad", "")))
    genero_var   = tk.StringVar(value=datos.get("genero", ""))

    campos = [
        ("Nombre:", nombre_var),
        ("Apellido:", apellido_var),
        ("Email:", email_var),
        ("Edad:", edad_var),
        ("Género:", genero_var),
    ]
    for i, (txt, var) in enumerate(campos):
        f, c = (i // 2) * 2, i % 2
        tk.Label(form, text=txt.rstrip(":"), font=fuente(11, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE)\
          .grid(row=f, column=c, sticky="w", padx=(0, 28), pady=(0, 6))
        Entrada(form, textvariable=var, width=34)\
          .grid(row=f + 1, column=c, sticky="w", padx=(0, 28), pady=(0, 16), ipady=6)

    def guardar():
        try:
            if not all(v.get().strip() for _, v in campos):
                raise ValueError("Ningún campo puede estar vacío.")
            if "@" not in email_var.get() or "." not in email_var.get():
                raise ValueError("El formato del email no es válido.")
            edad = int(edad_var.get())

            usuarios.setdefault(usuario, {})
            usuarios[usuario].update({
                "nombre": nombre_var.get().strip(),
                "apellido": apellido_var.get().strip(),
                "email": email_var.get().strip(),
                "edad": edad,
                "genero": genero_var.get().strip(),
            })
            _guardar_usuarios(usuarios)
            messagebox.showinfo("Actualización Exitosa",
                                "La información de tu perfil ha sido guardada.",
                                parent=panel_contenedor)
        except ValueError as e:
            messagebox.showerror("Error de Validación", str(e), parent=panel_contenedor)

    Boton(cont, text="Guardar cambios", font=fuente(13, "bold"), command=guardar).pack(anchor="w", pady=(6, 0))
