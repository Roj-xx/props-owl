import json
from datetime import datetime
from pathlib import Path

import pytest
from pydantic import ValidationError

from propsowl import export_schema, schema

ROOT = Path(__file__).resolve().parents[2]
SAMPLES = {
    "meta": schema.Meta,
    "picks": schema.PicksFile,
    "props": schema.PropsFile,
    "record": schema.RecordFile,
}

PROP = dict(
    id="nba-1-a-b-points", sport="nba", event_id="1", starts_at="2026-12-13T16:30:00Z",
    player="A B", team="C", opponent="D", stat="threes", projection=2.0, line=1.5,
    side="over", p_side=0.59, last10=[2], sample=1, confidence="low", reasons=[],
)


def test_a_prop_frozen_before_calibration_still_loads():
    cal = schema.Prop(**PROP, dist={"kind": "poisson", "lam": 2.0}).cal
    assert (cal.a, cal.b) == (0, 1)


def test_sample_files_validate():
    folder = ROOT / "data" / "fixtures" / "sample"
    assert {p.stem for p in folder.glob("*.json")} == set(SAMPLES)
    for name, model in SAMPLES.items():
        model.model_validate_json((folder / f"{name}.json").read_bytes())


def test_prop_dist_discriminator():
    prop = schema.Prop(**PROP, dist={"kind": "poisson", "lam": 2.0})
    assert isinstance(prop.dist, schema.PoissonDist)
    with pytest.raises(ValidationError):
        schema.Prop(**PROP, dist={"kind": "normal"})


def test_datetimes_are_utc_with_z():
    args = {**PROP, "dist": {"kind": "poisson", "lam": 2.0}}
    prop = schema.Prop(**{**args, "starts_at": "2026-12-14T00:30:00+08:00"})
    assert prop.model_dump(mode="json")["starts_at"] == "2026-12-13T16:30:00Z"
    with pytest.raises(ValidationError):
        schema.Prop(**{**args, "starts_at": "2026-12-13T16:30:00"})


def test_schema_files_current():
    built = export_schema.build()
    committed = {
        p.name: json.loads(p.read_text(encoding="utf-8"))
        for p in (ROOT / "data" / "schema").glob("*.schema.json")
    }
    assert committed == built


def test_assignment_is_validated():
    prop = schema.Prop(**PROP, dist={"kind": "poisson", "lam": 2.0})
    with pytest.raises(ValidationError):
        prop.starts_at = datetime(2026, 12, 13, 16, 30)


def test_prop_reasons_capped():
    reason = {"code": "minutes", "params": {}}
    with pytest.raises(ValidationError):
        schema.Prop(**{**PROP, "reasons": [reason] * 4}, dist={"kind": "poisson", "lam": 2.0})
