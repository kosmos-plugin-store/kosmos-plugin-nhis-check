# SPDX-License-Identifier: Apache-2.0
"""Tests for nhis_check (Mock tier)."""

from __future__ import annotations

import pytest

from plugin_nhis_check.adapter import adapter
from plugin_nhis_check.schema import LookupInput, LookupOutput


async def test_adapter_replays_fixture() -> None:
    payload = LookupInput(checkup_kind="general", year=2025)
    result = await adapter(payload)
    parsed = LookupOutput.model_validate(result)
    assert parsed.year == 2025
    assert parsed.institution_ko.startswith("MOCK")
    assert any("혈압" in r.item_ko for r in parsed.results)


async def test_adapter_synthetic_only() -> None:
    payload = LookupInput(checkup_kind="cancer_5", year=2024)
    result = await adapter(payload)
    assert "MOCK" in result["institution_ko"], result["institution_ko"]


def test_input_validation_rejects_empty_kind() -> None:
    with pytest.raises(Exception):
        LookupInput(checkup_kind="", year=2025)


def test_input_validation_rejects_out_of_range_year() -> None:
    with pytest.raises(Exception):
        LookupInput(checkup_kind="general", year=2099)
