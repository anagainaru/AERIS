# Structured Verdict Generation

**Category:** Agent Output Pattern  
**Domain:** Vigil / Scientific Monitoring

---

## Definition

**Agent outputs structured JSON verdicts** instead of free-text responses. Ensures machine-parseable results with consistent schema.

---

## Vigil Verdict Schema

```json
{
  "classification": "numerical_instability | regime_transition | false_positive",
  "severity": "critical | warning | info",
  "reasoning": "...",
  "recommended_action": "terminate | adjust_params | continue",
  "confidence": 0.0-1.0
}
```

---

## Why Structured?

**Downstream automation:**
- Programmatic responses to verdicts
- Dashboard integration
- Alert routing by severity
- Action triggers (e.g., auto-terminate)

**Consistency:**
- Parseable even if reasoning varies
- Schema enforces completeness
- Easier to aggregate across runs

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — JSON verdicts from agent reasoning

---

## Related Concepts

- [[TriggerRenderReason]] — Reason phase outputs verdicts
- [[MonitorDetectTrigger]] — Verdict enables action
- [[CorrectnessVerification]] — Structured output aids validation

---

## Implementation

**Tool use:** `report_verdict(json_object)`  
**Schema enforcement:** Reject malformed outputs  
**Validation:** Check required fields present

---

**Status:** Vigil output pattern — enables agent-to-system integration
