# app.py - The Web API (formerly controller.py)

from fastapi import FastAPI
from circuit import build_circuit
from backend import get_backend
from optimizer import optimize_route

app = FastAPI(title="Quantum Aircraft Optimizer")

@app.post("/optimize")
def solve():
    # Step 1: Create the Quantum Circuit
    circuit = build_circuit()
    
    # Step 2: Get the Backend
    backend = get_backend()
    
    # Step 3: Run on the quantum computer
    job = backend.run(circuit, shots=1024)
    result = job.result()
    counts = result.get_counts()
    
    # Step 4: Optimize and find the best route
    answer = optimize_route(counts)
    
    return answer

@app.get("/")
def home():
    return {"message": "Quantum Aircraft System Running - Use POST /optimize"}