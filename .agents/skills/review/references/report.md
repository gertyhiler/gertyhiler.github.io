# Review handoff and report

Give each reviewer the direction, candidate commit or tree, target and comparison
base, approved requirements, scope, project references, and raw verification
evidence. Include previous findings for the same direction when repeating a review.
Keep reviewer handoffs independent. Pass raw evidence and the agreed brief without
the author's reasoning or other directions' findings.

Use the project's report language. A direction's report contains:

- **Scope** — direction, target/ref SHA, base, candidate and reviewed area.
  Identify the candidate mode and the brief or upstream package used.
- **Reviewer** — independent or explicitly requested direct execution, session
  identifier and runtime. Record model, reasoning effort and elapsed time when
  observed. Mark unavailable metadata as unknown.
- **Findings** — severity, location or reproducible evidence, trigger, expected and
  observed behavior, and impact. Identify baseline debt where it matters.
- **Verification** — commands or actions you ran, conditions and outcomes.
  Identify inspected results separately. For a changed contract with scenario
  evidence, give entry point, scenario, setup, action, expectation and result.
- **Documentation** — canonical source and status: current, update required, or
  unaffected. Explain how the change affects the source, including outside the diff.
- **Conclusion** — GO when material risks were checked and no material finding
  remains. NO-GO when a material defect or evidence gap remains. State which part
  was unverified and why.

The consolidated report lists each direction with its applicability and reason.
Record the completed independent result, the labeled direct result or the gap for
each applicable direction. A direct pass leaves required independent review open.
Distinguish a direction that timed out or lacked a reviewer from one outside
scope. Preserve findings and verdicts by direction and any unresolved differences.
For an integration candidate, identify the target and source SHAs, merge method,
resulting tree and checks on that tree. Record any owner decision beside the
original finding and exact candidate.

## Review message

The coordinator uses the same format for the owner handoff and for feedback
prepared for another author's MR or PR. Base the message on the consolidated
report. Retain the detailed candidate evidence for the project's review and
delivery records. Address the recipient and include only facts suitable for
that audience. Publish through the project's authorized workflow when requested.

Use the project's report language. For Russian messages use this template:

```markdown
**Ревью: [approved / changes required / нужен ребейз]**

[Что держит MR или что позволяет его принять. В повторном ревью — какие пункты закрыты и в каком коммите.]

1. `[high / medium / low]` — `путь:строка` — [что происходит]. Сценарий: [условие → действие → сбой]. [Кого затрагивает и что становится недоступно или работает неверно]. Нужно: [ожидаемое поведение и конкретный сценарий проверки].

Проверено: [что посмотрел или запустил и какой результат получил].
Не проверено: [что ещё нужно подтвердить, если это влияет на решение].
Готово со стороны окружения: [что уже подтверждено и где, если это важно для MR].
[Когда вернусь к ревью и что проверю отдельно после rollout, если это требуется.]
```

Keep the verdict heading and the labels for fields you use. In each finding
label the trigger, action and failure as `Сценарий` and the requested change
and check as `Нужно` (or `Предлагаю` for an optional suggestion).

- **`approved`** — material findings and evidence gaps are resolved for the
  stated scope. For a clean candidate give only the verdict and `Проверено`.
  For a scoped review name the scope in `Проверено`. A `low` finding may use
  `Предлагаю` in place of `Нужно`.
- **`changes required`** — a material finding or evidence gap remains. Lead with
  the blocker. For a gap, name the missing evidence and how to obtain it. Use
  the project's severity scale when it defines one, and cite reproducible
  runtime evidence when there is no meaningful file and line.
- **`нужен ребейз`** — integration with the target is confirmed blocked pending
  a rebase. Give the target branch, conflict locations, and scenarios to rerun.
  Preserve any other unresolved material findings.
- On repeat review, identify the closed items and the commit that contains the
  verified fix. Include environment evidence and rollout follow-up only when
  relevant. The verdict describes the reviewed candidate. Platform approvals and
  acceptance of risk follow project policy.
