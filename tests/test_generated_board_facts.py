"""The generated client carries BoardFacts and the stream response that uses it."""

import re
from pathlib import Path

import attrs
import yaml

from forge_dashboard._generated.api.dashboard import stream_dashboard
from forge_dashboard._generated.models import BoardFacts

SPEC = Path(__file__).resolve().parent.parent / "openapi" / "openapi.yaml"


def test_board_facts_has_an_attribute_for_every_spec_property() -> None:
    props = yaml.safe_load(SPEC.read_text())["components"]["schemas"]["BoardFacts"]["properties"]
    fields = {f.name for f in attrs.fields(BoardFacts)}
    assert props
    assert {re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower() for name in props} <= fields


def test_stream_response_is_generated() -> None:
    assert callable(stream_dashboard.sync_detailed)
