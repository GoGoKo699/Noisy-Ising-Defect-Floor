"""Check the string multiplier and pulse bound with the standard library."""
from cmath import exp
from math import cos, sin, pi, log


def check():
    q = 4096
    scale = 0.18
    rho = exp(-scale).real
    angles = [2*pi*j/q for j in range(q)]
    kernel = [(1-rho**2)/(1+rho**2-2*rho*cos(k)) for k in angles]
    for length in range(12):
        multiplier = rho*sum(v*exp(1j*length*k) for v, k in zip(kernel, angles))/q
        assert abs(multiplier - rho**(1+length)) < 1e-12
    # A trajectory crossing zero momentum, with varying field and offset.
    h = 0.05
    path = [0.04, -0.07, 0.06, 0.1, -0.11, 0.15, 0.02, 0.09]
    averages = 0
    for theta in angles:
        a, b = 1, 0
        for j, k in enumerate(path):
            u = 2*h*sin(k)
            phase = exp(-1j*(theta+4*h*(2-0.3*j-cos(k))))
            a, b = cos(u)*a-1j*sin(u)*b, phase*(cos(u)*b-1j*sin(u)*a)
        assert abs(abs(a)**2+abs(b)**2-1) < 1e-12
        averages -= log(abs(a)**2)/q
    bound = -2*sum(log(cos(2*h*sin(k))) for k in path)
    assert 0 < averages <= bound + 1e-12
    print("Poisson-kernel multipliers and variable-momentum pulse bound verified.")


if __name__ == "__main__":
    check()
