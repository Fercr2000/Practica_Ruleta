# Práctica: la Ruleta de Decisiones 🎡
## BLOQUE 2 — Que sea bonito (con `rich`)

**Requisito:** tener terminado y funcionando el bloque 1.
**Tiempo estimado:** una o dos tardes.
**Lo que vas a hacer:** coger tu programa, que ya funciona, y vestirlo.

---

## Antes de empezar

Si no has terminado el bloque 1, vuelve. En serio. Este bloque consiste en **cambiar cosas de un programa que ya funciona**, y si el de abajo no funciona, aquí no vas a arreglarlo, solo vas a añadir confusión encima.

Comprueba que tienes:

- [ ] Tu `ruleta.py` funcionando de principio a fin
- [ ] Una copia de seguridad, `ruleta_basica_mia.py`, para poder comparar el antes y el después
- [ ] El entorno virtual activado (el `(.venv)` en la terminal)

### Lo que vas a aprender aquí (que no es solo poner colores)

Este bloque parece de decoración, pero enseña tres cosas importantes de verdad:

1. **Qué es una librería y por qué se usan.** Vas a hacer con dos líneas lo que antes te costó diez, y vas a entender el porqué **porque ya escribiste las diez**.
2. **Cómo se lee una documentación.** Aquí no te voy a dar todo el código: te voy a decir qué buscar y dónde. Esa es la habilidad que de verdad separa a quien programa de quien copia.
3. **Refactorizar**, que es mejorar un código sin cambiar lo que hace. Es la mitad del trabajo real de un programador.

---

## Parte 0 — Instalar `rich`

### 0.1. ¿Qué es una librería?

Una **librería** es código que ha escrito otra persona y que tú puedes usar. Nada más. En vez de pintar la barra de carga a mano con `#`, usas la de alguien que ya la ha pulido durante años.

`rich` es una librería para poner bonita la terminal: colores, cajas, tablas, barras de progreso y animaciones. Está hecha por Will McGugan y la usa muchísima gente.

### 0.2. Instalarla

Con el `(.venv)` visible en la terminal:

```
pip install rich
```

`pip` es el instalador de paquetes de Python: le dices un nombre y lo descarga de internet y lo mete en tu cajita.

Comprueba que ha ido bien:

```
pip list
```

Debe aparecer `rich` en la lista.

> **Si sale `ModuleNotFoundError` más adelante**, casi siempre es que instalaste con el entorno desactivado, o que VS Code está usando otro Python. Revisa que aparezca el `(.venv)` y que en `Ctrl + Shift + P` → `Python: Select Interpreter` esté elegido el del `.venv`.

### 0.3. Guardar la lista de lo que necesita tu proyecto

Un detalle de profesional que cuesta un comando:

```
pip freeze > requirements.txt
```

Esto crea un archivo con la lista de todo lo instalado. Si mañana le pasas el proyecto a alguien, esa persona escribe `pip install -r requirements.txt` y tiene exactamente lo mismo que tú. Ábrelo y míralo, es solo texto.

### 0.4. El momento bonito

Ejecuta esto:

```
python -m rich
```

Sale una demostración a todo color de lo que sabe hacer la librería. **Eso** es lo que tienes ahora disponible. Míralo con calma y quédate con lo que te llame la atención.

---

## Parte 1 — Explorar antes de tocar nada

`rich` trae demos de regalo. Cada una es un comando de terminal. Ejecútalas todas antes de escribir una sola línea: media hora aquí te ahorra buscar a ciegas después.

| Comando | Qué te enseña |
|---|---|
| `python -m rich` | Demo general de todo |
| `python -m rich.spinner` | **La galería de spinners animándose todos a la vez** |
| `python -m rich.color` | Todos los colores con nombre que existen |
| `python -m rich.emoji` | Todos los emojis con su nombre para usar en el texto |
| `python -m rich.panel` | Ejemplos de paneles (las cajas con borde) |
| `python -m rich.progress` | Ejemplos de barras de progreso |
| `python -m rich.box` | Los estilos de borde para paneles y tablas |
| `python -m rich.table` | Ejemplos de tablas |
| `python -m rich.style` | Cómo se combinan colores y estilos |
| `python -m rich.rule` | Líneas separadoras con título |
| `python -m rich.text` | Cosas que se pueden hacer con el texto |

El de los spinners es el más divertido: te los enseña todos moviéndose. Los hay de relojes, lunas, planetas, puntitos, barritas y bastantes tonterías más. **Elige el tuyo ahora** y apunta el nombre, lo vas a necesitar.

> **Nota:** estas demos son animaciones, así que tienen que ejecutarse en una terminal de verdad. Si las lanzas desde otro sitio raro puede que no se vean.

Y la documentación oficial, que vas a usar mucho: **https://rich.readthedocs.io**

Ábrela y busca "Progress". No entiendas todo, no hace falta. Solo acostúmbrate a que existe y a que la respuesta a casi todo está ahí. Leer documentación es incómodo al principio y luego es tu superpoder.

---

## Parte 2 — El plan del bloque

Vas a sustituir cada pieza casera por su equivalente de `rich`, **de una en una y ejecutando entre medias**:

```
        TU VERSIÓN                          CON RICH
─────────────────────────────────────────────────────────────────
print("hola")                     →   console.print("hola")
input("1. ")                      →   console.input("[green]1.[/green] ")
print("=" * 40)                   →   Panel(...)
print("#", end="", flush=True)    →   Progress(...) con barra y spinner
"LA GANADORA".center(40)          →   Panel(..., title="La ganadora")
```

Fíjate en que **la lógica no cambia nada**. El `while`, el `if/elif/else`, el `random.choice`, la lista: todo eso se queda exactamente igual. Solo cambian las líneas que muestran cosas.

Eso es una señal de que tu programa estaba bien organizado: si la parte de "pensar" y la de "mostrar" están separadas, puedes cambiar una sin tocar la otra. Cuando en el futuro alguien te hable de *separar la lógica de la presentación*, es esto.

---

## Parte 3 — Paso a paso

Igual que en el bloque 1: **un paso, ejecutar, siguiente paso.**

---

### Paso 1 — La consola

Arriba del archivo, con los otros `import`:

```python
from rich.console import Console

console = Console()
```

Esa línea crea tu "pantalla" de `rich`. A partir de ahora todo lo que quieras mostrar bonito sale por ahí.

Ahora prueba la diferencia:

```python
print("Esto va [bold cyan]sin[/bold cyan] colores")
console.print("Esto va [bold cyan]con[/bold cyan] colores")
```

Ejecuta y mira. En la primera línea las etiquetas salen literalmente escritas; en la segunda, hacen efecto.

**Tu tarea:** cambia **todos** los `print` de tu programa por `console.print`. De momento sin colores, solo el cambio. Ejecuta y comprueba que todo sigue igual que antes.

> Esto es *refactorizar*: cambiar cómo está escrito el código sin cambiar lo que hace. Si al terminar el programa se comporta exactamente igual, lo has hecho bien.

---

### Paso 2 — Colores

Las etiquetas van entre corchetes, se abren y se cierran:

```python
console.print("[bold cyan]Hola[/bold cyan]")
console.print("[red]Cuidado[/red] y esto normal")
console.print("[yellow]Aviso[/yellow]")
console.print("[dim]Esto en gris apagado[/dim]")
```

Estilos que puedes combinar: `bold`, `italic`, `underline`, `dim`, `strike`, y cualquier color de `python -m rich.color`. También fondos: `[white on blue]`.

**Tu tarea:** dale color a tres cosas.

- El número de cada opción cuando lo pides
- El aviso de "esa ya estaba" (algo que llame la atención sin agobiar)
- El aviso de "no has escrito nada"

**Elige tú la paleta.** Que no se parezca a la mía. Abre `python -m rich.color`, busca colores que te gusten juntos y compón. Esto no es relleno: elegir bien los colores para que la información importante destaque es una decisión de diseño de verdad, y se aprende probando.

> **Cuidado con un detalle:** si tu texto lleva corchetes de verdad (por ejemplo dibujaste la barra con `[####]`), `rich` va a intentar interpretarlos como una etiqueta. Se escapan doblándolos: `[[` y `]]`.

---

### Paso 3 — Pedir datos con color

`console.input()` funciona igual que `input()`, pero admite etiquetas:

```python
entrada = console.input(f"  [bold green]{numero}.[/bold green] ")
```

**Tu tarea:** cambia el `input()` de tu bucle por `console.input()`.

---

### Paso 4 — Paneles

Un panel es una caja con borde, título y contenido. Sustituye a tus marcos de `=` y `-`:

```python
from rich.panel import Panel

console.print(Panel("Contenido de la caja",
                    title="Un título",
                    border_style="cyan"))
```

Prueba también:

```python
console.print(Panel("Texto", title="Título", border_style="green", padding=(1, 4)))
```

`padding=(1, 4)` es "1 línea de aire arriba y abajo, 4 espacios a los lados". Cámbialo y mira qué pasa.

**Tu tarea:**

1. Mete la bienvenida (título + instrucciones) en un panel.
2. Mete la ganadora en otro panel, con `title="🏆 La ganadora es"`.

Para saltos de línea dentro del panel, usa `\n`:

```python
Panel("Primera línea\nSegunda línea", title="Ejemplo")
```

Prueba distintos bordes: `python -m rich.box` te enseña los que hay (`ROUNDED`, `DOUBLE`, `HEAVY`...). Se usan así:

```python
from rich import box
console.print(Panel("Hola", box=box.DOUBLE))
```

---

### Paso 5 — La barra de progreso de verdad

Aquí está la chicha del bloque. Compara mentalmente con la tuya mientras lo lees:

```python
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn

with Progress(
    SpinnerColumn(spinner_name="clock"),
    TextColumn("[bold cyan]Girando la ruleta..."),
    BarColumn(bar_width=30, complete_style="cyan"),
    console=console,
    transient=True,
) as progreso:
    tarea = progreso.add_task("girar", total=100)
    for paso in range(40):
        time.sleep(0.075)
        progreso.update(tarea, advance=2.5)
```

Léelo despacio, línea a línea:

- **`Progress(...)`** monta la barra con las columnas que le pidas, **en el orden en que se las pidas**. Prueba a cambiar el orden y lo verás.
- **`SpinnerColumn`** es el bicho que da vueltas. `spinner_name` es el que elegiste en la galería.
- **`TextColumn`** es el texto de al lado.
- **`BarColumn`** es la barra en sí.
- **`with ... as progreso:`** significa "mientras dure este bloque, la barra está viva; al salir, se limpia sola". El `with` aparecerá mucho en tu vida (archivos, conexiones); de momento quédate con la idea de "abrir algo y cerrarlo solo".
- **`add_task(..., total=100)`** crea una tarea que estará completa al llegar a 100.
- **`advance=2.5`**, cuarenta veces, suma 100. Ahí está la cuenta.
- **`transient=True`** hace que la barra desaparezca al terminar. Quítalo y mira la diferencia; decide cuál te gusta más.

**Tu tarea:** sustituye tu barra de `#` por esta, **usando tus constantes `SEGUNDOS` y `PASOS`** en lugar de los números sueltos. Tendrás que calcular dos cosas:

```
espera en cada paso  =  SEGUNDOS entre PASOS
avance en cada paso  =  100 entre PASOS
```

Escríbelo con esos dos cálculos arriba del bucle, con nombres claros, y usa las variables dentro. Si `PASOS` es 40 y `SEGUNDOS` es 3, comprueba a mano que los números salen: 0.075 y 2.5.

**Prueba a romperlo:** pon `SEGUNDOS = 10`. ¿Sigue cuadrando la barra al 100%? Si has hecho bien los cálculos, sí, sin tocar nada más. Ese es exactamente el premio de no dejar números sueltos por ahí.

Otras columnas que puedes añadir, por si te apetece investigar en la documentación: `TimeRemainingColumn` (cuánto queda), `TaskProgressColumn` (el porcentaje).

---

### Paso 6 — Emojis y detalles

`rich` entiende nombres de emoji entre dos puntos:

```python
console.print("Vamos allá :rocket: y con suerte :four_leaf_clover:")
```

Los nombres salen todos con `python -m rich.emoji`.

**Tu tarea:** ponle un emoji al título y otro al panel de la ganadora. Sin pasarse: dos o tres en todo el programa, no quince.

Otro detalle bonito, la línea separadora con título:

```python
console.rule("[bold cyan]Sorteo")
```

---

### Paso 7 — Repasar el conjunto

Ejecuta el programa entero varias veces y míralo con ojo crítico:

- ¿Hay demasiados colores? Menos es más. Si todo destaca, no destaca nada.
- ¿Se entiende de un vistazo qué te está pidiendo y qué te está diciendo?
- ¿El tiempo de carga es agradable o se hace largo? Ajusta `SEGUNDOS`.
- ¿Los imports están todos juntos arriba?
- ¿Sigue funcionando el caso de cero opciones y el de una sola? (Se olvidan siempre al reformar.)

Abre al lado tu `ruleta_basica_mia.py` y compáralos. Mismo programa, misma lógica, otra cara. Eso es lo que hace una librería.

---

### Paso 8 — Retos opcionales

Por orden de dificultad. Coge los que te apetezcan, o inventa otros:

**Fácil**
- Un mensaje distinto según cuántas opciones haya: con 2, "duelo"; con 10, "esto va a estar reñido".
- Mostrar la lista completa de opciones antes de sortear, para confirmar.
- Cambiar el spinner y los colores hasta que la salida sea inconfundiblemente tuya.

**Medio**
- Una cuenta atrás de "3... 2... 1..." antes de destapar la ganadora, con `time.sleep` entre número y número.
- Una tabla (`rich.table`) con todas las opciones numeradas antes del sorteo.
- Preguntar al final si quiere volver a sortear con las mismas opciones. Ojo, que esto es más difícil de lo que parece: necesitas otro bucle alrededor de la parte del sorteo.

**Difícil**
- **Barra con degradado**: que los caracteres de la barra vayan cambiando de color poco a poco, de un cian oscuro a uno claro. `rich` no lo trae de serie, así que hay que fabricar una columna propia. Necesitas crear una **clase**, que es un concepto que todavía no has visto. Si te apetece pelearte con ello, adelante y pregunta; y si no, déjalo apuntado para dentro de unas semanas. Estará ahí esperándote.

---

## Parte 4 — Errores típicos de este bloque

| Lo que ves | Qué significa | Qué hacer |
|---|---|---|
| `ModuleNotFoundError: No module named 'rich'` | Python no encuentra la librería | ¿Está el `(.venv)` en la terminal? Actívalo y reinstala. Revisa también el intérprete elegido en VS Code |
| Los colores salen escritos como `[bold]` | Estás usando `print` normal | Tiene que ser `console.print` |
| `MarkupError` | Una etiqueta mal cerrada, o corchetes de texto que `rich` intenta interpretar | Revisa que cada `[x]` tenga su `[/x]`. Si son corchetes literales, dóblalos: `[[` `]]` |
| La barra no llega al 100% | Los `advance` no suman `total` | Multiplica el avance por los pasos y comprueba que da 100 |
| La barra parpadea o se descoloca | Estás haciendo `print` dentro del bloque `with` | Saca los `print` fuera, o usa `progreso.console.print` |
| `ImportError: cannot import name ...` | Has escrito mal el nombre de lo que importas | Ojo a las mayúsculas: es `Progress`, no `progress` |
| Todo va bien pero no se ven los colores | Alguna terminal antigua no los soporta | Prueba la terminal integrada de VS Code |

Y el método de siempre: leer el error entero, `print` por en medio, comentar trozos, buscar el mensaje en internet, y contárselo al patito de goma.

---

## Parte 5 — Preguntas finales

1. ¿Qué es una librería, con tus palabras?
2. ¿Para qué sirve el entorno virtual y qué pasaría si instalas todo sin él?
3. ¿Qué diferencia hay entre `print` y `console.print`?
4. En el bloque 1 hiciste la barra con `#` y `flush=True`. ¿Qué está haciendo `rich` por ti ahora? ¿Crees que por dentro hace algo muy distinto?
5. Si `SEGUNDOS = 5` y `PASOS = 50`, ¿qué valores tienen que salir en los dos cálculos de la barra?
6. ¿Por qué la lógica del programa (el `while`, el `if`, el `random.choice`) no ha cambiado nada en todo este bloque? ¿Qué te dice eso sobre cómo estaba escrito?
7. ¿Qué hace `transient=True` y cuándo lo querrías quitar?

Y ahora sí, abre mi `ruleta.py` y compáralo con el tuyo. Habrá cosas distintas y está bien: no hay una única forma correcta. Fíjate solo en si hay algún detalle que a ti no se te había ocurrido, y quédate con lo que te convenza.

---

## Chuleta rápida de `rich`

```python
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn

console = Console()

# TEXTO CON COLOR
console.print("[bold cyan]Hola[/bold cyan]")
console.print("[red]Error[/red] normal [dim]apagado[/dim]")
console.print("Con emoji :rocket:")

# PEDIR DATOS
respuesta = console.input("[green]Escribe: [/green]")

# CAJAS
console.print(Panel("Contenido", title="Título", border_style="cyan"))
console.print(Panel("Contenido", padding=(1, 4)))

# LÍNEA SEPARADORA
console.rule("[bold]Sección")

# BARRA DE PROGRESO
with Progress(
    SpinnerColumn(spinner_name="clock"),
    TextColumn("[bold cyan]Cargando..."),
    BarColumn(bar_width=30, complete_style="cyan"),
    console=console,
    transient=True,
) as progreso:
    tarea = progreso.add_task("carga", total=100)
    for paso in range(PASOS):
        time.sleep(espera_por_paso)
        progreso.update(tarea, advance=avance_por_paso)
```

**Comandos para explorar:**
```
python -m rich          python -m rich.spinner    python -m rich.color
python -m rich.emoji    python -m rich.panel      python -m rich.progress
python -m rich.box      python -m rich.table      python -m rich.rule
```

**Documentación:** https://rich.readthedocs.io

---

Cuando termines vas a tener un programa que de verdad se usa para decidir la cena, hecho por ti, y bonito. Eso la primera semana de programar no lo tiene todo el mundo. 🎡
