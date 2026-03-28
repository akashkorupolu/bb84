from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global toggle
eve_enabled = False

# -----------------------
# Helper functions
# -----------------------
def prepare_qubit(bit, basis):
    qc = QuantumCircuit(1, 1)
    if bit == 1:
        qc.x(0)
    if basis == "x":
        qc.h(0)
    return qc

from qiskit_aer import Aer
from qiskit import transpile
import random

def measure_qubit(qc, basis, noise_prob=0.02):

    # Apply measurement basis
    if basis == "x":
        qc.h(0)

    # 🔥 Add noise BEFORE measurement (better)
    if random.random() < noise_prob:
        qc.x(0)   # simulate bit-flip noise

    qc.measure(0, 0)

    simulator = Aer.get_backend("aer_simulator")
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=1).result()

    counts = result.get_counts()
    measured = int(max(counts, key=counts.get))

    return measured

# -----------------------
# API Endpoints
# -----------------------

@app.post("/toggle-eve")
def toggle_eve(enable: bool):
    global eve_enabled
    eve_enabled = enable
    return {"eve_enabled": eve_enabled}


@app.get("/run")
def run_bb84(n: int = 10):

    # Alice
    alice_bits = [random.randint(0, 1) for _ in range(n)]
    alice_bases = [random.choice(["+", "x"]) for _ in range(n)]

    qubits = [prepare_qubit(b, ba) for b, ba in zip(alice_bits, alice_bases)]

    # Eve
    eve_bases = []
    eve_results = []

    for i in range(n):
        if eve_enabled:
            eve_basis = random.choice(["+", "x"])
            qc = qubits[i].copy()

            measured = measure_qubit(qc, eve_basis)
            qubits[i] = prepare_qubit(measured, eve_basis)

            eve_bases.append(eve_basis)
            eve_results.append(measured)
        else:
            eve_bases.append(None)
            eve_results.append(None)

    # Bob
    bob_bases = [random.choice(["+", "x"]) for _ in range(n)]
    bob_results = []

    for i in range(n):
        qc = qubits[i].copy()
        bob_results.append(measure_qubit(qc, bob_bases[i]))

    # Compare
    alice_key, bob_key = [], []
    for i in range(n):
        if alice_bases[i] == bob_bases[i]:
            alice_key.append(alice_bits[i])
            bob_key.append(bob_results[i])

    if not alice_key:
        return {"error": "No matching bases"}

    errors = sum(1 for i in range(len(alice_key)) if alice_key[i] != bob_key[i])
    error_rate = (errors / len(alice_key)) * 100

    eve_detected = error_rate >= 20

    return {
        "alice_bits": alice_bits,
        "alice_bases": alice_bases,
        "bob_bases": bob_bases,
        "bob_results": bob_results,
        "eve_enabled": eve_enabled,
        "eve_detected": eve_detected,
        "error_rate": error_rate,
        "final_key": "".join(map(str, alice_key)) if not eve_detected else None
    }