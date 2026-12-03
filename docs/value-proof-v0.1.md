# QERI Value Proof Engine — experimental v0.1

More Intelligence. Better Quality. Lower Cost. Prove It.

## Acceptance policy
Compare predefined success and adverse-event rates and fully loaded cost per unit. Accept only if success rate strictly improves, cost per unit strictly falls and observed adverse rate does not increase. Exact integer cross multiplication governs the decision. Report successes per dollar, but never allow a ratio to override a safety gate. These are descriptive comparisons, not statistical inference.

## AI benchmark plan
Freeze evaluation dataset, task definitions, model versions, prompts, tools, scoring rubric, hardware, concurrency and budget before execution. Count failures and retries. Capture input/output tokens, latency distributions, throughput, joules (metered or explicitly estimated), inference, tools, proof generation and verification, and human review costs. Use paired trials, uncertainty intervals, held-out tests and security evaluation. No real model benchmark has been run here.

## Healthcare benchmark plan
Predefine population, eligibility, observation period, clinical endpoint, adverse events, risk adjustment, comparison strategy and payer/provider cost perspective. Include intervention, staffing, monitoring, downstream claims and proof costs. Track missingness, access, subgroup disparities, mortality and utilization. Use an appropriate controlled study and uncertainty intervals before asserting benefit or savings. Never treat lower utilization alone as quality. No patient data or clinical outcomes are used in this reference.

## Evidence and verification
Synthetic aggregate inputs and computed outcomes are signed via QERI v0.1. Independent verification must pin an authorized public key from outside the receipt and recompute the predicate. A valid signature does not establish source truth, causation, authorization or statistical significance. Rejected comparisons produce a signed receipt but the acceptance verifier returns false. No ZK proof or quantum computation implemented. Future circuits should bind fixed-point/integer counts, evidence commitments, policy versions and threshold comparisons; evaluate proof overhead in total cost.

## Run
pip install -e '.[dev]'
python examples/value_benchmark.py
pytest -q

## Next milestones
1. Benchmark manifests and source attestation, trusted signer registry and replay protection.
2. Actual model benchmark runner with measured cost and latency.
3. Synthetic patient-level risk-adjustment evaluation with confidence intervals.
4. ZK circuit and independent verifier; benchmark proof overhead.
5. Quantum simulator adapter and evidence capture; no quantum advantage assumed.
