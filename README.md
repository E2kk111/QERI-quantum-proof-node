# QERI™ — Quantum Proof Node

**Any model. Any agent. Any application. Verifiable outcomes.**

QERI is an experimental, model-agnostic agent-to-proof protocol for accountable execution, cryptographic provenance, and independently inspectable outcomes.

## Website

**Backed up. Can it come back?** AION Verified Recovery™ proposes a restoration test that records which application checks passed while a patch is pending.

[Open the QERI™ Proof-Stack Delivery Tracker](https://qeri-proof-stack.adabakadiri.chatgpt.site) (private access). The tracker covers milestones, test evidence and decisions across the proof stack.

## Architecture

- **QERI:** proof-node protocol, evidence receipts, and verification.
- **DIQSION:** proposed optional tiny-model outcome intelligence adapter.
- **Quantum Harness:** proposed governed execution and quantum-service gateway.
- **AION:** proposed deterministic policy and authority integration.

## Implemented in v0.1

A local, synthetic-only Python reference for signed receipts, evidence hashes, and deterministic acceptance checks. **This is not a zero-knowledge proof, quantum computation, post-quantum cryptography, or a production-grade authorization system.**

## Run

```bash
pip install -e '.[dev]'
python examples/agent_to_proof.py
pytest -q
```

See [protocol specification](docs/protocol-v0.1.md) and [threat model](docs/threat-model.md).

## QERI Value Proof Engine — experimental v0.1

**More Intelligence. Better Quality. Lower Cost. Prove It.**

The value engine evaluates synthetic AI and healthcare comparisons using three mandatory gates: higher success rate, lower fully loaded cost per unit, and no increase in observed adverse-event rate. Signed receipts bind the inputs and computed outcomes; the value verifier checks a pinned signer key and recomputes the predicate.

- [Value proof specification](docs/value-proof-v0.1.md)
- [Benchmark example](examples/value_benchmark.py)
- [Value engine](qeri/value.py)
- [Automated tests](tests/test_value.py)

```bash
python examples/value_benchmark.py
```

These examples do not demonstrate actual AI superiority, healthcare savings, causal benefit, statistical significance, quantum computation, or zero-knowledge proofs. Real-world source validation and safety evaluation remain necessary.

## Roadmap

1. Versioned receipts and identity/policy bindings.
2. Genuine ZK circuit for a narrow outcome predicate and independent verifier.
3. DIQSION adapter with deterministic authorization boundaries.
4. Quantum simulator and calibration provenance adapter.
5. Crypto-agility, threat assessment, and independent security review.

Apache-2.0 licensed. Research/reference implementation; no patient data or real-world control actions.
