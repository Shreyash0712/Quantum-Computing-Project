from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator 

n = 2
secret_string = '11' 

bv_circuit = QuantumCircuit(n + 1, n)

for qubit in range(n):
    bv_circuit.h(qubit)

bv_circuit.x(n)
bv_circuit.h(n)
bv_circuit.barrier()

for i, char in enumerate(reversed(secret_string)):
    if char == '1':
        bv_circuit.cx(i, n) 
bv_circuit.barrier()

for qubit in range(n):
    bv_circuit.h(qubit)
bv_circuit.barrier()

for i in range(n):
    bv_circuit.measure(i, i)

print(bv_circuit)

simulator = AerSimulator()

job = simulator.run(bv_circuit, shots=1024) 
result = job.result()
counts = result.get_counts()

print("Measurement results:", counts)