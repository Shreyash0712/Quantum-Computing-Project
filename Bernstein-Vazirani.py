from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator # CHANGED

# --- Define problem size and secret string ---
n = 2
secret_string = '11' # You can change this to '10', '01', etc.

# --- Create the Circuit ---
bv_circuit = QuantumCircuit(n + 1, n)

# 1. Apply Hadamard gates to the input qubits (0 to n-1)
for qubit in range(n):
    bv_circuit.h(qubit)

# 2. Prepare the output qubit (n) in state |->
bv_circuit.x(n)
bv_circuit.h(n)
bv_circuit.barrier()

# --- Define the Oracle ---
# The oracle applies a CNOT for each '1' in the secret string
# We reverse the string to match Qiskit's little-endian bit ordering
for i, char in enumerate(reversed(secret_string)):
    if char == '1':
        bv_circuit.cx(i, n) # Control is the input qubit, target is the output qubit
bv_circuit.barrier()

# 3. Apply Hadamard gates to input qubits again
for qubit in range(n):
    bv_circuit.h(qubit)
bv_circuit.barrier()

# 4. Measure the input qubits
for i in range(n):
    bv_circuit.measure(i, i)

# Draw the circuit
print(bv_circuit)

# --- Simulate and get results ---
simulator = AerSimulator() # CHANGED

# CHANGED: Use the .run() method
job = simulator.run(bv_circuit, shots=1024) 
result = job.result()
counts = result.get_counts()

print("Measurement results:", counts)