from dataclasses import replace
import pytest
from qeri import Harness
from qeri.value import Arm, POLICY, evaluate, issue, verify_value

def test_dual_gate():
    r = evaluate(Arm(100,85,1,50000), Arm(100,95,1,15000))
    assert r["accepted"]
    assert r["cost_reduction_fraction"] == pytest.approx(.7)

def test_cheaper_but_worse():
    assert not evaluate(Arm(100,85,1,50000), Arm(100,84,1,15000))["accepted"]

def test_safety_gate():
    assert not evaluate(Arm(100,85,1,50000), Arm(100,95,2,15000))["accepted"]

def test_more_expensive():
    assert not evaluate(Arm(100,85,1,50000), Arm(100,95,1,60000))["accepted"]

def test_invalid_inputs():
    with pytest.raises(ValueError):
        Arm(100,101,0,100)

def test_normalization():
    assert evaluate(Arm(100,80,2,10000), Arm(200,180,4,15000))["accepted"]

def test_signed_and_pinned():
    h = Harness(proof_policy=POLICY)
    r = issue(h,"ai",Arm(100,85,1,50000),Arm(100,95,1,15000),"test")
    assert verify_value(r,r.public_key_hex)
    assert not verify_value(r,"00"*32)
    assert not verify_value(replace(r,evidence={**r.evidence,"action":"other"}),r.public_key_hex)

def test_signed_false_claim():
    h = Harness(proof_policy=POLICY)
    r = h.execute("value-benchmark","evaluate",{"domain":"ai","benchmark_id":"fake","synthetic":True,
        "baseline":{"units":100,"successful":85,"adverse":1,"cost_cents":50000},
        "candidate":{"units":100,"successful":80,"adverse":1,"cost_cents":10000},
        "result":{"accepted":True}},approved=True)
    assert not verify_value(r,r.public_key_hex)
