"""Paper T T9 public JSON schema and READY != admitted example."""
import json
from pathlib import Path
from energy_transition.temporal_join_admission_policy import assess,DEFAULT_PASSPORT,GATES

ROOT=Path(__file__).resolve().parents[1]

def test_demo_gate_structure_and_abstention():
    demo=json.loads((ROOT/"examples/paper_t_ready_demo.json").read_text())
    schema=json.loads((ROOT/"schemas/paper_t_temporal_passport.schema.json").read_text())
    assert set(demo["evidence"])==set(GATES)
    assert set(schema["properties"]["evidence"]["required"])==set(GATES)
    assert all(set(demo["evidence"][k])=={"passed","basis"} for k in GATES)
    status=assess(demo)
    assert status["decision"]=="READY_FOR_INDEPENDENT_SOURCE_REVIEW"
    assert not status["physical_hour_join_admitted"]
    assert not status["independent_evidence_verification_performed"]

def test_real_efs_remains_blocked():
    result=assess(DEFAULT_PASSPORT)
    assert result["decision"]=="BLOCK_PHYSICAL_JOIN"
    assert not result["physical_hour_join_admitted"]
