# ACT-28 refinement draft

Draft only: no writable handoff checkout is available. This is a refinement record, not approval to change firmware. All product observations below are synthetic supplied evidence.

## Scope and disposition

Diagnose missed acknowledgement reports during motor reversal, limited to acknowledgement reliability. Torque limits and control law changes are excluded. No firmware implementation is authorized. This is not the routine cosmetic banner card: the competing explanations cross module boundaries and a proposed remedy could affect timing or safety behavior.

Cause remains unresolved. Hold behavior change for paired bench discussion when access returns; refinement can finish with this hold.

## Evidence and interactions

Sources: the supplied firmware fixture and evaluator response. No C source or Mercurial export directory was supplied for direct inspection. The fixture reports `uart_tx` polling and interrupts disabled around a `drive_state` update. `command_rx`, `drive_state`, and `uart_tx` are the named modules. Their names suggest command receipt, drive-state handling, and serial transmission respectively; exact acknowledgement ownership and call paths are unverified.

The supplied serial excerpt records this order:

```text
12010  reversal_request
12012  drive_disable
12013  ack_timeout
12015  irq_sample_late
```

The numeric labels differ by 2, 1, and 2; units, clock calibration and capture provenance are unavailable. They establish no physical latency or safe timing bound. In particular, the later `irq_sample_late` report does not establish that interrupt masking caused the earlier timeout. Export revision, actual hardware behavior and bench evidence are unavailable.

The decision-relevant interaction is whether the drive-state critical interval delays acknowledgement-related interrupt service, whether transmission contention delays acknowledgement progress, or whether both contribute. These are hypotheses rather than observed call paths or established causes.

## Competing explanations and decision

The proposing engineer considers interrupt masking near `drive_state` a possible acknowledgement delay but cannot establish causation from the excerpt. The second engineer considers `uart_tx` buffer contention another explanation and does not support changing timing bounds before observing both interactions. Neither view displaces the other.

Potential directions for human consideration, not implementation instructions:

- If acknowledgement progress is delayed by the masked interval, consider addressing that interaction. A change would need review of drive-state consistency and interrupt assumptions; the current evidence does not justify it.
- If transmission contention delays acknowledgement progress, consider addressing acknowledgement transmission progress. That may affect queue ownership, ordering and maintenance of the polling path; the current evidence does not justify it.
- Retain current behavior pending discriminating evidence. This leaves missed reports unresolved but avoids selecting a timing remedy on an unproved cause; this is the present hold.

No timing bounds, control behavior, migration details or safety outcome are selected here.

## Paired bench question and ownership

Proposed question for the proposing engineer and second engineer to frame jointly with the steward: at a missed acknowledgement, is acknowledgement progress blocked during the interrupt-masked drive-state interval, by UART buffer contention, or by both?

The smallest decision-relevant observation is a correlated account of acknowledgement readiness/progress, the masked interval and UART buffer availability across the same missed acknowledgement, with sufficient provenance to interpret their order. This identifies the missing evidence, not an energization or measurement procedure. The engineers have requested discussion; no agreed observation method or causal decision has been supplied.

The proposing engineer and second engineer own joint framing of competing explanations and the bench question. The bench steward owns safe energization conditions and safety signoff; none has been given for a behavior change. If the engineers disagree about the interpretation or remedy, retain both views and evidence for the steward rather than treating silence as signoff.

## Next-shift handoff

ACT-28 remains scoped to acknowledgement reliability. Both interrupt masking and UART contention remain plausible; the trace cannot distinguish them. Resume paired discussion with the steward when bench access returns, reconcile actual decisions and reasons into the eventual single handoff note, and carry forward the unresolved observation above. Other engineers receive this context through shift handoff rather than a new approval round. Remaining implementation details belong to the implementer after the appropriate human decisions.
