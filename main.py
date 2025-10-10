#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l=[]
    with open(filename, encoding='utf8') as f:
        for line in f:
            line = line.strip()
            if line:
                n = [int(x) for x in line.split(";")]
                l.append(n)
    return l

def get_list_k(data, k):
    "retourne la kième liste"
    return data[k]

def get_first(l):
    "retourne le premier élément"
    return l[0]

def get_last(l):
    "retourne le dernier élément"
    n = len(l)
    return l[n-1]

def get_max(l):
    "retourne le maximum"
    return max(l)

def get_min(l):
    "retoune le minimum"
    return min(l)

def get_sum(l):
    "fait la somme"
    return sum(l)


#### Fonction principale

def main():
    "faire appel aux fonctions secondaires"
    pass
    data = read_data(FILENAME)
    for i, l in enumerate(data):
      print(i,l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
