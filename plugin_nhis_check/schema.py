# SPDX-License-Identifier: Apache-2.0
"""Pydantic v2 schemas for the nhis_check mock-tier lookup primitive.

This adapter is **mock**: 국민건강보험공단 (NHIS) 의 건강검진 결과 조회는 NPKI 본인인증
+ 행정용 간편인증 후 사용자별 결과를 반환합니다. 일반 시민용 OpenAPI 가 공개되어
있지 않으므로 KOSMOS 는 응답 shape 만 mirror 하고 실제 호출은 하지 않습니다
(memory feedback_mock_evidence_based).
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class LookupInput(BaseModel):
    """`nhis_check.lookup` 입력 — 검진 종류 + 연도."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    checkup_kind: str = Field(
        min_length=1,
        max_length=64,
        description=(
            "검진 종류 (예: 'general' = 일반건강검진, "
            "'cancer_5' = 5대 암 검진, 'lifestyle' = 생활습관평가)."
        ),
    )
    year: int = Field(
        ge=2010,
        le=2050,
        description="검진 수검 연도.",
    )


class CheckupResult(BaseModel):
    """단일 검진 결과 row."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    item_ko: str = Field(description="검진 항목 한국어 (예: '혈압', '공복혈당').")
    value: str = Field(description="측정 결과 값 (단위 포함).")
    judgment_ko: str = Field(description="판정 한국어 (예: '정상', '주의', '의심').")


class LookupOutput(BaseModel):
    """`nhis_check.lookup` 응답."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    checkup_kind: str = Field(description="질의한 검진 종류 (echo).")
    year: int = Field(ge=2010, le=2050, description="질의한 연도 (echo).")
    checkup_date_iso: str = Field(description="검진 수검일 ISO-8601.")
    institution_ko: str = Field(description="검진 기관명 한국어 (mock 합성값).")
    results: list[CheckupResult] = Field(
        default_factory=list,
        description="검진 결과 항목 목록.",
    )
    overall_judgment_ko: str = Field(description="종합 판정 한국어.")
