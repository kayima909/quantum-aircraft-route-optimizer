# entity.py - The Quantum Circuit Blueprint

from qiskit import QuantumCircuit

def create_circuit(num_qubits=4):
    # 4 qubits = 4 possible routes
    # Qubit 0 = Route via Nairobi
    # Qubit 1 = Route via Addis
    # Qubit 2 = Route via Dubai
    # Qubit 3 = Route via Doha
    
    qc = QuantumCircuit(num_qubits)
    
    # Put all routes in superposition - try all at once
    qc.h(range(num_qubits))  
    
    # Measure the qubits to get classical 0s and 1s
    qc.measure_all()
    
    return qc