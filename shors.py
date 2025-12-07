import random
from datetime import datetime
import math

# Helper function to note the steps with the time-stamp
def write(text):
    now = datetime.now()
    time_now = f"{now.hour:02d}:{now.minute:02d}:{now.second:02d}"    
    steps.write(f"{time_now} {text}\n")

# Main :D
with open("public_keys.txt", 'r') as public:
    for N in public:
        N = int(N.strip())
        
        with open("steps.txt", 'a') as steps:
            while True:
                write(f"===============================================================================================")    
                write(f"public key: {N}")
                
                g = random.randint(2, N-1)            
                while math.gcd(N, g) != 1:
                    g = random.randint(2, N-1)
                write(f"random g: {g}")
                
                r = 1
                while True:
                    if pow(g, r, N) == 1:
                        if r % 2 == 0:
                            break
                        g = random.randint(2, N-1)
                    r+=1
                write(f"r for which g^r%N ==1: {r}")
                
                a = (pow(g, r//2, N)) + 1
                b = (pow(g, r//2, N)) - 1
                write(f"Term A: {a}, Term B: {b}")
                
                p = int(math.gcd(a, N))
                q = int(N//p)
                write(f"Factor P: {p}, Factor Q: {q}")
                
                if p != 1 and q != 1:
                    break