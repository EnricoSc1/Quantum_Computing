# Generated from: Inverse_QFT.ipynb
# Converted at: 2026-11-30T15:37:13.509Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.circuit.library import CPhaseGate
%matplotlib inline

def build_circuit(ket, measure = False):

    state = [i for i in ket]
    n_qbs = len(state)

    qc = QuantumCircuit(n_qbs)

    for i in range(n_qbs):
        if state[i] == '1': qc.x(n_qbs - 1 - i)

    return qc

def quantum_fourier_transform(qc):

    n_qbs = Statevector(qc).num_qubits
    
    for i in reversed(range(n_qbs)):
        qc.h(i)
        for j in reversed(range(1, i + 1)):
            qc.cp(np.pi / (2 ** ( j )), i, i - j)

    for i in range(n_qbs // 2):
        qc.swap(n_qbs - 1 - i, i)
    
    return qc

def inverse_quantum_fourier_transform(qc):

    n_qbs = Statevector(qc).num_qubits
    
    for i in range(n_qbs // 2):
        qc.swap(n_qbs - 1 - i, i)

    for i in range(n_qbs):
        for j in range(1, i + 1):
            qc.cp(- np.pi / (2 ** ( j )), i, i - j)
        qc.h(i)
        
    return qc

sv = input('What is the initial (single ket) to start with? ')

qc = build_circuit(sv)
quantum_fourier_transform(qc)
inverse_quantum_fourier_transform(qc)
qc.draw(output = 'mpl')

print(sv)
Statevector(qc).draw('latex')
