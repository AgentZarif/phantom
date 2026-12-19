# Novelty audit and kill criteria

## Current candidate contribution

PHANTOM has derived a Hadamard-sampling plus maximum-likelihood attack for the binary-phase cloning game. For the uniform random truth-table ensemble, a proof draft combines:
- an exact identity between each fixed-shift overlap and the total variation distance of two Walsh-power spectra of independent restrictions;
- a first-moment limit of 2/pi;
- a Euclidean Lipschitz estimate and Hamming-cube concentration;
- a union bound over all nonzero shifts.

The resulting draft shows that the information-theoretic strong game for the uniform full-truth-table ensemble can be won with probability 1-o(1) using O(n) copies.

**No novelty claim is approved yet.** The proof and attack need independent review and a full prior-art comparison.

## Important prior-art collision

Poremba, Ragavan, and Vaikuntanathan explicitly describe measure-and-broadcast attacks for BB84 and subspace-coset-state candidates. Those attacks exploit the learnability of those state families from polynomially many copies. PHANTOM's proposed strategy is different in detail: a fixed Hadamard-basis measurement produces samples from a translated Walsh-power spectrum, and recipients use the revealed function to perform maximum-likelihood shift recovery. It must be checked whether this exact reduction or a general theorem covering it already appears elsewhere.

The core paper also distinguishes strong/full-description games from oracle models and sometimes restricts recipients to QPT. PHANTOM's current attack uses unbounded recipient-side computation and a full truth-table description, so it does not settle the compact-key QPT problem.

## Claims we must not make

1. “We invented unclonable encryption.”
2. “We are the first to make unclonable encryption multi-copy secure.”
3. “No one has studied strong cloning games.”
4. “The current attack breaks post-quantum PRF-key schemes.”
5. “The current attack is polynomial-time.”
6. “This survives P=NP.”
7. “Numerical success proves an asymptotic theorem.”

## Required checks

- Compare with the generic BB84/coset measurement attacks in the ITCS 2026 paper.
- Search for existing Fourier-sampling and maximum-likelihood attacks in cloning games, pseudorandom-state cryptography, and hidden-shift decoding.
- Check whether the restriction-spectrum identity or its Hamming-cube concentration argument is already known in equivalent form.
- Have a second reader independently verify all constants in the Lipschitz and tail argument.
- Check exact key representation and adversary complexity in every theorem.
- Analyze whether any efficient compact-key recipient can exploit the samples without computing the full spectrum.

## Pivot criteria

Pivot if the exact strong-game attack is already known; if the concentration proof has a flaw; or if a proposed QPT extension silently uses exponential-time Fourier analysis. Preserve a verified negative result even if the compact-key direction remains open.

## Acceptable outcomes

A new theorem, attack, exact separation, or no-go result is acceptable if the model and assumptions are explicit and the result is independently reproducible.
