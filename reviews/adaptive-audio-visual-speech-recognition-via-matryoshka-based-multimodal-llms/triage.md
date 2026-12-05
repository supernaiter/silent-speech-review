# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Koumparoulis et al. 2020 read: decimation factor "selected uniformly over a 1-9 range" (Sec. 3), one system at d = 1-9, 44.86-53.67% WER on TCD-TIMIT (Table 2); in the population, undated in the ledger version that matched | M06 verdict ahead -> standard; Verdict, M06 section, M03 usual approach, slots, verdict.json, row, Appendix (multi-rate wording 4 hits, 1 design); reference added; authors' scoped "first Matryoshka-based Multimodal LLM" claim credited |
| 2 | applied | 427 was an absence count, not a design count | M06 slot matched set to null; field "Fixed rate per model; one prior multi-rate VSR model"; audit usual approach now LLM decoders 2 of 445 |
| 3 | applied | Recounted Tables I and IV: SS 13/16 (9 lower, 4 tied, 8 within 0.1), MSS 8, MS 7; Table I and IV use different encoder-LLM setups | M06 evidence paragraph, Verdict, claims-outrun bullet; "two backbones" -> "two encoder-LLM setups" |
| 4 | applied | In context (Sec. III-B) "competing methods" are those the target trails (auto-avsr, Whisper-Flamingo, USR, all >= 1982 h) | 1982 contradiction removed; replaced by "its SS variant surpassing Llama-AVSR" against the 0.9% tie in Table II; concession credited |
| 5 | applied in part | Llama-AVSR (2024-09) is tallied under [concurrent] in all counts; the Appendix and reference note state this once; the [concurrent] label is the ±6-month rule. Read-entry role for MMS-LLaMA stays "prior" with timing "concurrent" because the table schema allows only target / sota / prior | Appendix setting line, reference note, M06/M03 audits, extra.json, plan.json |
| 6 | applied | VSP-LLM and arXiv 2302.08102 (prompt-tuned speaker-adaptive VSR) share author M. Kim | reference note for VSP-LLM; Appendix M06 and M03 lines |
| 7 | applied | Sec. II-B: methods "need to decide the compression rate to apply beforehand" | M06 usual approach now quotes the authors |
| 8 | applied | MMS-LLaMA "query allocation strategy that adjusts the number" of tokens (Sec. 1) | M06 usual approach |
| 9 | applied | Fig. 5 setting differs from Table I LRS2 | "used for the cost analysis" removed |
| 10 | applied | Contribution claim quoted (Sec. I); concessions at ASR rate 20 (Sec. III-C) and SS at low ASR rates (Appendix) | claims-outrun bullet 1 |
| 11 | applied | Paper states 10 epochs for its own model only; authors attribute gains to joint training (Sec. III-C) | claims-outrun bullet 2; question on baseline epochs |
| 12 | applied | Authors use Table III only for robustness to inference-time pooling | Table III bullet deleted |
| 13 | applied | Verdict based on protocol (frozen-encoder LoRA recipe); 2020 sampled multi-rate training named | M03 section, slot note |
| 14 | applied | USR 2.0 App. Table 13: three seeds for 50-epoch low-resource LRS3 runs | M12 state of the art, slot, M12 table entry |
| 15 | applied | 153 = 195 - 42 | M12 slot field "at least 153 of 195", matched null; audit note says "found by subtraction" |
| 16 | applied | wording | sentence rewritten as pattern-match statement in the Appendix |
| 17 | applied | wording | plan.json and M06 inclusion rule: matches count as designs only after their full-text passage is read |
| 18 | applied | one slot, one value | appended M03 state of the art now LRS2 4.3% against 6.4% at (16,5) |
| 19 | applied | dates now resolved over every version of a study (same ledger key) | all M03/M06 dated counts rerun: prior 445, [concurrent] 62, [later] 103, unresolved 129; M12 unchanged |
| 20 | applied | modality-specific LoRA hit is not scale-specific | multi_lora dropped from the M06 topic; M03 keeps scale-specific LoRA 0 |
| 21 | applied | VSP-LLM uses QLoRA and content-dependent deduplication | M03 and M06 wording |
| 22 | applied | MoME Sec. 4.2: babble noise from NOISEX on LRS2 | M06 evidence: "every babble SNR on LRS2 (Table 2; rate pair not given)" |
| 23 | rejected | Fig. 5 TFLOPs values are figure-only; the inference cannot be checked from the text; the question to the authors stays | none |
| 24 | rejected | 225 h describes the LRS2 corpus (Sec. III-A), 223 h the labelled training hours in Table II; not an inconsistency | none |

Applied 22 (one in part), rejected 2.
