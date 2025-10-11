from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

n = 2 

dj_circuit = QuantumCircuit(n + 1, n)

for qubit in range(n):
    dj_circuit.h(qubit)

dj_circuit.x(n)
dj_circuit.h(n)
dj_circuit.barrier()

dj_circuit.cx(0, n)
dj_circuit.cx(1, n) 
dj_circuit.barrier() 

for qubit in range(n):
    dj_circuit.h(qubit)
dj_circuit.barrier()

for i in range(n):
    dj_circuit.measure(i, i)

print(dj_circuit)

simulator = AerSimulator()
job = simulator.run(dj_circuit, shots=1024) 
result = job.result()
counts = result.get_counts()

print("Measurement results:", counts)
