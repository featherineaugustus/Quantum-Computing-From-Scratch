# Mathematical cheat sheet

## States and measurements

| Concept | Formula |
| --- | --- |
| Pure state | $\lvert\psi\rangle=\sum_j\psi_j\lvert j\rangle,\quad\sum_j\lvert\psi_j\rvert^2=1$ |
| Inner product | $\langle a\vert b\rangle=a^\dagger b$ |
| Measurement with projectors $P_j$ | $p_j=\langle\psi\vert P_j\vert\psi\rangle$ and $\psi_j'=P_j\psi/\sqrt{p_j}$ for $p_j>0$ |
| Shot-frequency variance | $\operatorname{Var}(\hat p)=p(1-p)/S$ for $S$ independent shots |
| Tensor ordering | $\lvert ab\rangle=\lvert a\rangle\otimes\lvert b\rangle$ at index $2a+b$ |
| Qiskit index | $j=\sum_k 2^k b_k$, with qubit 0 rightmost in a displayed ket |
| Reduced pure state | $\rho_A=MM^\dagger$ for the coefficient matrix $M$ with rows indexed by subsystem A |
| Mixed state | $\rho=\sum_k p_k\lvert\psi_k\rangle\langle\psi_k\rvert$ |
| Channel and observable | $\mathcal E(\rho)=\sum_k K_k\rho K_k^\dagger$, $\mathbb E[O]=\operatorname{tr}(\rho O)$ |
| Pure-reference fidelity | $F(\psi,\rho)=\langle\psi\vert\rho\vert\psi\rangle$ |

## Gates

$$
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$

- For a Pauli $A$, $R_A(t)=\cos(t/2)I-i\sin(t/2)A$.
- $P(\phi)=\operatorname{diag}(1,e^{i\phi})$. H–P–H on zero gives $p(1)=\sin^2(\phi/2)$.
- $U^\dagger U=I$. Apply $A$ then $B$ by computing $BA\psi$.
- CNOT sends $(a,b)$ to $(a,b\oplus a)$ when the first displayed bit controls.

## Algorithms and resources

- Bell state $\Phi^+=(\lvert00\rangle+\lvert11\rangle)/\sqrt2$. Teleportation branch $(a,b)$ leaves $X^bZ^a\psi$ on the recipient.
- Grover diffusion $D=2ss^\dagger-I$. For $M$ marked of $N$, $p_k=\sin^2((2k+1)\arcsin\sqrt{M/N})$.
- QFT $F_{kj}=e^{2\pi i kj/L}/\sqrt L$. Its inverse maps an exact grid phase ramp to $k=L\varphi$.
- For $r=\operatorname{ord}_N(a)$ even and $a^{r/2}\not\equiv\pm1\bmod N$, try $\gcd(a^{r/2}\pm1,N)$.
- Three-bit repetition with independent X error rate $p$ has logical failure $3p^2-2p^3$ with ideal checks and recovery.
- Each complex128 entry uses 16 bytes, so dense statevectors and density matrices use $16\cdot2^n$ and $16\cdot4^n$ bytes.
