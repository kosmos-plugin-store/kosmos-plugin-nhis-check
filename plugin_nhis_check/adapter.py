# SPDX-License-Identifier: Apache-2.0
"""KOSMOS plugin adapter for nhis_check (Mock tier).

Layer 2 (orange) — citizen-scoped data; consent required.

memory feedback_mock_evidence_based: NHIS 건강검진 결과 조회는 NPKI + 행정용
간편인증으로만 접근 가능하며, KOSMOS 는 본 인증 흐름의 partnership 이 없습니다.
응답 shape 만 mirror, 실제 호출은 하지 않습니다.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .schema import LookupInput, LookupOutput

_FIXTURE_PATH = (
    Path(__file__).resolve().parent.parent / "tests" / "fixtures"
    / "plugin.nhis_check.lookup.json"
)


def _build_tool() -> Any:
    from kosmos.tools.models import GovAPITool

    return GovAPITool(
        id="plugin.nhis_check.lookup",
        name_ko="국민건강보험공단 건강검진 결과 조회",
        ministry="OTHER",
        category=["건강", "검진"],
        endpoint="mock://nhis_check",
        auth_type="api_key",
        input_schema=LookupInput,
        output_schema=LookupOutput,
        search_hint=(
            "국민건강보험공단 NHIS 건강검진 결과 조회 mock / "
            "NHIS health checkup lookup mock"
        ),
        auth_level="AAL1",
        pipa_class="non_personal",
        is_irreversible=False,
        dpa_reference=None,
        is_personal_data=False,
        primitive="lookup",
        published_tier_minimum="digital_onepass_level1_aal1",
        nist_aal_hint="AAL1",
        adapter_mode="mock",
    )


_TOOL_CACHE: Any = None


def __getattr__(name: str) -> Any:
    global _TOOL_CACHE
    if name == "TOOL":
        if _TOOL_CACHE is None:
            _TOOL_CACHE = _build_tool()
        return _TOOL_CACHE
    raise AttributeError(name)


async def adapter(payload: LookupInput) -> dict[str, Any]:
    if not _FIXTURE_PATH.is_file():
        raise RuntimeError(
            f"mock fixture missing at {_FIXTURE_PATH}; record one and commit."
        )
    raw = json.loads(_FIXTURE_PATH.read_text(encoding="utf-8"))
    _ = payload.model_dump()
    return raw
