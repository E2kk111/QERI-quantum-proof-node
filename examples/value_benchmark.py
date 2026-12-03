import json
from qeri import Harness
from qeri.value import Arm, POLICY, issue, verify_value

h = Harness(proof_policy=POLICY)
for domain, baseline, candidate in [
    ("ai", Arm(10000, 8500, 0, 50000), Arm(10000, 9500, 0, 15000)),
    ("healthcare", Arm(1000, 620, 20, 1200000000), Arm(1000, 780, 20, 960000000))
]:
    receipt = issue(h, domain, baseline, candidate, "synthetic-"+domain+"-v1")
    print(json.dumps(receipt.evidence["inputs"], indent=2))
    # Demo only: real independent verifier must get pinned key from trusted registry.
    print("Verified:", verify_value(receipt, receipt.public_key_hex))
