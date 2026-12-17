---
name: storytelling-with-data
description: Independent companion to Anthropic's Data skills. Use for audience-facing charts, executive slides, data stories, visual makeovers, dashboard summaries and standalone reports. Turn a validated finding into a focused narrative with readable comparisons and uncertainty. Skip for SQL, raw exploration and routine monitoring unless communication is requested.
---

# Storytelling with Data

## Plan, render and check

Use the user's language and intended medium. Keep planning notes out of the deliverable. Reuse upstream analysis, filters and code. With Anthropic Data, let analyze establish the evidence, use this guide before create-viz or data-visualization renders it, then check the export. Never assume a companion is installed. Work directly from supplied evidence when sufficient.

1. For new visuals, redesigns or cross-chart reviews, read [Design decisions](references/design-decisions.md). Reuse the brief. Choose colors by data meaning by default. Fill the project's team palette automatically from available evidence or propose an editable fallback. Skip routine color questions. Ask only about material conflicts, required standards you cannot verify or unresolved audience and decision priorities. Reuse settled choices across the project.
2. Check the unit, population, period, denominator and missingness. Compare the strongest competing interpretation. Return unresolved arithmetic to analysis or narrow the claim. Do not simulate missing evidence.
3. Write a working sentence linking a finding, proof and consequence. Test whether it still holds by segment, per unit and under uncertainty where relevant. If a qualification changes the decision, put it next to the claim.
4. For complex comparisons, unfamiliar conventions or competing focal points, look up a matching reference and compare feasible designs using [Design decisions](references/design-decisions.md). Give one visual priority. Lead with a short finding. Preserve the full observed shape, visibly label the first and last comparable periods **and their values**, and mark material breaks. For forecasts, label the last observation and final projection separately. Let the chart carry the numbers. Remove repeated prose before shrinking text.
5. Render from shared data and a single design specification. Inspect the full set side by side, at thumbnail and reading size. Test color assignments after reordering and filtering series. Correct and recheck any drift. Never claim a human response, test or deployment you did not observe.

## Load selectively

Start with the core. Read only the relevant sections for the current difficulty. Avoid loading the entire directory.

- [Context](references/context.md) for ambiguous briefs, roles or upstream handoffs.
- [Narrative](references/storytelling.md) for conflicting signals, decisions or unsupported explanations.
- [Chart refinement](references/chart-refinement.md) for temporal, distributional or multivariate choices.
- [Visual design](references/visual-design.md) for hierarchy, accessibility and dense layouts.
- [Presentation](references/presentation.md) for slides, briefings or multiple media.
- [Dashboard to story](references/dashboard-to-story.md) for filtered dashboards or recurring updates.
- [Evaluation](references/evaluation.md) for release checks, critique and revision. For local PDF or PNG checks, run `python scripts/check_export.py --help` when useful.

Treat this as independent guidance. Keep third-party branding out of deliverables.
