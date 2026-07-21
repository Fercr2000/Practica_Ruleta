# Manual de Git y GitHub
## Cómo trabajar en esta práctica

Vas a tener **tu propio repositorio**, copia de este, donde trabajarás y donde quedará tu código para siempre. Este manual te lleva de la mano desde cero.

No hace falta que entiendas Git del todo hoy: con seguir los pasos y repetirlos unas cuantas veces, la mecánica se te queda sola.

---

## Parte 0 — Entender qué es esto antes de tocar nada

### ¿Qué es Git?

Git es un **historial de tu proyecto**. Cada vez que terminas algo, le sacas una foto. Y esas fotos se guardan todas, para siempre.

Eso te da tres superpoderes:

1. **Puedes volver atrás.** Si rompes algo, vuelves a la foto de ayer y ya está.
2. **Puedes probar cosas sin miedo.** Haces una copia paralela, experimentas, y si sale mal la tiras.
3. **Podéis trabajar varias personas** sin pisaros el código.

El tercero es el motivo por el que se inventó, pero el primero es el que te va a salvar a ti.

### ¿Y GitHub?

Git vive en tu ordenador. **GitHub es la web donde se guarda una copia** para que esté a salvo y para que otras personas la vean.

> Git es el programa que guarda las fotos; GitHub es la nube donde las subes.

Son cosas distintas y mucha gente las confunde durante meses. Tú ya no.

### El mapa de esta práctica

```
   REPO DEL PROFESOR                     TU REPO                    TU ORDENADOR
   (público, plantilla)                  (tuyo)                     (donde trabajas)

  ┌──────────────────┐   Use this   ┌──────────────────┐  clone   ┌──────────────┐
  │ main             │  template    │ main             │ ───────→ │ carpeta con  │
  │  └ enunciado/    │ ───────────→ │ bloque-1  ← aquí │ ←─────── │ tus archivos │
  │ solucion         │              │ bloque-2         │   push   │              │
  │  └ su código     │              │                  │          │              │
  └──────────────────┘              └──────────────────┘          └──────────────┘
     solo lectura                      tú mandas aquí
```

Tres sitios, y conviene tenerlos claros desde el principio:

- **El repo del profesor**: puedes leerlo, no puedes cambiarlo.
- **Tu repo en GitHub**: es tuyo, mandas tú.
- **Tu ordenador**: donde de verdad escribes código. Lo que hagas aquí no está en GitHub hasta que hagas `push`.

### Los cuatro comandos

| Comando | Qué hace | En cristiano |
|---|---|---|
| `git add` | Marca qué cambios quieres guardar | "estos de aquí" |
| `git commit` | Los guarda en el historial, con un mensaje | "guardar foto" |
| `git push` | Sube el historial a GitHub | "y súbela a la nube" |
| `git pull` | Trae lo que haya nuevo en GitHub | "actualízame" |

Con esos cuatro haces el 90% de todo. De verdad.

### ¿Qué es una rama?

Una **rama** (*branch*) es una línea de trabajo paralela.

Imagina que el proyecto es un cuaderno. La rama `main` es el cuaderno bueno, el que tiene que estar siempre presentable. Cuando vas a probar algo, no escribes ahí: coges una hoja aparte (tu rama), trabajas tranquila, y cuando está terminado y bien, lo pasas al cuaderno bueno.

```
main      ●───────●───────●──────────────●
                          │              ↑
bloque-1                  └──●──●──●─────┘
                             trabajas aquí     y luego se une
```

En tu rama puedes romper lo que quieras: `main` no se entera.

**Regla de esta práctica: nunca trabajes directamente en `main`.** Siempre en una rama tuya.

---

## Parte 1 — Instalación y configuración (solo una vez)

### 1.1. Instalar Git

**Windows:** descárgalo de https://git-scm.com/downloads y dale a siguiente a todo. Te instala también una terminal llamada *Git Bash* que va muy bien.

**Mac:** escribe `git --version` en la terminal. Si no lo tienes, te ofrece instalarlo él solo.

**Linux:** `sudo apt install git`

Comprueba:

```bash
git --version
```

Si responde con un número de versión, ya está.

### 1.2. Decirle quién eres

Git firma cada foto que sacas con tu nombre. Se configura una vez y no se vuelve a tocar:

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@correo.com"
```

Usa **el mismo correo de tu cuenta de GitHub**, así los cambios te aparecen atribuidos a ti.

### 1.3. Cuenta de GitHub

En https://github.com. Elige un nombre de usuario que no te dé vergüenza enseñar en una entrevista de trabajo dentro de tres años: esto acaba siendo tu carta de presentación.

### 1.4. Resolver lo de la contraseña ahora, no luego

Cuando vayas a subir algo por primera vez, Git te pedirá credenciales, y aquí viene la sorpresa: **la contraseña de GitHub no vale**. La quitaron hace años por seguridad.

Resuélvelo antes de necesitarlo. Instala el programa oficial `gh` desde https://cli.github.com y ejecuta una vez:

```bash
gh auth login
```

Te hace unas preguntas, abre el navegador, y queda resuelto para siempre.

*(Alternativa si no quieres instalar nada: crear un token en los ajustes de tu cuenta de GitHub, en Developer settings → Personal access tokens, y usarlo como contraseña. Guárdalo bien, solo se enseña una vez.)*

---

## Parte 2 — Crear tu repositorio

### 2.1. Copiar la plantilla

1. Entra en el repositorio de la práctica en GitHub.
2. Pulsa el botón verde **`Use this template`** → `Create a new repository`.
3. Ponle nombre (`ruleta-decisiones` está bien).
4. Déjalo **público**.
5. Crear.

Ya tienes **tu** repositorio, con los enunciados dentro, independiente del original.

> **Importante: usa `Use this template`, no `Fork`.** Se parecen, pero con un fork tus pull requests apuntarían por defecto al repositorio de tu profesor en vez de al tuyo, y eso lía muchísimo. Si te has equivocado, bórralo y hazlo otra vez con la plantilla.

### 2.2. Invitar a tu profesor

Para que pueda revisar tu trabajo:

`Settings` → `Collaborators` → añadir su usuario de GitHub.

Le llegará una invitación que tiene que aceptar.

### 2.3. Descargarlo a tu ordenador

**Clonar** es descargarte el proyecto entero con todo su historial. Ponte en la carpeta donde quieras tenerlo:

```bash
cd Documentos
git clone https://github.com/TU_USUARIO/ruleta-decisiones.git
cd ruleta-decisiones
```

La URL exacta la copias del botón verde `Code` de **tu** repositorio.

**Esto se hace una sola vez.** A partir de ahora no vuelves a clonar: actualizas con `git pull`.

### 2.4. Abrirlo en VS Code

```bash
code .
```

(El punto significa "esta carpeta"). Si ese comando no te funciona, abre VS Code y usa `Archivo` → `Abrir carpeta`.

---

## Parte 3 — El ciclo de trabajo diario

Este es **el ritual**. Al principio míralo cada vez; en dos semanas te saldrá de memoria.

### 3.1. Antes de empezar: crear tu rama

```bash
git switch main          # ponerse en la rama principal
git pull                 # traer lo último (por si hay cambios)
git switch -c bloque-1   # crear tu rama y saltar a ella
```

`switch -c` es "crear y cambiar" (*create*). Sin la `-c`, solo cambia a una que ya existe.

Nombres de rama: minúsculas, sin espacios, con guiones, describiendo qué haces. `bloque-1`, `barra-de-carga`, `arreglar-lista-vacia`. Nada de `rama1`, `prueba`, `asdf`.

Para ver dónde estás:

```bash
git branch
```

Salen todas las ramas y un `*` en la que estás ahora.

### 3.2. Trabajar

Programa. Edita. Prueba. Rompe cosas. Arréglalas. Git no te molesta mientras tanto.

### 3.3. Ver qué has cambiado

```bash
git status
```

**Este comando es tu mejor amigo. Úsalo constantemente**, antes y después de cada cosa. Te dice en qué rama estás, qué archivos has tocado y qué está preparado para guardar. Y cuando algo va mal, casi siempre te sugiere el comando exacto que necesitas.

Para ver las diferencias línea a línea:

```bash
git diff
```

Se sale con `q` si se queda en pantalla completa.

### 3.4. Guardar (commit)

```bash
git add .
git commit -m "añade el bucle que pide opciones"
```

- `git add .` prepara **todos** los archivos cambiados. También puedes preparar uno solo: `git add src/ruleta.py`.
- `-m` es el mensaje.

**Sobre los mensajes de commit:**

En presente, describiendo qué hace el cambio, y que se entienda sin abrir el código:

| ✅ Bien | ❌ Mal |
|---|---|
| `añade el bucle de opciones` | `cambios` |
| `evita que se repitan opciones` | `arreglos varios` |
| `pone la barra de carga con rich` | `asdf` |
| `arregla el error con la lista vacía` | `ya funciona` |
| `mete las constantes al principio` | `.` |

Suena a formalismo tonto ahora, pero dentro de dos meses vas a buscar "¿cuándo metí esto?" en una lista de sesenta commits, y ahí lo agradeces. Además es de las primeras cosas que mira quien revisa tu trabajo.

**¿Cada cuánto?** Cada vez que termines algo que funcione, aunque sea pequeño. Un commit por cada paso del enunciado está muy bien. Es preferible pasarse que quedarse corta: muchos commits pequeños son fáciles de leer y de deshacer; uno gigante con todo mezclado no hay quien lo revise.

### 3.5. Subir (push)

```bash
git push
```

La **primera vez** en una rama nueva, Git te dirá que no sabe dónde subirla y te dará el comando exacto:

```bash
git push -u origin bloque-1
```

El `-u` establece el enlace entre tu rama local y la de GitHub. A partir de ahí, `git push` a secas ya funciona.

Ve a tu repositorio en GitHub y mira tus cambios ahí. La primera vez que ves tu código subido da bastante gustito.

---

## Parte 4 — Al terminar un bloque: la pull request

Una **pull request** (PR) es pedir que tu rama se una a `main`. Es donde tu profesor revisa el trabajo y comenta.

1. Entra en **tu** repositorio en GitHub. Suele salir un aviso ofreciéndote crear la PR de la rama que acabas de subir.
2. Si no sale: pestaña `Pull requests` → `New pull request`.
3. Comprueba que va de `bloque-1` hacia `main`, **y que los dos son tu repositorio**. Si ves ahí el nombre de tu profesor, algo va mal: para y pregunta.
4. Título claro. En la descripción, cuenta qué has hecho y qué te ha costado más. Esto último no es relleno: es donde tu profesor descubre qué necesitas repasar.
5. `Create pull request`. Y avísale.

Si te piden cambios, **no crees otra rama**: sigue trabajando en la misma, haz `commit` y `push` otra vez, y la PR se actualiza sola. Eso sorprende a todo el mundo la primera vez.

Cuando esté aprobada, se mezcla (`Merge`).

### Y después

```bash
git switch main
git pull                 # traerte lo que se acaba de mezclar
git switch -c bloque-2   # empezar el siguiente
```

---

## Parte 5 — Consultar el código del profesor

Cuando tu profesor te dé permiso (normalmente al terminar el bloque 1), puedes traerte su código de referencia a tu repositorio.

### 5.1. Añadir su repositorio como segundo remoto

Un **remoto** es simplemente "un GitHub al que este proyecto está conectado". Ahora mismo tienes uno, que se llama `origin` y es el tuyo. Vamos a añadir otro:

```bash
git remote add profe https://github.com/USUARIO_DEL_PROFE/ruleta-decisiones.git
git fetch profe
```

- `remote add profe URL` — "conéctame también a este otro sitio y llámalo `profe`".
- `fetch profe` — "descárgame lo que haya ahí, pero no me cambies nada de lo mío".

Comprueba a qué estás conectada:

```bash
git remote -v
```

Deberían salir `origin` (el tuyo) y `profe` (el suyo).

> Esto que acabas de hacer es exactamente cómo se colabora en proyectos de código abierto de verdad. Ahí se suelen llamar `origin` y `upstream`, pero la idea es idéntica: tu copia por un lado, el proyecto original por otro. Acabas de aprender algo que a mucha gente le lleva meses ver claro.

### 5.2. Crear tu rama con su código

```bash
git switch -c solucion profe/solucion
```

"Créame una rama llamada `solucion` que sea igual que la rama `solucion` del remoto `profe`."

Ya la tienes en tu ordenador. Si quieres que también esté en tu GitHub:

```bash
git push -u origin solucion
```

**Antes de cambiar de rama**, asegúrate de tener tu trabajo guardado con un commit. Si no, `git status` te avisará.

### 5.3. Probar su versión

```bash
python -m venv .venv                 # si no lo tienes ya
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/ruleta.py
```

El `requirements.txt` es la lista de librerías que hacen falta. `pip install -r` las instala todas de golpe: es la forma estándar de arrancar cualquier proyecto de Python que te descargues, y ahora ya sabes hacerlo.

### 5.4. Volver a lo tuyo

```bash
git switch bloque-2
```

La rama `solucion` se queda ahí, quietecita, para cuando quieras consultarla.

> **Aunque puedas modificar tu copia de esa rama, no lo hagas.** Es tu material de consulta: si la cambias, deja de servir para comparar. Y sobre todo: **mírala después de haber hecho tu versión, no antes.** Copiar antes de intentarlo es exactamente la forma de terminar la práctica sin haber aprendido nada, que es mucho peor negocio que no terminarla.

---

## Parte 6 — Chuleta

```bash
# --- MIRAR ---
git status                       # ¿qué tengo cambiado? (úsalo siempre)
git diff                         # ver los cambios línea a línea
git log --oneline                # historial resumido
git branch                       # en qué rama estoy
git remote -v                    # a qué GitHub estoy conectada

# --- TRABAJAR ---
git switch main                  # ir a la rama principal
git pull                         # traer lo último de GitHub
git switch -c mi-rama            # crear rama nueva y saltar a ella
git switch mi-rama               # saltar a una rama que ya existe

# --- GUARDAR Y SUBIR ---
git add .                        # preparar todos los cambios
git add archivo.py               # preparar solo uno
git commit -m "mensaje"          # guardar
git push                         # subir
git push -u origin mi-rama       # subir una rama nueva la primera vez

# --- OTRO REMOTO ---
git remote add profe URL         # conectar con otro repositorio
git fetch profe                  # descargar lo que haya ahí
git switch -c solucion profe/solucion

# --- RESCATES ---
git restore archivo.py           # deshacer cambios sin guardar de un archivo
git reset --soft HEAD~1          # deshacer el último commit y conservar el trabajo
git stash                        # apartar los cambios un momento
git stash pop                    # recuperarlos
```

**El ciclo de siempre, en cuatro líneas:**

```bash
git status
git add .
git commit -m "qué he hecho"
git push
```

---

## Parte 7 — Cuando algo salga mal

Tranquila. **Git casi nunca pierde nada.** Si has hecho commit alguna vez, tu trabajo está ahí aunque parezca que no.

| Lo que pasa | Qué significa | Qué hacer |
|---|---|---|
| `fatal: not a git repository` | No estás dentro de la carpeta del proyecto | `cd ruleta-decisiones` |
| `Please tell me who you are` | Falta configurar nombre y correo | Vuelve al punto 1.2 |
| `Authentication failed` | Credenciales | `gh auth login` |
| `Permission denied` o `403` al hacer push | Estás intentando subir al repo del profesor, no al tuyo | `git remote -v` y comprueba que `origin` es **tu** URL |
| `Updates were rejected` | Hay cambios en GitHub que tú no tienes | `git pull` y luego `git push` otra vez |
| `nothing to commit` | No has cambiado nada, o no has guardado el archivo | `Ctrl + S` en VS Code y repite |
| `error: pathspec ... did not match` | Nombre de rama mal escrito | `git branch` para ver los nombres exactos |
| `Your local changes would be overwritten` | Quieres cambiar de rama con trabajo sin guardar | Haz commit primero, o `git stash` |
| He hecho commit en `main` sin querer | Pasa mucho | No lo subas. Avisa y lo arregláis juntos |
| Se ha abierto un editor raro a pantalla completa | Es Vim, pidiéndote un mensaje | Escribe el mensaje, `Esc`, luego `:wq` y Enter. Para evitarlo, usa siempre `-m` |
| Estoy perdidísima y quiero empezar de cero | Nada es irreversible | Sube lo que tengas si puedes, borra la carpeta y `git clone` otra vez |

### Un aviso importante

Hay comandos de Git que **sí borran trabajo de verdad**: `git reset --hard`, `git checkout -- .`, `git push --force`. Los vas a encontrar en internet cuando busques cómo salir de un lío.

**No los ejecutes sin entender qué hacen.** Si estás atascada, para y pregunta. Perder una tarde de trabajo por copiar un comando de un foro es una experiencia por la que no hace falta que pases.

### Lo que nunca se sube

- La carpeta `.venv/` — pesa muchísimo y se regenera con un comando
- `__pycache__/` — archivos temporales de Python
- Contraseñas, tokens o claves — **nunca, jamás**, ni "solo un momento"
- Archivos enormes que no sean código

De esto se encarga el `.gitignore` que viene en el repositorio. Si ves alguna de estas cosas en `git status`, avisa antes de hacer commit.

---

## Parte 8 — Rutina resumida

**Una sola vez, al principio:**

```
Use this template  →  invitar al profesor  →  git clone
```

**Al empezar algo nuevo:**

```bash
cd ruleta-decisiones
git switch main
git pull
git switch -c nombre-de-mi-rama
```

**Cada vez que termines algo que funcione:**

```bash
git status
git add .
git commit -m "qué he hecho"
git push
```

**Al terminar un bloque:** abre una pull request en tu repositorio y avisa.

---

## Para picarte un poco

Este repositorio es **tuyo** y es público. Cada commit que haces aparece en tu perfil de GitHub, en ese calendario de cuadraditos verdes. Dentro de unos años, ese perfil es lo primero que va a mirar quien te quiera contratar, y contará una historia sobre ti.

La ruleta de decisiones es el primer capítulo. Que se note. 🎡
