class LinkedList:
    head=None

class Node:
    value=None
    nextNode=None
    
def add(L,element):
    newNode = Node()
    newNode.value = element
    newNode.nextNode = L.head
    L.head = newNode
    return

def search(L,element):
    i = L.head
    position = 0
    while i is not None:
        if i.value == element:
            return position
        else:
            i = i.nextNode
            position += 1
    return None

def insert(L,element,position):
    if position < 0:
        return None
    if position == 0:
        add(L, element)
    # Búsqueda del Nodo Anterior
    positionList = 0
    current = L.head
    while current is not None and positionList < position-1:
        current = current.nextNode
        positionList += 1
    if current is None:
        return None
    # creamos el nuevo nodo
    newNode = Node()
    # el nuevo nodo tiene los datos del elemento a insertar
    newNode.value = element
    # el nuevo nodo apunta a lo que antes seguía del nodo actual
    newNode.nextNode = current.nextNode
    # el nodo actual ahora apunta al nuevo nodo
    current.nextNode = newNode
    return position

def delete(L, element):
    i = L.head
    prev = None 
    if(element is not None):
        while i is not None:
            if i.value == element:
                if prev == None:
                    L.head = i.nextNode
                else:
                    prev.nextNode = i.nextNode
                return None 
            prev = i
            i = i.nextNode
        return None
        
def length(L):
    positionList = 0
    i = L.head
    while i is not None:
        i = i.nextNode
        positionList += 1
    return positionList

def access(L, position):
    positionList = 0
    i = L.head
    element = None
    while i is not None:
        if(positionList == position):
            element = i.value
        positionList += 1
        i = i.nextNode
    return element  

def update(L, element, position):
    if position < 0:
        return None
    i = L.head
    positionList = 0
    while i is not None:
        if(positionList == position):
            i.value = element
            return position
        positionList += 1
        i = i.nextNode
    return None

def imprimir_lista_enlazada(L):
    if L is None or L.head is None:
        print("[]")
        return
    actual = L.head
    elementos = []
    while actual is not None:
        elementos.append(str(actual.value))
        actual = actual.nextNode
    formato_lista = "[" + ", ".join(elementos) + "]"
    print(formato_lista)