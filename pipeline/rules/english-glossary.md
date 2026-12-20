# English terms for component reviews (fixed 2026-11-14; Naoki: reviews in English only)

> 2026-12-09: before the Appendix the published text no longer uses "slot-filled", "pattern match", "ledger", "wiki" or "(inference)" (see review-format.md rules 6-11). These terms remain valid in the Appendix and in JSON only.


Use these exact strings in review text, scripts and gates.

## Section headings (in this order)
| Japanese (old) | English |
|---|---|
| 要点 | Summary |
| 何をしたか | What the paper did |
| それまでの到達点 | State of the art before |
| 何が変わったか | What changed |
| 分野での位置づけ | Position in the field |
| 主張の範囲 | Scope of the claims |
| 実用上の意味 | Practical value |
| 前進、未解決、後退した軸 | Axes moved, unresolved, regressed |
| 限界 | Limitations |
| 残る問い | Open questions for the authors |
| 付録A 検討した論文 | Appendix A. Papers considered |
| 付録B 数値の出所 | Appendix B. Sources of numbers |
| 参考文献 | References |
| **状態** line | **Status** line |

## Number provenance tags (in parentheses after a number)
| 本文確認 | text-verified |
| 図読み | read from figure |
| 台帳のみ | ledger only |
| 査読者の計算 | reviewer's calculation |
| 査読者の推定 | reviewer's estimate |
| 照合できなかったもの | could not be verified |

## Count tiers
| 枠記録 | slot-filled |
| 文字列一致 | pattern match |
| 確認済み | confirmed |

## Chronology labels (reference list and text)
| 先行 | prior |
| ［同時期］ | [concurrent] |
| ［後続］ | [later] |
| 時期未確定 | date unresolved |

## Slot classes and verdicts
changed / incidental / inherited; ahead / standard / behind / not reported / not applicable.

## Other
- 推測 → "(inference)"; 再現率の目安 → "recall estimate"; 既知項目の再現率 → "known-item recall"; 未読 → "unread".
- Reference list intro: "Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib)." Review link label: "[review]".
- Plain, precise academic English; no marketing words; keep every number, citation [n] and link exactly.

## Writing rule added 2026-11-14 (Naoki: "言い訳やめなさい")
No disclaimers about our own process anywhere in the published review: no Status line, no header block about versions read / wiki scope / commit / recall / what was not checked, no "could not verify", "not checked", "cannot be judged here", "within the wiki search", "recall not measured". The header is one line: authors, venue, year, DOI/arXiv links. Search counts and recall live only in Appendix A as plain data. Appendix B has no "could not be verified" category. Gaps in the PAPER ("the paper does not report …") remain findings and stay.
