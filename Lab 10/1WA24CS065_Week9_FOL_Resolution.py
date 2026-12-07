print("Name: Ashmitha Sasikumar \nUSN: 1WA24CS065")
from itertools import count

counter = count()


def is_var(t):
    return t[0].islower()


def walk(t, theta):
    while is_var(t) and t in theta:
        t = theta[t]
    return t


def unify(a, b, theta):
    if theta is None:
        return None
    a, b = walk(a, theta), walk(b, theta)
    if a == b:
        return theta
    if is_var(a):
        return {**theta, a: b}
    if is_var(b):
        return {**theta, b: a}
    return None


def unify_args(xs, ys):
    theta = {}
    for x, y in zip(xs, ys):
        theta = unify(x, y, theta)
        if theta is None:
            return None
    return theta


def apply(lit, theta):
    neg, pred, args = lit
    return (neg, pred, tuple(walk(a, theta) for a in args))


def rename(clause):
    n = next(counter)
    return frozenset(
        (neg, p, tuple(a + "_" + str(n) if is_var(a) else a for a in args))
        for neg, p, args in clause
    )


def canon(clause):
    mapping = {}
    out = []
    for neg, p, args in sorted(clause, key=str):
        new_args = []
        for a in args:
            if is_var(a):
                mapping.setdefault(a, "v" + str(len(mapping)))
                a = mapping[a]
            new_args.append(a)
        out.append((neg, p, tuple(new_args)))
    return frozenset(out)


def is_tautology(clause):
    return any((not n, p, a) in clause for n, p, a in clause)


def resolve(c1, c2):
    c2 = rename(c2)
    results = []
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1]:
                theta = unify_args(l1[2], l2[2])
                if theta is not None:
                    rest = (c1 - {l1}) | (c2 - {l2})
                    new = canon(frozenset(apply(l, theta) for l in rest))
                    results.append((new, theta))
    return results


def lit(text):
    neg = text.startswith("~")
    text = text.lstrip("~")
    pred, args = text.rstrip(")").split("(")
    return (neg, pred, tuple(a.strip() for a in args.split(",")))


def clause(text):
    return canon(frozenset(lit(t.strip()) for t in text.split("|")))


def show(c):
    if not c:
        return "{ }  (empty clause)"
    return " ∨ ".join(
        ("¬" if n else "") + p + "(" + ", ".join(a) + ")"
        for n, p, a in sorted(c, key=str)
    )


def show_theta(theta):
    items = []
    for var in theta:
        val = walk(var, theta)
        if not is_var(val):
            items.append(val + "/" + var.split("_")[0])
    return "{" + ", ".join(sorted(set(items))) + "}"


def banner(text):
    print()
    print("=" * 78)
    print(text.center(78))
    print("=" * 78)


def resolution_prove(kb, negated_query, query_text):
    clauses = [clause(c) for c in kb] + [clause(negated_query)]
    parents = {c: None for c in clauses}
    known = set(clauses)
    empty = frozenset()
    proved = False

    while not proved:
        current = list(known)
        new_found = False
        for i in range(len(current)):
            for j in range(i + 1, len(current)):
                for res, theta in resolve(current[i], current[j]):
                    if is_tautology(res) or res in known:
                        continue
                    known.add(res)
                    parents[res] = (current[i], current[j], theta)
                    new_found = True
                    if res == empty:
                        proved = True
                        break
                if proved:
                    break
            if proved:
                break
        if not new_found:
            break

    banner("KNOWLEDGE BASE (CNF)")
    number = {}
    for idx, c in enumerate(clauses, 1):
        number[c] = idx
        tag = "  <-- negated query" if idx == len(clauses) else ""
        print(f"  [{idx:>2}]  {show(c)}{tag}")

    banner("PROOF BY RESOLUTION")
    if not proved:
        print("  Query cannot be proved from the given KB.")
        return False

    steps = []

    def trace(c):
        p = parents[c]
        if p is None:
            return
        trace(p[0])
        trace(p[1])
        if c not in [s[0] for s in steps]:
            steps.append((c, p))

    trace(empty)
    nxt = len(clauses) + 1
    for c, (a, b, theta) in steps:
        number[c] = nxt
        print(f"  [{nxt:>2}]  {show(c)}")
        print(f"        from [{number[a]}] + [{number[b]}]   unifier: {show_theta(theta)}")
        print()
        nxt += 1

    banner(f"RESULT: {query_text} is PROVED  (empty clause derived)")
    return True


kb = [
    "~food(x) | likes(John,x)",
    "food(Apple)",
    "food(Vegetables)",
    "~eats(y,z) | killed(y) | food(z)",
    "eats(Anil,Peanuts)",
    "alive(Anil)",
    "~eats(Anil,w) | eats(Harry,w)",
    "killed(g) | alive(g)",
    "~alive(k) | ~killed(k)",
]

resolution_prove(kb, "~likes(John,Peanuts)", "likes(John, Peanuts)")
