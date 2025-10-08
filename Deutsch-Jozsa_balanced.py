from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# We need 2 qubits for input and 1 for the oracle's output
n = 2 

# --- Create the Circuit ---
dj_circuit = QuantumCircuit(n + 1, n)

# 1. Apply Hadamard gates to the input qubits
for qubit in range(n):
    dj_circuit.h(qubit)

# 2. Prepare the output qubit in state |->
dj_circuit.x(n)
dj_circuit.h(n)
dj_circuit.barrier()

# --- Define the Oracle (THIS IS THE MODIFIED PART) ---
# This balanced oracle applies a CNOT from each input to the output.
# For a 2-qubit input (qubit 0 and 1), this function is f(x) = x_0 XOR x_1.
dj_circuit.cx(0, n) # CNOT from input qubit 0 to output qubit n
dj_circuit.cx(1, n) # CNOT from input qubit 1 to output qubit n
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
simulator = AerSimulator()
job = simulator.run(dj_circuit, shots=1024) 
result = job.result()
counts = result.get_counts()

print("Measurement results:", counts)
# Expected Output: {'11': 1024}