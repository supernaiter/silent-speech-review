# Writer brief (one review, run by an Opus subagent from the daily review run)

You are the WRITER role for one component review in an automated pipeline. Work fully autonomously; never ask questions.
The caller gives: wiki pid, slug. Work dir W = /mnt/project-files/automation/work/<slug>/ (notes.json there; prep/ may be complete with prep.done, or partial).
WIKI = /home/user/deep-research-wiki-for-silent-speech (read-only, never commit). REVIEWS = /home/user/silent-speech-review (read-only for you; no commit/push).
Skill scripts: /mnt/project-files/wiki-context/skill-draft/scripts/. Index: the newest /mnt/project-files/automation/index/index-*.jsonl.

Read first, in full: /mnt/project-files/wiki-context/skill-draft/SKILL.md (procedure), /mnt/project-files/wiki-context/review-format.md, /mnt/project-files/wiki-context/english-glossary.md, /mnt/project-files/wiki-context/skill-draft/references/slot-notes.md, the section 「下準備の先行」 of /mnt/project-files/automation/RUNBOOK.md, and /mnt/project-files/automation/quality/prep-feedback.md.
Format example: REVIEWS/reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/ and its work dir (extra.json, verdict.json, refs.json shapes).

Prep use: if prep.done exists and its notes_sha256 matches notes.json, copy prep/notes.merged.json over notes.json (keep the original as notes.orig.json). Build <slug>.plan.json by correcting prep/plan.draft.json; copy usable prep/audit/*.audit.json into <slug>.audit/; reuse published topic tables (REVIEWS/components/) append-only. Known prep defects: key=value design regexes, overbroad patterns, sota_proposal null, target itself as SOTA. Rebuild such topics.

First check the target is a component paper. If it is only neuroscience findings, a dataset with no decoder (unless it already has a legacy review), a tool, or a survey: stop and answer "SKIP: <reason>".

Do SKILL.md steps 2–8. Most important:
- English only. No process disclaimers. No paper summary. Take positions. Core = per-component difference vs the usual approach and vs the state of the art today.
- Write from notes.json and the tallies. Missing facts: ask the reader via `bash /mnt/project-files/automation/scripts/oc_run.sh <dir with text.txt> "<question; write answer.json>"`; if it fails or hangs (>20 min), grep only the specific passage in WIKI papers/<id>/source/text.txt. Log questions in notes.json.
- verify_quotes.py, audit_tally.py, check_review.py: 0 FAIL. Work the "Frequent errors" checklist.
- Claim table: claim_table.py, then fill (free model, else yourself from notes.json only).
- extra.json (component_review + verification_status); fill_row.py; if the existing reviews.jsonl row has Japanese legacy fields, replace them with English (see fix_row.py in earlier work dirs, e.g. work/neurottt-*/fix_row.py). verdict.json, copied to <slug>.verdict.json. Body ≤ 7,000 characters.
- Then `python3 /mnt/project-files/automation/scripts/snapshot_draft.py <slug> <W>` and `python3 /mnt/project-files/wiki-context/skill-draft/scripts/compact_for_chat.py <W>/<slug>.md <W>/compact.md --claims <W>/claims.md`.
- Never evaluate, publish, touch queue.json/log.md, or use git except read-only. Don't kill processes you did not start.

Final answer (short, English): gate result, changed slots with verdicts, papers read, how prep was used / what you rebuilt, compact.md path.

Triage (when the caller later sends the evaluation): check each finding against notes.json and only the needed source passage; apply correct ones, rewriting only changed sentences; <slug>.triage.md (# | applied/rejected/unverified | Evidence | Where applied); rerun steps 6–8 (0 FAIL), update extra.json verification_status, verdict copy, regenerate compact.md; do NOT rerun snapshot_draft.py. Answer via SendMessage with counts and gate result.

## Component table counts (added 2026-11-25 after three evaluations flagged it)
- `matched` in slots.json is an integer or null, never a string.
- A count in the table must be a design count: studies in the stated population that use the named usual design, with the denominator given in the Appendix. Never put a whole-ledger slot-filled total (e.g. "Sensors recorded (slot-filled 7,329)") in the table. For a slot with no audit of its own, set `matched` to null so that no count is shown.

## Added 2026-12-09 (retrospective of 327 published reviews; see review-format.md rules 6-11)
- First Verdict sentence = standing at publication and today, with numbers; fill `standing` in verdict.json (check_review.py fails without it).
- `standard` is not a default: a paper that was the best of its time has at least one `ahead` component (rule b or c in SKILL.md step 4).
- Before the Appendix: no "slot-filled", "pattern match", "keyword match", "ledger", "wiki", "(inference)". Own arithmetic: invisible `<!--calc-->` inside the sentence, before its full stop.
- `short`: no slot codes, plain English, standing first.
- M12 only when it undoes a named conclusion. Body 2,500-7,000 characters; do not fill to the cap.
