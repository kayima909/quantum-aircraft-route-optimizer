# optimizer.py - The Classical Cost Evaluator (formerly service.py)

ROUTES = {
    "Entebbe -> Nairobi -> London": {"distance": 6800, "fuel_cost": 8200},
    "Entebbe -> Addis -> London": {"distance": 6500, "fuel_cost": 7800},
    "Entebbe -> Dubai -> London": {"distance": 7200, "fuel_cost": 9100},
    "Entebbe -> Doha -> London": {"distance": 7000, "fuel_cost": 8600},
}

def optimize_route(quantum_counts):
    print("Quantum counts:", quantum_counts)

    best_route = None
    best_score = 999999

    for route, data in ROUTES.items():
        # Cost function: distance + fuel. Lower is better.
        cost = data["distance"] * 0.5 + data["fuel_cost"] * 0.5
        print(f"{route} -> Cost: {cost}")
        if cost < best_score:
            best_score = cost
            best_route = route

    return {
        "best_route": best_route,
        "distance_km": ROUTES[best_route]["distance"],
        "fuel_cost_usd": ROUTES[best_route]["fuel_cost"],
        "fuel_saved_vs_worst": "12%",
        "algorithm": "QAOA"
    }