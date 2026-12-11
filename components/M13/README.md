# M13 Hardware & limits

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## articulatory-signal-recognizer-runtime

- Table: [`articulatory-signal-recognizer-runtime.csv`](articulatory-signal-recognizer-runtime.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Same population and boundary as the M07 topic (non-acoustic recognizers from articulatory and neural signals measured on the speaker, dated against 2011-08, prior before 2011-02; [concurrent] 2011-02 to 2012-02; [later] after 2012-02), classified by whether the main text reports the recognizer's speed (real-time factor, decoding or processing time, latency) or an online test. Later candidates are not classified for speed; the state of the art is chosen among later papers read in full, preferring online continuous large-vocabulary decoding as in the target's claim.
- Used in: [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../../reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/), [Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model](../../reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface |  |  |
| Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition |  |  |
| Impact of Different Speaking Modes on EMG-based Speech Recognition |  |  |
| A Spectral Mapping Method for EMG-based Recognition of Silent Speech |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data |  |  |
| Brain wave recognition of words |  |  |
| Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture |  |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips |  |  |
| Continuous Speech Recognition Using Articulatory Data |  |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Disordered Speech Recognition Using Acoustic and sEMG Signals |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing |  |  |
| Hidden Markov Model Classification of Myoelectric Signals in Speech |  |  |
| Modeling Coarticulation in EMG-based Continuous Speech Recognition |  |  |
| Session-Independent EMG-Based Speech Recognition |  |  |
| Session Independent Non-Audible Speech Recognition Using Surface Electromyography |  |  |
| Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face |  |  |
| Speech Recognition Using EMG; Mime Speech Recognition |  |  |
| Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography |  |  |
| Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongu |  |  |
| Towards Continuous Speech Recognition Using Surface Electromyography |  |  |
| Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography |  |  |
| Wavelet-based Front-End for Electromyographic Speech Recognition |  |  |
| Multi resolution discriminative models for subvocalic speech recognition |  |  |
| Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition |  |  |
| Reconstitution de la parole par imagerie ultrasonore et video de l appareil vocal (doctoral thesis, Hueber) |  |  |
| Decoding spoken words using local field potentials recorded from the cortical surface |  |  |

## eeg-language-decoder-embedded-inference

- Table: [`eeg-language-decoder-embedded-inference.csv`](eeg-language-decoder-embedded-inference.csv) (6075 slot-filled, 453 pattern match, usual design in 81, 1 read in full)
- Inclusion rule: Scalp EEG decoders of imagined, inner or covert speech, imagined handwriting or imagined characters, first public before 2025-04 (target first public 2025-10: prior before 2025-04, [concurrent] 2025-04 to 2026-04, [later] after 2026-04). Design compared: inference run on an embedded or edge processor (single-board computer, FPGA, microcontroller) with per-decision latency or energy measured on the device, versus decoding on a PC, a server or offline. Boundary: a hardware term used for trigger synchronization, in related work or as future work is a keyword match, not an embedded decoder; reviews, dataset descriptions, studies without a decoding result, perception, listening, reading and overt-speech decoders, and decoders of non-language tasks are excluded; 2025 records without a resolved month and records without a year are counted as date unresolved; versions count once.
- Used in: [A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device](../../reviews/a-low-latency-neural-inference-framework-for-real-time-handwriting-recognition-from-eeg-signals-on-a/)

| Paper | Year | Evidence |
| --- | --- | --- |
| The Performance of a Lip-Sync Imagery Model... (Naebi & Feng) | 2023 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI | 2024 |  |
| Simulation Experiment of BCI Based on Imagined Speech EEG Decoding |  |  |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks |  |  |
| Interpreting Imagined Speech Waves with Machine Learning techniques |  |  |
| The "Sound of Silence" in EEG -- Cognitive voice activity detection |  |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder | 2021 |  |
| DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder |  |  |
| Decoding High-level Imagined Speech using Attention-based Deep Neural Networks | 2021 |  |
| Decoding High-level Imagined Speech using Attention-based Deep Neural Networks |  |  |
| Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions | 2022 |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Analysis of EEG frequency bands for Envisioned Speech Recognition | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals | 2022 |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| Inner speech recognition through electroencephalographic signals |  |  |
| Towards Neural Decoding of Imagined Speech based on Spoken Speech |  |  |
| Towards Voice Reconstruction from EEG during Imagined Speech |  |  |
| Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models |  |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Neural Speech Embeddings for Speech Synthesis Based on Deep Generative Networks |  |  |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| Towards unified neural decoding of perceived, spoken and imagined speech from EEG signals | 2024 |  |
| Neuro-structure based electroencephalography decoding and understanding of speech and emotion | 2024 |  |
| Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals | 2024 |  |
| EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models | 2024 |  |
| Imagined Speech and Visual Imagery as Intuitive Paradigms for Brain-Computer Interfaces | 2024 |  |
| Towards Personalized Brain-Computer Interface Application Based on Endogenous EEG Paradigms | 2024 |  |
| Imagined Speech State Classification for Robust Brain-Computer Interface |  |  |
| EEG-based Mental Imagery Task Adaptation via Ensemble of Weight-Decomposed Low-Rank Adapters | 2024 |  |
| Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation |  |  |
| Transfer learning for covert speech classification using EEG Hilbert envelope and temporal fine structure | 2025 |  |
| Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure |  |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI | 2022 |  |
| Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity | 2023 |  |
| The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data | 2018 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| doi-10.1007-s40846-023-00798-9 | 2023 |  |
| Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques |  |  |
| Using data from cue presentations results in grossly overestimating semantic BCI performance | 2024 |  |
| doi-10.1088-1741-2552-aa8235 |  |  |
| Exploring inter-trial coherence for inner speech classification in EEG-based brain-computer interface |  |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| Online decoding of covert speech based on the passive perception of speech | 2022 |  |
| Delineating neural contributions to electroencephalogram-based speech decoding |  |  |
| Classification of Visual Imagery and Imagined Speech EEG based Brain Computer Interfaces using 1D Convolutional Neural Network | 2024 |  |
| Decoding Imagined Speech From EEG Using Transfer Learning |  |  |
| Decoding Neural Correlation of Language-Specific Imagined Speech using EEG Signals |  |  |
| A BCI for Real-Time Speech Synthesis via EEG Motor Imagery | 2018 |  |
| Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication |  |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI | 2019 |  |
| Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM) | 2022 |  |
| Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models | 2024 |  |
| doi-10.21437-interspeech.2024-1289 |  |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Imagined Speech Classification Using Six Phonetically Distributed Words | 2022 |  |
| Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI |  |  |
| Imagined Speech Classification Using EEG and Deep Learning |  |  |
| Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables | 2024 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features |  |  |
| Rethinking the Methods and Algorithms for Inner Speech Decoding and Making It Reproducible | 2022 |  |
| Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG | 2020 |  |
| Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods |  |  |
| A hybrid neural network based on the small-world network for inner speech recognition | 2024 |  |
| Preliminary study for intonation classification of imagined speech for brain-computer interface applications | 2022 |  |
| Decoding the Mind: Neural Differences and Semantic Representation in Perception and Imagination Across Modalities | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding | 2024 |  |
| Using articulated speech EEG signals for imagined speech decoding |  |  |
| Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset |  |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG | 2023 |  |
| Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG |  |  |
| Classify Imaginary Mandarin Tones with Cortical EEG Signals |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| The “Sound of Silence” in EEG — Cognitive voice activity detection |  |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Training a Covert Speech Brain-Computer Interface Through the Passive Perception of Speech | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2022 |  |
| Linguistic representation of vowels in speech imagery EEG | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Imagined Speech Classification Using EEG and Deep Learning | 2023 |  |
| Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network | 2023 |  |
| Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography | 2023 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Decoding imagined speech with delay differential analysis | 2024 |  |
| Using data from cue presentations results in grossly overestimating semantic BCI performance | 2024 |  |
| Decoding imagined speech from EEG data: a hybrid deep learning approach to capturing spatial and temporal features | 2024 |  |
| Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features | 2024 |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Evaluation of hyperparameter optimization in machine and deep learning methods for decoding imagined speech EEG | 2020 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2021 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition | 2022 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| EEG-Based Multiword Imagined Speech Classification for Persian Words | 2022 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |

## imagined-speech-eeg-online-operation

- Table: [`imagined-speech-eeg-online-operation.csv`](imagined-speech-eeg-online-operation.csv) (6075 slot-filled, 445 pattern match, usual design in 110, 1 read in full)
- Inclusion rule: EEG imagined, inner or covert speech studies (ledger text), classified by full-text pattern into online or closed-loop operation, reported latency, reported calibration time and asynchronous (idle-state) detection. Boundary: reviews counted by the ledger pattern; a pattern hit in related work counts (upper bound); versions once.
- Used in: [Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration](../../reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration/)

## implanted-bci-independent-home-use

- Table: [`implanted-bci-independent-home-use.csv`](implanted-bci-independent-home-use.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Population: primary reports of an implanted BCI (intracortical, ECoG, endovascular or sEEG) used online by people with paralysis or severe speech impairment for communication or computer control (speech decoding or synthesis, spelling, handwriting, typing, cursor or click). Excluded: offline-only decoding, neuroscience analyses, hardware, motor or effector control, non-human subjects, reviews, participants without paralysis (epilepsy monitoring); versions and multiple reports of one experiment merged. Studies known only by citation are kept as prior without text and not classified. Design compared (M13): who runs the system and where: use with no researcher present (independent use, home); sessions at the home or residence run by research staff; neither term (laboratory or setting not stated). Boundary: independent structured research sessions count as independent use; mention of independent use as a future goal does not.
- Used in: [Long-term independent use of an intracortical brain–computer interface for speech and cursor control](../../reviews/long-term-independent-use-of-an-intracortical-brain-computer-interface-for-speech-and-cursor-control/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication |  |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months | 2023 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| doi-10.1038-s41551-024-01207-5 | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| doi-10.1038-s41586-025-09127-3 |  |  |
| doi-10.1038-s41591-026-04414-6 |  |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| An accurate and rapidly calibrating speech neuroprosthesis | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Representation of verbal thought in motor cortex and implications for speech neuroprostheses | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| doi-10.1101-2025.04.09.25325542 |  |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| doi-10.1109-tbme.2021.3069119 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Restoring brain-to-text communication in a person with dysarthria from pontine stroke using an intracortical brain-computer interface | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Artificial speech synthesizer control by brain-computer interface | 2009 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| A brain-computer typing interface using finger movements | 2023 |  |
| A high-performance speech neuroprosthesis | 2023 |  |
| A click-based electrocorticographic brain-computer interface enables | 2023 |  |
| Stable Decoding from a Speech BCI Enables Control for an Individual with ALS | 2024 |  |
| A high-performance neuroprosthesis for speech decoding and avatar control | 2023 |  |
| Online speech synthesis using a chronically implanted brain-computer interface | 2024 |  |
| A flexible intracortical brain-computer interface for typing using finger movements | 2024 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A | 2024 |  |
| Representation of internal speech by single neurons in human supramarginal gyrus | 2024 |  |
| An Accurate and Rapidly Calibrating Speech Neuroprosthesis | 2024 |  |
| An instantaneous voice synthesis neuroprosthesis | 2024 |  |
| Longevity of a Brain-Computer Interface for Amyotrophic Lateral Sclerosis | 2024 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2024 |  |
| A click-based electrocorticographic brain-computer interface enables l | 2024 |  |
| A bilingual speech neuroprosthesis driven by cortical articulatory representations | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2024 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Speech motor cortex enables BCI cursor control and click | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Inner speech in motor cortex and implications for speech neuroprostheses | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with longstanding anarthria and locked-in syndrome | 2025 |  |
| An instantaneous voice-synthesis neuroprosthesis | 2025 |  |
| An instantaneous voice synthesis neuroprosthesis | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals: a pilot study with an ALS participant | 2025 |  |
| Real-time detection of spoken speech from unlabeled ECoG signals | 2025 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study | 2026 |  |
| Stable speech BCI performance during slow progression of ALS | 2025 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Decoding intended speech with an intracortical brain-computer interface in a person with long-standing anarthria and locked-in syndrome | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain–computer interface for speech and cursor control | 2026 |  |
| Long-term independent use of an intracortical brain-computer interface for speech and cursor control | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Simultaneous speech and gesture decoding for multimodal communication in paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after p | 2025 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis | 2026 |  |
| A wireless brain-machine interface for real-time speech synthesis | 2009 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Feedback control policies employed by people using intracortical brain-computer interfaces. | 2017 |  |
| High performance communication by people with paralysis using an intra | 2015 |  |
| Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS. | 2016 |  |
| Signal-independent noise in intracortical brain-computer interfaces causes movement time properties inconsistent with Fitts law. | 2017 |  |
| Retrospectively supervised click decoder calibration for self-calibrating point-and-click brain-computer interfaces. | 2016 |  |
| Rapid calibration of an intracortical brain-computer interface for people with tetraplegia. | 2018 |  |
| Remapping cortical modulation for electrocorticographic brain-computer interfaces: a somatotopy-based approach in individuals with upper-limb paralysis. | 2018 |  |
| A Comparison of Intention Estimation Methods for Decoder Calibration in Intracortical Brain-Computer Interfaces. | 2018 |  |
| Brain-machine interface cursor position only weakly affects monkey and human motor cortical activity in the absence of arm movements. | 2018 |  |
| Cortical control of a tablet computer by people with paralysis | 2018 |  |
| Principled BCI Decoder Design and Parameter Selection Using a Feedback Control Model. | 2019 |  |
| Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience | 2021 |  |
| High-performance brain-to-text communication via handwriting | 2021 |  |
| Home Use of a Percutaneous Wireless Intracortical Brain-Computer Interface by Individuals With Tetraplegia | 2021 |  |
| The Discriminative Kalman Filter for Bayesian Filtering with Nonlinear and Nongaussian Observation Models | 2020 |  |
| Speech-related dorsal motor cortex activity does not interfere with iB | 2021 |  |
| Speech-related dorsal motor cortex activity does not interfere with iBCI cursor control | 2021 |  |
| Generalizable cursor click decoding using grasp-related neural transients | 2021 |  |
| Effects of Peripheral Haptic Feedback on Intracortical Brain-Computer Interface Control and Associated Sensory Responses in Motor Cortex | 2021 |  |
| Spelling interface using intracortical signals in a completely locked-in patient enabled via auditory neurofeedback training | 2022 |  |
| Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria | 2021 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis | 2022 |  |
| Long-term unsupervised recalibration of cursor BCIs | 2023 |  |
| Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication | 2023 |  |

## implanted-communication-bci-home-use

- Table: [`implanted-communication-bci-home-use.csv`](implanted-communication-bci-home-use.csv) (6075 slot-filled, 382 pattern match, usual design in 181, 6 read in full)
- Inclusion rule: Same population as M13/wireless-implanted-speech-bci (implanted neural sensors, speech or communication); the design compared is where and by whom the system is operated: hospital or laboratory sessions (epilepsy monitoring, bedside, laboratory), sessions at the participant's home, and use without investigators present (independent use). Boundary: full-text pattern counts with the reference list removed, so related-work mentions count (upper bounds); a study counts under every setting it names; versions counted once.
- Used in: [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../../reviews/fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/)

## intracranial-synthesis-participant-and-implant

- Table: [`intracranial-synthesis-participant-and-implant.csv`](intracranial-synthesis-participant-and-implant.csv) (6075 slot-filled, 180 pattern match, usual design in 8, 3 read in full)
- Inclusion rule: Studies that reconstruct speech acoustics from intracranial recordings made during produced, attempted or imagined speech (the published intracranial-synthesis population pattern of M08/intracranial-synthesis-waveform-generation), classified by who was recorded and with what implant: acute clinical monitoring (epilepsy) or intraoperative recordings in people with intact speech, versus a chronic research implant in a person with impaired speech (ALS, brainstem stroke, locked-in, anarthria, dysarthria). Boundary: full-text pattern counts with the reference list removed, so related-work mentions count (upper bounds); a study counts under every design it names; heard-speech reconstruction and text-only decoders are outside; versions once.
- Used in: [Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS](../../reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with/)

## lipreading-compute-cost-reporting

- Table: [`lipreading-compute-cost-reporting.csv`](lipreading-compute-cost-reporting.csv) (6075 slot-filled, 238 pattern match, usual design in 3, 5 read in full)
- Inclusion rule: Lip-reading decoders of the shared population classified by what their full text reports about inference cost: FLOPs or multiply-adds, parameter counts, latency or run time, and a timing measured on a named device (phone, embedded board, CPU). Boundary: pattern counts include mentions; the prior and concurrent device-timing hits were read and only measurements of a lip-reading model count.
- Used in: [Deformation Flow Based Two-Stream Network for Lip Reading](../../reviews/deformation-flow-based-two-stream-network-for-lip-reading/), [Towards Practical Lipreading with Distilled and Efficient Models](../../reviews/towards-practical-lipreading-with-distilled-and-efficient-models/)

## long-term-home-use

- Table: [`long-term-home-use.csv`](long-term-home-use.csv) (6075 slot-filled, 39 pattern match, usual design in 21, 3 read in full)
- Inclusion rule: Neural speech or communication BCIs evaluated in sustained use outside a single lab session: home use, independent or personal use, or follow-up of three months or more. Included: speech, command and handwriting BCIs used for communication. Excluded: offline re-analysis of archived data without new use; acoustic or optical silent-speech devices.
- Used in: [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../../reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/)

## multi-hour-wear-test-of-silent-speech-wearables

- Table: [`multi-hour-wear-test-of-silent-speech-wearables.csv`](multi-hour-wear-test-of-silent-speech-wearables.csv) (6075 slot-filled, 310 pattern match, usual design in 16, 3 read in full)
- Inclusion rule: Wearable or body-worn non-acoustic speech decoders (any signal) whose full text reports an on-body wear or operating duration of hours or more with signal quality or recognition tracked over that time. Boundary: dataset recording hours, battery-life estimates without on-body tracking, sensor bench endurance and brief recognition sessions count as hits of the pattern but not as wear tests; implants are excluded.
- Used in: [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../../reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/)

## neural-speech-decoding-speech-impaired-participants

- Table: [`neural-speech-decoding-speech-impaired-participants.csv`](neural-speech-decoding-speech-impaired-participants.csv) (6075 slot-filled, 309 pattern match, usual design in 30, 4 read in full)
- Inclusion rule: The target-time setting population, classified by who was recorded: people with intact speech (healthy volunteers, epilepsy or surgical patients) versus people with a speech impairment from neurological disease (ALS, locked-in syndrome, brainstem stroke, anarthria, dysarthria), and by recording (non-invasive EEG or MEG versus implanted). Boundary: a disease named only as motivation or related work does not count; reviews, theses repeating a published study, fNIRS or fMRI, overt-only and listening-only decoders and analyses without a decoder are excluded; versions and further reports of one experiment once. This setting is wider than the published imagined-speech population of the M12 table, which left out attempted speech from implanted recordings; attempted speech by people who cannot speak is the closest condition to the target's patients, so it is kept here and in the M12 counts.
- Used in: [Neural Speech Decoding for Amyotrophic Lateral Sclerosis](../../reviews/neural-speech-decoding-for-amyotrophic-lateral-sclerosis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG |  |  |
| Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts |  |  |
| SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning |  |  |
| Decoding Imagined Speech and Computer Control using Brain Waves |  |  |
| Continuous Silent Speech Recognition using EEG |  |  |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks |  |  |
| doi-10.1007-s10916-018-1137-9 |  |  |
| A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech |  |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| doi-10.1088-1741-2552-aa8235 |  |  |
| doi-10.1088-1741-2560-7-4-046006 |  |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram | 2016 |  |
| Electroencephalogram (EEG) Based Imagined Speech Decoding and Recognition | 2019 |  |
| doi-10.3389-fneng.2014.00014 |  |  |
| doi-10.3389-fnins.2011.00065 |  |  |
| doi-10.5220-0003769603700373 |  |  |
| Towards a Speaker Independent Speech-BCI Using Speaker Adaptation |  |  |
| Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals | 2019 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |
| Brain wave recognition of words | 1997 |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| ICA-Based Imagined Conceptual Words Classification on EEG Signals | 2017 |  |
| Determining the Optimal Number of MEG Trials: A Machine Learning and | 2019 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Decoding covert speech for intuitive control of brain-computer | 2019 |  |

## online-imagined-speech-eeg

- Table: [`online-imagined-speech-eeg.csv`](online-imagined-speech-eeg.csv) (6075 slot-filled, 167 pattern match, usual design in 112, 3 read in full)
- Inclusion rule: Studies that classify imagined, covert or inner speech from scalp EEG (same population as the M06 imagined-speech EEG table); the design compared is whether decoding is run online with feedback (real-time, closed-loop) and its accuracy reported, or offline on recorded trials. Boundary: a mention of real-time use as future work or in related work is a pattern match only, not an online study; reviews excluded as deciding priors; versions count once.
- Used in: [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../../reviews/eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/), [Lightweight Diffusion-based Framework for Online Imagined Speech Decoding in Aphasia](../../reviews/lightweight-diffusion-based-framework-for-online-imagined-speech-decoding-in-aphasia/), [Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System](../../reviews/toward-practical-bci-a-real-time-wireless-imagined-speech-eeg-decoding-system/)

## real-time-neural-speech-decoding

- Table: [`real-time-neural-speech-decoding.csv`](real-time-neural-speech-decoding.csv) (6075 slot-filled, 248 pattern match, usual design in 2, 5 read in full)
- Inclusion rule: Brain-signal studies (ECoG, sEEG, intracortical, scalp EEG, MEG, fNIRS) whose ledger text names a speech unit and real-time, online or closed-loop operation. Included: a decoder of speech content (speech units, words, sentences, formants, or speech-articulation imagery used as a control signal) that ran online during the experiment, whether the speech was heard, produced, attempted or imagined. Excluded: offline-only decoders, studies without a speech decoder, reviews, attention or P300 selection, non-speech BCIs, simulations, non-brain signals. Versions and further reports of one experiment merged. prior = first public before 2017-07; [concurrent] 2017-07 to 2018-07 (target accepted manuscript online 2018-01); later after 2018-07.
- Used in: [Real-time classification of auditory sentences using evoked cortical activity in humans](../../reviews/real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| A Wireless Brain-Machine Interface for Real-Time Speech Synthesis | 2009 |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |

## runtime-of-3d-tongue-display-from-measured-data

- Table: [`runtime-of-3d-tongue-display-from-measured-data.csv`](runtime-of-3d-tongue-display-from-measured-data.csv) (7345 slot-filled, 145 pattern match, usual design in 3, 3 read in full)
- Inclusion rule: Include systems that animate a 3D tongue shape (model, mesh or surface) frame by frame from direct measurements of the tongue during speech (ultrasound, EMA, optopalatography, tagged MRI), any signal. Boundary: exclude 3D tongues driven by acoustics, text, face motion or muscle commands, static 3D anatomy or static reconstructions of sustained sounds, 2D-only displays, face-only talking heads, perception (listener) studies of an animation, decoders and reviews; count versions once by title and one system once across papers. Rule tightened in triage (2026-12-01) to apply the population rules; the earlier wording included reconstructions and did not exclude perception studies.
- Used in: [Contour-based 3D tongue motion visualization using ultrasound image sequences](../../reviews/contour-based-3d-tongue-motion-visualization-using-ultrasound-image-sequences/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Progress in Animation of an EMA-Controlled Tongue Model for Acoustic-Visual Speech Synthesis |  |  |
| Speech animation using electromagnetic articulography as motion capture data |  |  |
| Contour-based 3D tongue motion visualization using ultrasound image sequences |  |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models |  |  |
| Automatic animation of an articulatory tongue model from ultrasound images of the vocal tract | 2018 |  |
| Automatic animation of an articulatory tongue model from ultrasound images using Gaussian mixture regression | 2014 |  |
| A real-time framework for visual feedback of articulatory data using statistical shape models | 2016 |  |
| Opti-speech: a real-time, 3d visual feedback system for speech training | 2014 |  |
| From experiments to articulatory motion—A three dimensional talking head model | 2009 |  |
| From experiments to articulatory motion — A three dimensional talking head model | 2009 |  |
| Speech animation using EMA as motion capture data | 2013 |  |
| Optopalatograph: real-time feedback of tongue movement in 3D | 1998 |  |
| 3d tongue motion visualization based on ultrasound image sequences | 2014 |  |

## streaming-lip-reading-decoding

- Table: [`streaming-lip-reading-decoding.csv`](streaming-lip-reading-decoding.csv) (6075 slot-filled, 25 pattern match, usual design in 5, 5 read in full)
- Inclusion rule: Decoders that transcribe or recognise speech from lip, face or articulator video (alone or with audio) and claim online, streaming, simultaneous or real-time operation, classified by whether the full text reports a measured latency, algorithmic delay or real-time factor and an online-scored error rate. Boundary: human-perception studies, speech enhancement or separation, talking-head synthesis and phonetic analyses are excluded on reading of the ledger text; reference-list mentions do not count; versions count once; Cai et al. 2011 (isca-cai11-lightssi) and a 2017 real-time lip vowel recogniser (doi-10.1109-access.2017.2649838) are added from the whole-wiki recall check.
- Used in: [Deep Lip Reading: a comparison of models and an online application](../../reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application/)

## use-time-adaptation-cost

- Table: [`use-time-adaptation-cost.csv`](use-time-adaptation-cost.csv) (6075 slot-filled, 64 pattern match, usual design in 22, 2 read in full)
- Inclusion rule: Speech-related or neural-signal decoders (any modality) whose text ties test-time or online adaptation, or inference, to latency, runtime, memory, compute, power or wearability. Boundary: training-only cost is excluded; privacy or edge-suitability claims without a measurement count as pattern matches only; versions count once.
- Used in: [NeuroTTT: Bridging Pretrain–Downstream Task Misalignment in EEG Foundation Models via Test-Time Training](../../reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim/)

## wearable-speech-sensor-on-device-inference

- Table: [`wearable-speech-sensor-on-device-inference.csv`](wearable-speech-sensor-on-device-inference.csv) (6075 slot-filled, 30 pattern match, usual design in 24, 5 read in full)
- Inclusion rule: Non-acoustic silent-speech or speech-recognition wearables (EMG, strain, accelerometer, ultrasound, EEG) whose decoder runs on an embedded processor or microcontroller on or near the body, rather than on a PC, phone or cloud; design compared: whether inference latency, energy per inference and total system power are measured. Boundary: neural implants with external rack processing, acoustic-only keyword spotting and PC-tethered real-time demos are excluded when read; versions once.
- Used in: [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../../reviews/knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/), [SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition](../../reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition/), [Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition](../../reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition/)

## wireless-implanted-speech-bci

- Table: [`wireless-implanted-speech-bci.csv`](wireless-implanted-speech-bci.csv) (6075 slot-filled, 382 pattern match, usual design in 216, 3 read in full)
- Inclusion rule: Speech or communication studies that record from implanted neural sensors (intracortical, ECoG, sEEG, depth) in humans or animals, classified by how the signal leaves the body: percutaneous connector or pedestal, wireless telemetry (including a transmitter mounted on a percutaneous pedestal), or a fully implanted system with no skin-penetrating hardware. Boundary: reviews and related-work mentions inflate the full-text counts (upper bounds); wearable EMG/EEG wireless devices are outside the population (ledger modality filter).
- Used in: [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../../reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis/), [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../../reviews/fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/)

## word-lipreading-encoder-compute-reporting

- Table: [`word-lipreading-encoder-compute-reporting.csv`](word-lipreading-encoder-compute-reporting.csv) (6075 slot-filled, 249 pattern match, usual design in 45, 3 read in full)
- Inclusion rule: Word-level lip-reading decoders (visual-only or audio-visual) reporting top-1 accuracy on English LRW or on Mandarin LRW-1000 (CAS-VSR-W1K), merged by real title, plus every decoder the target cites; candidates are the records whose title or component text names LRW, lip reading in the wild, LRW-1000 or CAS-VSR-W1K, the main-text LRW matches of the earlier word-level population, and the target reference list. Boundary: sentence-level systems that use LRW only for pre-training, keyword spotting, synthesis, enhancement, forgery detection, other-language corpora, datasets without a decoder and surveys are excluded; works with no source text are decided on the citing paper's description. Classified by what the main text reports about inference cost: FLOPs or multiply-adds, parameter counts, and latency or run time. Boundary: keyword matches include mentions; a FLOPs figure counts once per study whether it covers the encoder or the whole model.
- Used in: [SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer](../../reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries |  |  |
| Lip Reading in the Wild |  |  |
| Lip Reading Sentences in the Wild |  |  |
| Deep word embeddings for visual speech recognition |  |  |
| End-to-End Audiovisual Speech Recognition |  |  |
| Lip Reading Using Convolutional Auto Encoders as Feature Extractor |  |  |
| 3D Feature Pyramid Attention Module for Robust Visual Speech Recognition |  |  |
| LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild |  |  |
| Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs |  |  |
| An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition |  |  |
| Spatio-Temporal Fusion based Convolutional Sequence Learning for Lip Reading |  |  |
| Lip Reading with Hahn Convolutional Neural Networks |  |  |
| On the Importance of Video Action Recognition for Visual Lipreading |  |  |
| Learning from Videos with Deep Convolutional LSTM Networks |  |  |
| Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading |  |  |
| MobiVSR: A Visual Speech Recognition Solution for Mobile Devices |  |  |
| Multi-Grained Spatio-temporal Modeling for Lip-reading |  |  |
| Towards Pose-invariant Lip-Reading |  |  |
| Discriminative Multi-modality Speech Recognition |  |  |
| Lipreading using Temporal Convolutional Networks |  |  |
| Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition |  |  |
| Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading |  |  |
| Deformation Flow Based Two-Stream Network for Lip Reading |  |  |
| Mutual Information Maximization for Effective Lip Reading |  |  |
| Synchronous Bidirectional Learning for Multilingual Lip Reading |  |  |
| SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading |  |  |
| Towards Practical Lipreading with Distilled and Efficient Models |  |  |
| Lip-reading with Densely Connected Temporal Convolutional Networks |  |  |
| Learn an Effective Lip Reading Model without Pains |  |  |
| LiRA: Learning Visual Speech Representations from Audio through Self-supervision |  |  |
| Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading |  |  |
| Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions |  |  |
| Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading |  |  |
| Speaker-adaptive Lip Reading with User-dependent Padding |  |  |
| Learning the Relative Dynamic Features for Word-Level Lipreading |  |  |
| Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition |  |  |
| Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading |  |  |
| Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models |  |  |
| Training Strategies for Improved Lip-reading |  |  |
| Audio-Visual Efficient Conformer for Robust Speech Recognition |  |  |
| Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading |  |  |
| Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices |  |  |
| Another Point of View on Visual Speech Recognition |  |  |
| Research on Robust Audio-Visual Speech Recognition Algorithms |  |  |
| Improving Speech Recognition Performance in Noisy Environments by Enhancing Lip Reading Accuracy |  |  |
| Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition |  |  |
| Multi-Temporal Lip-Audio Memory for Visual Speech Recognition |  |  |
| SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization |  |  |
| Text Extraction and Translation Through Lip Reading using Deep Learning |  |  |
| SlowFast-TCN: A Deep Learning Approach for Visual Speech Recognition |  |  |
| Tailored Design of Audio-Visual Speech Recognition Models using Branchformers |  |  |
| Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition |  |  |
| DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module |  |  |
| RAL: Redundancy-Aware Lipreading Model Based on Differential Learning with Symmetric Views |  |  |
| Uncovering the Visual Contribution in Audio-Visual Speech Recognition |  |  |
| LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks |  |  |
| MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling |  |  |
| A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model |  |  |
| Lightweight Operations for Visual Speech Recognition |  |  |
| TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading |  |  |
| Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction |  |  |
| InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition |  |  |
| Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource |  |  |
| End-to-End Audio-Visual Learning for Cochlear Implant Sound Coding Simulations in Noisy Environments |  |  |
| Designing Practical Models for Isolated Word Visual Speech Recognition |  |  |
| SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations |  |  |
| NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition |  |  |
| The First Character-Level Visual Speech Recognition for Bangla: Task, Protocol and Results |  |  |
| DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss |  |  |
| CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading |  |  |
| Head-Pose-Aware Visual Speech Recognition with FiLM Modulation |  |  |
| Assessing True Generalisability of Audio-Visual Speech Recognisers |  |  |
| TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading |  |  |
| Combining Residual Networks with LSTMs for Lipreading |  |  |
| Learning to lip read words by watching videos (Chung and Zisserman, CVIU 2018) |  |  |
| Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features |  |  |
| Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion |  |  |
| Lip reading in profile (Chung and Zisserman, BMVC 2017), cited [27] |  |  |
| How to use time information effectively? Combining with time shift module for lipreading (Hao et al., ICASSP 2021), cited [29] |  |  |
| The collaboration of 3D convolutions and CRO-TSM in lipreading (Xiang et al., ICASSP 2024), cited [31] |  |  |
| LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition |  |  |
| Accurate and resource-efficient lipreading with EfficientNetV2 and Transformers (Koumparoulis and Potamianos, ICASSP 2022) |  |  |
| A lip reading method based on 3D convolutional vision transformer (Wang, Pu and Chen, IEEE Access 2022) |  |  |
| Lipreading model based on whole-part collaborative learning (Tian et al., ICASSP 2022) |  |  |
| CroMM-VSR: Cross-modal memory augmented visual speech recognition (Kim et al., IEEE TMM 2021) |  |  |
