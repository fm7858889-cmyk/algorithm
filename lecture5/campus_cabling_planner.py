buildings = ["A", "B", "C", "D", "E", "F"]
cables = [
    (4, "A", "B"), (3, "A", "C"), (2, "B", "C"),
    (7, "B", "D"), (8, "C", "E"), (2, "D", "E"),
    (6, "E", "F"), (5, "D", "F"), (3, "C", "D"),
]


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def cabling_planner(buildings, cables):
    parent = {b: b for b in buildings}
    chosen = []
    total = 0
    for cost, u, v in sorted(cables):
        ru, rv = find(parent, u), find(parent, v)
        if ru != rv:
            parent[ru] = rv
            chosen.append((u, v, cost))
            total += cost
    return chosen, total


if __name__ == "__main__":
    chosen, total = cabling_planner(buildings, cables)
    print("=== Campus Cabling Planner (Kruskal) ===")
    for u, v, cost in chosen:
        print(f"  {u} - {v}: {cost}")
    print("  Total cable cost:", total)
