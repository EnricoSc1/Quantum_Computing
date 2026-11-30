# Generated from: test_QPE.ipynb
# Converted at: 2026-11-30T15:35:43.081Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
%matplotlib inline

#The operator we are considering is represented by the Controlled Phase Gate, whose eigenvector is |10...0>
def build_register(qc, dim_eigenvector, phase):

    n = qc.num_qubits

    qc.x(n - 1)
    qc.h(range(n - dim_eigenvector))

    for i in range(n - dim_eigenvector):
        qc.cp((2 ** i) * phase % (2 * np.pi), i, n - dim_eigenvector)
    
    return qc

def measure_counts(qc, dim_eigenvector):

    n = qc.num_qubits
    qc.measure(range(n - dim_eigenvector), range(n - dim_eigenvector))

    return qc

def inverse_qft(qc, dim_eigenvector):

    n = qc.num_qubits

    for i in range((n - dim_eigenvector) // 2):

        qc.swap(i, n - 1 - dim_eigenvector - i)
    
    for i in range(n - dim_eigenvector):
        for j in range(1, i + 1):
            qc.cp( - np.pi / (2 ** j), i, i - j)
        qc.h(i)

    return qc

phase = 2 * np.pi * (1 / 6)

n = 23
n_count = n - 1

qc = QuantumCircuit(n, n_count)
build_register(qc, 1, phase)
qc.barrier()
inverse_qft(qc, 1)
qc.barrier()
measure_counts(qc, 1).draw();

aer = AerSimulator()
job = aer.run(qc, shots = 1000)
res = job.result()
counts = res.get_counts()

plot_histogram(counts);

max_outcome = int(max(counts),2)
print(max_outcome / (2**n_count))

print(phase / (2 * np.pi))
