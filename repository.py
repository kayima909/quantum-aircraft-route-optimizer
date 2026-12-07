# repository.py - The Hardware Abstraction Layer

from qiskit_aer import AerSimulator
from config import BACKEND_NAME

def get_backend():
    # For now we use the local simulator. 
    if BACKEND_NAME == "aer_simulator":
        return AerSimulator()
    
    # In the future, you will add real hardware connections here.
    # Example of what it will look like when you use a real IBM chip:
    # from qiskit_ibm_runtime import QiskitRuntimeService
    # service = QiskitRuntimeService()
    # return service.get_backend(BACKEND_NAME)
    
    return AerSimulator() # Fallback