# controller.py - The Web API (The Front Door)

from fastapi import FastAPI
from entity import create_circuit
from repository import get_backend
from service import solve_aircraft

# Initialize the FastAPI application
app = FastAPI(title="Quantum Aircraft Optimizer")

@app.post("/solve")
def solve():
    # Step 1: Create the Quantum Entity (Blueprint)
    circuit = create_circuit()
    
    # Step 2: Get the Backend from the Repository (Simulator)
    backend = get_backend()
    
    # Step 3: Run the circuit on the quantum computer
    # We use the SHOTS variable from config.py implicitly via the backend, 
    # but here we explicitly pass 1024 to be clear.
    job = backend.run(circuit, shots=1024)
    result = job.result()
    counts = result.get_counts()
    
    # Step 4: Service interprets the quantum result and finds the best route
    answer = solve_aircraft(counts)
    
    return answer

@app.get("/")
def home():
    return {"message": "Quantum Aircraft System Running - Use POST /solve"}