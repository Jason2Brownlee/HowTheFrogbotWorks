# Research record

[Working agreement](../project.md) · [Brief](brief.json) · [Sources](sources.md) · [Claims](claims.md) · [Models](../models/README.md) · [End-to-end notes](author_notes.md) · [History](../history.md)

## Choose the primary question

| Mode | Success | Test that can defeat the framing |
|---|---|---|
| `catalog` | A bounded description of what exists, with inclusion criteria, a usable comparison and disputed cases. | Try borderline cases, duplicates, missing families and alternatives to the taxonomy. Never imply exhaustive coverage without a defined population and search. |
| `synthesis` | An answer to a specific question that no single source makes easy to see. | Reconcile differences in assumptions and methods. Try to answer the question with the strongest rival explanation. |
| `replication` | A bounded reproduction or verification of a specified result and an account of discrepancies. | Check edition, inputs, access, metrics, independent controls and what could explain disagreement. |
| `extension` | A defined change to an established baseline with a falsifiable consequence. | Search for prior equivalents. Require matched comparisons, a worked counterexample or discriminating test. Limit any priority claim to the evidence. |

Choose one primary success condition. A catalog can support a synthesis. A derivation or small executable check can belong in either. A new presentation alone does not require an extension project. Reassess after reading. If the alleged contribution already exists, keep the question and the useful evidence, remove the priority claim, and revise the remaining tasks in place. The reader still gets a book.

## Decide what deserves another source

Start with a claim that could change the answer. Search its alternate terminology, original statement, strongest criticism and relevant competitor. Keep the actual queries, dates, coverage, inclusion logic and exclusions in `search.md`. Stop when retained claims are supported at their stated scope, alternatives have received a fair hearing and further reading would not change the decision. Name the unresolved assumption when that cannot be achieved. Never chase a fixed paper count.

## Record the inspected edition

Edit [sources.json](sources.json). The dashboard is generated. Use stable IDs such as L01. Supply strings for each field. Keep optional detail in a linked source note if necessary. Preserve prior assessments through receipts when superseding them.

| Field | What belongs here |
|---|---|
| id, work | Immutable ID and verified bibliographic identity, or an explicitly marked lead. |
| edition | Particular journal version, report, author manuscript or revision, including date when known. |
| file, origin | Exact received filename and its actual origin, separate from the canonical DOI. Record a retrieval URL and date when retrieved, or the author’s provenance note. Add a digest when identity matters. |
| access | Lead, metadata, abstract, selected passages, full text, inherited inspection or unavailable. Distinguish what was independently checked. |
| locators | Inspected sections, printed pages, PDF pages where necessary, theorem, figure or equation. Include any edition mismatch. |
| finding, limit | Precise support, assumptions, exceptions, conflicting evidence, what was left unchecked and consequence for the book. |

If provenance is obvious from the file and can be verified, record how. Do not infer where an author downloaded a copy from a plausible URL. Mark the actual origin unknown when needed. Ask for the filename and source in one line only when the missing information affects identification, retrieval or a central conclusion. An identified but unread paper remains a lead. Preserve inspection boundaries on later reuse. Check disputed statements against definitions and neighboring context before alleging an error. Link each needed attachment to the exact future task.

## Trace material claims

Edit [claims.json](claims.json). Use stable IDs such as C01. Record a concise claim, evidence kind, checkable basis, limiting assumptions, one public home and disposition. A claim may change as the evidence develops. Retain the reason for any correction in the task receipt.

```json
{
  "id": "C01",
  "claim": "At 30 requests the two strategies cost the same.",
  "kind": "exact example",
  "basis": "30 × 12 = 300 + 30 × 2 = 360 work units",
  "limit": "One unchanged list. No rebuilds.",
  "home": "content/docs/03-index-cost.md#table-3-1",
  "status": "supported"
}
```

For a cited result give L-ID, actual locator and scoped statement. For a derivation give premises and the public section containing the argument. For a measurement give run ID, output path, metric and configuration. For a conjecture give a proposed test. Use supported, qualified, open or withdrawn. Keep open claims out of the book as established findings. Withdrawn rows preserve the reason. The ledger serves editors. Publish the scientific evidence, critiques, derivations and important qualifications in the book itself.
