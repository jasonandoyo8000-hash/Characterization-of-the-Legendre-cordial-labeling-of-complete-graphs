#Characterization of the Legendre cordial labeling of complete graphs

from sympy import legendre_symbol, primerange

def delta(s):
    if s%2==0:
        return 1
    else:
        return 0
    
def condition(n,p):
    q = n//p
    psi = max([0,2*(n-q*p)-p+1])
    
    A, B = [], []
    for s in range(2,n-q*p+2):
        if s!= p:
            A.append((s-1-delta(s))*legendre_symbol(s,p))
    for s in range(n-q*p+2,2*(n-q*p)+1):
        if s!=p:
            B.append((2*(n-q*p)-s+1-delta(s))*legendre_symbol(s,p))
    S = sum(A)+sum(B)
    
    if S==2*n*q-p*q**2-q+psi or S==2*n*q-p*q**2-q+psi+2 or S==2*n*q-p*q**2-q+psi-2:
        return True
    else:
        return False

n = 4

print([p for p in primerange(3,100) if condition(n,p)])
