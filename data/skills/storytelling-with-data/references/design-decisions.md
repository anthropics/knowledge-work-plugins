# Decide with the reader in mind

## Resolve the brief

Read the brief, examples, standards and previous answers first. Ask in the user's language only when an unresolved issue would change the result. Combine essential questions. If two supported findings imply different decisions, recommend a focus and ask which decision matters. Carry the answer across revisions. Honor delegated choices. Proceed with independent checks while waiting.

## Choose colors and fill team identity

1. Start from the message. Use one accent on the decisive evidence and legible neutrals for context. Judge direction against the metric's purpose. A fall in wait time can be good. For unknown implications, use a neutral emphasis and describe the change without assigning success or failure.
2. For a light survey chart focused on dissatisfaction, use dark red `#AD302D` for negative responses, light gray `#DCE1E6` for neutral and slate `#596575` for positive. Use white labels on red and slate, dark ink `#1B2630` on light gray. Pair the highlight with direct labels. Adapt to the actual finding and background.
3. Fill team identity in the shared design specification automatically. Prefer the user's explicit assignments, then current brand guidance or design tokens, then consistent examples in approved reports. A logo supplies a candidate accent only. Never derive a status meaning from it. Track source and confidence per role. Keep explicit assignments fixed. Fill gaps with compatible defaults.
4. With no materials, derive a provisional team palette from the project colors, including ink, background, accent and status roles. Use a neutral accent for general emphasis, such as `#245887` on white. Reserve status colors for their meanings. Keep the palette editable and mark inferred or proposed choices as such in the specification. Never present them as official. Do not add a branding panel to the chart.
5. If the team explicitly assigns purple to negative responses, use that mapping consistently. If purple is only a brand accent, keep the semantic mapping. Ask one targeted question only if equally authoritative rules conflict materially or exact brand compliance is required and evidence is missing. Otherwise proceed without a color questionnaire. Accept later overrides by role and update all affected views.

## Find a relevant precedent

When the chart choice is complex, the color convention is unfamiliar, visual priorities conflict, or the user asks for examples, look up a relevant reference before settling on the design. Use the supplied guide first for local meanings. For external searches, describe only the generic task, data shape and medium. Keep private names, numbers and files out of queries.

Open the specific source and check its example, population, intended comparison and limitations. For a visual claim inspect the example itself when possible. Use the following as starting points, then follow the relevant chart or topic link.

| Question | Starting point | Check |
| --- | --- | --- |
| Which comparison works with these variables? | [From Data to Viz](https://www.data-to-viz.com/) and [SWD chart guide](https://www.storytellingwithdata.com/chart-guide) | Data shape, chart assumptions and a simpler alternative |
| What should the color encode? | [ONS color guidance](https://service-manual.ons.gov.uk/data-visualisation/colours/using-colours-in-charts) | Emphasis, distinct categories or ordered quantities |
| Will the meaning survive without hue? | [W3C use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) | Equivalent visible cue such as a text label, shape or pattern |
| What should lead a multi-chart story? | [SWD dashboard example](https://www.storytellingwithdata.com/blog/from-dashboard-to-story) | Reader's decision, relevant subset and emphasis |

Prefer a domain standard or primary example when conventions matter. If sources conflict, compare assumptions and favor the one matching the task. Keep local preferences separate from published guidance and from the data supporting the claim. Give the user a short source link and the specific design choice it informed in the handoff, outside the graphic unless requested. If lookup is unavailable, disclose the gap and use a conservative draft. Never cite an uninspected example as verified.

## Choose the chart by task

Start with what the reader needs to see. Use a supplied chart chooser to generate candidates. Check the data before adopting any branch.

| Main task | First candidate | When the first choice hides evidence |
| --- | --- | --- |
| Compare levels or change | Sorted bars or dots for groups, lines for time | Split crowded series into aligned panels. Keep ranks and values distinct. |
| Inspect distribution | Individual dots or a histogram | Compare common bins or ordered response shares if the mean hides opposing tails. |
| Assess relationship | Scatterplot of paired observations | Use density for overlap or facets for a third variable. Check subgroup reversals. |
| Compare composition | Stacked bars for additive parts, 100% bars for shares | Pair shares with totals when volume changes. Use aligned dots for small differences between internal segments. |

For a complex case, compare two feasible designs on the same evidence and at the same delivery size. Check the reader's exact comparison, the easiest misreading, missingness and uncertainty. For a close call, sketch both. Favor the simplest design that retains the decisive exception. If two tasks compete, lead with one and place the second in a supporting view. Ask about the decision only if the trade-off remains meaningful. Do not require the user to pick technical chart names.

## Fix the reading order and shared style

1. Write one supported headline. Map the first look to its decisive mark, the second to its comparator and the third to context. Put any conclusion-changing caveat beside the evidence. Use size, spacing and direct labels before adding color. Inspect at thumbnail size for competing focal points, then at reading size for detail.
2. Specify one shared mapping before rendering. Store the semantic key, display label, exact color, redundant cue and role for each recurring series or status in the plotting code or project brief. Share typography, category order, units, precision, axis policy and annotation placement. Use a single accent for focus when color is free. If hue already identifies a category, use weight or a callout for emphasis.
3. Use distinct hues for unordered groups, ordered lightness for magnitude, and a diverging scale only around a meaningful reference. Do not infer good or bad from direction alone. Never recycle a reserved status color as decoration. If a required color has poor contrast, retain it where readable and use a contrasting label or outline. Flag any necessary substitution.
4. Bind by stable key, never by row position. Compare all views side by side. Reverse series order, remove one group, then restore it. Check that the remaining keys retain the same colors, cues and labels across panels, filters, legends and exports. Check comparable scales and units. Explain intentional changes such as sorting by current rank. Correct drift in the shared mapping and recheck every affected view.
5. When human feedback is available, show the draft and ask without suggesting an answer, “Apa yang pertama kamu lihat? Pesan apa yang kamu tangkap? Apa arti warna itu?” Compare actual answers with the intended reading. Revise the conflicting cue. Label a visual self-check as such and never report human agreement without a response.
