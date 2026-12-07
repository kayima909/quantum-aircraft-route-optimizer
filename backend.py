# backend.py - The Hardware Abstraction (formerly repository.py)

from qiskit_aer import AerSimulator
from config import BACKEND_NAME

def get_backend():
    # For now we use the local simulator. 
    if BACKEND_NAME == "aer_simulator":
        return AerSimulator()
    
    # In the future, real hardware connections go here.
    return AerSimulator() 