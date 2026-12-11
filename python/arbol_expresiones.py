# arbol_expresiones.py
# Practica - Arboles de expresiones.
#
# Objetivo: construir el arbol de una expresion aritmetica a partir de su
# notacion postfija, evaluarlo y escribirlo en las tres notaciones.
#
# Expresiones: numeros enteros no negativos y los operadores + - * /
# Ejemplo: "3 4 + 2 *" es (3 + 4) * 2
#
#         *
#        / \
#       +   2
#      / \
#     3   4
#
# Hay que completar los metodos marcados con TODO (cada uno lanza ahora
# NotImplementedError) y sustituir cada "O(?)" por el coste que consigue tu
# implementacion. Lo que ya esta escrito no se toca: los tests dependen de los
# nombres (raiz, valor, izquierdo, derecho).
#
# Orden de trabajo y tests de cada paso:
#   1. construir                     -> test_arbol_expresiones.PruebasConstruccion
#   2. evaluar                       -> test_arbol_expresiones.PruebasEvaluacion
#   3. prefija, infija, postfija     -> test_arbol_expresiones.PruebasNotaciones
#   4. altura, num_hojas             -> test_arbol_expresiones.PruebasMetricas
# Ampliacion (opcional): infija_minima, por_niveles, construir_prefija
#   -> PruebasAmpliacion (se saltan mientras no los hagas).
#
# Ejecutar los tests:
#   python3 -m unittest -v test_arbol_expresiones
#
# Para ver tu arbol (utilidades.py ya esta hecho):
#   from utilidades import dibujar, infija_a_postfija
#   print(dibujar(ArbolExpresion(infija_a_postfija("(3 + 4) * 2"))))

OPERADORES = ("+", "-", "*", "/")


class Nodo:
    # __slots__: cada nodo solo tiene hueco para estos tres campos.
    __slots__ = ("valor", "izquierdo", "derecho")

    def __init__(self, valor, izquierdo=None, derecho=None):
        self.valor = valor          # str: un numero ("3") o un operador ("+")
        self.izquierdo = izquierdo
        self.derecho = derecho

    def es_hoja(self):
        return self.izquierdo is None and self.derecho is None


class ArbolExpresion:

    def __init__(self, postfija=None):
        # ArbolExpresion()             -> arbol vacio
        # ArbolExpresion("3 4 + 2 *")  -> arbol de la expresion
        self.raiz = None
        if postfija is not None:
            self.raiz = self.construir(postfija)

    def __str__(self):
        return self.infija()

    # --- Ejercicio 1: construir ---------------------------------------------
    # Define la construcción del árbol a partir de una expresión escrita en notación postfija.
    def construir(self, postfija):
        # Coste indicado debajo.
        # Devuelve la RAIZ (un Nodo) del arbol de la expresion postfija.
        # Si esta mal formada (faltan o sobran operandos, token que no es un
        # numero ni un operador, cadena vacia): raise ValueError("...")
        # Referencia de la práctica: tiempo y memoria adicional O(len(postfija.split())), con tokens de tamaño acotado.
        # Incluye pila, tokens y árbol nuevo. Si los tokens crecen, también cuenta len(postfija) caracteres.
        # Separa la expresión por espacios para obtener números y operadores como tokens.
        lista_elementos_texto = postfija.split()
        # Crea la pila de raíces de los subárboles que se van construyendo.
        lista_elementos_nodos = []
        # Comprueba si la cadena recibida está vacía.
        if (postfija == ""):
            # Rechaza la expresión vacía porque no contiene ningún árbol.
            raise ValueError("La cadena está vacía")
        
        
        
        # Procesa los tokens de izquierda a derecha.
        for elemento in lista_elementos_texto:
            # Comprueba si el token contiene únicamente dígitos.
            if elemento.isdigit():
                # Crea una hoja que guarda ese número como texto y no tiene hijos.
                nodo_nuevo = Nodo(elemento, None, None)
                # Apila la hoja como un subárbol ya disponible.
                lista_elementos_nodos.append(nodo_nuevo)
            # Comprueba si el token es uno de los operadores admitidos.
            elif elemento in "+-*/":
                # Comprueba que hay al menos dos subárboles para los dos operandos del operador.
                if len(lista_elementos_nodos) < 2:
                    # Rechaza la expresión si falta alguno de los operandos.
                    raise ValueError("Faltan operandos")
                # Desapila primero el subárbol derecho: es el último operando leído en postfija.
                elemento_derecho = lista_elementos_nodos.pop()
                # Desapila después el subárbol izquierdo, respetando el orden en restas y divisiones.
                elemento_izquierdo = lista_elementos_nodos.pop()
                
                # Crea un nodo operador que une los dos subárboles como hijos.
                nodo_nuevo = Nodo(elemento, elemento_izquierdo, elemento_derecho)
                # Apila la raíz del subárbol combinado para poder usarlo en una operación posterior.
                lista_elementos_nodos.append(nodo_nuevo)
            # Entra si el token no es ni un número ni un operador permitido.
            else:
                # Rechaza ese token porque no pertenece al formato de las expresiones admitidas.
                raise ValueError("Hay operandos que no son números ni operadores")
        
        # Comprueba que al terminar solo queda la raíz de un único árbol.
        if (len(lista_elementos_nodos) != 1):
            # Rechaza la entrada si quedaron operandos o subárboles sin combinar.
            raise ValueError("Sobran operandos")
        # Devuelve la raíz del árbol completo que ha quedado en la pila.
        return lista_elementos_nodos[0]
        
        
    # Define el auxiliar que aplica un operador a dos operandos ya evaluados.
    def _realiza_calculo(self, operando1, operando2, operador):
        # Tiempo: O(1); memoria adicional: O(1), en el modelo de aritmética elemental.
        # Realiza una operación; no cuenta el coste en bits de enteros arbitrariamente grandes.
        # Comprueba si el operador representa una suma.
        if operador == "+":
            # Devuelve la suma de ambos operandos.
            return operando1 + operando2
        # Comprueba si el operador representa una resta.
        elif operador == "-":
            # Resta el segundo operando al primero y devuelve el resultado.
            return operando1 - operando2
        # Comprueba si el operador representa una multiplicación.
        elif operador == "*":
            # Devuelve el producto de los dos operandos.
            return operando1 * operando2
        # Comprueba si el operador representa una división.
        elif operador == "/":
            # Divide el primer operando entre el segundo; Python lanzará un error si se divide entre cero.
            return operando1 / operando2

    # --- Ejercicio 2: evaluar -----------------------------------------------
    # Define la consulta pública que obtiene el valor de toda la expresión.
    def evaluar(self):
        # Coste: ver el comentario de complejidad junto a la función.
        # "3 4 + 2 *" -> 14       "7 2 /" -> 3.5
        # Arbol vacio: raise ValueError("..."). La division por cero ya
        # lanza ZeroDivisionError por si sola.
        # Tiempo: O(n); memoria adicional O(h+1) por recursión, peor O(n).
        # n = nodos del árbol/subárbol recorrido; h = su altura. Aritmética elemental O(1).
        # Inicia la evaluación recursiva en la raíz y devuelve el valor calculado.
        return self._evaluar(self.raiz)

    # Define la evaluación recursiva de la expresión cuya raíz es el nodo recibido.
    def _evaluar(self, nodo: Nodo):
        # Tiempo: O(n); memoria adicional O(h+1) por recursión, peor O(n).
        # n = nodos del árbol/subárbol recorrido; h = su altura. Aritmética elemental O(1).
        # Comprueba si se ha intentado evaluar un árbol vacío.
        if (nodo is None):
            # Lanza ValueError porque un árbol vacío no representa ningún número ni operación.
            raise ValueError("Árbol vacío")

        # Comprueba si el nodo es una hoja que contiene un número.
        if nodo.es_hoja():
            # Convierte el texto de la hoja en un entero y lo devuelve como valor de ese operando.
            return int(nodo.valor)
        # Evalúa por completo el subárbol izquierdo para obtener el primer operando.
        a = self._evaluar(nodo.izquierdo)
        # Evalúa por completo el subárbol derecho para obtener el segundo operando.
        b = self._evaluar(nodo.derecho)
        
        # Aplica el operador guardado en el nodo a los dos valores obtenidos.
        resultado = self._realiza_calculo(a, b, nodo.valor)
        
        # Devuelve el resultado de la expresión representada por este subárbol.
        return resultado

    # --- Ejercicio 3: las tres notaciones -----------------------------------
    # Tokens separados por un espacio. Arbol vacio -> ""
    # Define la obtención de la expresión en notación prefija.
    def prefija(self):
        # Coste: O(n)      (3 + 4) * 2  ->  "* + 3 4 2"
        # Referencia de la práctica: tiempo y memoria adicional O(n), incluida la salida.
        # n = número de nodos del árbol; tokens de tamaño acotado.
        # Si los tokens crecen, añadir su número total de caracteres a ambos costes.
        # Crea la lista en la que se acumularán los valores de los nodos.
        lista_nodos = []
        # Recorre desde la raíz en orden raíz, izquierdo, derecho.
        self._prefija(self.raiz, lista_nodos)
        
        # Une los tokens con un espacio entre ellos para formar la cadena prefija.
        cadena_resultado = " ".join(lista_nodos)
        
        # Devuelve la cadena que acaba de construirse.
        return cadena_resultado
    
    # Define el recorrido recursivo que añade los tokens en orden prefijo.
    def _prefija(self, nodo: Nodo, lista_nodos):
        # Tiempo y memoria adicional: O(n), contando las referencias añadidas a lista_nodos.
        # n = número de nodos del subárbol recibido.
        # Comprueba si esta rama del árbol está vacía.
        if nodo is None:
            # Termina esta llamada sin añadir ningún token para una rama vacía.
            return
        # Añade primero el valor de la raíz del subárbol actual.
        lista_nodos.append(nodo.valor)
        # Añade después todos los tokens de su subárbol izquierdo.
        self._prefija(nodo.izquierdo, lista_nodos)
        # Añade por último todos los tokens de su subárbol derecho.
        self._prefija(nodo.derecho, lista_nodos)
        

    # Define la obtención de la expresión en notación postfija.
    def postfija(self):
        # Coste: O(n)      (3 + 4) * 2  ->  "3 4 + 2 *"
        # Referencia de la práctica: tiempo y memoria adicional O(n), incluida la salida.
        # n = número de nodos del árbol; tokens de tamaño acotado.
        # Si los tokens crecen, añadir su número total de caracteres a ambos costes.
        # Crea la lista en la que se acumularán los tokens del recorrido.
        lista_nodos = []
        # Recorre desde la raíz en orden izquierdo, derecho, raíz.
        self._postfija(self.raiz, lista_nodos)
        
        # Une todos los tokens mediante espacios para formar la expresión postfija.
        cadena_resultado = " ".join(lista_nodos)
        
        # Devuelve la cadena postfija resultante.
        return cadena_resultado
    
    # Define el recorrido recursivo que añade los tokens en orden postfijo.
    def _postfija(self, nodo, lista_nodos):
        # Tiempo y memoria adicional: O(n), contando las referencias añadidas a lista_nodos.
        # n = número de nodos del subárbol recibido.
        # Comprueba si el subárbol recibido está vacío.
        if nodo is None:
            # Termina esta rama sin añadir nada cuando no existe nodo.
            return
        # Añade primero los tokens del subárbol izquierdo.
        self._postfija(nodo.izquierdo, lista_nodos)
        # Añade después los tokens del subárbol derecho.
        self._postfija(nodo.derecho, lista_nodos)
        # Añade finalmente el operador o número de la raíz actual.
        lista_nodos.append(nodo.valor)

    # Define la obtención de la expresión infija con los paréntesis correspondientes.
    def infija(self):
        # (3 + 4) * 2 -> "((3 + 4) * 2)"
        # Cada operacion entre parentesis; una hoja sola, sin ellos: "7"
        # Tiempo y memoria adicional: O(n), incluidos fragmentos y salida.
        # n = número de nodos del árbol; tokens de tamaño acotado.
        # Si los tokens crecen, añadir su número total de caracteres a ambos costes.
        # Crea una lista para guardar los fragmentos sin copiar cadenas de subárboles completos.
        fragmentos = []
        # Recorre el árbol desde la raíz y añade números, operadores, espacios y paréntesis.
        self._infija(self.raiz, fragmentos)
        # Une los fragmentos una sola vez; una lista vacía produce la cadena vacía.
        return "".join(fragmentos)
    
    # Define el auxiliar que añade a fragmentos la expresión del subárbol recibido.
    def _infija(self, nodo: Nodo, fragmentos):
        # Tiempo y memoria adicional: O(n), incluidos los fragmentos añadidos.
        # n = número de nodos del subárbol recibido.
        # Comprueba si esta rama del árbol está vacía.
        if nodo is None:
            # Termina la llamada sin añadir fragmentos cuando no existe ningún nodo.
            return
        
        # Comprueba si el nodo es una hoja que solo representa un número.
        if nodo.es_hoja():
            # Añade el número tal como está guardado, sin poner paréntesis a una hoja.
            fragmentos.append(nodo.valor)
            # Termina esta llamada porque la hoja no contiene ninguna operación que recorrer.
            return

        # Añade el paréntesis que abre la operación del nodo actual.
        fragmentos.append("(")
        # Añade recursivamente la expresión del operando izquierdo.
        self._infija(nodo.izquierdo, fragmentos)
        # Añade el operador con un espacio a cada lado.
        fragmentos.append(f" {nodo.valor} ")
        # Añade recursivamente la expresión del operando derecho.
        self._infija(nodo.derecho, fragmentos)
        # Añade el paréntesis que cierra esta operación.
        fragmentos.append(")")
        

    # --- Ejercicio 4: metricas ----------------------------------------------
    def num_nodos(self):
        # O(n). Hecho como ejemplo del patron: metodo publico que llama a un
        # auxiliar recursivo que recibe el nodo.
        return self._num_nodos(self.raiz)

    def _num_nodos(self, nodo):
        if nodo is None:
            return 0
        i = self._num_nodos(nodo.izquierdo)
        d = self._num_nodos(nodo.derecho)
        return 1 + i + d

    # Define la consulta pública de la altura del árbol.
    def altura(self):
        # Coste: O(n)      vacio -> -1, una hoja -> 0
        # Tiempo: O(n); memoria adicional O(h+1) por recursión, peor O(n).
        # n = nodos del árbol/subárbol recorrido; h = su altura. Aritmética elemental O(1).
        # Comprueba si el árbol no tiene raíz.
        if (self.raiz is None):
            # Devuelve -1, que es la altura convenida para el árbol vacío.
            return -1
        #contador_maximo = 0
        #contador_auxiliar = 0
        #return self._altura_2(self.raiz, contador_maximo, contador_auxiliar)
        # Obtiene y devuelve la altura recorriendo el árbol a partir de su raíz.
        return self._altura(self.raiz)
    
    # Define el cálculo recursivo de la altura de un subárbol.
    def _altura(self, nodo:Nodo|None):
        # Tiempo: O(n); memoria adicional O(h+1) por recursión, peor O(n).
        # n = nodos del árbol/subárbol recorrido; h = su altura. Aritmética elemental O(1).
        # Comprueba si la rama recibida está vacía.
        if nodo is None:
            # Devuelve -1 para que una hoja termine teniendo altura 0.
            return -1
        
        # Calcula las alturas de ambos hijos, toma la mayor y añade el nivel del nodo actual.
        return 1 + max(self._altura(nodo.izquierdo), self._altura(nodo.derecho))
    
    def _altura_2(self, nodo: Nodo, contador_maximo, contador_auxiliar):
        # Objetivo del ejercicio altura: tiempo O(n); memoria adicional O(h+1) (no corresponde con esta implementación).
        # n = número de nodos del subárbol; h = su altura. Auxiliar alternativo incompleto, no usado por altura().
        if nodo != self.raiz:
            contador_auxiliar += 1
        
        if (contador_auxiliar > contador_maximo):
            contador_maximo = contador_auxiliar
            
        if nodo.izquierdo is None and nodo.derecho is None:
            contador_auxiliar -= 1
            return contador_maximo

        
        contador_maximo = self._altura(nodo.izquierdo, contador_maximo, contador_auxiliar)
        contador_maximo = self._altura(nodo.derecho, contador_maximo, contador_auxiliar)
        
        return contador_maximo

    # Define la consulta del número de hojas del árbol de expresión.
    def num_hojas(self):
        # Coste: O(n)
        # Tiempo: O(n); memoria adicional O(h+1) por recursión, peor O(n).
        # n = nodos del árbol/subárbol recorrido; h = su altura. Aritmética elemental O(1).
        # Comprueba el caso especial del árbol vacío.
        if (self.raiz is None):
            # Devuelve cero porque un árbol vacío no contiene ninguna hoja.
            return 0
        # Aplica hojas = internos + 1: cada operador de este árbol tiene exactamente dos hijos.
        return self.num_internos() + 1

    # Define la consulta del número de nodos operadores del árbol.
    def num_internos(self):
        # Coste: O(n)
        # Tiempo: O(n); memoria adicional O(h+1) por recursión, peor O(n).
        # n = nodos del árbol/subárbol recorrido; h = su altura. Aritmética elemental O(1).
        # Comprueba si el árbol está vacío.
        if (self.raiz is None):
            # Devuelve cero porque no existe ningún nodo interno.
            return 0
        
        # Inicia a cero el número de nodos internos encontrados.
        contador = 0
        
        # Cuenta los nodos internos a partir de la raíz y devuelve el total acumulado.
        return self._num_internos(self.raiz, contador)
    
    # Define el auxiliar que recorre el subárbol n acumulando el número de nodos internos.
    def _num_internos(self, n: Nodo, contador):
        # Tiempo: O(N); memoria adicional O(h+1) por recursión, peor O(N).
        # N = número de nodos del subárbol recibido en n; h = su altura. El parámetro n es un nodo, no una cantidad.
        # Comprueba si el nodo tiene dos hijos, como ocurre con los operadores de este árbol.
        if (n.izquierdo is not None and n.derecho is not None):
            # Cuenta el propio nodo como un operador interno.
            contador +=1
            # Recorre el subárbol izquierdo y conserva el contador actualizado que devuelve.
            contador = self._num_internos(n.izquierdo, contador)
            # Recorre el subárbol derecho partiendo del contador que dejó el izquierdo.
            contador = self._num_internos(n.derecho, contador)
        
        # Devuelve el contador acumulado a la llamada que estaba procesando su padre.
        return contador
        
        
    
    # --- Ampliacion (opcional) ----------------------------------------------
    def infija_minima(self):
        # Coste: ver el comentario de complejidad junto a la función.      (3 + 4) * 2  ->  "(3 + 4) * 2"
        #                  3 + (4 * 2)  ->  "3 + 4 * 2"
        #                  8 - (4 - 1)  ->  "8 - (4 - 1)"
        
        # Ampliación, referencia: tiempo y memoria adicional O(n), incluida salida (no corresponde con esta implementación).
        # n = número de nodos recorridos; tokens de tamaño acotado.
        # Coste deducido del recorrido con construcción lineal de salida; ampliación incompleta.
        nodo_actual = self.raiz
        
        cadena_resultado = ""
        self._infija_minima(nodo_actual, cadena_resultado)

        return cadena_resultado
    
    def _infija_minima(self, nodo: Nodo, cadena_resultado):
        # Ampliación, referencia: tiempo y memoria adicional O(n), incluida salida (no corresponde con esta implementación).
        # n = número de nodos recorridos; tokens de tamaño acotado.
        # Coste deducido del recorrido con construcción lineal de salida; ampliación incompleta.
        if nodo.valor.isdigit():
            return nodo.valor
        
        if nodo.valor == "+":
            if nodo.izquierdo.valor in "+-":
                cadena_resultado = cadena_resultado + f"{self._infija_minima(nodo.izquierdo)}{nodo.valor}"
            elif nodo.izquierdo.valor in "x/":
                cadena_resultado = cadena_resultado + f"({self._infija_minima(nodo.izquierdo)}){nodo.valor}"
            
            if nodo.derecho.valor in "+-":
                cadena_resultado = f"{self._infija_minima(nodo.izquierdo)}{nodo.valor}" + cadena_resultado
            elif nodo.izquierdo.valor in "x/":
                cadena_resultado =  f"({self._infija_minima(nodo.izquierdo)}){nodo.valor}" + cadena_resultado
            
            
            
            
            
            
            
            
            
            
            
            
            
            
        

    def por_niveles(self):
        # Coste: ver el comentario de complejidad junto a la función.      (3 + 4) * 2  ->  "* + 2 3 4"   (nivel a nivel)
        # TODO: usa collections.deque como cola.
        # Ampliación, recorrido pedido: tiempo y memoria adicional O(n) (no corresponde con esta implementación).
        # n = número de nodos del árbol. Incluye cola y salida; tokens de tamaño acotado. Pendiente.
        raise NotImplementedError

    def construir_prefija(self, prefija):
        # Coste: ver el comentario de complejidad junto a la función.      "* + 3 4 2"  ->  raiz del arbol de (3 + 4) * 2
        # Mal formada: raise ValueError("...")
        # TODO: sin pila, con recursion.
        # Ampliación: tiempo y memoria adicional O(len(prefija.split())) (no corresponde con esta implementación).
        # Tokens de tamaño acotado; incluye árbol nuevo, tokens y recursión. Pendiente.
        # Coste deducido usando un índice compartido, sin copiar el resto de tokens en cada llamada.
        raise NotImplementedError


if __name__ == "__main__":
    from utilidades import dibujar
    a = ArbolExpresion("3 4 + 2 *")
    print(dibujar(a))
    print("prefija :", a.prefija())
    print("infija  :", a.infija())
    print("postfija:", a.postfija())
    print("valor   :", a.evaluar())
