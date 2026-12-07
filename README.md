# ✈️ Quantum Aircraft Route Optimizer

A hybrid quantum-classical web application that uses Qiskit to optimize flight routes based on distance and fuel costs.

## 🏗️ Architecture
This project uses a modular, enterprise-grade architecture:
- **`config.py`**: The control panel (settings and shots).
- **`entity.py`**: The quantum blueprint (creates the Qiskit circuit).
- **`repository.py`**: The hardware abstraction (connects to the AerSimulator).
- **`service.py`**: The classical brain (calculates costs and finds the best route).
- **`controller.py`**: The web API (FastAPI endpoint to serve the results).

## 🚀 How to Run

### 1. Install Dependencies
```bash
pip install qiskit qiskit-aer fastapi uvicorn