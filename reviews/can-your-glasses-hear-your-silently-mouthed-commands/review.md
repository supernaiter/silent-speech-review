# Can your glasses “hear” your silently mouthed commands?
Simeng Huang, Fengliang He, Xiubin Fan, Xiangyu Xu, Jiadi Yu and Hong-Ning Dai · arXiv, 2026 · [arXiv](https://arxiv.org/abs/2612.23874)

## Verdict

At release and today, HushCast’s 95.2% personalized command accuracy has no matched ranking against MuteIt’s 94.8% on unvoiced words in noise-free conditions [[1]](#ref-1), [[2]](#ref-2). A single inertial sensor inside commercial glasses picks up enough motion to distinguish a small set of silently mouthed commands. The hardest test for that design came when four wearers walked. Even with training tailored to walking, their scores fell to roughly 31–47% (Fig. 14) [[1]](#ref-1). For someone who wants to issue a command on the move, that range matters more than the stationary average.

## Against the field, component by component

### M12 Which movements can the decoder ignore?

**Usual approach:** Both studies tested repeated commands and movement. MuteIt tested movement with ten users and a second inertial sensor to help cancel body motion [[2]](#ref-2). HushCast asks how far one frame sensor and motion-specific training can go [[1]](#ref-1).
**State of the art:** The 2022 earable study reported 91.9% word recognition while walking (Fig. 20) [[2]](#ref-2). Its twin-sensor setup also beat three single-sensor alternatives in its own motion test (Fig. 19) [[2]](#ref-2). The difference between that study and HushCast mixes sensor placement, hardware, vocabulary and training. It does not measure the benefit of a second sensor on glasses. HushCast separates walking from head movement, which yielded about 75–91% in the four-person test [[1]](#ref-1).

The cleanest evidence for a design choice comes from Table 3. Replacing selected articulation intervals with the full ten-second recording reduced overall accuracy from 95.2% to 89.6% [[1]](#ref-1). This control holds the position of the sensor fixed. It gives the timing step credit for discarding unhelpful parts of a recording. It says little about what happens when a step and a syllable move the frame at the same instant.

The movement experiment makes that distinction testable. The training mixtures add separately recorded movements to stationary commands. The test uses people actually mouthing commands while walking [[1]](#ref-1). A person can change how they articulate as they walk, and the frame can shift on the nose. The synthetic mixtures omit those interactions. The real walking test exposes the system to both without separating their effects. A comparison with training on real walking trials would tell us how much of the loss comes from the simulation.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Repeated silent commands | – | – | standard |
| M02 Training-only supervision | Command labels | – | – | standard |
| M03 Training and adaptation | Personalized random split | – | – | standard |
| M04 Use-time action | Mouth a prompted command | – | – | standard |
| M05 Sensors | One glasses IMU | Twin IMUs in MuteIt | Jaw and reference sensors | standard |
| M06 Processing and decoding | Segment and combine motion intervals | – | – | standard |
| M07 Lexicon and LM | Fixed command list | – | – | standard |
| M08 Output | Top-ranked command | – | – | standard |
| M09 Confirmation | No live confirmation test | – | – | not applicable |
| M10 Correction | No re-entry task | – | – | not applicable |
| M11 Reference construction | Prompted command identity | – | – | standard |
| M12 Evaluation | Separate walking test | Offline label in broad matches (3) | MuteIt pooled movement scenarios | standard |
| M13 Device and cost | Processing after acquisition | – | – | standard |

## Where the claims outrun the evidence

Each wearer supplied examples on both sides of a random recording split [[1]](#ref-1). The two language averages therefore address repeatability after calibration. They leave open how well yesterday’s model works when the wearer puts the glasses back on today. The English and Mandarin sets also contained different numbers of commands, 12 and 10 respectively [[1]](#ref-1). The equal averages give little reason to expect transfer across languages.

The device spends about 164–188 ms processing an input after acquisition [[1]](#ref-1). A ten-second recording can contain a short command and a long pause. A user waiting for an action cares about the time from finishing the command to seeing the result. Measuring that delay requires a live stopping rule.

## What the field needs next

1. **M05** Record an ear reference and the frame together. Score the same walking trials with and without the reference, keeping the command list and training time fixed.
2. **M12** Hold out a day after the glasses have been removed and refitted. Compare synthetic movement training with equally many real walking examples for each wearer.
3. **M09** Allow long intervals with no command. Count false actions per hour during ordinary speech, chewing and walking, alongside missed commands.

## Questions for the authors

- Did adjacent repetitions of a command ever fall on opposite sides of the random split?
- Which command pairs account for the largest loss during walking, and do the detected intervals change for those pairs?

## Appendix: literature search

### M12 inertial-glasses-commands

Inclusion rule: inertial recordings used to recognize silent or unvoiced commands. Separate a single glasses sensor from jaw sensing with a movement reference. Exclude motion sensing without command decoding.

The search covered 8,995 folders representing 7,388 unique studies. The evaluation slot was filled for 6,960 unique studies. A broad pattern match returned 15 unique candidates. Three of 14 with recorded evaluation fields carried an offline label. Those matches include other tasks and give no estimate of the prevalence of walking tests. Full texts compared here were HushCast [[1]](#ref-1) and MuteIt [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Huang, S., He, F., Fan, X., Xu, X., Yu, J., Dai, H. “Can your glasses “hear” your silently mouthed commands?.” *arXiv*, 2026. arXiv:[2612.23874](https://arxiv.org/abs/2612.23874).
2. <a id="ref-2"></a>Srivastava, T., Khanna, P., Pan, S., Nguyen, P., Jain, S. “MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(3). doi:[10.1145/3550281](https://doi.org/10.1145/3550281).
