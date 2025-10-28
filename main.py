#  Algorytm przeszukiwania grafu w głąb
#  Niech G = (V,E) będzie danym grafem spójnym, a v ∈ V wierzchołkiem początkowym.
#  1. Odwiedzamy wierzchołek v (zaznaczamy go jako odwiedzone) i wkładamy go na STOS.
#  2. Dopóki STOS nie jest pusty, powtarzamy:
#  Jeżeli v jest wierzchołkiem na wierzchu STOSU, to sprawdzamy, czy istnieje wierzchołek
#  sąsiedni z v, który nie był jeszcze odwiedzone.
#  (a) Jeżeli u jest takim wierzchołkiem, to odwiedzamy u (zaznaczamy jako odwiedzone) i
#  wkładamy go na STOS.
#  (b) Jeżeli takiego u nie ma, to zdejmujemy v ze STOSU.
#  Uwagi:
#  Jeśli jest kilka wierzchołków do wyboru, to wybieramy zgodnie z ustalonym porządkiem.
#  Wierzchołki na STOSIE w dowolnym kroku tworzą ścieżkę od korzenia do wierzchołka aktualnie odwiedzanego.
#  Jeśli w powy»szej procedurze w kroku 2(a), w którym odwiedzamy wierzchołek u, do początkowo
#  pustego zbioru E′ krawędzi dodawać będziemy krawędź {v,u}, to otrzymamy drzewo
#  spinające DFS (ang. Depth-First Search)

import networkx as nx
import matplotlib.pyplot as plt
import random

class Stos:
    def __init__(self):
        self.items = []

    # Θ(1)
    # sprawdzanie, czy stos jest pusty
    def is_empty(self):
        return self.items == []

    # Θ(1)
    # dodanie elementu na koniec listy
    def push(self, item):
        self.items.append(item)

    # Θ(1)
    # usunięcie elementu z końca listy
    def pop(self):
        return self.items.pop()

    # Θ(1)
    # sprawdza, jaki jest ostatni element listy
    def peek(self):
        return self.items[-1]

    # Θ(1)
    # sprawdza liczbę elementów
    def size(self):
        return len(self.items)


def graph_from_file():
    try:
        plik = open(f'{input("Podaj nazwę pliku: ")}.txt')
        wazony = input('Jeśli graf jest ważony, wpisz "w": ')
        if (wazony == 'w' or wazony == '"w"'):
            wazony = True
        else:
            wazony = False

        lista_wspolrzednych = plik.readlines(1)
        lista_wspolrzednych = str(lista_wspolrzednych)
        if lista_wspolrzednych[0] != '[':
            return None, None, None, None
        lista_wspolrzednych = lista_wspolrzednych.translate({ord(i): None for i in "()\\[n]'"})
        punkty = []
        punkt = ['', '']
        liczba = ""
        for a in range(len(lista_wspolrzednych)):
            if lista_wspolrzednych[a-1] == ',':
                continue
            if lista_wspolrzednych[a].isdecimal():
                liczba += lista_wspolrzednych[a]
                if a+1 == len(lista_wspolrzednych):
                    punkt[1] = int(liczba)
                    punkty.append(punkt)
            elif lista_wspolrzednych[a] == ',':
                punkt[0] = int(liczba)
                liczba = ""
            else:
                punkt[1] = int(liczba)
                punkty.append(punkt)
                liczba = ""
                punkt = ['', '']

        poczatek = None
        while not poczatek:
            try:
                poczatek = int(input('Podaj nr wierzchołka startowego: '))
            finally:
                continue

        koniec = None
        meta = None
        try:
            meta = int(input('Jeśli szukasz trasy do konkretnego wierzchołka, wpisz jego numer: '))
        except Exception:
            pass

        if type(meta) == int:
            if meta <= len(punkty):
                koniec = meta
            else:
                print(f'Nie ma takiego numeru wierzchołka.')

        macierz = []
        for krawedz in range(len(punkty)):
            lista_m_sasiedztwa = plik.readlines(1)
            lista_m_sasiedztwa = str(lista_m_sasiedztwa)
            lista_m_sasiedztwa = lista_m_sasiedztwa.translate({ord(i): None for i in ",\\[n]'"})
            liczba = ""
            wiersz_macierzy = []
            for b in range(len(lista_m_sasiedztwa)):
                if (lista_m_sasiedztwa[b].isdecimal() or lista_m_sasiedztwa[b] == '.' or lista_m_sasiedztwa[b] == 'e'
                        or lista_m_sasiedztwa[b] == '+' or lista_m_sasiedztwa[b] == '-'):
                    liczba += lista_m_sasiedztwa[b]
                    if b+1 == len(lista_m_sasiedztwa):
                        wiersz_macierzy.append(float(liczba))
                elif liczba != "":
                    wiersz_macierzy.append(float(liczba))
                    liczba = ""
            macierz.append(wiersz_macierzy)
            print(macierz)
        plik.close()
        # Utworzenie grafu

        graph = nx.Graph()

        # Dodanie wierzchołków
        positions = {i: (punkt[0], punkt[1]) for i, punkt in enumerate(punkty)}

        # Dodanie krawędzi z macierzy sąsiedztwa
        for i, row in enumerate(macierz):
            for j, weight in enumerate(row):
                if weight > 0:  # Dodaj krawędź tylko jeśli waga > 0
                    graph.add_edge(i, j, weight=weight)

        return graph, poczatek, koniec, positions, wazony
    except Exception as e:
        print(f"Błąd: {e}")
        return None, None, None, None, None

# Funkcja do stworzenia spójnego grafu
# n - liczba wierzchołków, m - liczba krawędzi (m >= n-1 dla spójności)
def generate_connected_graph(n, m):
    # Parametry grafu

    if m < n - 1:
        raise ValueError("Liczba krawędzi musi być większa lub równa liczbie wierzchołków minus jeden.")

    # Tworzymy minimalny graf spójny (drzewo)
    G = nx.random_tree(n)

    # Dodajemy dodatkowe krawędzie, aby osiągnąć m krawędzi
    while len(G.edges) < m:
        u, v = random.sample(list(G.nodes), 2)  # Konwersja G.nodes na listę
        if not G.has_edge(u, v):
            G.add_edge(u, v)

    # Wybór wierzchołka początkowego
    poczatek = random.choice(list(G.nodes))
    print(f"Wierzchołek początkowy: {poczatek}")

    return G, poczatek

# Funkcja zwraca podaną jako argument listę, posortowaną od najmniejszego do największego elementu
def sort(lista, wagi=False):
    if wagi == False:
        for i in range(len(lista) - 1):
            i_min = i
            for j in range(i + 1, len(lista)):
                if lista[j] < lista[i_min]:
                    i_min = j
            schowek = lista[i]
            lista[i] = lista[i_min]
            lista[i_min] = schowek
    else:
        for i in range(len(lista) - 1):
            i_min = i
            for j in range(i + 1, len(lista)):
                if lista[j][1] < lista[i_min][1]:
                    i_min = j
            schowek = lista[i]
            lista[i] = lista[i_min]
            lista[i_min] = schowek
    return lista


# algorytm przeszukiwania:
def DFS(graf, poczatek, koniec, wazony = False):
    odwiedzone = []
    stos = Stos()
    krawedzie = list()
    zdjete = list()
    trasa = None

    odwiedzone.append(poczatek)
    stos.push(poczatek)

    while not stos.is_empty():
        v = stos.peek()  # ostatni element ze stosu
        print(f'v: {v}')

        # Pobieramy sąsiadów
        neighbors = list(graf.neighbors(v))

        if wazony:
            # [sasiad, waga_krawedzi]
            neighbors = [[u, graf[v][u]['weight']] for u in neighbors]

        # Sortujemy sąsiadów
        neighbors = sort(neighbors, wazony)
        print(f'sąsiedzi {v}: {neighbors}')

        nieodwiedzone = False  # Flaga sprawdzająca, czy były nieodwiedzone sąsiedzi
        # Przechodzimy po sąsiadach
        sprawdzany = v
        for u in neighbors:

            if wazony:
                sprawdzany = u[0]
                s = u[0]
            else:
                sprawdzany = u
                s = u

            if sprawdzany == koniec:
                krawedzie.append((v, s))
                break
            if s not in odwiedzone:
                print(f'Dodaję {s} do stosu.')
                odwiedzone.append(s)
                stos.push(s)
                krawedzie.append((v, s))
                nieodwiedzone = True
                break
        print(sprawdzany)

        if sprawdzany == koniec:
            odwiedzone.append(sprawdzany)
            trasa = stos.items
            trasa.append(sprawdzany)
            break

        # Jeśli nie było nowych nieodwiedzonych sąsiadów, zdejmujemy wierzchołek ze stosu
        if not nieodwiedzone:
            print(f'Zdejmuję {v} ze stosu.')
            zdjete.append(v)
            stos.pop()

    return odwiedzone, krawedzie, trasa


def rysuj(graf1, krawedzie2, wierzcholki_dfs, poczatek, trasa, positions=None, wazony=False):
    graf2 = nx.Graph()  # Tworzymy nowy graf dla przejrzystości
    graf2.add_nodes_from(graf1.nodes)  # Kopiujemy wierzchołki
    for u, v in krawedzie2:  # Dodajemy krawędzie z wagami
        if graf1.has_edge(u, v):
            graf2.add_edge(u, v, weight=graf1[u][v].get('weight', None))  # Przenosimy wagi

    fig, axs = plt.subplots(2, 2, figsize=(16, 12), gridspec_kw={'height_ratios': [3, 1]})

    # Graf 1
    axs[0, 0].set_title("Graf 1")
    if positions:
        pos1 = positions
    else:
        pos1 = nx.spring_layout(graf1)
    nx.draw(graf1, pos=pos1, with_labels=True, node_color='lightblue', edge_color='gray', node_size=500, font_size=10,
            ax=axs[0, 0])
    if wazony:
        edge_labels1 = nx.get_edge_attributes(graf1, 'weight')
        nx.draw_networkx_edge_labels(graf1, pos=pos1, edge_labels=edge_labels1, font_size=8, ax=axs[0, 0])

    # Graf 2
    axs[0, 1].set_title("Graf 2")
    nx.draw(graf2, pos=pos1, with_labels=True, node_color='lightblue', edge_color='gray', node_size=500, font_size=10,
            ax=axs[0, 1])

    # Rysowanie trasy czerwonymi liniami
    if trasa:
        edges_in_path = [(trasa[i], trasa[i + 1]) for i in range(len(trasa) - 1)]
        nx.draw_networkx_edges(graf2, pos=pos1, edgelist=edges_in_path, edge_color='red', width=2.5, ax=axs[0, 1])

    if wazony:
        edge_labels2 = nx.get_edge_attributes(graf2, 'weight')
        nx.draw_networkx_edge_labels(graf2, pos=pos1, edge_labels=edge_labels2, font_size=8, ax=axs[0, 1])

    # Tekst z lewego grafu
    axs[1, 0].axis('off')
    axs[1, 0].text(0.5, 0.7, f"V = {list(graf1.nodes)}", ha='center', fontsize=10)
    axs[1, 0].text(0.5, 0.55, f"E = {list(graf1.edges)}", ha='center', fontsize=10)
    axs[1, 0].text(0.5, 0.4, f"Wierzchołek początkowy: {poczatek} Wierzchołek końcowy: {koniec}", ha='center', fontsize=10)

    # Tekst z prawego grafu
    axs[1, 1].axis('off')
    axs[1, 1].text(0.5, 0.7, f"V = {list(graf2.nodes)}", ha='center', fontsize=10)
    axs[1, 1].text(0.5, 0.55, f"E' = {krawedzie2}", ha='center', fontsize=10)
    axs[1, 1].text(0.5, 0.4, f"Kolejność DFS: {wierzcholki_dfs} ", ha='center', fontsize=10)
    if trasa:
        axs[1, 1].text(0.5, 0.25, f"Znaleziona trasa: {trasa} ", ha='center', fontsize=10)

    plt.tight_layout()
    plt.show()



def rys2(graf, krawedzie):
    pos = nx.spring_layout(graf)
    nx.draw(graf, pos, with_labels=True, node_color='lightblue', edge_color='gray', node_size=500, font_size=10)
    plt.title("Graf spójny")
    plt.show()
    graf2 = graf.copy()
    graf2.remove_edges_from(list(graf2.edges))
    graf2.add_edges_from(krawedzie)
    nx.draw(graf2, pos, with_labels=True, node_color='lightblue', edge_color='gray', node_size=500, font_size=10)
    plt.show()


if __name__ == '__main__':
    graf, poczatek, koniec, positions, wazony = graph_from_file()
    wierzcholki_dfs, krawedzie, trasa = DFS(graf, poczatek, koniec, wazony)
    print(f'Kolejność DFS wierzchołków: {wierzcholki_dfs}')
    if trasa:
        print(f'Znaleziona trasa: {trasa}')
    print("Otrzymane drzewo spinające DFT T = (V, E'):")
    print(f" V = {list(graf.nodes)} oraz E' = {krawedzie} ")
    rysuj(graf, krawedzie, wierzcholki_dfs, poczatek, trasa, positions, wazony)

    # wcześniejsza wersja (można zakomentować wszystko powyżej w main i odkomentować to):
    # graf, poczatek = generate_connected_graph(6, 10)
    # odwiedzone, krawedzie, trasa = DFS(graf, poczatek, None)
    # rys2(graf, krawedzie)
