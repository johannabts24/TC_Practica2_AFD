## Información de los Integrantes
* **Institución:** Instituto Politécnico Nacional (IPN)
* **Escuela:** Escuela Superior de Cómputo (ESCOM) 
* **Unidad de Aprendizaje:** Teoría de la Computación 
* **Programa Académico:** Ingeniería en Sistemas Computacionales / Plan 2020 
* **Grupo:** 4CM4
* **Alumnos:** 
   * Diego Ruperto Hernandez (Boleta: 2024630696)
   * Maria Jose Venegas Martinez (Boleta: 2024630831)

---

## Objetivo
El propósito de esta práctica es profundizar en la comprensión y aplicación de los Autómatas Finitos No Deterministas (AFND) mediante el uso de JFLAP, y desarrollar una aplicación con interfaz gráfica que permita simular Autómatas Finitos Deterministas (AFD) a partir de diferentes formatos de entrada.

## Introduccion 
En esta practica exploraremos los conceptos de: **Automata Finito Determinista**, este concepto es basico en nuestra unidad de aprendizaje y para nuestra practica ya que nos ayudara de mucho para realizar todo el trabajo.

**Un Autómata Finito Determinista consta de:**
1. Un conjunto finito de estados, a menudo designado como Q.
2. Un conjunto finito de símbolos de entrada, a menudo designado como
∑ (sigma).
3. Una función de transición que toma como argumentos un estado y un
símbolo de entrada y devuelve un estado. La función de transición se
designa habitualmente como ᵟ o Δ (delta).
4. Un estado inicial, uno de los estados de Q.
5. Un conjunto de estados finales o de aceptación F. El conjunto F es un
subconjunto de Q.


## Funcionalidades del Sistema
La aplicación (desarrollada en Python con Tkinter) implementa los siguientes módulos:

1. **Subcadenas, Prefijos y Sufijos:**
   * Cálculo exhaustivo de todas las subcadenas, prefijos y sufijos de una cadena de entrada.
   * Interfaz gráfica organizada para la visualización de resultados.

2. **Cerraduras de Kleene y Positiva:** 
   * Cálculo de la cerradura de Kleene ($\Sigma^*$) y la cerradura positiva ($\Sigma^+$) para un alfabeto definido.
   * Opción para especificar la longitud máxima de las cadenas a generar.

3. **Automatas Finitos Deterministas (Carga):**
   * Carga de AFD por distintos documentos, tanto .jff y .json.
   * Se nuestra el modelo del AFD. 
   * Apartir de estos datos se crea la quintupla de el AFD.
   * Opción para probar cualquier cadena en el ADF.
   * Visualización del camino tomado por cada digito de la cadena entre los estados del AFD hasta ser rechazada o aceptada.

4. **Automatas Finitos Deterministas (Construye):**
   * Opción de especificar la quintupla de un AFD de forma manual.
   * Apartir de esos datos se crea el diagrama del AFD.
   * Opción para probar cualquier cadena en el ADF.
   * Visualización del camino tomado por cada digito de la cadena entre los estados del AFD hasta ser rechazada o aceptada.
   * Se muestra el modelo del AFD. 
   * Opcion de guardar el modelo del AFD en los archivos .jff y .json

## Instalación de entorno virtual
 **Instalación y Configuración de Python:** Antes de comenzar a utilizar **Tkinter** para desarrollar la interfaz gráfica de la práctica, es necesario tener Python instalado y configurado. Para ello, siga los siguientes pasos:

1.**Instalar Python**

* Descargue Python: Visite la página oficial de Python en https://www.python.org/downloads/.
* Instale Python: Ejecute el instalador. Durante la instalación, asegúrese de marcar la casilla **"Add Python to PATH"** para que Python se pueda ejecutar desde cualquier terminal.
* Verifique la Instalación : Una vez instalado, abra una terminal (símbolo del sistema en Windows o terminal en macOS/Linux) y ejecute el siguiente comando:

```
python --version
```

Esto debería mostrar la versión instalada de Python. Para esta aplicacion ocuparemos la version de python 3.12.3

2.**Instalar Visual Studio Code**

Visual Studio Code (VS Code) es un entorno de desarrollo ligero y flexible que puede utilizar para programar en Python.
* Descargue VS Code: Diríjase al sitio oficial de Visual Studio Code y descargue la versión para su sistema operativo.
* Instale la Extensión de Python: Abra **VS Code**, diríjase a la pestaña de **Extensiones** (ícono de cubo en la barra lateral), busque e instale la extensión de **Python**. Esto habilitará herramientas adicionales como el resaltado de sintaxis y depuración para Python.

## Preparación del entorno virtual
1.**Crear un Entorno Virtual en Python**

Es recomendable trabajar en entornos virtuales para mantener las dependencias del proyecto aisladas. A continuación, se explica cómo crear un entorno virtual para su proyecto:
* Abra una terminal en Visual Studio Code.
* Navegue hasta la carpeta de su proyecto o cree una nueva carpeta para su proyecto con:

```
mkdir MiProyecto
cd MiProyecto
```

* Cree un entorno virtual ejecutando el siguiente comando:

```
python -m venv venv
```

Esto creará una carpeta llamada venv que contendrá su entorno virtual.

* Active el entorno virtual :
   * En Windows: ```venv\Scripts\activate```
   * En macOS/Linux: ```source venv/bin/activate```

* Verifique que el entorno está activado: El nombre del entorno (venv) debería aparecer al principio de la línea en su terminal.

2.**Instalar Tkinter**

Con el entorno virtual activado, instale el paquete de Tkinter, que es necesario para desarrollar la interfaz gráfica.
Para ello, ejecute el siguiente comando en la terminal:

   * En Windows: ```pip install tk```
   * En macOS/Linux: ```sudo apt-get install python3-tk   ```

**Probar un Programa Simple en Tkinter**
* Cree un archivo Python: En la carpeta de su proyecto, cree un archivo con el nombre **app.py**.
* Escriba el siguiente código básico en el archivo app.py para probar Tkinter:

 ```python
from tkinter import Tk, Label

app = Tk()
app.title("Hola mundo")
label = Label(app, text="¡Hola, mundo!")
label.pack()
app.mainloop()   
```

* Ejecute el archivo desde la terminal : ```python app.py```

* Verifique que se abre la aplicación: Esto debería abrir una ventana de navegador con el mensaje: **¡Hola Mundo!**

Recomendación
Asegúrese de activar el entorno virtual cada vez que trabaje en su proyecto, para garantizar que las dependencias se instalen correctamente en el entorno aislado.

Una vez listo nuestro compilador, nuestro lenguaje de programacion y las librerias que instalamos dentro de nuestro entorno virtual aislado pasaremos con la funcionalidad de nuestro codigo. 

# Funcionalidad del código
## Logica de las cadenas (Operaciones sobre cadenas)

### Prefijos: 
Un prefijo es una subcadena que aparece al inicio de una cadena original $w$. Formalmente, una cadena $x$ es un prefijo de $w$ si existe una cadena $y$ tal que $w = xy$.

$$P(w) = \{x \mid \exists y \in \Sigma^*, w = xy\}$$

**Implementacion del codigo**
```python
def get_prefixes(string):
    """Calcula todos los prefijos de una cadena."""
    # Retorna una lista de rebanadas (slices) desde el inicio
    return [string[:i] for i in range(len(string) + 1)] 
```
**Como funciona**:
* **Rango de Iteración**: El ```range(len(string) + 1)``` asegura que se incluya desde el índice 0 hasta la longitud total, permitiendo capturar tanto la cadena vacía ($\lambda$) como la cadena completa.
* **Slicing Dinámico**: Utiliza la sintaxis de Python [:i] para extraer subcadenas que comienzan siempre en la posición inicial (índice 0) y terminan en la posición $i$.
* **Comprensión de Listas**: Genera la colección completa de prefijos en una sola línea, manteniendo una complejidad de tiempo ```$O(n^2)$``` debido a la creación de las subcadenas.Resultado Estructurado: Para una cadena como "abc", la función devuelve de forma ordenada: ```['', 'a', 'ab', 'abc']```.

### Sufijos: 
Un sufijo es una subcadena que aparece al final de una cadena original $w$. Formalmente, una cadena $y$ es un sufijo de $w$ si existe una cadena $x$ tal que $w = xy$.

$$S(w) = \{y \mid \exists x \in \Sigma^*, w = xy\}$$

**Implementacion del codigo**
```python
def get_suffixes(string):
    """Calcula todos los sufijos de una cadena."""
    # Retorna una lista de rebanadas (slices) hasta el final
    return [string[i:] for i in range(len(string) + 1)] 
```
**Como funciona**:
* **Desplazamiento del Índice**: El ```range(len(string) + 1)``` define el punto de inicio de cada subcadena. Al incrementar ```$i$```, el punto de corte se mueve hacia la derecha.
* **Slicing Inverso**: Utiliza la sintaxis de Python ```[i:]``` para extraer todo el contenido desde la posición ```$i$``` hasta el último carácter de la cadena original.
* **Inclusión de la Cadena Vacía**: Cuando ```$i$``` alcanza el valor de ```len(string)```, el slice ```[len:]``` genera automáticamente la cadena vacía ($\lambda$), cumpliendo con la definición formal de sufijos.
* **Orden de Generación**: Para una cadena como "abc", la función genera los sufijos en orden decreciente: ```['abc', 'bc', 'c', '']```.

### Subcadenas:
Una subcadena es cualquier segmento contiguo de una cadena original $w$. Formalmente, una cadena $z$ es una subcadena de $w$ si existen dos cadenas $x, y \in \Sigma^*$ tales que $w = xzy$.

$$\text{Sub}(w) = \{z \mid \exists x, y \in \Sigma^*, w = xzy\}$$

**Implementacion del codigo**
```python
def get_substrings(string):
    """Calcula todas las subcadenas posibles ordenadas por longitud."""
    substrings = {""} # Inicializa con la cadena vacía (λ)
    n = len(string)
    for i in range(n):
        for j in range(i + 1, n + 1):
            substrings.add(string[i:j])
    return sorted(list(substrings), key=lambda x: (len(x), x))
```
**Como funciona**:
* **Doble Iteración (Anidada)**: Utiliza dos ciclos for para definir los límites de cada segmento. El índice ```i``` marca el inicio de la subcadena, mientras que j marca el final (exclusivo).
* **Uso de Conjuntos (set)**: Se utiliza ```substrings = {""}``` para evitar duplicados de forma eficiente. Esto es crucial cuando la cadena original tiene caracteres repetidos (ej. "aaaa").
**Slicing de Rangos**: La operación ```string[i:j]``` extrae todas las combinaciones posibles de caracteres contiguos dentro del rango ```$[i, j)$```.
* **Criterio de Ordenamiento**: La función sorted utiliza una llave lambda para organizar los resultados primero por su longitud ```(len(x))``` y, en caso de empate, de forma alfabética (x).
* **Resultado Estructurado**: Para una cadena "abc", el conjunto se transforma en una lista ordenada: ```['', 'a', 'b', 'c', 'ab', 'bc', 'abc']```.

## Logica de las lenguajes (Operaciones sobre Lenguajes)
Este módulo implementa las operaciones de potencias de un alfabeto $\Sigma$ para generar conjuntos de cadenas según las reglas de los lenguajes formales.

### Detalles tecnicos de Implementacion
* **Uso de ```itertools```**: Se eligió esta librería estándar de Python porque es altamente eficiente para manejar combinaciones y permutaciones, evitando el uso de múltiples ciclos anidados manuales que aumentarían la complejidad computacional.
* **Concatenación**: Debido a que ```itertools.product``` devuelve tuplas $(ej: ('a', 'b'))$, utilizamos ```''.join(c)``` para unir esos caracteres en una sola cadena de texto $("ab")$ antes de mostrarla en la interfaz.

### Cerradura de Kleene
La cerradura de Kleene de un alfabeto $\Sigma$, denotada como $\Sigma^*$, es el conjunto de todas las cadenas posibles que pueden formarse con los símbolos de $\Sigma$, incluyendo la cadena vacía ($\lambda$). Formalmente, es la unión infinita de potencias del alfabeto.

$$\Sigma^* = \bigcup_{i=0}^{\infty} \Sigma^i = \Sigma^0 \cup \Sigma^1 \cup \Sigma^2 \cup \dots$$

**Implementacion del codigo**
```python
def get_kleene_closure(alphabet, max_n):
    """Calcula la unión de Sigma^0 hasta Sigma^n."""
    closure = set()
    for i in range(max_n + 1):
        # Acumula las potencias desde i = 0 hasta max_n
        closure.update(get_sigma_n(alphabet, i))
    return sorted(list(closure), key=lambda x: (len(x), x))
```
**Como funciona**:
* **Unión de Potencias**: Utiliza un ciclo for que itera desde $0$ hasta ```max_n```. En cada paso, invoca a una función auxiliar ```(get_sigma_n)``` que genera todas las combinaciones de longitud exacta ```$i$```.
* **Base de la Cerradura**: Al iniciar el rango en $0$, la función garantiza la inclusión de $\Sigma^0$, que por definición siempre contiene únicamente a la cadena vacía ($\lambda$).
* **Estructura de Conjunto**: El uso de ```set()``` y el método ```.update()``` asegura que no existan elementos duplicados durante la construcción del lenguaje, permitiendo una gestión de memoria eficiente.
* **Ordenamiento Canónico**: Al igual que en las subcadenas, el resultado final se organiza primero por longitud y luego de forma lexicográfica, lo que facilita la lectura del lenguaje generado.
* **Resultado Estructurado**: Para $\Sigma = \{a, b\}$ y ```$n=2$```, el resultado es: ```['', 'a', 'b', 'aa', 'ab', 'ba', 'bb']```.

### Cerradura Positiva
La cerradura positiva de un alfabeto $\Sigma$, denotada como $\Sigma^+$, es el conjunto de todas las cadenas posibles que pueden formarse con los símbolos de $\Sigma$, con una longitud mínima de 1. 
Formalmente, es la cerradura de Kleene excluyendo la cadena vacía ($\lambda$).

$$\Sigma^+ = \Sigma^* - \{\lambda\} = \bigcup_{i=1}^{\infty} \Sigma^i$$

**Implementacion del codigo**
```python
def get_positive_closure(alphabet, max_n):
    """Calcula la unión de Sigma^1 hasta Sigma^n."""
    closure = set()
    for i in range(1, max_n + 1):
        # El rango inicia en 1 para excluir la cadena vacía
        closure.update(get_sigma_n(alphabet, i))
    return sorted(list(closure), key=lambda x: (len(x), x))
```
**Como funciona**:
* **Exclusión de $\Sigma^0$**: A diferencia de la cerradura de Kleene, el ciclo for inicia en $1$. Esto garantiza que todas las cadenas generadas tengan al menos un símbolo del alfabeto original.
* **Crecimiento Exponencial**: La función acumula los conjuntos de cadenas de longitud $1, 2, \dots, n$. El tamaño del conjunto resultante crece según la fórmula $|\Sigma|^1 + |\Sigma|^2 + \dots + |\Sigma|^n$.
* **Gestión de Memoria**: Al igual que en los módulos anteriores, el uso de ```set().update()``` permite integrar las potencias del alfabeto eliminando cualquier redundancia técnica antes de la conversión final a lista.
* **Criterio de Ordenamiento**: El resultado se entrega organizado bajo un esquema de longitud ascendente y luego lexicográfico, lo cual es el estándar para representar lenguajes formales en computación.
* **Resultado Estructurado**: Para $\Sigma = \{0, 1\}$ y $n=2$, el resultado es: ```['0', '1', '00', '01', '10', '11']```.

## Logica de los AFD
### Clase DFA (Lógica del Autómata)
Esta clase representa la definición formal de un Autómata Finito Determinista. Actúa como el motor lógico que procesa las cadenas, gestiona la persistencia de datos (archivos) y calcula las coordenadas para la representación gráfica.

$$M = (Q, \Sigma, \delta, q_0, F)$$

**Implementacion del codigo**
```python
class DFA:
    def __init__(self):
        self.states = []           # Conjunto Q
        self.alphabet = []         # Alfabeto Sigma
        self.initial_state = None  # Estado inicial q0
        self.final_states = []     # Conjunto de estados finales F
        self.transitions = {}      # Función de transición delta: (q, a) -> q'
```
**Como funciona**:
* **Procesamiento de Cadenas**: El método validate_string implementa la función extendida de transición. Recorre la cadena símbolo a símbolo; si al finalizar el recorrido el estado actual $q \in F$, la cadena es aceptada.
* **Persistencia Multiformato**:

    * 1. ```JSON```: Guarda y carga la estructura utilizando diccionarios nativos de Python.
    * 2. ```JFF (JFLAP)```: Implementa el parseo y generación de ```XML``` para asegurar la compatibilidad con herramientas externas de teoría de la computación.

* **Renderizado Matemático**: El método draw_on_canvas calcula la posición de los estados utilizando funciones trigonométricas ```($sin, cos$)``` para distribuir los nodos en un círculo perfecto dentro del Canvas.
* **Manejo de Transiciones**: Utiliza un diccionario donde las llaves son tuplas (estado_origen, simbolo) y el valor es el estado_destino, permitiendo un acceso de complejidad ```$O(1)$``` durante la simulación.

## Interfaz Grafica (main.py)
### Clase App (Interfaz Gráfica)
La clase App actúa como el controlador principal de la aplicación. Gestiona la interfaz multpestaña utilizando tkinter y conecta las entradas del usuario con la lógica de autómatas y lenguajes.

**Implementacion del codigo**
```python
class App:    
    def __init__(self, root):
        self.root = root
        # Inicialización de motores AFD
        self.dfa_sim = DFA() 
        self.dfa_const = DFA()
        self.c_in = {} # Entradas para el constructor
        
        # Configuración de Notebook (Pestañas)
        self.nb = ttk.Notebook(self.root)
        self.setup_tabs() # Define la UI de cada módulo
```
**Como funciona (Llamadas a funciones)**:
* **Delegación de Tareas**: La clase no calcula las cerraduras o transiciones por sí misma; en su lugar, captura los datos de los ```tk.Entry``` y los envía a ```strings_logic.py``` o ```afd_logic.py```, recibiendo los resultados para imprimirlos en los objetos ```tk.Text```.
* **Sincronización de Datos**: Antes de validar o guardar, la clase ejecuta una función de "barrido" que lee todas las celdas de la tabla $\delta$ y los campos de texto para actualizar el objeto matemático DFA.
* **Renderizado de Grafos**: Invoca el método ```.draw_on_canvas()``` del objeto autómata, pasando la referencia del ```tk.Canvas``` correspondiente para dibujar estados y transiciones.
* **Formato por Pestañas**: El diseño visual se basa en una estética Dark Mode con acentos de color específicos para cada funcionalidad, facilitando la navegación mediante un componente ```ttk.Notebook```.

### **Pestaña 1: Operaciones sobre Cadenas**
Esta parte del programa sirve para que el usuario escriba una palabra y vea cuáles son sus prefijos, sufijos y subcadenas. Es la herramienta básica para analizar cómo se forma una cadena de texto.

**Implementación del código**
```python
# --- PESTAÑA 1: CADENAS ---
def setup_tab_cadenas(self):
    t = self.temas
    # Crea el espacio para escribir y el espacio para ver resultados
    left_p = tk.Frame(main_f, bg="#1e293b", width=350)
    self.ent_w = tk.Entry(left_p, font=("Consolas", 13), bg="#0f172a", fg="white")
    
    # Botón que activa el análisis
    tk.Button(left_p, text="ANALIZAR", command=self.run_c, bg=t["btn"])
    
    # Cuadro de texto donde se muestra la respuesta
    self.txt_c = tk.Text(right_p, bg="#020617", fg=t["accent"])
```

**Como funciona**:
* **Recibe el texto**: El programa toma lo que escribiste en la caja de entrada (`ent_w`).
* **Usa la lógica**: Envía esa palabra a las funciones que ya tienes programadas para que calculen las partes de la cadena.
* **Prepara el mensaje**: Acomoda los resultados (prefijos, sufijos, etc.) con etiquetas y espacios para que se entiendan bien.
* **Limpia y muestra**: Borra lo que estaba escrito antes en la pantalla de resultados y pone la nueva información.
* **Colores**: Usa el color verde (tema 0) para que sepas que estás en la sección de cadenas.


### **Función de ejecución (`run_c`)**
Se encarga de conectar lo que el usuario escribe con los cálculos matemáticos.

**Implementación del código**
```python
def run_c(self):
    # Obtiene la palabra escrita
    w = self.ent_w.get()
    
    # Junta todos los resultados en un solo texto
    res = f"PREFIJOS: {get_prefixes(w)}\n\nSUFIJOS: {get_suffixes(w)}\n\nSUBCADENAS: {get_substrings(w)}"
    
    # Borra el cuadro de texto y pega el resultado nuevo
    self.txt_c.delete("1.0", tk.END)
    self.txt_c.insert(tk.END, res)
```

**Como funciona**:
* **Lectura**: Guarda en una variable llamada `w` lo que pusiste en la pantalla.
* **Cálculo**: Llama a las funciones externas para obtener las listas de prefijos, sufijos y subcadenas.
* **Vaciado**: Usa `delete` para que el resultado anterior no se amontone con el nuevo.
* **Escritura**: Pone el texto final en el cuadro negro para que el usuario lo pueda leer.


### **Pestaña 2: Operaciones sobre Lenguajes**
Esta parte sirve para crear listas de palabras combinando los símbolos de un alfabeto (como "a, b"). El usuario decide qué símbolos usar y qué tan largas pueden ser las combinaciones.

**Implementación del código**
```python
# --- PESTAÑA 2: LENGUAJES ---
def setup_tab_lenguajes(self):
    t = self.temas
    # Espacios para escribir el alfabeto (Σ) y el límite de largo (n)
    self.ent_l = tk.Entry(left_p, font=("Consolas", 13), bg="#0f172a")
    self.ent_n = tk.Entry(left_p, font=("Consolas", 13), bg="#0f172a")
    
    # Botón que inicia la creación de las listas
    tk.Button(left_p, text="GENERAR", command=self.run_l, bg=t["btn"])
    
    # Pantalla donde aparecen los lenguajes generados
    self.txt_l = tk.Text(right_p, bg="#020617", fg=t["accent"])
```

**Como funciona**:
* **Pide datos**: Necesita que escribas los símbolos separados por comas y un número para el tamaño máximo.
* **Calcula cerraduras**: Usa la lógica matemática para generar la "Cerradura de Kleene" (que incluye la palabra vacía) y la "Cerradura Positiva".
* **Muestra resultados**: Pone las listas de palabras resultantes en el cuadro de texto de la derecha.
* **Colores**: Usa el color amarillo/dorado (tema 1) para identificar esta sección.

---

### **Función de ejecución (`run_l`)**
Es la encargada de leer el alfabeto y el número que pusiste para calcular los lenguajes.

**Implementación del código**
```python
def run_l(self):
    # Limpia y separa los símbolos del alfabeto
    sig = [x.strip() for x in self.ent_l.get().split(",") if x.strip()]
    
    # Intenta leer el número n; si no es un número, avisa del error
    try: n_val = int(self.ent_n.get().strip())
    except: messagebox.showerror("Error", "n debe ser entero"); return
    
    # Llama a la lógica y guarda los resultados en 'res'
    res = f"SIGMA* (n={n_val}): {get_kleene_closure(sig, n_val)}\n\n" \
          f"SIGMA+ (n={n_val}): {get_positive_closure(sig, n_val)}"
    
    # Borra la pantalla anterior y escribe la nueva
    self.txt_l.delete("1.0", tk.END)
    self.txt_l.insert(tk.END, res)
```

**Como funciona**:
* **Limpieza**: Toma lo que escribiste en el alfabeto, quita espacios y separa los símbolos por las comas.
* **Seguridad**: Revisa que el número $n$ sea válido. Si escribes letras donde va el número, te muestra una ventana de error.
* **Cálculo**: Envía el alfabeto y el número a las funciones `get_kleene_closure` y `get_positive_closure`.
* **Actualización**: Borra todo el texto viejo y pega las nuevas listas de palabras generadas.

### **Pestaña 3: Simulador de Autómatas**
Esta sección sirve para probar autómatas que ya tienes guardados en tu computadora. Puedes ver cómo están dibujados y checar si aceptan o rechazan las palabras que tú escribas.

**Implementación del código**
```python
# --- PESTAÑA 3: SIMULADOR ---
def setup_tab_simulador(self):
    t = self.temas
    # Botón para buscar el archivo del autómata en la PC
    tk.Button(top, text="CARGAR ARCHIVO", command=self.importar_sim, bg=t["btn"])
    
    # El dibujo del autómata (círculos y flechas)
    self.can_sim = tk.Canvas(paned, bg="#020617")
    
    # Campo para escribir la palabra a probar
    self.ent_cad_sim = tk.Entry(val_f, font=("Consolas", 14))
    tk.Button(val_f, text="VALIDAR EN AFD", command=self.validar_sim)
```

**Como funciona**:
* **Carga archivos**: Te permite abrir archivos de tipo JSON o JFF (de JFLAP).
* **Dibuja el AFD**: En cuanto abres el archivo, el programa dibuja el diagrama de estados automáticamente.
* **Muestra la tabla**: Crea una tabla de transiciones para que veas a qué estado se va con cada letra.
* **Comprobación de cadenas**: Tú escribes una cadena y el simulador te dice paso a paso qué camino siguió el autómata.

### **Funciones Principales del Simulador**
Estas tres funciones se encargan de leer el archivo, probar la palabra y actualizar los datos en pantalla.

**Implementación del código**
```python
# 1. Función para abrir el archivo
def importar_sim(self):
    p = filedialog.askopenfilename() # Abre la ventana para elegir archivo
    if p:
        if p.endswith(".json"): self.dfa_sim.load_from_json(p)
        else: self.dfa_sim.load_from_jff(p)
        self.dfa_sim.draw_on_canvas(self.can_sim) # Lo dibuja
        self.update_q_ui() # Actualiza la fórmula de abajo

# 2. Función para probar la palabra
def validar_sim(self):
    rec, ok = self.obtener_recorrido_str(self.dfa_sim, self.ent_cad_sim.get())
    self.txt_trace_sim.delete("1.0", tk.END)
    self.txt_trace_sim.insert(tk.END, rec) # Pone el camino seguido
    # Cambia el color: verde si sirve, rojo si no
    self.lbl_res_sim.config(text="ACEPTADA" if ok else "RECHAZADA", 
                            fg="#10b981" if ok else "#ef4444")

# 3. Función para mostrar la fórmula matemática
def update_q_ui(self):
    d = self.dfa_sim
    # Junta todos los estados, alfabeto y finales en un texto
    self.lbl_q.config(text=f"M = ({{Estados}}, {{Alfabeto}}, δ, Inicial, {{Finales}})")
```

**Como funciona**:
* **Importar**: Busca el archivo en tu carpeta. Si es un archivo compatible, lo lee, dibuja el diagrama en el cuadro negro y llena la tabla de transiciones.
* **Validar**: Revisa la palabra que escribiste. Te muestra en un cuadro de texto el "recorrido" (paso por paso) y al final te pone en letras grandes y de color si la palabra es **ACEPTADA** o **RECHAZADA**.
* **Actualizar formula**: Es puramente visual; escribe en la parte de arriba la definición formal del autómata $M = (Q, \Sigma, \delta, q_0, F)$ para que sepas exactamente qué autómata tienes cargado.

### **Pestaña 4: Constructor de AFD**
Esta sección permite que el usuario "fabrique" su propio autómata. Tú escribes los estados y las letras, y el programa genera una tabla para que rellenes a dónde va cada flecha.

**Implementación del código**
```python
# --- PESTAÑA 4: CONSTRUCTOR ---
def setup_tab_constructor(self):
    t = self.temas
    # Botón para crear la cuadrícula de la tabla delta
    tk.Button(p_left, text="GENERAR TABLA δ", command=self.gen_matriz_c)
    
    # Botón para dibujar el autómata y probar una palabra
    tk.Button(val_f_c, text="DIBUJAR Y VALIDAR", command=self.upd_and_test_c)
    
    # Botones para guardar tu trabajo
    tk.Button(f_save, text="GUARDAR JSON", command=self.exportar_json_c)
```
**Como funciona**:
* **Crea la tabla**: Al poner los estados y el alfabeto, el programa genera celdas vacías para que definas las transiciones.
* **Sincroniza**: Toma todo lo que escribiste en las tablitas y lo convierte en un autómata real en la memoria.
* **Dibuja y Prueba**: Genera el diagrama visual y te dice si la palabra que quieres probar es válida para ese diseño.
* **Exporta**: Te permite guardar tu autómata para usarlo después en este programa o en JFLAP.

### **Funciones del Constructor**
Estas funciones gestionan la creación de la tabla, la actualización del dibujo y el guardado de archivos.

**Implementación del código**
```python
# 1. Crea la tabla de transiciones en pantalla
def gen_matriz_c(self):
    # Lee estados y alfabeto para crear las filas y columnas
    self.celdas_const = self.mostrar_tabla(self.f_m_c, self.dfa_const, editable=True)

# 2. Guarda los datos escritos en el objeto AFD
def sync_dfa_const(self):
    # Recorre cada celda de la tabla y guarda el estado de destino
    for (q, a), ent in self.celdas_const.items():
        dest = ent.get().strip()
        if dest: self.dfa_const.transitions[(q, a)] = dest

# 3. Dibuja y valida la cadena
def upd_and_test_c(self):
    self.sync_dfa_const() # Primero guarda los cambios
    self.dfa_const.draw_on_canvas(self.can_c) # Luego lo dibuja
    # Muestra si la cadena es ACEPTADA o RECHAZADA

# 4. Guarda en archivos JSON o JFF
def exportar_json_c(self):
    self.sync_dfa_const()
    # Abre ventana para poner nombre al archivo y guardar
```

**Como funciona**:

* **Generar Matriz**: Es la que pone los cuadritos en blanco. Si pones estados "q0, q1" y letras "a, b", te hace una tabla de 2x2 para que rellenes los destinos.
* **Sincronizar**: Es el paso más importante. Lee cada cuadrito de la tabla y le dice al programa: "Si estoy en q0 y llega una 'a', ve a q1".
* **Dibujar y Probar**: Actualiza el dibujo del autómata en el cuadro negro y te muestra el camino que sigue la palabra que escribiste en el cuadro de texto.
* **Exportar**: Toma toda la configuración (estados, inicial, finales y tabla) y crea un archivo en tu computadora para que no pierdas tu trabajo.
* **Mostrar Tabla**: Es una función auxiliar que borra lo que había antes y acomoda los labels y cuadros de entrada de forma ordenada usando una rejilla (grid).

## Como es que se debe ejecutar y utilizar
### Primeros pasos
Lo primero que haremos sera como anteriormente lo habiamos explicado crear nuestro entorno virtual,en el cual debemos de verificar que la version de ```python es 3.12.3```, una vez comprobado esta version lo que tenemos que hacer es instalar Tkinter, la version que ocuparemos de Tkinter sera: ```8.6.14``` dentro de nuestro entorno virtual para estar listos para poder ejecutar el programa y asi ver la interfaz grafica.

* Para saber que version tenemos dentro de nuestro entorno virtual desde la linea de comando es: 
  * Saber version de python: ```python3 --version```
  * Saber que version de Tkinter: ```python3 -m tkinter```

Una vez creado nuestro entorno virtual y la libreria de Tkinter estamos listos para ejecutar el comando dentro de la terminal para compilar asi nuestro archivo principal que seria el comando: 

```
python3 main.py
```
### Pestaña 1 (Operaciones de cadenas)
Se desplegara la interfaz grafica con la pestaña de logica de cadenas, que nos permitira calcular el **sufijo, prefijo y subcadena**.
* El usuario debera introducir una cadena de la longitud que sea necesaria. 
* Una vez ingresada la cadena se mostraran los resultados dentro de la misma interfaz grafica.

### Pestaña 2 (Operaciones de lenguajes)
Dentro de la otra pestaña tenemos la de logica de lenguajes que nos permitira calcular **Cerradura de Kleene y la Cerradura Positiva**.
* El usuario debera introducir el  alfabeto separado por comas cada uno de los simbolos que se introduzcan, para despues pedir la longitud maxima que se podran tener en las cadenas. 
* Una vez ingresada la informacion generaremos los lenguajes que se mostraran dentro de la interfaz grafica.

### Pestaña 3 (Carga de un AFD)
Dentro de la tercera pestaña tenemos la carga de documentos para permitir mostar **Modelo de Automata Finito Determinista**
* El usuario debera introdcir el archivo ```.jff o .json``` para que el programa pueda leerlo y generar el modelo de automata finito determinista.
* Una vez ingresada esta información y generado el AFD con todo y su quintupla el usuario debera ingresar la cadena de su preferencia para probar el AFD, si la cadena es aceptada o rechazada y el camino que tomo entre cada estado para finalmente quedarse estancada o ser aceptada. 

### Pestaña 4 (Creacion de un AFD)
Dentro de la cuarta pestaña tenemos la construcción manual de un **Automata Finito Determinista**
* El usuario debera introducir la quitupla en cada espacio de esta pestaña y de forma ordenada.
* Una vez ingresada esta información se generara el modelo del AFD de acuerdo a lo que ingreso el usuario para que de igual forma que en la pestaña anterior este pueda ser probado a travez de la cadena que introducira el usuario, donde esta sera aceptada o rechazada y mostrara el camino que tomo entre cada estado para finalmente quedarse estancada o ser aceptada. 
* Se tendra la opcion de exportar los resultados a los archivos ```.jff o .json```.
