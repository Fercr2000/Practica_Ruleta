"""
Ruleta de decisiones
--------------------
Pide opciones una a una. Cuando termines, pulsa Enter en blanco (o escribe "fin")
y sortea una ganadora.

Instalar:  pip install rich
Ejecutar:  python ruleta.py
"""

import random
import time

from rich.color import Color
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, ProgressColumn, SpinnerColumn, TextColumn
from rich.style import Style
from rich.text import Text

console = Console()


# AJUSTES  (cambia estos números y ejecuta otra vez para ver qué pasa) --------

SEGUNDOS_SPINNER = 3.0    # cuánto dura la carga
PASOS_SPINNER = 60        # en cuántos trocitos se divide esa carga
ANCHO_BARRA = 34          # cuántos caracteres mide la barra

# Los dos colores del degradado, en (rojo, verde, azul) de 0 a 255.
CIAN_OSCURO = (0, 90, 120)
CIAN_CLARO = (140, 255, 255)


# BARRA CON DEGRADADO --------------------------------------------------------
# rich no trae barras con degradado, así que nos hacemos una.
# Es una barra normal, sólo que pintamos cada carácter de un color un poco
# distinto al anterior: los primeros oscuros y los últimos claros.

def mezclar_colores(color_a, color_b, avance):
    """Devuelve un color entre color_a y color_b.

    avance = 0.0 -> color_a
    avance = 1.0 -> color_b
    avance = 0.5 -> justo en medio de los dos
    """
    rojo = color_a[0] + (color_b[0] - color_a[0]) * avance
    verde = color_a[1] + (color_b[1] - color_a[1]) * avance
    azul = color_a[2] + (color_b[2] - color_a[2]) * avance
    return Color.from_rgb(rojo, verde, azul)


class BarraDegradada(ProgressColumn):
    """Columna de barra que pinta cada carácter de un color distinto."""

    def render(self, tarea):
        # Cuántos caracteres van pintados ya
        porcentaje = tarea.completed / tarea.total
        pintados = int(ANCHO_BARRA * porcentaje)

        barra = Text()
        for posicion in range(ANCHO_BARRA):
            if posicion < pintados:
                avance = posicion / (ANCHO_BARRA - 1)
                color = mezclar_colores(CIAN_OSCURO, CIAN_CLARO, avance)
                barra.append("━", style=Style(color=color))
            else:
                barra.append("━", style="grey23")   # parte todavía vacía
        return barra


# 1. PEDIR LAS OPCIONES ------------------------------------------------------

console.print(Panel(
    'Escribe una opción y pulsa Enter.\n'
    'Cuando hayas terminado, pulsa [bold cyan]Enter[/bold cyan] en blanco '
    'o escribe [bold cyan]fin[/bold cyan].',
    title="🎡  Ruleta de decisiones",
    border_style="cyan",
))

opciones = []

while True:
    numero = len(opciones) + 1
    entrada = console.input(f"  [bold green]{numero}.[/bold green] ")
    entrada = entrada.strip()

    if entrada == "" or entrada.lower() == "fin":
        break

    if entrada in opciones:
        console.print("     [yellow]Esa ya estaba.[/yellow]")
        continue

    opciones.append(entrada)


# 2. COMPROBAR QUE HAY OPCIONES SUFICIENTES ----------------------------------

if len(opciones) == 0:
    console.print("[red]No has escrito ninguna opción.[/red]")

elif len(opciones) == 1:
    console.print(f"\n[yellow]Solo hay una opción:[/yellow] [bold]{opciones[0]}[/bold]")

else:
    console.print(f"\n[dim]{len(opciones)} opciones en juego.[/dim]\n")

    # 3. ELEGIR LA GANADORA --------------------------------------------------
    # Esta es la línea que decide de verdad. Todo lo demás es presentación.
    ganadora = random.choice(opciones)

    # 4. RELOJ + BARRA DE CARGA ----------------------------------------------
    # La idea de cualquier carga es siempre la misma:
    # repetir muchas veces "espera un poquito y avanza un poquito".
    # Si dura 3 segundos partidos en 60 pasos, cada paso espera 3/60 = 0.05 s
    # y avanza 100/60 = 1.67 por ciento.

    espera_por_paso = SEGUNDOS_SPINNER / PASOS_SPINNER
    avance_por_paso = 100 / PASOS_SPINNER

    with Progress(
        SpinnerColumn(spinner_name="clock"),
        TextColumn("[bold cyan]Girando la ruleta..."),
        BarraDegradada(),
        console=console,
        transient=True,      # la barra desaparece al acabar
    ) as progreso:
        tarea = progreso.add_task("girar", total=100)

        for paso in range(PASOS_SPINNER):
            time.sleep(espera_por_paso)
            progreso.update(tarea, advance=avance_por_paso)

    # 5. ENSEÑAR LA GANADORA -------------------------------------------------
    console.print()
    console.print(Panel(
        f"[bold white]{ganadora}[/bold white]",
        title="🏆  La ganadora es",
        border_style="green",
        padding=(1, 4),
    ))
