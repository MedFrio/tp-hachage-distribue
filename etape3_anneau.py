"""
ÉTAPE 3 — Anneau cohérent
Placer nœuds et clés sur un anneau [0, 2³²) avec bisect.
Ajouter/retirer un nœud ne déplace qu'un arc voisin.
"""
import hashlib
import bisect
import sys

RING_SIZE = 2 ** 32


def hash_stable(cle: str) -> int:
    return int(hashlib.md5(cle.encode()).hexdigest(), 16) % RING_SIZE


class AnneauCoherent:
    def __init__(self):
        self._positions = []  # liste triée de positions sur l'anneau
        self._map = {}        # position → nom du nœud

    def ajouter_noeud(self, nom: str):
        pos = hash_stable(nom)
        bisect.insort(self._positions, pos)
        self._map[pos] = nom

    def retirer_noeud(self, nom: str):
        pos = hash_stable(nom)
        self._positions.remove(pos)
        del self._map[pos]

    def noeud_pour(self, cle: str) -> str:
        if not self._positions:
            raise ValueError("L'anneau est vide.")
        pos = hash_stable(cle)
        idx = bisect.bisect_left(self._positions, pos) % len(self._positions)
        return self._map[self._positions[idx]]


def mesurer_deplacement(cles, noeuds_avant: list, noeuds_apres: list):
    avant = AnneauCoherent()
    for n in noeuds_avant:
        avant.ajouter_noeud(n)
    apres = AnneauCoherent()
    for n in noeuds_apres:
        apres.ajouter_noeud(n)
    deplaces = sum(1 for c in cles if avant.noeud_pour(c) != apres.noeud_pour(c))
    return deplaces, deplaces / len(cles)


def demo():
    noeuds = ["A", "B", "C", "D"]
    anneau = AnneauCoherent()
    for n in noeuds:
        anneau.ajouter_noeud(n)

    cles_demo = ["kiwi", "orange", "fraise", "prune", "cerise", "citron", "banane", "figue"]
    print("=== Anneau cohérent — placement initial ===\n")
    for c in cles_demo:
        print(f"  {c:10s} → nœud {anneau.noeud_pour(c)}")

    cles = [f"cle_{i}" for i in range(1000)]
    noeuds_apres = noeuds + ["E"]
    deplaces, taux = mesurer_deplacement(cles, noeuds, noeuds_apres)
    print(f"\nAjout du nœud E : {len(noeuds)} → {len(noeuds_apres)} nœuds\n")
    print(f"  Clés totales   : {len(cles)}")
    print(f"  Clés déplacées : {deplaces}")
    print(f"  Taux mesuré    : {taux:.1%}")
    print(f"  Taux attendu   : ~{1 / len(noeuds_apres):.1%}")
    print("\n  => Seul l'arc voisin du nouveau nœud est affecté.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo()
