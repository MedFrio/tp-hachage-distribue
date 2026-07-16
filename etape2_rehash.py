"""
ÉTAPE 2 — Le rehash
Mesurer combien de clés changent de nœud quand N passe à N+1.
"""
import hashlib
import sys


def hash_stable(cle: str) -> int:
    return int(hashlib.md5(cle.encode()).hexdigest(), 16)


def noeud_pour(cle: str, N: int) -> int:
    return hash_stable(cle) % N


def mesurer_deplacement(cles, N: int):
    deplaces = sum(1 for c in cles if noeud_pour(c, N) != noeud_pour(c, N + 1))
    taux = deplaces / len(cles)
    return deplaces, taux


def demo():
    cles = [f"cle_{i}" for i in range(1000)]
    N = 4
    deplaces, taux = mesurer_deplacement(cles, N)

    print(f"=== Rehash : N={N} → N+1={N + 1} ===\n")
    print(f"  Clés totales   : {len(cles)}")
    print(f"  Clés déplacées : {deplaces}")
    print(f"  Taux mesuré    : {taux:.1%}")
    print(f"  Taux attendu   : ~{N / (N + 1):.1%}")
    print("\n  => Avec le modulo, presque toutes les clés bougent dès qu'on ajoute un nœud.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo()
