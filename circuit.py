# circuit.py - The Quantum Circuit Blueprint (formerly entity.py)

from qiskit import QuantumCircuit

def build_circuit(num_qubits=4):
    # 4 qubits = 4 possible routes
    qc = QuantumCircuit(num_qubits)
    
    # Put all routes in superposition
    qc.h(range(num_qubits))  
    
    # Measure to get classical 0s and 1s
    qc.measure_all()
    
    return qc