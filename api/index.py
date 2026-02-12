from flask import Flask, render_template, jsonify, request
import numpy as np
import pandas as pd
import math
import random
from sklearn.cluster import KMeans
# import tensorflow as tf (Heavy, simulated for Vercel demo)

app = Flask(__name__)

# --- 1. Data Mock (Solomon C101 Subset) ---
# Hardcoded for Vercel performance (File I/O can be tricky with paths)
DEPOT = {'id': 0, 'x': 40.0, 'y': 50.0}
CUSTOMERS = [
    {'id': 1, 'x': 45.0, 'y': 68.0, 'demand': 10.0},
    {'id': 2, 'x': 45.0, 'y': 70.0, 'demand': 30.0},
    {'id': 3, 'x': 42.0, 'y': 66.0, 'demand': 10.0},
    {'id': 4, 'x': 42.0, 'y': 68.0, 'demand': 10.0},
    {'id': 5, 'x': 42.0, 'y': 65.0, 'demand': 10.0},
    {'id': 6, 'x': 40.0, 'y': 69.0, 'demand': 20.0},
    {'id': 7, 'x': 40.0, 'y': 66.0, 'demand': 20.0},
    {'id': 8, 'x': 38.0, 'y': 68.0, 'demand': 20.0},
    {'id': 9, 'x': 38.0, 'y': 70.0, 'demand': 10.0},
    {'id': 10, 'x': 35.0, 'y': 66.0, 'demand': 10.0},
    {'id': 11, 'x': 35.0, 'y': 69.0, 'demand': 10.0},
    {'id': 12, 'x': 25.0, 'y': 85.0, 'demand': 20.0},
    {'id': 13, 'x': 22.0, 'y': 75.0, 'demand': 30.0},
    {'id': 14, 'x': 22.0, 'y': 85.0, 'demand': 10.0},
    {'id': 15, 'x': 20.0, 'y': 80.0, 'demand': 40.0},
    {'id': 16, 'x': 20.0, 'y': 85.0, 'demand': 40.0},
    {'id': 17, 'x': 18.0, 'y': 75.0, 'demand': 20.0},
    {'id': 18, 'x': 15.0, 'y': 75.0, 'demand': 20.0},
    {'id': 19, 'x': 15.0, 'y': 80.0, 'demand': 10.0},
    {'id': 20, 'x': 30.0, 'y': 50.0, 'demand': 10.0}
]

# --- 2. Quantum Logic (Simulated Annealing) ---
class QuantumInspiredAnnealer:
    def __init__(self, customers, depot):
        self.customers = customers
        self.depot = depot
        self.num_nodes = len(customers)
        self.T = 1000.0
        self.alpha = 0.95 # Faster cooling for web demo
        self.min_T = 1.0
        
    def get_route_cost(self, route):
        cost = 0
        curr = self.depot
        for idx in route:
            node = self.customers[idx]
            cost += math.sqrt((curr['x']-node['x'])**2 + (curr['y']-node['y'])**2)
            curr = node
        cost += math.sqrt((curr['x']-self.depot['x'])**2 + (curr['y']-self.depot['y'])**2)
        return cost

    def run(self):
        current_route = list(range(self.num_nodes))
        random.shuffle(current_route)
        current_cost = self.get_route_cost(current_route)
        best_route = current_route[:]
        best_cost = current_cost
        
        while self.T > self.min_T:
            i, j = random.sample(range(self.num_nodes), 2)
            new_route = current_route[:]
            new_route[i], new_route[j] = new_route[j], new_route[i]
            new_cost = self.get_route_cost(new_route)
            
            delta = new_cost - current_cost
            if delta < 0 or random.random() < math.exp(-delta / self.T):
                current_route = new_route
                current_cost = new_cost
                if current_cost < best_cost:
                    best_cost = current_cost
                    best_route = current_route
            self.T *= self.alpha
        return best_route, best_cost

# --- 3. Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/kmeans', methods=['POST'])
def run_kmeans():
    k = int(request.json.get('k', 3))
    df = pd.DataFrame(CUSTOMERS)
    X = df[['x', 'y']].values
    
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    df['cluster'] = kmeans.fit_predict(X)
    
    clusters = []
    for i in range(k):
        points = df[df['cluster'] == i][['x', 'y', 'id']].to_dict('records')
        clusters.append({
            'cluster_id': i,
            'points': points,
            'centroid': {'x': float(kmeans.cluster_centers_[i][0]), 'y': float(kmeans.cluster_centers_[i][1])}
        })
    
    return jsonify({'clusters': clusters})

@app.route('/api/quantum', methods=['POST'])
def run_quantum():
    # Run on a small subset for speed
    subset = CUSTOMERS[:15]
    solver = QuantumInspiredAnnealer(subset, DEPOT)
    route_indices, cost = solver.run()
    
    route_nodes = [subset[i] for i in route_indices]
    full_path = [DEPOT] + route_nodes + [DEPOT]
    
    return jsonify({
        'cost': round(cost, 2),
        'path': full_path,
        'method': "Simulated Annealing (Quantum Proxy)"
    })

@app.route('/api/lstm', methods=['POST'])
def run_lstm():
    # Simulated LSTM Prediction for Vercel (TF is too heavy for standard serverless)
    # We predict traffic multipliers based on "hour of day" input
    hour = int(request.json.get('hour', 8))
    
    # Logic extracted from run_lstm_experiment.py
    if (8 <= hour <= 10) or (17 <= hour <= 19):
        base_traffic = np.random.uniform(1.8, 2.5) # Peak
        status = "High Traffic (Peak)"
    elif (11 <= hour <= 16):
        base_traffic = np.random.uniform(1.2, 1.5) # Moderate
        status = "Moderate Traffic"
    else:
        base_traffic = np.random.uniform(1.0, 1.1) # Low
        status = "Free Flow"
        
    lstm_cost_mult = base_traffic
    static_cost_mult = 1.0
    
    return jsonify({
        'hour': hour,
        'traffic_multiplier': round(lstm_cost_mult, 2),
        'status': status,
        'comparison': {
            'static_routing_cost_index': 100, 
            'lstm_routing_cost_index': round(100 * lstm_cost_mult, 2)
        }
    })

# For Vercel, app is the entry point
if __name__ == '__main__':
    app.run(debug=True)
