# AI-assisted acquisition and analytical judgement

[Course overview](../README.md) · [All chapters](../README.md#course-navigation) · [Demo guide](../demos/README.md)

## What an AI-generated answer establishes

A language model produces candidate code and explanations from patterns learned during training and information available in its current context. A system with browsing or execution tools can inspect new evidence. Training, retrieval at inference time and running code are three distinct operations. Ask which of these actually happened. A confident description of a page is inexpensive to produce, even when the assistant has never requested it.

Generation can vary across models, prompts and runs. Fixing a prompt alone does not reproduce a result if the page, model, package version or system clock changes. Retain the raw response and run the accepted code against it. That separates changes in the source from changes in the transformation.

![Training, current evidence and a repeatable run](../figures/ai-evidence.svg)

## Seven failure modes and how to test for them

| Failure mode | Evidence to request or produce |
|---|---|
| Variable outputs or incomplete reproducibility | Run the accepted parser twice on the same saved input. Compare keys, counts and values. Record dependencies and settings. |
| Plausible but incorrect results | Read at least one source record independently. Include an edge case that would expose a wrong assumption. |
| Incomplete understanding of the pipeline | Trace a displayed number through the app, export, normalization and original response. Check which stage introduced a missing value. |
| Weak evaluation | Define a baseline, expected outcome and decision threshold before seeing the generated chart. Choose tests that could disprove the claim. |
| Fragile software | Exercise a missing heading, a duplicate identifier and a failed request. Expect a useful error and preserve the last good export. |
| Governance blind spots | Identify the data owner, licence, redistribution conditions, privacy implications and selection bias. Record AI-assisted decisions and who reviewed them. |
| Historical inertia | Inspect the current endpoint, schema and official documentation. A remembered library call, installation recipe or selector can outlive its usefulness. A newer tool still needs evidence of suitability. |

**Good practice in a team.** Use AI to explain unfamiliar HTML, propose alternatives, write a small parser and help diagnose a failing test. Read the code you accept. Inspect the input data before modelling. Interpret metrics using their denominators and units. Share the pipeline, validation and decision record alongside the result. For models, include the comparison baseline and the data period used for validation.

### Historical inertia in a live project

A suggestion learned from earlier practice might recommend an obsolete API wrapper, manually copying browser-driver files, repeated manual downloads, an unnecessarily verbose implementation, or a baseline that only checked execution. Compare the proposal with current documentation and the installed version. Measure whether automation, a newer library, interpretability methods or an LLM step improve the specific task. Updating a model or its retrieval corpus can help a provider reduce lag. Supplying current source evidence and testing the delivered code are controls available to the analyst today.

**Banking example.** An AI-generated pipeline can correctly report two security identifiers while a credit analyst needs exposure to their common issuer. An identifier match establishes instrument identity. Combining different identifiers requires a defensible issuer relationship. Conversely, the same ticker can refer to unrelated companies on different exchanges.

## Designing an independent check

A useful test isolates a possible failure. One correctly extracted row tests field selection. A record outside a displayed preview tests coverage. A second share class tests aggregation. A changed date tests temporal alignment. A repeated run on saved HTML tests reproducibility. Write the expected behaviour and the evidence that would change your conclusion.

**Practice.** First define the unit and the comparison you intend to make. Ask your AI what assumptions its proposed extraction makes. Choose one assumption, inspect the original evidence and record whether the assumption held. Finish the sentence *“This check would fail if …”*.

**Decision record:** Business question → unit of observation → source and as-of date → extraction method → independent check → remaining uncertainty. Record the AI tool and the decision it helped you make. Keep credentials and client information out of the record.

---

[Previous · Preparation](../setup/README.md) | [Next · Acquisition](../acquisition/README.md)
