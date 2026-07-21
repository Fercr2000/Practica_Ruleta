# Práctica: la Ruleta de Decisiones 🎡
## BLOQUE 1 — Que funcione (solo Python, sin adornos)

**Nivel:** primeros días programando
**Tiempo estimado:** 2 o 3 tardes, sin prisa
**Lo que vas a construir:** un programa que te pregunta opciones ("pizza", "sushi", "kebab"), se lo piensa un momento, y elige una al azar.

---

## Cómo está organizada esta práctica

La práctica tiene **dos bloques**, y van en este orden por un motivo importante:

| | |
|---|---|
| **Bloque 1** (este) | Que **funcione**. Solo Python y `print`. Sin librerías, sin colores, sin nada. |
| **Bloque 2** (después) | Que sea **bonito**. Coges el programa que ya funciona y lo vistes con la librería `rich`. |

Esta separación no es un capricho. Es como se trabaja de verdad:

> **Primero que funcione, luego que sea bonito. Nunca al revés.**

Si mezclas las dos cosas desde el principio, cuando algo falle no vas a saber si el fallo está en tu lógica o en el adorno, y te vas a atascar el doble. Con un programa que ya funciona en la mano, embellecerlo es un paseo.

Además hay una ventaja pedagógica: en el bloque 2 vas a ver **la misma cosa hecha de dos maneras**, y ahí es cuando de verdad entiendes qué está haciendo la librería por ti.

### Sobre el código de referencia

Tienes un archivo `ruleta_basica.py`, que es mi versión de este bloque. Te pido un favor: **no lo abras todavía**. Escribe tú la tuya primero, aunque te quede distinta, aunque uses otros nombres de variable, aunque tardes tres veces más. La referencia es para mirarla **al final** y comparar, no para copiar.

Programar no se aprende leyendo código, se aprende escribiéndolo, equivocándose y arreglándolo. El rato que pasas atascada es literalmente el rato en el que estás aprendiendo. No es tiempo perdido, es la clase.

Y una regla de oro para todo el documento: **si algo no lo entiendes, pruébalo**. Abre Python, escribe la línea, mira qué pasa. Es imposible romper nada.

---

## Parte 0 — Preparar el terreno

### 0.1. ¿Qué es un entorno virtual y por qué me obligan a hacerlo?

En este bloque no vamos a instalar nada, pero el entorno lo montamos ya, porque en el bloque 2 hará falta y porque conviene que lo tengas como costumbre desde el primer día.

Cuando instalas una herramienta extra para Python, esa herramienta se guarda en algún sitio de tu ordenador. Si la instalas "a lo bruto", va al Python general del sistema. Con un proyecto no pasa nada. Pero cuando tengas cinco, uno necesitará la versión 2 de algo y otro la versión 5, se pisarán entre ellos y tendrás un lío considerable.

Un **entorno virtual** (o *venv*) es una cajita aislada para un solo proyecto. Dentro instalas lo que quieras y no afecta a nada de fuera. Si algún día se estropea, borras la carpeta y la vuelves a crear. Cero drama.

> **Mentalidad:** una carpeta de proyecto = un entorno virtual. Siempre. Es un gesto de 20 segundos que te ahorra tardes enteras.

### 0.2. Crear la carpeta del proyecto

1. Crea una carpeta en tu ordenador llamada `ruleta`.
2. Abre VS Code.
3. `Archivo` → `Abrir carpeta...` → elige la carpeta `ruleta`.

Importante: abre **la carpeta**, no un archivo suelto. VS Code trabaja por carpetas y muchas cosas (como detectar el entorno) solo funcionan bien así.

### 0.3. Crear el entorno virtual

Abre la terminal dentro de VS Code:

- Menú `Terminal` → `Nueva terminal`
- O el atajo `Ctrl + ñ` (varía según el teclado)

Se abre un panel abajo. Ahí escribes comandos y pulsas Enter.

**Windows:**
```
python -m venv .venv
```

**Mac / Linux:**
```
python3 -m venv .venv
```

Tarda unos segundos y aparece una carpeta `.venv` en tu proyecto. **Nunca toques nada de dentro.** Es del ordenador, no tuya.

> ¿Por qué el punto delante en `.venv`? Por convención, los nombres que empiezan por punto son archivos "de fontanería" que las herramientas ocultan para no molestar. No tiene ningún efecto mágico.

### 0.4. Activar el entorno

Crear la caja no es lo mismo que entrar en ella. Hay que **activarla**:

**Windows (PowerShell):**
```
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```
.venv\Scripts\activate.bat
```

**Mac / Linux:**
```
source .venv/bin/activate
```

Sabrás que ha funcionado porque al principio de la línea aparece `(.venv)`:

```
(.venv) C:\Users\tu\ruleta>
```

Ese `(.venv)` es tu semáforo verde. Hay que activarlo **cada vez que abras una terminal nueva**.

> **Error típico en Windows:** *"No se puede cargar el archivo... la ejecución de scripts está deshabilitada"*. Windows bloquea scripts por seguridad. Se arregla ejecutando una vez esto en PowerShell y respondiendo `S`:
> ```
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

### 0.5. Decirle a VS Code cuál es tu Python

1. Pulsa `Ctrl + Shift + P` (paleta de comandos).
2. Escribe `Python: Select Interpreter`.
3. Elige el que ponga `.venv` (suele salir como *Recommended*).

También te conviene instalar la extensión **Python** de Microsoft si no la tienes (icono de cuadraditos en la barra izquierda → buscar "Python").

### 0.6. Comprobar que todo va

Crea un archivo `ruleta.py` y escribe dentro:

```python
print("Hola, aquí empieza todo")
```

Ejecútalo desde la terminal:

```
python ruleta.py
```

Si sale el mensaje, ya está todo listo. Si no, no sigas: arregla esto primero.

---

## Parte 1 — Los ingredientes que vas a necesitar

Antes de montar nada, vamos a ver las piezas por separado. Crea un archivo `pruebas.py` y ve probando cada cosa. Ese archivo es tu banco de trabajo: cuando algo no te salga en el programa grande, vuelve aquí y pruébalo aislado.

### 1.1. La lista: la estructura de datos de esta práctica

Una **estructura de datos** es simplemente una forma de guardar varias cosas juntas de manera ordenada. Aquí solo necesitas una: la **lista**.

Una lista es una fila de cajones numerados. Se escribe con corchetes:

```python
opciones = ["pizza", "sushi", "kebab"]
```

Cosas que puedes hacerle:

```python
opciones = []                      # lista vacía, así empezarás siempre

opciones.append("pizza")           # añadir al final
opciones.append("sushi")

print(opciones)                    # ['pizza', 'sushi']
print(len(opciones))               # 2  -> cuántos elementos tiene
print(opciones[0])                 # 'pizza'  -> el primero
print(opciones[1])                 # 'sushi'
print("pizza" in opciones)         # True  -> ¿está ya dentro?
```

Tres avisos que le dan un disgusto a todo el mundo la primera semana:

1. **Se empieza a contar en cero.** El primero es `opciones[0]`, no `opciones[1]`. Sí, es raro. Sí, te acostumbras.
2. **`append` modifica la lista, no devuelve una nueva.** Se escribe `opciones.append("pizza")` a secas. Si escribes `opciones = opciones.append("pizza")` te cargas la lista (se queda en `None`).
3. **Una lista vacía es "falsa".** `if opciones:` significa "si la lista tiene algo". Útil y muy usado.

> **Para pensar:** ¿por qué una lista y no tres variables `opcion1`, `opcion2`, `opcion3`? Porque no sabes cuántas opciones va a escribir el usuario. Podrían ser 2 o 40. Una lista crece sola; las variables sueltas no. Esa es exactamente la razón por la que existen las estructuras de datos.

### 1.2. Pedir datos al usuario

```python
nombre = input("¿Cómo te llamas? ")
print("Hola", nombre)
```

`input()` para el programa, espera a que escribas algo y pulses Enter, y te devuelve **siempre texto** (aunque escribas un número).

Un método imprescindible cuando pides texto:

```python
entrada = "  pizza  "
print(entrada.strip())      # 'pizza'  -> quita espacios de los lados
```

`.strip()` limpia los espacios que la gente mete sin querer. Sin él, `" pizza"` y `"pizza"` serían dos opciones distintas para el programa.

Otro que te vendrá bien:

```python
print("FIN".lower())        # 'fin'  -> todo a minúsculas
```

Así, si el usuario escribe `FIN`, `Fin` o `fin`, lo tratas igual. Se llama **normalizar**, y se hace constantemente.

### 1.3. Juntar texto para mostrarlo

Vas a querer mostrar cosas como `3. ` o `Hay 5 opciones`. Hay dos formas:

```python
numero = 3

# Forma 1: pegando trozos con +  (¡solo funciona entre textos!)
print("  " + str(numero) + ". ")

# Forma 2: f-string, mucho más cómoda
print(f"  {numero}. ")
```

La `f` delante de las comillas significa "aquí dentro puedes meter variables entre llaves". Es la forma moderna y la que vas a usar siempre. Fíjate en que en la forma 1 hace falta `str(numero)` para convertir el número en texto; con la f-string eso se hace solo.

Y un par de trucos de texto que dan mucho juego para dibujar cosas sin librerías:

```python
print("=" * 40)                  # ======================================== 
print("HOLA".center(40))         # centra el texto en 40 caracteres
print("hola".upper())            # HOLA
```

### 1.4. Repetir hasta que pase algo: el `while`

Un `for` sirve cuando sabes cuántas vueltas vas a dar. Aquí **no lo sabes**: el usuario escribirá las opciones que le dé la gana. Para eso está el `while`:

```python
while True:
    texto = input("Escribe algo (o 'fin'): ")
    if texto == "fin":
        break          # rompe el bucle y sigue con el resto del programa
    print("Has escrito:", texto)
```

`while True` significa "repite para siempre". Da un poco de miedo, pero es correcto y muy común: el `break` es la puerta de salida.

> **Si se te va de las manos** y el programa no para nunca: `Ctrl + C` en la terminal lo corta. Te va a pasar. A todo el mundo le pasa.

También existe `continue`, que significa "esta vuelta la doy por terminada, vuelve arriba". Te servirá para el caso de la opción repetida.

### 1.5. Elegir al azar

```python
import random

opciones = ["pizza", "sushi", "kebab"]
print(random.choice(opciones))
```

`random.choice()` coge un elemento al azar de una lista. Eso es. **Toda la lógica de tu ruleta es esta línea.** El resto del programa es presentación.

Vale la pena que lo interiorices ahora: en casi cualquier programa real, la parte que "hace lo importante" es diminuta, y el 90% del código es interfaz, avisos y casos raros. Es normal y no significa que lo estés haciendo mal.

### 1.6. Esperar

```python
import time

print("Un momento...")
time.sleep(2)          # se queda parado 2 segundos
print("¡Ya!")
```

`sleep` acepta decimales: `time.sleep(0.05)` espera cinco centésimas.

### 1.7. Imprimir sin saltar de línea

Este lo vas a necesitar para la barra de carga, y es de los pocos que no se adivinan:

```python
print("#", end="", flush=True)
```

- `end=""` significa "al terminar no saltes de línea". Por defecto `print` salta siempre.
- `flush=True` significa "sácalo a pantalla ya, ahora mismo". Sin esto, Python guarda el texto en un cajón y lo suelta todo de golpe al final, y tu barra de carga aparecería entera de una vez en lugar de ir creciendo.

Pruébalo con y sin `flush=True` para verlo:

```python
import time

for i in range(20):
    print("#", end="", flush=True)
    time.sleep(0.1)
print()
```

---

## Parte 2 — El plano del programa

### 2.1. Diagrama de flujo

Así se mueve tu programa de principio a fin:

```mermaid
flowchart TD
    A([Inicio]) --> B[Mostrar título y explicación]
    B --> C[Crear lista vacía de opciones]
    C --> D[/Pedir una opción al usuario/]
    D --> E{¿Está vacía<br/>o es 'fin'?}
    E -- Sí --> H{¿Cuántas opciones hay?}
    E -- No --> F{¿Ya estaba<br/>en la lista?}
    F -- Sí --> G[Avisar: repetida]
    G --> D
    F -- No --> I[Añadir a la lista]
    I --> D
    H -- Ninguna --> J[Avisar y terminar]
    H -- Solo una --> K[Poco que decidir]
    H -- Dos o más --> L[Elegir ganadora al azar]
    L --> M[Mostrar carga durante N segundos]
    M --> N[Mostrar la ganadora]
    J --> Z([Fin])
    K --> Z
    N --> Z
```

Fíjate en un detalle importante: **la ganadora se elige ANTES de la animación de carga**. La carga no está calculando nada, es puro teatro. Igual que las ruletas y las cajas de recompensas de los videojuegos: el resultado ya está decidido, el espectáculo viene después.

### 2.2. Las dos mitades

Tu programa tiene dos fases muy distintas y conviene que las veas separadas:

```
┌──────────────────────────────┐
│  FASE 1: RECOGER             │   Un bucle que no sabe
│  Pedir opciones una a una    │   cuántas vueltas dará.
│  hasta que el usuario pare   │   -> while
└──────────────────────────────┘
              ↓
        la lista `opciones`
              ↓
┌──────────────────────────────┐
│  FASE 2: SORTEAR             │   Pasos fijos, uno detrás
│  Elegir, esperar, enseñar    │   de otro.
└──────────────────────────────┘
```

Entre las dos fases hay un único puente: la lista. La fase 1 la llena, la fase 2 la usa. Pensar así —"¿qué dato pasa de una parte a la otra?"— es una de las costumbres más útiles que puedes coger.

### 2.3. Pseudocódigo del esqueleto

Pseudocódigo es escribir el programa en español, sin preocuparte de la sintaxis. Sirve para pensar sin pelearte con los paréntesis. **Escríbelo tú a mano antes de programar**, aunque sea en un papel.

```
IMPORTAR random y time

MOSTRAR un título y las instrucciones

CREAR una lista vacía llamada opciones

REPETIR PARA SIEMPRE:
    PEDIR al usuario una opción
    LIMPIAR los espacios de los lados

    SI está vacía O es "fin":
        SALIR del bucle

    SI ya está en la lista:
        AVISAR de que está repetida
        VOLVER arriba sin añadirla

    AÑADIR la opción a la lista

SI la lista está vacía:
    AVISAR de que no ha escrito nada

SI NO, SI solo tiene una opción:
    DECIR que no hay mucho que decidir

SI NO:
    ELEGIR una ganadora al azar de la lista

    CALCULAR cuánto hay que esperar en cada paso
    REPETIR tantas veces como pasos haya:
        ESPERAR un poquito
        PINTAR un trocito de barra

    MOSTRAR la ganadora
```

Compara esto con el diagrama. Es lo mismo contado de otra forma. Cuando te pierdas escribiendo código, vuelve aquí.

---

## Parte 3 — Paso a paso

Hazlo en este orden. La regla es sagrada: **al terminar cada paso, ejecuta el programa.** No escribas cincuenta líneas y luego pruebes; escribe cinco y prueba. Así, cuando algo falle, sabes seguro dónde está el fallo, porque es lo último que has tocado.

Para ejecutar, con el `(.venv)` activo:

```
python ruleta.py
```

O el botón ▶ de arriba a la derecha en VS Code.

---

### Paso 1 — La versión mínima que ya funciona

**Objetivo:** que elija una de tres opciones fijas.

```python
import random

opciones = ["pizza", "sushi", "kebab"]
print(random.choice(opciones))
```

Ejecútalo cinco veces seguidas. Sale una distinta cada vez. **Ya tienes una ruleta.** Todo lo demás es hacerla agradable de usar.

---

### Paso 2 — Que las opciones las escriba el usuario

**Objetivo:** sustituir la lista fija por un bucle que pregunta.

- Empieza con `opciones = []`.
- Monta un `while True` que pida con `input()`.
- Si lo que escribe está vacío, `break`.
- Si no, `append` a la lista.
- Al salir del bucle, elige al azar y muestra.

**Prueba a romperlo:** escribe tres opciones y pulsa Enter en blanco. Bien. Ahora ejecuta otra vez y pulsa Enter en blanco a la primera, sin escribir nada. ¿Qué pasa?

Debería petar con un error que dice algo así como `IndexError: Cannot choose from an empty sequence`. **Eso es bueno.** Acabas de descubrir tú sola un caso que no habías previsto. Guárdalo, lo arreglas en el paso 5.

> Los mensajes de error dan miedo al principio, pero léelos: la última línea te dice qué ha pasado, y algo más arriba, en qué línea de tu archivo. Casi siempre es suficiente para arreglarlo.

---

### Paso 3 — Numerar y limpiar

**Objetivo:** que se vea ordenado y que no acepte basura.

- Que el prompt muestre el número de la opción: `1.`, `2.`, `3.`... Piensa cómo lo calculas. Pista: tiene que ver con `len()`, y ojo, que la primera opción es la número 1 pero la lista todavía tiene 0 elementos.
- Aplica `.strip()` a lo que escribe el usuario.
- Acepta también la palabra `fin` para terminar, en mayúsculas o minúsculas (`.lower()`).

**Prueba a romperlo:** escribe `   ` (solo espacios). ¿Se añade a la lista una opción invisible? Si es así, arréglalo.

---

### Paso 4 — No admitir repetidas

**Objetivo:** si escribe "pizza" dos veces, avisar y no añadirla.

Necesitas `in` para comprobar si ya está, y `continue` para volver arriba sin añadir.

**Prueba a romperlo:** escribe "Pizza" y luego "pizza". ¿Las detecta como iguales? Piensa si quieres que lo haga, y si la respuesta es sí, ya sabes qué método usar. (Cuidado: si las comparas en minúsculas pero guardas lo que escribió el usuario, tendrás que comparar una cosa y guardar otra. Es un problema más enrevesado de lo que parece; si te lía, déjalo estar y sigue.)

---

### Paso 5 — Los casos raros

**Objetivo:** que el programa no explote nunca.

Tres situaciones al terminar de recoger:

| Cuántas opciones hay | Qué debe hacer |
|---|---|
| Ninguna | Avisar de que no ha escrito nada |
| Una sola | Decirle que no hay mucho que decidir, y cuál es |
| Dos o más | Sortear |

Esto es un `if / elif / else`. Y de paso arreglas el error del paso 2.

> Esto se llama **manejar casos límite**, y es la diferencia entre un ejercicio y un programa que le puedes pasar a alguien. La gente siempre, siempre hace cosas que no habías previsto.

---

### Paso 6 — La barra de carga a mano

**Objetivo:** que el programa se lo piense un rato antes de contestar.

La idea de cualquier barra de progreso del mundo es la misma:

```
repetir muchas veces:
    esperar un poquito
    pintar un trocito
```

Empieza por lo más tonto que funcione:

```python
import time

for paso in range(40):
    time.sleep(0.075)
    print("#", end="", flush=True)
print()
```

Ejecútalo y entiende **exactamente** por qué funciona antes de seguir. Es fea, pero es una barra de progreso de verdad, hecha por ti, sin ninguna librería.

**Ahora hazlo bien: no dejes números sueltos.** Pon arriba del todo del archivo:

```python
SEGUNDOS = 3.0
PASOS = 40
```

Y calcula tú lo que hay que esperar en cada paso a partir de esos dos. Es una división. Si lo haces así, cambiar la duración a 5 segundos es tocar **un** número y que todo lo demás cuadre solo.

> Esos valores de arriba se llaman **constantes de configuración**. Ponerlas juntas al principio, en MAYÚSCULAS, es una convención universal. Tu yo del mes que viene te lo agradecerá.

**Prueba a romperlo:** pon `PASOS = 5`. La barra da saltos y se ve fatal. Pon `PASOS = 500`. Va suavísima pero cada paso es tan corto que no se aprecia. Ahí, entre medias, está el criterio.

Cuando la tengas, ponle unos corchetes alrededor para que parezca una barra de verdad: un `[` antes del bucle y un `]` después.

---

### Paso 7 — Presentar el resultado

**Objetivo:** que la ganadora se vea, no que aparezca de refilón.

Sin librerías, con `print` puedes hacer bastante más de lo que parece:

```python
print("=" * 40)
print("LA GANADORA ES".center(40))
print(ganadora.upper().center(40))
print("=" * 40)
```

Y con `+`, `-` y `|` se dibujan cajas. Prueba, invéntate tu propio marco. Esto es dibujar con caracteres, y aunque parezca una tontería, te obliga a pensar en anchos y en centrados, que es justo lo que hace por dentro cualquier librería de interfaz.

Ponle también un título al principio del programa, antes de pedir la primera opción.

---

### Paso 8 — Repasar y ordenar

**Objetivo:** dejarlo presentable antes de pasar al bloque 2.

- ¿Están las constantes arriba del todo?
- ¿Hay comentarios que expliquen **por qué** haces las cosas, no **qué** haces? (`# elegimos antes de la animación, la carga es solo teatro` es un buen comentario; `# suma uno a i` no lo es.)
- ¿Los nombres de las variables se entienden solos? `opciones` sí, `lista2` no.
- ¿Has separado el archivo en bloques con algún comentario de cabecera?

Ejecútalo unas cuantas veces haciendo cosas raras a propósito: Enter directo, solo una opción, veinte opciones, opciones repetidas, opciones con espacios. Si aguanta todo eso, está terminado.

---

## Parte 4 — Comandos útiles

| Comando | Qué hace |
|---|---|
| `python ruleta.py` | Ejecutar tu programa |
| `python` | Abrir Python interactivo para probar cosas sueltas (`exit()` para salir) |
| `Ctrl + C` | Cortar un programa que no para |
| `python -m venv .venv` | Crear el entorno virtual |
| `deactivate` | Salir del entorno virtual |
| `pip list` | Qué tienes instalado en este entorno |

> **Truco:** `python` a secas abre una consola donde escribes Python línea a línea y ves el resultado al momento. Es el mejor sitio para resolver dudas del tipo "¿y esto qué devuelve?". Úsalo mucho.
>
> ```
> >>> "  Hola  ".strip()
> 'Hola'
> >>> len([1, 2, 3])
> 3
> ```

Y dentro de VS Code:

| Atajo | Qué hace |
|---|---|
| `Ctrl + Shift + P` | Paleta de comandos (todo se hace desde ahí) |
| `Ctrl + ñ` | Abrir/cerrar la terminal |
| `Ctrl + /` | Comentar o descomentar las líneas seleccionadas |
| `Ctrl + S` | Guardar (¡guarda antes de ejecutar!) |

---

## Parte 5 — Cuando algo falle

Va a fallar. Es parte del oficio, no una señal de que no vales para esto.

| Lo que ves | Qué significa | Qué hacer |
|---|---|---|
| `IndentationError` | Los espacios del principio de línea no cuadran | Python usa la sangría para saber qué va dentro de qué. Cuatro espacios por nivel, siempre igual. No mezcles tabuladores y espacios |
| `SyntaxError` | Hay algo mal escrito | Mira la línea que dice **y también la de arriba**. Suele ser un paréntesis o una comilla sin cerrar |
| `NameError: name 'x' is not defined` | Usas algo que no existe | Una errata en el nombre, o lo usas antes de crearlo |
| `IndexError` | Pides el elemento 3 de una lista que tiene 2 | Comprueba el tamaño con `len()` antes |
| `TypeError: can only concatenate str` | Intentas sumar texto y número | Usa `str(numero)`, o mejor, una f-string |
| `AttributeError` | Le pides a algo un método que no tiene | Por ejemplo `.strip()` a un número |
| El programa no para nunca | Un `while` sin salida | `Ctrl + C`, y revisa dónde debería estar el `break` |
| La barra sale toda de golpe al final | Falta `flush=True` | Revisa el `print` de dentro del bucle |
| No pasa nada al ejecutar | ¿Has guardado el archivo? | `Ctrl + S`. Le pasa a todo el mundo |

**Método para desatascarse, en orden:**

1. Lee el error entero. La **última línea** dice qué pasa, y más arriba se ve **en qué línea tuya**.
2. Pon `print()` por en medio para ver qué valen tus variables en ese punto. Sin vergüenza. Esto lo hace todo el mundo, incluida la gente que lleva veinte años.
3. Comenta trozos (`Ctrl + /`) hasta que vuelva a funcionar. Lo último que descomentaste es el culpable.
4. Copia el mensaje de error en un buscador. En serio, es una técnica legítima y todos los profesionales la usan a diario.
5. Explícale el problema en voz alta a alguien, o a la pared. La mitad de las veces lo resuelves a mitad de la frase. Tiene nombre y todo: *el patito de goma*.

---

## Parte 6 — Antes de pasar al bloque 2

Contesta a estas preguntas. Si sabes responderlas, has aprendido de verdad y no has copiado:

1. ¿Por qué la lista de opciones tiene que ser una lista y no varias variables sueltas?
2. ¿Por qué el bucle de recoger opciones es un `while` y no un `for`?
3. ¿Qué diferencia hay entre `break` y `continue`?
4. Si `SEGUNDOS = 4` y `PASOS = 80`, ¿cuánto espera en cada paso? ¿Y cuánto dura la barra entera?
5. ¿Por qué se elige la ganadora antes de la animación y no después? ¿Cambiaría algo el resultado si fuera al revés?
6. ¿Qué pasa si el usuario no escribe ninguna opción? ¿Y si escribe solo una?
7. ¿Para qué sirve `.strip()` y qué pasaría si lo quitas?
8. ¿Qué hace exactamente `flush=True` y por qué hace falta en la barra de carga?

Y ahora sí: abre `ruleta_basica.py` y compara. **Lo normal es que sea distinto al tuyo, y eso no significa que el tuyo esté mal.** Fíjate solo en dos cosas: si hay algún caso raro que tú no habías contemplado, y si hay alguna forma de escribir algo que te resulte más clara que la tuya. Quédate con lo que te convenza y descarta el resto.

**Guarda una copia de tu archivo** con el nombre `ruleta_basica_mia.py` antes de seguir. En el bloque 2 vas a modificar el original, y va a estar bien poder comparar el antes y el después.

---

## Chuleta rápida del bloque 1

```python
# LISTAS
lista = []                    # crear vacía
lista.append(cosa)            # añadir al final
len(lista)                    # cuántos hay
lista[0]                      # el primero
cosa in lista                 # ¿está dentro? True o False

# TEXTO
texto.strip()                 # quitar espacios de los lados
texto.lower()                 # todo a minúsculas
texto.upper()                 # TODO A MAYÚSCULAS
texto.center(40)              # centrar en 40 caracteres
"=" * 40                      # repetir un carácter 40 veces
f"Hay {n} opciones"           # meter variables dentro de un texto
str(numero)                   # convertir un número en texto

# BUCLES
while True:                   # repetir para siempre
    if condicion:
        break                 # salir del bucle
    if otra_condicion:
        continue              # saltar a la siguiente vuelta

for i in range(10):           # repetir 10 veces exactas
    ...

# DECISIONES
if a:
    ...
elif b:
    ...
else:
    ...

# AZAR Y TIEMPO
import random, time
random.choice(lista)          # un elemento al azar
time.sleep(0.5)               # esperar medio segundo

# IMPRIMIR
print("hola")                 # normal
print("#", end="", flush=True)  # sin salto de línea y saliendo ya
```

---

Cuando tengas esto funcionando y probado, pasa al **Bloque 2**, donde lo vas a dejar precioso. 🎡
