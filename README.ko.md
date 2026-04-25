# kosmos-plugin-nhis-check (Mock)

> KOSMOS 플러그인 — 국민건강보험공단 (NHIS) 건강검진 결과 조회 (`nhis_check.lookup`).
>
> ⚠️ **이 플러그인은 mock tier 입니다.** 실제 NHIS API 를 호출하지 않으며, 응답 shape 만 mirror 합니다.

## 왜 Mock 인가?

`feedback_mock_evidence_based` 5점 척도 매트릭스 평가:

- 📄 **Public spec**: 부분적 — NHIS 사이트의 화면 구성 + 검진 결과 PDF 양식만 공개.
- 🔑 **Authentication**: NPKI 본인인증 + 행정용 간편인증 (KOSMOS 미보유).
- 🌐 **Egress**: live tier 시 https://www.nhis.or.kr 호출 필요.
- 🧪 **Evidence**: <https://www.nhis.or.kr/nhis/healthin> 의 자료실 + 공식 결과 양식 mirror.
- 📜 **License**: 공공저작물 자유이용허락 (KOGL) 표시 적용 가능.

partnership 또는 NHIS OpenAPI 출시 후 live tier 로 전환합니다.

## 설치

```bash
kosmos plugin install nhis-check
```

## 개발

```bash
uv sync
uv run pytest
```

테스트는 `tests/fixtures/plugin.nhis_check.lookup.json` 을 replay (Constitution §IV).

## 권한 Layer

이 어댑터는 **Layer 2 (orange)** 입니다 — 시민의 의료 정보를 조회하므로 명시적 동의가 필수. live tier 로 전환 시 `processes_pii: true` + `pipa_class: personal_sensitive` (PIPA §23 민감정보) + PIPA §26 trustee acknowledgment 블록 필수.

## 사용 예시

```python
from plugin_nhis_check.adapter import adapter
from plugin_nhis_check.schema import LookupInput

result = await adapter(LookupInput(checkup_kind="general", year=2025))
print(result["overall_judgment_ko"])
for item in result["results"]:
    print(f"  {item['item_ko']}: {item['value']} ({item['judgment_ko']})")
```

## Live tier 전환 절차

1. NHIS 와의 partnership 또는 OpenAPI 사양 확정.
2. `manifest.yaml`: `tier: live`, `mock_source_spec: null`, `processes_pii: true`, `permission_layer: 3`.
3. `pipa_trustee_acknowledgment` 블록 + `pipa_class: personal_sensitive` 설정.
4. NPKI 세션 + httpx 호출 구현. SSRF / timeout / response-size cap 적용 (`docs/plugins/security-review.md` § L2+ Sandboxing).
5. fixture 갱신 (마스킹 데이터로 정제 — 의료 정보는 PIPA §23 민감정보 분류).

자세한 절차는 [docs/plugins/live-vs-mock.md](https://github.com/umyunsang/KOSMOS/blob/main/docs/plugins/live-vs-mock.md), [docs/plugins/security-review.md](https://github.com/umyunsang/KOSMOS/blob/main/docs/plugins/security-review.md) 참고.

## 참고

- 국민건강보험공단: <https://www.nhis.or.kr>
- 「개인정보 보호법」 제23조 (민감정보의 처리 제한): https://www.law.go.kr
- KOSMOS plugin guide: <https://github.com/umyunsang/KOSMOS/blob/main/docs/plugins/quickstart.ko.md>

## 라이선스

Apache-2.0.
