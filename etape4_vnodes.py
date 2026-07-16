"""
ÉTAPE 4 — Nœuds virtuels
Semer V répliques par nœud physique pour lisser la charge.
"""
import hashlib
import bisect
import statistics
import sys

RING_SIZE = 2 ** 32


def hash_stable(cle: str) -> int:
    return int(hashlib.md5(cle.encode()).hexdigest(), 16) % RING_SIZE


class AnneauVirtuel:
    def __init__(self, vnodes: int = 150):
        self.vnodes = vnodes
        self._positions = []
        self._map = {}

    def ajouter_noeud(self, nom: str):
        for i in range(self.vnodes):
            cle_virt = f"{nom}#{i}"
            pos = hash_stable(cle_virt)
            bisect.insort(self._positions, pos)
            self._map[pos] = nom

    def retirer_noeud(self, nom: str):
        for i in range(self.vnodes):
            cle_virt = f"{nom}#{i}"
            pos = hash_stable(cle_virt)
            self._positions.remove(pos)
            del self._map[pos]

    def noeud_pour(self, cle: str) -> str:
        if not self._positions:
            raise ValueError("L'anneau est vide.")
        pos = hash_stable(cle)
        idx = bisect.bisect_left(self._positions, pos) % len(self._positions)
        return self._map[self._positions[idx]]


def mesurer_equilibrage(noeuds: list, cles: list, vnodes: int):
    anneau = AnneauVirtuel(vnodes)
    for n in noeuds:
        anneau.ajouter_noeud(n)
    charge = {n: 0 for n in noeuds}
    for c in cles:
        charge[anneau.noeud_pour(c)] += 1
    ecart = statistics.stdev(charge.values())
    return charge, ecart


def demo():
    noeuds = ["A", "B", "C"]
    cles = [f"cle_{i}" for i in range(10_000)]

    print("=== Nœuds virtuels — impact de V sur l'équilibrage ===\n")
    print(f"{'V':>6}  {'écart-type':>12}  charge par nœud")
    for v in [1, 10, 50, 150, 300]:
        charge, ecart = mesurer_equilibrage(noeuds, cles, v)
        detail = "  ".join(f"{n}:{charge[n]}" for n in noeuds)
        print(f"{v:>6}  {ecart:>12.1f}  {detail}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo()
