# Documentación de `curses.window` en Python

## Introducción

`curses.window` es una de las clases fundamentales de la biblioteca `curses` de Python. Representa una ventana de texto dentro del terminal, que puede ser la pantalla completa, una región de ella o una ventana superpuesta a otras.

Por ejemplo:

```python
import curses

win = curses.newwin(10, 40, 5, 10)
```

Esto crea una ventana de 10 filas y 40 columnas, situada en la posición `(5, 10)` de la pantalla.

Las coordenadas de las ventanas y de sus contenidos suelen expresarse como `(y, x)`, es decir, `(fila, columna)`, empezando en cero.

> Esta documentación explica los métodos de `curses.window` que aparecen en los stubs proporcionados. Algunos detalles pueden variar según la versión de Python, ncurses y el terminal. Para comportamientos específicos, consulta también la documentación oficial de Python y ncurses.

---

## 1. Escribir caracteres y texto

### `addch()`

Escribe un carácter en la ventana, en la posición actual del cursor o en una posición especificada.

```python
win.addch('A')
win.addch(3, 5, 'A')
```

El segundo ejemplo escribe `A` en la fila 3, columna 5.

También permite aplicar atributos:

```python
win.addch('A', curses.A_BOLD)
```

Se puede utilizar para escribir caracteres especiales, bordes, símbolos o caracteres Unicode.

### `addstr()`

Escribe una cadena de texto.

```python
win.addstr("Hola mundo")
win.addstr(2, 5, "Hola mundo")
```

El texto se escribe desde la posición actual del cursor o desde las coordenadas indicadas.

También admite atributos:

```python
win.addstr(1, 1, "Error", curses.A_BOLD)
```

### `addnstr()`

Es similar a `addstr()`, pero limita la cantidad de caracteres que escribe.

```python
win.addnstr("Hola mundo", 4)
```

Escribe solamente `Hola`.

También admite coordenadas:

```python
win.addnstr(2, 3, "Hola mundo", 4)
```

Es útil para evitar escribir texto que sobrepase una región.

### `echochar()`

Escribe un carácter y realiza inmediatamente la actualización correspondiente de la pantalla.

```python
win.echochar('X')
```

Conceptualmente, equivale a escribir un carácter y refrescarlo. En código moderno normalmente se utiliza `addch()` y luego `refresh()`.

### `insch()`

Inserta un carácter en la posición del cursor.

```python
win.insch('X')
win.insch(2, 5, 'X')
```

Los caracteres que están a la derecha se desplazan una posición, y el último puede perderse si se llega al límite.

### `insstr()`

Inserta una cadena en lugar de sobrescribir directamente los caracteres existentes.

```python
win.insstr("Hola")
win.insstr(2, 5, "Hola")
```

### `insnstr()`

Igual que `insstr()`, pero limita la cantidad de caracteres insertados.

```python
win.insnstr("Hola mundo", 4)
```

Inserta solamente `Hola`.

### `hline()`

Dibuja una línea horizontal de caracteres.

```python
win.hline('-', 10)
win.hline(2, 3, '-', 10)
```

El segundo ejemplo dibuja 10 guiones desde la fila 2, columna 3.

### `vline()`

Dibuja una línea vertical.

```python
win.vline('|', 5)
win.vline(2, 3, '|', 5)
```

Dibuja 5 barras verticales desde la posición indicada.

---

## 2. Bordes y decoración

### `border()`

Dibuja los bordes de la ventana.

```python
win.border()
```

Se pueden especificar los caracteres de cada lado y esquina:

```python
win.border(
    '|', '|',
    '-', '-',
    '+', '+',
    '+', '+'
)
```

| Parámetro | Posición |
|---|---|
| `ls` | Borde izquierdo |
| `rs` | Borde derecho |
| `ts` | Borde superior |
| `bs` | Borde inferior |
| `tl` | Esquina superior izquierda |
| `tr` | Esquina superior derecha |
| `bl` | Esquina inferior izquierda |
| `br` | Esquina inferior derecha |

### `box()`

Dibuja un borde alrededor de la ventana.

```python
win.box()
```

También se pueden especificar los caracteres verticales y horizontales:

```python
win.box('|', '-')
```

Es una forma sencilla de dibujar un marco.

### `bkgd()`

Establece el carácter y atributo de fondo de la ventana, y aplica ese fondo a las celdas existentes.

```python
win.bkgd(' ', curses.A_NORMAL)
```

### `bkgdset()`

Establece el carácter y atributo de fondo que se utilizarán en las operaciones posteriores, sin modificar inmediatamente todas las celdas existentes.

```python
win.bkgdset(' ', curses.A_REVERSE)
```

Diferencia principal:

- `bkgd()` cambia el fondo y lo aplica al contenido existente.
- `bkgdset()` prepara el fondo para el contenido futuro.

### `getbkgd()`

Devuelve el carácter y atributo de fondo actual.

```python
bg = win.getbkgd()
```

### `standout()`

Activa el atributo de resaltado.

```python
win.standout()
win.addstr("Texto resaltado")
```

### `standend()`

Desactiva el atributo de resaltado.

```python
win.standend()
```

### `attron()`

Activa uno o varios atributos.

```python
win.attron(curses.A_BOLD)
win.addstr("Texto en negrita")
```

### `attroff()`

Desactiva uno o varios atributos.

```python
win.attroff(curses.A_BOLD)
```

### `attrset()`

Establece los atributos activos de escritura.

```python
win.attrset(curses.A_REVERSE)
win.addstr("Texto invertido")
```

A diferencia de `attron()`, establece el conjunto de atributos en lugar de añadir uno a los que ya están activos.

### `chgat()`

Cambia los atributos de caracteres que ya están escritos sin modificar su contenido.

```python
win.addstr(2, 3, "Hola mundo")
win.chgat(2, 3, 5, curses.A_BOLD)
```

El segundo ejemplo aplica negrita a los primeros 5 caracteres de `Hola mundo`.

Hay variantes para especificar la cantidad de caracteres o comenzar en la posición actual.

---

## 3. Borrar contenido

### `clear()`

Marca la ventana para que se borre y se redibuje completamente durante la siguiente actualización.

```python
win.clear()
win.refresh()
```

### `erase()`

Borra el contenido de la ventana utilizando el carácter de fondo.

```python
win.erase()
```

No realiza por sí mismo la actualización física de la pantalla.

### `clrtobot()`

Borra desde la posición actual del cursor hasta el final de la ventana.

```python
win.move(3, 0)
win.clrtobot()
```

### `clrtoeol()`

Borra desde la posición actual del cursor hasta el final de la línea.

```python
win.move(3, 5)
win.clrtoeol()
```

### `delch()`

Elimina el carácter de la posición actual.

```python
win.delch()
win.delch(2, 5)
```

Los caracteres posteriores de esa línea se desplazan a la izquierda.

### `deleteln()`

Elimina la línea donde se encuentra el cursor.

```python
win.deleteln()
```

Las líneas inferiores se desplazan hacia arriba.

### `insertln()`

Inserta una línea vacía en la posición actual del cursor.

```python
win.insertln()
```

Las líneas posteriores se desplazan hacia abajo.

### `insdelln()`

Inserta o elimina un número determinado de líneas.

```python
win.insdelln(3)   # Inserta 3 líneas
win.insdelln(-3)  # Elimina 3 líneas
```

### `redrawln()`

Marca un rango de líneas para que se redibujen.

```python
win.redrawln(2, 5)
```

Marca 5 líneas empezando por la línea 2.

### `redrawwin()`

Marca toda la ventana para que se redibuje.

```python
win.redrawwin()
```

Se utiliza cuando el contenido de la pantalla física puede no coincidir con el contenido lógico de la ventana.

### `clearok()`

Indica si la siguiente actualización debe limpiar y redibujar completamente la pantalla física.

```python
win.clearok(True)
```

Es útil si el terminal se ha quedado visualmente desincronizado.

---

## 4. Movimiento del cursor y coordenadas

### `move()`

Mueve el cursor dentro de la ventana.

```python
win.move(5, 10)
```

Lo posiciona en la fila 5, columna 10. No mueve la ventana por la pantalla, solo el cursor dentro de ella.

### `getyx()`

Devuelve las coordenadas actuales del cursor.

```python
y, x = win.getyx()
```

### `getbegyx()`

Devuelve la posición de origen de la ventana dentro de la pantalla.

```python
y, x = win.getbegyx()
```

Por ejemplo, una ventana creada con `newwin(10, 40, 5, 10)` tendrá normalmente origen `(5, 10)`.

### `getmaxyx()`

Devuelve las dimensiones de la ventana.

```python
height, width = win.getmaxyx()
```

### `getparyx()`

Devuelve la posición de la ventana respecto a su ventana padre.

```python
y, x = win.getparyx()
```

En ventanas sin padre puede devolver `(-1, -1)`.

### `enclose()`

Comprueba si una posición está dentro del borde de la ventana.

```python
inside = win.enclose(0, 0)
```

Devuelve `True` si las coordenadas están dentro de la región de la ventana, incluido el borde.

---

## 5. Leer caracteres y texto

### `getch()`

Lee un carácter o tecla del teclado y devuelve su código numérico.

```python
key = win.getch()
```

Ejemplo:

```python
if key == ord('q'):
    break
```

También permite leer desde una posición especificada:

```python
key = win.getch(2, 5)
```

Normalmente, para leer una tecla se utiliza la variante sin coordenadas.

### `get_wch()`

Similar a `getch()`, pero devuelve un carácter Unicode o un código de tecla especial.

```python
key = win.get_wch()
```

Ejemplo:

```python
if key == 'ñ':
    print("Has pulsado ñ")
```

Es preferible a `getch()` cuando necesitas manejar caracteres Unicode. Las teclas especiales pueden devolverse como enteros.

### `getkey()`

Lee una tecla y devuelve su representación como cadena.

```python
key = win.getkey()
```

Una tecla normal devuelve un carácter y una tecla especial puede devolver un nombre como `"KEY_UP"`.

### `getstr()`

Lee una cadena introducida por el usuario.

```python
text = win.getstr()
```

También puedes limitar su longitud:

```python
text = win.getstr(20)
```

O indicar la posición de lectura:

```python
text = win.getstr(2, 5, 20)
```

En Python devuelve `bytes`, por lo que puedes convertirlo a texto con:

```python
text = win.getstr().decode()
```

### `inch()`

Lee el carácter que hay en una posición de la ventana.

```python
ch = win.inch()
ch = win.inch(2, 5)
```

Devuelve un entero que puede contener el carácter junto con atributos asociados.

### `instr()`

Lee una cadena de caracteres de la ventana.

```python
text = win.instr()
```

Puedes limitar su longitud:

```python
text = win.instr(20)
```

También puedes indicar coordenadas:

```python
text = win.instr(2, 5, 20)
```

Devuelve `bytes`.

---

## 6. Actualizar la pantalla

La ventana mantiene un contenido lógico en memoria. Cuando escribes texto, normalmente no se actualiza inmediatamente el terminal.

### `refresh()`

Actualiza la ventana en la pantalla física.

```python
win.addstr(0, 0, "Hola")
win.refresh()
```

Es la forma más sencilla de escribir y mostrar contenido.

### `noutrefresh()`

Actualiza la estructura virtual de pantalla de `curses`, pero no realiza todavía la actualización física del terminal.

```python
win.addstr(0, 0, "Hola")
win.noutrefresh()
curses.doupdate()
```

Es útil cuando tienes varias ventanas:

```python
win1.noutrefresh()
win2.noutrefresh()
win3.noutrefresh()

curses.doupdate()
```

Así se puede actualizar todo de manera más eficiente, evitando refrescar cada ventana por separado.

### `is_wintouched()`

Comprueba si la ventana ha sido modificada desde la última actualización.

```python
changed = win.is_wintouched()
```

### `is_linetouched()`

Comprueba si una línea concreta ha sido modificada.

```python
changed = win.is_linetouched(3)
```

### `touchwin()`

Marca toda la ventana como modificada.

```python
win.touchwin()
```

### `untouchwin()`

Marca toda la ventana como no modificada.

```python
win.untouchwin()
```

### `touchline()`

Marca un rango de líneas como modificadas o no modificadas.

```python
win.touchline(2, 5, True)
```

Marca 5 líneas desde la línea 2.

### `syncup()`

Sincroniza el estado de modificación de la ventana con su ventana padre.

### `syncdown()`

Sincroniza el estado de modificación de la ventana con el de su ventana padre, teniendo en cuenta las áreas compartidas.

### `cursyncup()`

Sincroniza la posición del cursor de la ventana con su ventana padre.

### `syncok()`

Activa o desactiva la sincronización automática de cambios con la ventana padre.

```python
win.syncok(True)
```

---

## 7. Crear ventanas derivadas

### `derwin()`

Crea una ventana derivada dentro de otra ventana.

```python
sub = win.derwin(5, 10, 2, 3)
```

Crea una ventana de 5 filas y 10 columnas dentro de `win`, empezando en la fila 2, columna 3.

**Importante:** comparte el contenido de memoria con la ventana padre. Si escribes en una, el contenido compartido se refleja en la otra.

### `subwin()`

Crea una ventana que comparte memoria con otra ventana, pero utilizando coordenadas de la pantalla.

```python
sub = win.subwin(5, 10, 3, 5)
```

La posición `(3, 5)` se interpreta como una posición absoluta de pantalla.

### `subpad()`

Crea una ventana derivada de un pad.

```python
sub = pad.subpad(5, 10, 2, 3)
```

Un pad puede tener dimensiones mayores que las de la pantalla y mostrar distintas regiones mediante operaciones de refresco.

---

## 8. Mover y redimensionar ventanas

### `mvwin()`

Mueve la ventana a una nueva posición de la pantalla.

```python
win.mvwin(10, 20)
```

La ventana pasa a estar situada en `(10, 20)`.

### `mvderwin()`

Mueve el área visible de una ventana derivada dentro de su ventana padre.

```python
sub.mvderwin(3, 5)
```

No mueve la ventana por la pantalla, sino la región que representa dentro del padre.

### `resize()`

Cambia el tamaño de la ventana.

```python
win.resize(20, 50)
```

Ahora tendrá 20 filas y 50 columnas.

Para consultar el tamaño actual:

```python
height, width = win.getmaxyx()
```

---

## 9. Superponer y copiar ventanas

### `overlay()`

Copia el contenido de una ventana sobre otra, ignorando los espacios que actúan como fondo.

```python
win1.overlay(win2)
```

Permite superponer contenido sin borrar lo que hay debajo cuando el carácter de origen es el carácter de fondo.

### `overwrite()`

Copia el contenido de una ventana sobre otra, incluyendo los caracteres de fondo.

```python
win1.overwrite(win2)
```

A diferencia de `overlay()`, sobrescribe también los espacios.

### `putwin()`

Guarda la estructura y contenido de una ventana en un archivo binario.

```python
with open("window.dat", "wb") as f:
    win.putwin(f)
```

Se utiliza para guardar el estado de una ventana y posteriormente recuperarlo con `curses.getwin()`.

---

## 10. Control de entrada y comportamiento

### `keypad()`

Activa o desactiva el reconocimiento de teclas especiales.

```python
win.keypad(True)
```

Permite interpretar correctamente teclas como:

- Flechas
- Inicio
- Fin
- Page Up
- Page Down

Sin `keypad(True)`, algunas teclas especiales pueden recibirse como secuencias de caracteres.

### `nodelay()`

Activa o desactiva la lectura no bloqueante.

```python
win.nodelay(True)
```

Con esto, `getch()` devuelve `-1` cuando no hay ninguna tecla disponible en lugar de esperar.

Es útil para juegos y aplicaciones interactivas.

### `timeout()`

Establece cuánto tiempo espera una lectura de teclado.

```python
win.timeout(1000)
```

Espera hasta 1000 milisegundos.

- `-1`: espera indefinidamente.
- `0`: lectura no bloqueante.
- `1000`: espera un segundo.

### `notimeout()`

Controla el comportamiento del tiempo de espera al interpretar secuencias de teclas especiales.

```python
win.notimeout(True)
```

No es lo mismo que `timeout()`: afecta a la interpretación de secuencias de teclas, no al tiempo general de espera de `getch()`.

### `immedok()`

Si se activa:

```python
win.immedok(True)
```

Las operaciones de escritura pueden provocar una actualización inmediata de la pantalla.

Normalmente se deja desactivado cuando se quiere controlar explícitamente cuándo se refresca.

### `leaveok()`

Permite que `curses` no tenga que posicionar el cursor físico del terminal en la posición lógica de la ventana tras una actualización.

```python
win.leaveok(True)
```

Es útil cuando la posición del cursor no es importante y se busca optimizar las actualizaciones.

---

## 11. Scroll y regiones de desplazamiento

### `scroll()`

Desplaza el contenido de la ventana.

```python
win.scroll(1)   # Una línea hacia arriba
win.scroll(-1)  # Una línea hacia abajo
```

### `scrollok()`

Permite o impide que la ventana se desplace automáticamente cuando se escribe más allá de la última línea.

```python
win.scrollok(True)
```

Si está desactivado, no se permite el desplazamiento automático.

### `setscrreg()`

Define la región de desplazamiento de la ventana.

```python
win.setscrreg(2, 8)
```

Establece una región de scroll entre las filas 2 y 8, ambas inclusive.

Es útil si tienes una ventana con un encabezado fijo y quieres que solo se desplace la parte inferior.

### `idlok()`

Permite a `curses` utilizar operaciones de inserción y eliminación de líneas del terminal cuando sea posible.

```python
win.idlok(True)
```

### `idcok()`

Permite utilizar operaciones de inserción y eliminación de caracteres del terminal.

```python
win.idcok(True)
```

Ambos son ajustes de optimización para el terminal.

---

## 12. Variantes de actualización y recorte

Algunos métodos de `window` tienen variantes que permiten actualizar o copiar solamente una parte de la ventana.

### `refresh(pminrow, pmincol, sminrow, smincol, smaxrow, smaxcol)`

Permite mostrar solamente una región de un pad o ventana dentro de un área de la pantalla.

```python
win.refresh(0, 0, 5, 10, 15, 40)
```

Los parámetros indican:

| Parámetro | Significado |
|---|---|
| `pminrow` | Fila inicial de la ventana origen |
| `pmincol` | Columna inicial de la ventana origen |
| `sminrow` | Fila inicial en pantalla |
| `smincol` | Columna inicial en pantalla |
| `smaxrow` | Fila final en pantalla |
| `smaxcol` | Columna final en pantalla |

Esta variante es especialmente útil con `curses.newpad()`.

### `noutrefresh(pminrow, pmincol, sminrow, smincol, smaxrow, smaxcol)`

Hace lo mismo que la variante especial de `refresh()`, pero prepara la actualización sin dibujar inmediatamente en el terminal.

Después puedes llamar a:

```python
curses.doupdate()
```

### `overlay(destwin, ...)`

Copia una región de la ventana origen sobre otra ventana, respetando los caracteres de fondo.

```python
win1.overlay(win2, 0, 0, 2, 2, 10, 30)
```

Los parámetros permiten definir la región origen y destino.

### `overwrite(destwin, ...)`

Igual que `overlay()`, pero copia también los caracteres de fondo.

```python
win1.overwrite(win2, 0, 0, 2, 2, 10, 30)
```

---

## 13. Otros atributos y métodos

### `encoding`

Es un atributo que indica la codificación utilizada por la ventana para convertir texto.

```python
print(win.encoding)
```

Por ejemplo, puede mostrar una codificación como `"utf-8"`.

### `get_wch()`

Variante de lectura Unicode. Las teclas especiales pueden devolverse como códigos enteros en lugar de cadenas.

### `getkey()`

Convierte la tecla recibida a una representación de cadena. Puede lanzar `curses.error` si no hay una tecla disponible.

### `cursyncup()`

Sincroniza el cursor de la ventana con el de su ventana padre. Es especialmente relevante para ventanas derivadas.

### `syncok(flag)`

Si se activa la sincronización automática, los cambios en la ventana derivada pueden propagarse al estado de modificación del padre.

### `syncup()` y `syncdown()`

Se utilizan para sincronizar las regiones modificadas entre ventanas relacionadas.

---

## 14. Resumen de los métodos más importantes

| Método | Uso |
|---|---|
| `addstr()` | Escribir texto |
| `addch()` | Escribir un carácter |
| `move()` | Mover el cursor |
| `getch()` | Leer una tecla |
| `get_wch()` | Leer una tecla Unicode |
| `getstr()` | Leer texto |
| `refresh()` | Mostrar cambios |
| `noutrefresh()` | Preparar actualización |
| `erase()` | Borrar ventana |
| `clear()` | Borrar y redibujar |
| `box()` | Dibujar un borde |
| `border()` | Dibujar bordes personalizados |
| `getyx()` | Obtener posición del cursor |
| `getmaxyx()` | Obtener dimensiones |
| `getbegyx()` | Obtener posición en pantalla |
| `mvwin()` | Mover ventana |
| `resize()` | Cambiar tamaño |
| `scroll()` | Desplazar contenido |
| `keypad()` | Habilitar teclas especiales |
| `timeout()` | Configurar espera de teclado |
| `nodelay()` | Leer sin bloquear |

---

## 15. Ejemplo práctico

Este ejemplo utiliza varios métodos de `curses.window` para crear una ventana con borde, mostrar texto y leer teclas.

```python
import curses


def main(stdscr):
    curses.curs_set(0)

    win = curses.newwin(10, 40, 2, 5)

    win.box()
    win.keypad(True)
    win.timeout(100)

    win.addstr(1, 2, "Mi ventana curses")
    win.addstr(3, 2, "Pulsa una tecla")
    win.addstr(7, 2, "ESC para salir")

    win.refresh()

    while True:
        key = win.getch()

        if key == 27:
            break

        win.erase()
        win.box()
        win.addstr(1, 2, "Mi ventana curses")
        win.addstr(3, 2, f"Tecla: {key}")
        win.addstr(7, 2, "ESC para salir")
        win.refresh()


curses.wrapper(main)
```

---

## 16. Diferencias importantes entre `window`, `pad`, `subwin` y `derwin`

- **`window`**: ventana normal que ocupa una región de la pantalla.
- **`pad`**: ventana que puede ser más grande que la pantalla y permite mostrar diferentes regiones mediante parámetros de refresco.
- **`subwin`**: ventana hija que comparte memoria con su padre y utiliza coordenadas de pantalla.
- **`derwin`**: ventana derivada que comparte memoria con su padre y utiliza coordenadas relativas al padre.

Estas diferencias son importantes al construir interfaces con paneles, menús, áreas de texto desplazables o ventanas superpuestas.

## Nota final

Los stubs describen las firmas de los métodos, pero algunas sobrecargas, comportamientos o restricciones pueden variar según la versión de Python, ncurses y el terminal. Para detalles exactos, conviene consultar la documentación oficial de [`curses`](https://docs.python.org/3/library/curses.html) y de ncurses.
