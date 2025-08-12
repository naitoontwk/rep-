def bicondicional(q, r):
    return q == r

def implicacion(a, b):
    # Implicación: solo es F cuando a es True y b es False
    return (not a) or b

def negacion(p):
    return not p

def bool_to_str(b):
    return 'V' if b else 'F'

print("| P | Q | R | ¬P | Q ↔ R | ¬P → (Q ↔ R) |")
print("1---|---|---|----|-------|--------------|")
for P in [True, False]:
    for Q in [True, False]:
        for R in [True, False]:
            notP = negacion(P)
            q_bic_r = bicondicional(Q, R)
            resultado = implicacion(notP, q_bic_r)
            print(f"| {bool_to_str(P)} | {bool_to_str(Q)} | {bool_to_str(R)} |  {bool_to_str(notP)} |   {bool_to_str(q_bic_r)}   |      {bool_to_str(resultado)}      |")
