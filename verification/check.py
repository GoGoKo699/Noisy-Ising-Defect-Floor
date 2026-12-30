import numpy as np
X = np.array([[0,1],[1,0.]])
H = np.array([[1,1],[1,-1.]])/np.sqrt(2)
I = np.eye(2)
V = np.block([[H,X*0],[X*0,X@H@X]])
F = np.kron(X,X)
assert np.allclose(V@F,F@V)
assert not np.allclose(np.kron(I,H)@F,F@np.kron(I,H))
def gate(g, i):
    return np.kron(np.kron(np.eye(2**i),g),np.eye(2**(2-i)))
swap = np.eye(4)[[0,2,1,3]]
for p in (.01, .2):
    rho = np.ones((16,16))/16
    for u in [gate(V,0),gate(swap,1),np.kron(V,V)]:
        rho=u@rho@u.T
        for j in range(4):
            a = rho.reshape(2**j,2,2**(3-j),2**j,2,2**(3-j))
            s = np.trace(a,axis1=1,axis2=4)
            rho=(1-p)*rho + p*np.einsum('abcd,ij->aibcjd',s,I/2).reshape(16,16)
    bits=np.array([[(-1)**int(b) for b in f'{k:04b}'] for k in range(16)])
    corr=np.diag(rho)@(bits[:,:-1]*bits[:,1:])
    lam=1-p
    # Outer bonds copy targets after two idle layers. Middle bond
    # combines the first split, two intermediate flips on each
    # branch as applicable, the fresh target and final flips.
    assert np.allclose(corr,[lam**4,lam**8,lam**4])
    print(p, np.round(corr,7))
