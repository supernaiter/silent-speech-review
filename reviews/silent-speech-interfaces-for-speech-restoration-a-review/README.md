# Silent Speech Interfaces for Speech Restoration: A Review

Jose A. Gonzalez-Lopez, Alejandro Gomez-Alanis, Juan M. Martin-Donas, Jose L. Perez-Cordoba, Angel M. Gomez  
arXiv 2020 · [DOI](https://doi.org/10.1109/ACCESS.2020.3026579) · [arXiv](https://arxiv.org/abs/2009.02110)

**Section:** [Surveys](../../README.md#surveys) · **Format:** itemized summary (earlier format; see the [component reviews](../../README.md#component-reviews))

A structured review of *Silent Speech Interfaces for Speech Restoration: A Review* (Jose A. Gonzalez-Lopez et al., arXiv 2020) for the silent speech interface field: sensor, task, evaluation conditions, results and limitations.

Review of SSI modalities for speech restoration, focusing on deployment bottlenecks such as latency, scarce patient data and modality trade-offs; cites ideal latency of about 50 ms, acceptable up to 100 ms.

## Evaluation conditions

| | |
| --- | --- |
| Sensor | Multimodal biosignal and articulator sensors (review) |
| Task | Survey |
| Vocabulary | Not applicable |
| Speaker | Not stated |
| Session | Not applicable |
| Online / offline | Not applicable |
| Key result | Not reported |

**Limitations.** A review that synthesizes uneven prior results without a unified benchmark and does not itself resolve deployment obstacles.

## Full review

### In short

Core SSI survey with concrete deployment constraints.

### Review

The full text is strongest where it stops being a catalog and starts naming bottlenecks. The latency discussion is unusually concrete, arguing that 50 ms is ideal and 100 ms may still be acceptable, which sharply favors direct synthesis over slower ASR-TTS cascades. The later challenge section also makes clear that SSI progress is held back less by model fashion than by tiny patient datasets, weak public data availability, and difficult real-world sensor placement.

### Why it matters

A strong field survey that is most useful for identifying what blocks SSI deployment: latency, scarce patient data, and modality-specific tradeoffs.

### Prior state of the art

SSI literature was fragmented across modalities and clinical populations.

### What changed

This review consolidates the sensing landscape and makes latency, patient data scarcity, and deployment practicality explicit cross-cutting bottlenecks.

### Position in the field

Core SSI background review for speech-restoration framing.

### Practical value

Useful as a top-level map of SSI modalities and system bottlenecks.

### Advanced

field_mapping; latency_requirements; modality_tradeoffs

### Unresolved

patient-scale data, robust public datasets, and clinically viable deployment remain unresolved.

### Evaluation details

| Item | Details |
| --- | --- |
| Task | survey |
| Input | non-acoustic biosignals and articulator sensing |
| Sensor | multimodal biosignal sensors |
| Body site | brain; face; lip; oral-cavity; throat; tongue |
| Metrics and results | The review cites an ideal SSI latency of about 50 ms, acceptable latency up to 100 ms, and disruptive delayed-feedback effects by 200 ms. |
| Evaluation protocol | comparative review of sensing modalities, restoration scenarios, latency requirements, and dataset constraints |

### Limits

- **Technical:** It is a review and therefore carries over the uneven quality and comparability of the literature it summarizes.
- **Evaluation:** The paper synthesizes prior results rather than running a unified benchmark.
- **Deployment:** It identifies many deployment obstacles but does not itself resolve them.
- **Scope of this review:** Speech-restoration SSI review, not a new system.

### Evidence

- The abstract frames the paper as a review of SSI research for speech restoration using non-acoustic biosignals and articulator sensing. (Abstract)
- The latency discussion states that 50 ms is ideal for SSI, values up to 100 ms may still be acceptable, and larger delays disrupt communication. (IV. SENSING TECHNIQUES)
- The challenges section says SSI studies mostly rely on small datasets recorded by different groups and that public datasets remain a major bottleneck. (V. C URRENT CHALLENGES AND FUTURE RESEARCH)
- The review explicitly covers brain activity sensors, muscle activity sensors, and articulator tracking as alternative SSI sensing routes. (IV. S ENSING TECHNIQUES)

## More reviews in Surveys

- [An Overview of Deep-Learning-Based Audio-Visual Speech Enhancement and Separation](../an-overview-of-deep-learning-based-audio-visual-speech-enhancement-and-separation/) (2020). Survey of deep-learning audio-visual speech enhancement and separation, mapping design choices and noting the lack of standardized audio-visual evaluation.
- [Advances and Challenges in Deep Lip Reading](../advances-and-challenges-in-deep-lip-reading/) (2021). Survey of deep lip reading covering datasets, pipeline modules, challenges and evaluation metrics; contributes no new model or experiments.
- [Biosignal-Based Spoken Communication: A Survey](../biosignal-based-spoken-communication-a-survey/) (2017). Survey that frames silent speech within biosignal-based spoken communication, spanning articulatory, muscular and neural signals for communication devices, rehabilitation and speech science.
- [An Introduction to Silent Paralinguistics](../an-introduction-to-silent-paralinguistics/) (2025). Survey introducing silent paralinguistics: conveying emotion and speaking style, not only content, in silent speech, reviewing biosignal sensing modalities and open research problems without new experiments.
- [Silent Speech Interfaces in the Era of Large Language Models: A Comprehensive Taxonomy and Systematic Review](../silent-speech-interfaces-in-the-era-of-large-language-models-a-comprehensive-taxonomy-and-system/) (2026). Taxonomy and review of silent speech interfaces in the LLM era across neural, EMG, magnetic, ultrasound, optical, acoustic and RF sensing, with benchmark and dataset tables.
- [Toward Robust, Reproducible, and Widely Accessible Intracranial Language Brain-Computer Interfaces: A Comprehensive Review of Neural Mechanisms, Hardware, Algorithms, Evaluation, Clinical Pathways and Future Directions](../toward-robust-reproducible-and-widely-accessible-intracranial-language-brain-computer-interfaces/) (2026). Review of intracranial language BCIs covering neural mechanisms, hardware, algorithms, evaluation and clinical pathways, proposing a composite weighted benchmark.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
