import networkx as nx

g = nx.DiGraph()

# Se voglio aggiungere un nodo / un edge alla volta
g.add_edge(1, 2)
g.add_edge("a", "b")    # Un edge è definito come una tupla

# Se voglio inserire più nodi o più edge insieme
g.add_nodes_from([6,7,8,"c","d"])   # Si aspetta una lista
#g.add_edges_from([(7, "c"), ("d", 8)])  # Si aspetta una lista di tuple
g.add_weighted_edges_from([(7, "c",5.0), ("d", 8,1.0), (1,7,2.0)])  # Qui il terzo parametro è il peso

print(g.nodes())
print(g.edges())
print(g.get_edge_data(7, "c"))



# In NetworkX i nodi e gli archi NON sono memorizzati come set,
# ma come dizionari annidati (dict di dict di dict).
# Tuttavia, a livello matematico, un grafo è definito come un insieme (set)
# di nodi e un insieme (set) di archi: niente duplicati e ordine irrilevante.

# Quando uso add_nodes_from() o add_edges_from(), passo una LISTA
# solo come input: NetworkX itera sulla lista e inserisce ogni nodo/arco
# nel suo dizionario interno. La lista serve solo per dire "aggiungi questi elementi".

# Esempio:
# g.add_nodes_from([6,7,8,"c","d"])
# → NetworkX prende la lista, e per ogni elemento crea una voce nel dizionario dei nodi.

# g.add_edges_from([(7, "c"), ("d", 8)])
# → passo una lista di tuple, e ogni tupla rappresenta un arco.
# Internamente NetworkX converte tutto in dizionari.

# DIFFERENZA TRA g.nodes() E g.nodes:
# - g.nodes() è una FUNZIONE: restituisce una NodeView (vista dinamica dei nodi).
# - g.nodes è un ATTRIBUTO: è comunque una NodeView, ma non è una chiamata.
# Entrambi si possono stampare, ma la forma corretta e standard è g.nodes().




