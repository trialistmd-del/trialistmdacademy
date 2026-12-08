import random
def run33(p, rnd):
    K = len(p); n = [0]*K; d = [0]*K; i = 0
    def dlts(k, m):
        return sum(1 for _ in range(m) if rnd.random() < p[k])
    while True:
        x = dlts(i, 3); n[i] += 3; d[i] += x
        if x == 1:
            y = dlts(i, 3); n[i] += 3; d[i] += y
            if d[i] <= 1:
                if i == K-1: return i, n
                i += 1; continue
        elif x == 0:
            if i == K-1: return i, n
            i += 1; continue
        # too toxic at i: de-escalate, requiring 6 at the MTD
        j = i - 1
        while j >= 0:
            if n[j] < 6:
                y = dlts(j, 3); n[j] += 3; d[j] += y
            if d[j] <= 1: return j, n
            j -= 1
        return -1, n

def oc33(p, sims=20000, seed=1):
    rnd = random.Random(seed); K = len(p)
    sel = [0]*(K+1); N = 0; nt = [0]*K
    for _ in range(sims):
        m, n = run33(p, rnd)
        sel[m+1] += 1; N += sum(n)
        for k in range(K): nt[k] += n[k]
    return [s/sims for s in sel], N/sims, [x/sims for x in nt]
