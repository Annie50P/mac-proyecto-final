# Interfaz/tab_registro.py
import tkinter as tk
from tkinter import ttk, messagebox
import datetime, os, csv
from .state import ruta_csv_actual
from ui import tema
from ui.tema import Boton, Entrada, fuente

def obtener_fecha_actual_espanol():
    ahora = datetime.datetime.now()
    dias = ["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]
    meses = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
    return f"{dias[ahora.weekday()]} {ahora.day} de {meses[ahora.month-1]}, {ahora.year}"

def generar_mensaje_retroalimentacion(datos):
    mensajes = ["¡Tu registro ha sido guardado con éxito!"]

    try:
        dolor = int(datos.get('dolor', 0))
        fatiga = int(datos.get('fatiga', 0))
    except ValueError:
        dolor, fatiga = 0, 0

    clima = datos.get('clima', '')
    dieta = datos.get('dieta', '')
    sueno = datos.get('sueno', '')
    actividad = datos.get('actividad', '')

    # Síntomas altos
    if dolor >= 4 or fatiga >= 4:
        mensajes.append("Vemos que hoy ha sido un día con síntomas elevados. Recuerda ser amable contigo mismo y descansar.")

    # Clima
    if clima in ["Lluvioso", "Húmedo"]:
        mensajes.append("Los días húmedos pueden intensificar la rigidez. Mantente abrigado y realiza estiramientos suaves.")

    # Dieta
    if dieta == "Inflamatoria":
        mensajes.append("Notamos una dieta pro-inflamatoria. Incluir más vegetales, granos integrales o pescado azul puede ayudar.")
    elif dieta == "Antiinflamatoria":
        mensajes.append("¡Excelente elección con una dieta antiinflamatoria! Es un gran apoyo para tu cuerpo.")

    # Sueño
    if sueno in ["Malo", "Horrible"]:
        mensajes.append(f"Un sueño '{sueno.lower()}' eleva la fatiga y el dolor. Prioriza higiene del sueño esta noche.")
    elif sueno in ["Excelente", "Bueno"]:
        mensajes.append("¡Qué bien esa buena noche de sueño! Mantener esa rutina te ayudará a estabilizar síntomas.")

    # Actividad
    if actividad == "Sí":
        mensajes.append("¡Felicidades por mantenerte activo! Cada movimiento cuenta.")
    else:
        if dolor < 3 and fatiga < 3:
            mensajes.append("En días suaves, una caminata corta puede ayudar a la movilidad.")
        else:
            mensajes.append("Hoy prioriza el descanso. Movilidad suave y pausas frecuentes.")

    return "\n\n- ".join(mensajes)

def mostrar_registro_diario(panel_contenedor: tk.Frame):
    for w in panel_contenedor.winfo_children():
        w.destroy()

    fecha_hoy = obtener_fecha_actual_espanol()

    marco_scroll = tema.pagina(panel_contenedor, "Registro diario",
                               f"{fecha_hoy} · Cuéntanos cómo te sentiste hoy. Toma menos de un minuto.")

    opciones_0_5 = [str(i) for i in range(6)]
    rigidez_var = tk.StringVar(value="0")
    dolor_var = tk.StringVar(value="0")
    inflamacion_var = tk.StringVar(value="0")
    fatiga_var = tk.StringVar(value="0")
    estado_animo_var = tk.StringVar(value="-- Seleccionar --")
    actividad_fisica_var = tk.StringVar(value="-- Seleccionar --")
    calidad_sueno_var = tk.StringVar(value="-- Seleccionar --")
    tipo_dieta_var = tk.StringVar(value="-- Seleccionar --")
    clima_actual_var = tk.StringVar(value="-- Seleccionar --")
    temperatura_var = tk.StringVar(value="")

    def campo(parent, texto, var, valores=None, fila=0, col=0, entrada=False):
        tk.Label(parent, text=texto, font=fuente(11, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO_SUAVE)\
            .grid(row=fila, column=col, sticky="w", padx=(0, 28), pady=(0, 6))
        if entrada:
            w = Entrada(parent, textvariable=var, width=22)
            w.grid(row=fila + 1, column=col, sticky="w", padx=(0, 28), pady=(0, 14), ipady=6)
        else:
            ttk.Combobox(parent, textvariable=var, values=valores, state="readonly", width=24,
                         font=fuente(12)).grid(row=fila + 1, column=col, sticky="w", padx=(0, 28), pady=(0, 14))

    sint_t = tema.tarjeta(marco_scroll, "Síntomas", "0 = nada · 5 = muy intenso. Toca un número.")
    sint = tk.Frame(sint_t, bg=tema.SUPERFICIE); sint.pack(anchor="w")
    for k, (texto, var, clave) in enumerate((("Dolor", dolor_var, "dolor_score"), ("Rigidez", rigidez_var, "rigidez_score"),
                                             ("Inflamación", inflamacion_var, "inflamacion_score"), ("Fatiga", fatiga_var, "fatiga_score"))):
        celda = tk.Frame(sint, bg=tema.SUPERFICIE)
        celda.grid(row=k // 2, column=k % 2, sticky="w", padx=(0, 48), pady=(0, 14))
        tk.Label(celda, text=texto, font=fuente(12, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO).pack(anchor="w", pady=(0, 6))
        tema.selector_escala(celda, var, tema.COLOR_SINTOMA[clave]).pack(anchor="w")

    fila_tarjetas = tk.Frame(marco_scroll, bg=tema.FONDO)
    fila_tarjetas.pack(fill="x", padx=36, pady=(0, 18))
    def subtarjeta(titulo, lado):
        m = tk.Frame(fila_tarjetas, bg=tema.SUPERFICIE, highlightthickness=1, highlightbackground=tema.BORDE, highlightcolor=tema.BORDE)
        m.pack(side="left", fill="both", expand=True, padx=lado)
        d = tk.Frame(m, bg=tema.SUPERFICIE); d.pack(fill="both", expand=True, padx=24, pady=20)
        tk.Label(d, text=titulo, font=fuente(15, "bold"), bg=tema.SUPERFICIE, fg=tema.TEXTO).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))
        return d
    entorno = subtarjeta("Clima y entorno", (0, 9))
    campo(entorno, "Tipo de clima", clima_actual_var, ["Soleado","Seco","Ventoso","Nublado","Lluvioso","Húmedo"], 1, 0)
    campo(entorno, "Temperatura (°C)", temperatura_var, fila=3, col=0, entrada=True)
    habitos = subtarjeta("Ánimo y hábitos", (9, 0))
    campo(habitos, "Estado de ánimo", estado_animo_var,
          ["Feliz","Tranquilo","Optimista","Neutral","Estresado","Ansioso","Irritable","Frustrado","Triste"], 1, 0)
    campo(habitos, "¿Actividad física?", actividad_fisica_var, ["Sí","No"], 1, 1)
    campo(habitos, "Calidad del sueño", calidad_sueno_var, ["Excelente","Bueno","Ok","Malo","Horrible"], 3, 0)
    campo(habitos, "Tipo de dieta", tipo_dieta_var, ["Antiinflamatoria","Balanceada","Inflamatoria"], 3, 1)

    def validar_y_guardar():
        obligatorios = [rigidez_var, dolor_var, inflamacion_var, fatiga_var,
                        estado_animo_var, actividad_fisica_var, calidad_sueno_var,
                        tipo_dieta_var, clima_actual_var]
        if "-- Seleccionar --" in [v.get() for v in obligatorios] or not temperatura_var.get():
            messagebox.showerror("Error", "Por favor, complete todos los campos.", parent=panel_contenedor)
            return
        try:
            float(temperatura_var.get().replace(",", "."))
        except ValueError:
            messagebox.showerror("Error", "La temperatura debe ser un número válido.", parent=panel_contenedor)
            return

        nueva_fila = [
            datetime.datetime.now().strftime("%Y-%m-%d"),
            clima_actual_var.get(),
            float(temperatura_var.get().replace(",", ".")),
            1 if actividad_fisica_var.get() == "Sí" else 0,
            calidad_sueno_var.get(),
            tipo_dieta_var.get(),
            rigidez_var.get(),
            dolor_var.get(),
            inflamacion_var.get(),
            fatiga_var.get(),
            estado_animo_var.get()
        ]
        nombre_archivo = ruta_csv_actual()
        try:
            existe = os.path.exists(nombre_archivo)
            with open(nombre_archivo, 'a', newline='', encoding='utf-8') as f:
                escritor = csv.writer(f)
                if not existe:
                    escritor.writerow([
                        'fecha','clima','temperatura_C','actividad_fisica','sueño','dieta_tipo',
                        'rigidez_score','dolor_score','inflamacion_score','fatiga_score','estado_animo'
                    ])
                escritor.writerow(nueva_fila)

            # Datos de feedback
            datos_fb = {
                "dolor": dolor_var.get(),
                "fatiga": fatiga_var.get(),
                "clima": clima_actual_var.get(),
                "dieta": tipo_dieta_var.get(),
                "sueno": calidad_sueno_var.get(),
                "actividad": actividad_fisica_var.get()
            }
            mensaje = generar_mensaje_retroalimentacion(datos_fb)
            items = mensaje.split("\n\n- ")[1:]
            tema.dialogo_registro(panel_contenedor, items, [
                ("Dolor", dolor_var.get(), tema.COLOR_SINTOMA["dolor_score"]),
                ("Rigidez", rigidez_var.get(), tema.COLOR_SINTOMA["rigidez_score"]),
                ("Inflamación", inflamacion_var.get(), tema.COLOR_SINTOMA["inflamacion_score"]),
                ("Fatiga", fatiga_var.get(), tema.COLOR_SINTOMA["fatiga_score"]),
            ])
        except Exception as e:
            messagebox.showerror("Error de Guardado", f"Ocurrió un error al guardar: {e}", parent=panel_contenedor)

    pie = tk.Frame(marco_scroll, bg=tema.FONDO)
    pie.pack(fill="x", padx=36, pady=(0, 30))
    Boton(pie, text="Guardar y analizar registro", font=fuente(13, "bold"),
          command=validar_y_guardar).pack(side="right")
    tk.Label(pie, text="Al guardar recibirás un mensaje con recomendaciones según tu día.",
             font=fuente(11), bg=tema.FONDO, fg=tema.TEXTO_SUAVE).pack(side="left")
