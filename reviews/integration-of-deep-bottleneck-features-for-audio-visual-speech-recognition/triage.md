# Triage: Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | applied | Corpus Table 2: clean-trained audio-only word accuracy 80.92-99.60% (city road) and 58.05-99.66% (expressway) from -5 to 20 dB, about 5% and 10% average WER; the target's multi-condition MFCC system averages 60.3% (Table 4). | Verdict: the 68.7% headline is set against this weaker baseline (inference, averaging differs). |
| 2 | applied | Set-count means of Table 6 over 19 matched and 12 mismatched sets: 11.9% multi-stream, 51.1% MFCC, 23.8% DBAF, against 18.9%, 60.3% and 36.1% in Tables 4-5. | Verdict sentence and the third bullet of "Where the claims outrun the evidence"; question on averaging shortened. |
| 3 | applied in part | Serdyuk et al. 2022, Sec. 4.2: audio-only 6.1% at 0 dB babble, audio-visual 3.1% (VGG) and 2.9% (ViT); Sec. 4.1: about 90k hours of training video. Offline decoding is not stated in the passages checked, so it is not claimed. | M06 state-of-the-art line, 13-components table and references now cite Serdyuk et al. with open vocabulary and 90k hours; this review's state-of-the-art entries in the M06 topic tables point to the same result. |
| 4 | applied | This review's tally entries repeated the table-level values. | Tally entries keyed to this review in all three topic tables rebuilt from this review's usual approach (42 of 82, 101 of 130, 65 of 82) and state of the art; prior lists hold only prior works read for this review, without the target or later papers. Published keys and earlier entries unchanged. |
| 5 | applied | Sec. 5: one pair set manually; Noda et al. and the corpus baseline pick per condition. | M12 discussion now says the single pair is milder than a per-condition best but still test-tuned; verdict names Papandreou et al. as the best comparable prior. |
| 6 | applied | Sec. 5, Fig. 5: the authors note significant SNR-dependent differences that the averages hide. | M06 discussion credits the caveat. |
| 7 | applied | Sec. 6 and Sec. 5 wording checked. | Claims bullets quote the full Sec. 6 sentence and keep the source's lower case. |
| 8 | applied | Sec. 1 credits Huang and Kingsbury for combining mid-level features of single-modality DBNs. | M06 usual approach names it as the nearest cited precedent, not a bottleneck design. |
| 9 | applied | Tamura et al. 2017, Sec. 1 and ref. 6: a bottleneck-feature AVSR recognizer, APSIPA ASC 2015. | Appendix and extra record list it as same-group [concurrent] work; its design details are not claimed. |
| 10 | applied | Corpus Sec. 2.3: gamma-distorted video simulating a driving car. | Second claims bullet states that this video is unused; next-steps item reworded. |
| 11 | applied | Multi-condition training sets are part of the audio corpora the corpus follows; the Noda review used a title-pattern population. | M03 table note gives the reason for standard; Appendix states that population definitions differ and counts are not comparable across the two reviews. |

Accepted 11 (one in part), rejected 0.
