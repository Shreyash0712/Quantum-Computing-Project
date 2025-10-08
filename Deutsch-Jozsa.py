from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator # CHANGED: Import AerSimulator from qiskit_aer

# We need 2 qubits for input and 1 for the oracle's output
n = 2 

# --- Create the Circuit ---
# n+1 qubits, n classical bits for measurement
dj_circuit = QuantumCircuit(n + 1, n)

# 1. Apply Hadamard gates to the input qubits
for qubit in range(n):
    dj_circuit.h(qubit)

# 2. Prepare the output qubit in state |->
dj_circuit.x(n)
dj_circuit.h(n)
dj_circuit.barrier()

# --- Define the Oracle ---
# A constant oracle (e.g., f(x) = 0) does nothing to the input qubits.
dj_circuit.barrier() 

# 3. Apply Hadamard gates to input qubits again
for qubit in range(n):
    dj_circuit.h(qubit)
dj_circuit.barrier()

# 4. Measure the input qubits
for i in range(n):
    dj_circuit.measure(i, i)

# Draw the circuit
print(dj_circuit)

# --- Simulate and get results ---
simulator = AerSimulator() # CHANGED: Create an instance of AerSimulator

# CHANGED: Use the .run() method and get the result from the job
job = simulator.run(dj_circuit, shots=1024) 
result = job.result()
counts = result.get_counts()

print("Measurement results:", counts)