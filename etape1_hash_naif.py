"""
ÉTAPE 1 — Hash naïf
Répartir K clés sur N nœuds par h(cle) % N.
"""
import hashlib
import collections
import sys


def hash_stable(cle: str) -> int:
    return int(hashlib.md5(cle.encode()).hexdigest(), 16)


def noeud_pour(cle: str, N: int) -> int:
    return hash_stable(cle) % N


def repartir(cles, N: int) -> collections.Counter:
    return collections.Counter(noeud_pour(c, N) for c in cles)


def demo():
    cles = ["kiwi", "orange", "fraise", "prune", "cerise", "citron", "banane", "figue"]
    N = 4
    print(f"=== Hash naïf — {len(cles)} clés sur {N} nœuds ===\n")

    placement = {c: noeud_pour(c, N) for c in cles}
    for noeud in range(N):
        keys = [c for c, n in placement.items() if n == noeud]
        print(f"  nœud {noeud} : {', '.join(keys)}")

    charge = repartir(cles, N)
    print("\nCharge par nœud :")
    for n in range(N):
        print(f"  nœud {n} : {charge[n]} clé(s)")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo()
