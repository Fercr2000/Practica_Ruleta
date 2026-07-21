# Manual de Git y GitHub
## Cómo trabajar con el repositorio de la práctica

Este manual es para que puedas descargar el proyecto, trabajar en él y subir tus cambios. No hace falta que entiendas Git del todo hoy: con seguir los pasos y repetirlos unas cuantas veces, la mecánica se te queda sola.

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

> Analogía: Git es el programa que guarda las fotos; GitHub es la nube donde las subes.

Son cosas distintas y mucha gente las confunde durante meses. Tú ya no.

### El mapa mental

Esto es todo lo que necesitas tener en la cabeza:

```
   TU ORDENADOR                            GITHUB (internet)
┌────────────────────────────┐          ┌──────────────────┐
│                            │          │                  │
│  Carpeta de trabajo        │          │   Repositorio    │
│  (los archivos que editas) │          │     remoto       │
│           │                │          │                  │
│      git add               │          │                  │
│           ↓                │          │                  │
│  Zona de preparación       │          │                  │
│           │                │          │                  │
│      git commit            │          │                  │
│           ↓                │          │                  │
│  Historial local  ─────────┼──push──→ │                  │
│                   ←────────┼──pull────┤                  │
└────────────────────────────┘          └──────────────────┘
```

Tres pasos para subir algo, siempre los mismos:

| Comando | Qué hace | En cristiano |
|---|---|---|
| `git add` | Marca qué cambios quieres guardar | "estos de aquí" |
| `git commit` | Los guarda en el historial, con un mensaje | "guardar foto" |
| `git push` | Sube el historial a GitHub | "y súbela a la nube" |

Y uno para bajar:

| `git pull` | Trae lo que haya nuevo en GitHub | "actualízame" |
|---|---|---|

Con esos cuatro comandos haces el 90% de todo. De verdad.

### ¿Qué es una rama?

Una **rama** (*branch*) es una línea de trabajo paralela.

Imagina que el proyecto es un cuaderno. La rama `main` es el cuaderno bueno, el que tiene que estar siempre presentable. Cuando vas a probar algo, no escribes ahí: coges una hoja aparte (tu rama), trabajas tranquila, y cuando está terminado y bien, lo pasas al cuaderno bueno.

```
main      ●───────●───────●──────────────●
                          │              ↑
bloque-1                  └──●──●──●─────┘
                             tú trabajas aquí   y luego se une
```

Ventaja para ti: en tu rama puedes romper lo que quieras. `main` no se entera.

**Regla de esta práctica: nunca trabajes directamente en `main`.** Siempre en tu rama.

---

## Parte 1 — Instalación y configuración (solo una vez)

### 1.1. Instalar Git

**Windows:** descárgalo de https://git-scm.com/downloads y dale a siguiente a todo. Te instala también una terminal llamada *Git Bash* que va muy bien.

**Mac:** escribe `git --version` en la terminal. Si no lo tienes, te ofrece instalarlo él solo.

**Linux:** `sudo apt install git`

Comprueba que ha funcionado:

```bash
git --version
```

Si te responde con un número de versión, ya está.

### 1.2. Decirle quién eres

Git firma cada foto que sacas con tu nombre. Configúralo una vez y no lo vuelves a tocar:

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@correo.com"
```

Usa **el mismo correo de tu cuenta de GitHub**, así los cambios te aparecen atribuidos a ti.

Comprueba:

```bash
git config --list
```

### 1.3. Crear tu cuenta de GitHub

En https://github.com. Elige un nombre de usuario que no te dé vergüenza enseñar en una entrevista de trabajo dentro de tres años: esto acaba siendo tu carta de presentación.

Pídele a tu profesor que te invite al repositorio. Te llegará un correo con una invitación que tienes que **aceptar**.

---

## Parte 2 — Descargar el proyecto

### 2.1. Clonar

Clonar es descargarte el proyecto entero con todo su historial.

Ponte en la carpeta donde quieras tenerlo (por ejemplo `Documentos`):

```bash
cd Documentos
git clone https://github.com/USUARIO/ruleta-decisiones.git
cd ruleta-decisiones
```

La URL exacta la copias del botón verde `Code` en la página del repositorio.

Se crea una carpeta con todo dentro. **Esto se hace una sola vez.** A partir de ahora no vuelves a clonar: actualizas con `git pull`.

### 2.2. La primera vez que subas algo te pedirá contraseña

Y aquí viene la sorpresa: **la contraseña de GitHub no vale**. La quitaron hace años por seguridad.

La forma más cómoda de resolverlo es instalar el programa oficial `gh` (https://cli.github.com) y ejecutar una vez:

```bash
gh auth login
```

Te hace unas preguntas, abre el navegador, y ya está resuelto para siempre.

Si prefieres no instalar nada, la alternativa es crear un *token* en los ajustes de tu cuenta de GitHub (*Developer settings* → *Personal access tokens*) y usarlo como contraseña. Guárdalo bien: solo se enseña una vez.

### 2.3. Abrirlo en VS Code

```bash
code .
```

(El punto significa "esta carpeta"). Si ese comando no te funciona, abre VS Code y usa `Archivo` → `Abrir carpeta`.

---

## Parte 3 — El ciclo de trabajo diario

Este es **el ritual**. Al principio míralo cada vez; en dos semanas te saldrá de memoria.

### 3.1. Antes de empezar: actualizarte y crear tu rama

```bash
git switch main          # ponerse en la rama principal
git pull                 # traer lo último de GitHub
git switch -c bloque-1   # crear tu rama y saltar a ella
```

`switch -c` es "crear y cambiar" (*create*). Sin la `-c` solo cambia a una que ya existe.

Nombres de rama: en minúsculas, sin espacios, con guiones y describiendo qué haces. `bloque-1`, `barra-de-carga`, `arreglar-lista-vacia`. Nada de `rama1`, `prueba`, `asdf`.

Comprueba dónde estás:

```bash
git branch
```

Te salen todas las ramas y un `*` en la que estás ahora.

### 3.2. Trabajar

Programa. Edita. Prueba. Rompe cosas. Arréglalas. Git no te molesta mientras tanto.

### 3.3. Ver qué has cambiado

```bash
git status
```

Este comando es tu mejor amigo. **Úsalo constantemente**, antes y después de cada cosa. Te dice en qué rama estás, qué archivos has tocado y qué está preparado para guardar. Además, cuando algo va mal, casi siempre te sugiere el comando exacto que necesitas.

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

Escríbelos en presente, describiendo qué hace el cambio, y que se entienda sin abrir el código:

| ✅ Bien | ❌ Mal |
|---|---|
| `añade el bucle de opciones` | `cambios` |
| `evita que se repitan opciones` | `arreglos varios` |
| `pone la barra de carga con rich` | `asdf` |
| `arregla el error con la lista vacía` | `ya funciona` |
| `mete las constantes al principio` | `.` |

Suena a formalismo tonto ahora, pero dentro de dos meses vas a buscar "¿cuándo metí esto?" en una lista de sesenta commits, y ahí lo agradeces. Además es de las primeras cosas que mira quien revisa tu trabajo.

**¿Cada cuánto hago commit?** Cada vez que termines algo que funcione, aunque sea pequeño. Un commit por cada paso del enunciado está muy bien. Es preferible pasarse de commits que quedarse corta: muchos commits pequeños son fáciles de leer y de deshacer; uno gigante con todo mezclado no hay quien lo revise.

### 3.5. Subir (push)

```bash
git push
```

La **primera vez** en una rama nueva, Git te dirá que no sabe dónde subirla y te dará el comando exacto. Es este:

```bash
git push -u origin bloque-1
```

El `-u` establece el enlace entre tu rama local y la de GitHub. A partir de ahí, `git push` a secas ya funciona.

Ve a GitHub y mira tus cambios ahí. La primera vez que ves tu código subido da bastante gustito.

---

## Parte 4 — Cuando termines un bloque: la pull request

Una **pull request** (PR) es pedir que tu rama se una a `main`. Es donde tu profesor revisa el trabajo y comenta.

1. Entra en el repositorio en GitHub. Suele salir un aviso ofreciéndote crear la PR de la rama que acabas de subir.
2. Si no sale: pestaña `Pull requests` → `New pull request`.
3. Elige: de `bloque-1` hacia `main`.
4. Ponle un título claro y, en la descripción, cuenta qué has hecho y qué te ha costado más. Esto último no es relleno: es donde tu profesor descubre qué necesitas repasar.
5. `Create pull request`.

Ahora se revisa. Si te piden cambios, **no crees otra rama**: sigue trabajando en la misma, haz `commit` y `push` otra vez, y la PR se actualiza sola. Eso sorprende a todo el mundo la primera vez.

Cuando esté aprobada, se mezcla (`Merge`).

### Y después de que se mezcle

Vuelve a la rama principal y actualízate antes de empezar el siguiente bloque:

```bash
git switch main
git pull
git switch -c bloque-2
```

---

## Parte 5 — Chuleta

```bash
# --- MIRAR ---
git status                       # ¿qué tengo cambiado? (úsalo siempre)
git diff                         # ver los cambios línea a línea
git log --oneline                # historial resumido
git branch                       # en qué rama estoy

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

# --- RESCATES ---
git restore archivo.py           # deshacer cambios sin guardar de un archivo
git restore .                    # deshacerlos todos (¡cuidado!)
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

## Parte 6 — Cuando algo salga mal

Tranquila. **Git casi nunca pierde nada.** Si has hecho commit alguna vez, tu trabajo está ahí aunque parezca que no.

| Lo que pasa | Qué significa | Qué hacer |
|---|---|---|
| `fatal: not a git repository` | No estás dentro de la carpeta del proyecto | `cd ruleta-decisiones` |
| `Please tell me who you are` | Falta configurar nombre y correo | Vuelve al punto 1.2 |
| `Authentication failed` | Credenciales | `gh auth login`, o usa un token |
| `Updates were rejected` | Hay cambios en GitHub que tú no tienes | `git pull` y luego `git push` otra vez |
| `Your branch is behind` | Tu copia está anticuada | `git pull` |
| `nothing to commit` | No has cambiado nada, o no has guardado el archivo | `Ctrl + S` en VS Code y repite |
| `error: pathspec ... did not match` | Nombre de rama mal escrito | `git branch` para ver los nombres exactos |
| He hecho commit en `main` sin querer | Pasa mucho | No lo subas. Avisa y lo arregláis juntos |
| He subido el `.venv` | Se cuela si falta el `.gitignore` | `git rm -r --cached .venv`, commit y push |
| Se ha abierto un editor raro de pantalla completa | Es Vim, pidiéndote un mensaje | Escribe el mensaje, `Esc`, luego `:wq` y Enter. Para evitarlo, usa siempre `-m` |
| Estoy perdidísima y quiero empezar de cero | Nada es irreversible | Sube lo que tengas si puedes, borra la carpeta y `git clone` otra vez |

### Un aviso importante

Hay comandos de Git que **sí borran trabajo de verdad**: `git reset --hard`, `git checkout -- .`, `git push --force`. Los vas a encontrar en internet cuando busques cómo salir de un lío.

**No los ejecutes sin entender qué hacen.** Si estás atascada, para y pregunta. Perder una tarde de trabajo por copiar un comando de un foro es una experiencia por la que no hace falta que pases.

### Lo que nunca se sube

- La carpeta `.venv/` — pesa muchísimo y se regenera con un comando
- `__pycache__/` — archivos temporales de Python
- Contraseñas, tokens o claves — **nunca, jamás**, ni "solo un momento"
- Archivos enormes que no sean código

De esto se encarga el `.gitignore` del repositorio. Si ves alguna de estas cosas en `git status`, avisa antes de hacer commit.

---

## Parte 7 — Rutina resumida

**Al empezar a trabajar:**

```bash
cd ruleta-decisiones
git switch main
git pull
git switch -c nombre-de-mi-rama    # solo si empiezas algo nuevo
```

**Cada vez que termines algo que funcione:**

```bash
git status
git add .
git commit -m "qué he hecho"
git push
```

**Al terminar un bloque:** abre una pull request en GitHub.

---

## Para picarte un poco

Cada commit que haces aparece en tu perfil de GitHub, en ese calendario de cuadraditos verdes. Dentro de unos años, ese perfil es lo primero que va a mirar quien te quiera contratar, y contará una historia sobre ti.

La ruleta de decisiones es el primer capítulo. Que se note. 🎡