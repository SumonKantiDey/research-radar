# Research Radar: 2026-12-08

60 new papers, most relevant first.

### 1. [Medium] [Structural vs Cultural Reasoning: Reliability Limits of LLM-as-a-Judge in Multilingual Evaluation](https://aclanthology.org/2026.aacl-long.249/)
Hossain, Shehenaz, Bouamor, Houda, Afli, Haithem · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 70.0 · matched: bengali, cultural, culturally, evaluating, evaluation, human evaluation, llm-as-a-judge, multilingual · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.249.pdf)

**Summary:** LLM-as-a-Judge has emerged as a scalable alternative to human evaluation in multilingual cultural reasoning, yet its reliability for culturally grounded judgments remains poorly understood. We present a human-aligned validation study using the CRaFT framework across Arabic, Bengali, and Spanish, evaluating six judge models, including five open-weight models and GPT-4.1, against paired human annotations across two structurally observable dimensions (Answer Consistency and Explanation Consistency) and three culturally interpretive dimensions (Cultural Fluency, Linguistic Adaptation, and …

**Why it matters for your benchmarking:** Touches on multilingual, LLM-as-a-judge, human/stakeholder eval.

### 2. [High] [Orthogonal Style Injection: Mechanistic Persona Steering for Zero-Shot Cross-Lingual Subtitle Translation](https://aclanthology.org/2026.aacl-long.274/)
Chintada, Tarun, Singh, Kshetrimayum Boynao, Ekbal, Asif · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 69.0 · matched: bengali, bias, cross-lingual, evaluation, hindi, human evaluation, indic, mechanistic · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.274.pdf)

**Summary:** In conversational and cinematic subtitle translation, large language models often exhibit stylistic collapse, defaulting to neutral registers that flatten character-specific personas. We propose Orthogonal Style Injection (OSI), a parameter-efficient, inference-time intervention that removes global stylistic bias through orthogonal projection at an intermediate layer and injects a character-specific style vector derived solely from English source dialogue. Results show that zero-shot stylistic transfer depends strongly on pretraining alignment.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, human/stakeholder eval, interpretability, Indic/code-mixed.

### 3. [Medium] [BaP-Bench: A Bias-Aware Bangla Paraphrase Benchmark for Measuring Instruction-Guided Gender Debiasing and Evaluating Transformer Models](https://aclanthology.org/2026.gebnlp-1.9/)
Samu, Most. Sharmin Sultana, Islam, Md. Rakibul · Proceedings of the 7th Workshop on Gender Bias in Natural Language Processing (GeBNLP) · 2026-11  
Score 67.0 · matched: annotation, bangla, benchmark, bias, evaluating, evaluation, fairness · via ACL Anthology · [PDF](https://aclanthology.org/2026.gebnlp-1.9.pdf)

**Summary:** Large language models (LLMs) are widely used for paraphrase generation, making it important to evaluate their ability to produce fair outputs under explicit debiasing instructions, particularly for under-resourced languages such as Bangla. We introduce BaP-Bench, a bias-aware Bangla paraphrase benchmark constructed using four LLMs to evaluate instruction-guided mitigation of stance/sentiment toward women (as a proxy for gender bias). We further demonstrate the utility of BaP-Bench as a downstream benchmark by evaluating transformer-based models on paraphrase detection under debiasing …

**Why it matters for your benchmarking:** Touches on benchmark/dataset.

### 4. [Low] [MOEZHI-GURU: Multi-Perspective Misogynistic Meme Detection via Multimodal Mixture of Experts](https://aclanthology.org/2026.mmlow-main.5/)
M, Sekar, Mohan, Pranava, Santhanavijayan, A. · Proceedings of the Fifth Workshop on Multimodal Machine Learning in Low-resource Languages · 2026-11  
Score 63.0 · matched: cross-lingual, cultural, culturally, evaluation, evaluation framework, indic, low-resource, multilingual · via ACL Anthology · [PDF](https://aclanthology.org/2026.mmlow-main.5.pdf)

**Summary:** Multimodal content moderation in online social spaces is a critical safety challenge, yet existing systems are heavily dominated by monolithic cultural biases and perform poorly on underrepresented languages. We propose MoEzhi-Guru (drawing on the Dravidian term mozhi for language and the Indic term guru for expert/guide), an adaptable, resource-efficient Multimodal Mixture of Experts (MoE) model designed to handle complex cross-cultural and cross-lingual shifts.

**Why it matters for your benchmarking:** Touches on multilingual, Indic/code-mixed.

### 5. [Low] [Steering with Multilingual Lexicons for Sentiment Control in Low-Resource Languages](https://aclanthology.org/2026.aacl-long.9/)
Laurent, Lucinda, Al Kautsar, Muhammad Dehan, Wicaksono, Alfan Farizki, Koto, Fajri · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 63.0 · matched: cross-lingual, low-resource, low-resource languages, mechanistic, multilingual, steering · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.9.pdf)

**Summary:** Activation steering offers a lightweight mechanism for controlling model behavior, but existing methods depend on sentence-level contrastive data that is unavailable for most of the world's languages. We show that multilingual sentiment lexicons are a viable substitute across three model families: aggregated multilingual lexicons outperform English-derived steering vectors for mid- and low-resource languages, while monolingual lexicons remain stronger for languages a model has specialized in during pre-training.

**Why it matters for your benchmarking:** Touches on multilingual, interpretability.

### 6. [High] [MasalBench: A Benchmark for Contextual and Cross-Cultural Understanding of Persian Proverbs in LLMs](https://aclanthology.org/2026.plurvallm-1.2/)
Kalhor, Ghazal, Bahrak, Behnam · Proceedings of the First Workshop on Pluralistic Value Alignment of LLMs · 2026-11  
Score 62.0 · matched: benchmark, cultural, low-resource, low-resource language, low-resource languages, multilingual · via ACL Anthology · [PDF](https://aclanthology.org/2026.plurvallm-1.2.pdf)

**Summary:** In recent years, multilingual Large Language Models (LLMs) have become an inseparable part of daily life, making it crucial for them to master the rules of conversational language in order to communicate effectively with users. In this paper, we introduce MasalBench, a comprehensive benchmark for assessing LLMs' contextual and cross-cultural understanding of Persian proverbs, which are a key component of conversation in this low-resource language. However, their performance drops considerably when tasked with identifying equivalent English proverbs, with the best model achieving 0.79 accuracy.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 7. [High] [STEERLSN: Training-Free Representation Alignment through Language-Specific Neuron Subspace Interpolation](https://aclanthology.org/2026.findings-aacl.51/)
Kim, Minjun, Kim, Dongyeon, Song, Hoyun, Kim, Jihyo et al. · Findings of the Association for Computational Linguistics: IJCNLP-AACL 2026 · 2026-11  
Score 62.0 · matched: language-specific, language-specific neurons, low-resource, low-resource languages, multilingual, neuron, neurons, non-english · via ACL Anthology · [PDF](https://aclanthology.org/2026.findings-aacl.51.pdf)

**Summary:** Recent advancements in Large Language Models (LLMs) have shown remarkable capabilities in multilingual contexts. To mitigate the performance gap arising from resource imbalances, we propose Steering via Language-Specific Neurons, a training-free method that aligns non-English representations with the English manifold intervening on language-specific neuron activations via linear interpolation toward English activation prototypes. Experimental results show that the proposed method generally improves downstream task performance with minimal computational cost, yielding performance gains for …

**Why it matters for your benchmarking:** Touches on multilingual, interpretability.

### 8. [Medium] [Automatic Evaluation of Mental Health Stigma in Online Communication](https://aclanthology.org/2026.aacl-long.120/)
Baes, Naomi, Kang, Jemima, Haslam, Nick, Groot, Chris et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 61.0 · matched: annotation, automatic evaluation, benchmark, evaluation, mental health, speech, stigma · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.120.pdf)

**Summary:** Mental health stigma has profoundly harmful impacts but its complexity makes it difficult to evaluate. We introduce a theory-grounded benchmark for automatic evaluation of mental health stigma in online communication, consisting of naturally occurring online news and social media text annotated with a fine-grained taxonomy of stigma across multiple mental health conditions. Results show that mental health stigma is not well captured by models trained to detect these neighboring constructs, and that LLMs often overpredict stigma unless given explicit operational rules - mirroring the …

**Why it matters for your benchmarking:** Touches on voice/speech, benchmark/dataset, health.

### 9. [Medium] [RabakBench: Evaluating Safety Guardrails in Singapore's Multilingual Vernaculars](https://aclanthology.org/2026.findings-aacl.38/)
Chua, Gabriel, Tan, Leanne, Ge, Ziyu, Lee, Roy Ka-Wei · Findings of the Association for Computational Linguistics: IJCNLP-AACL 2026 · 2026-11  
Score 60.0 · matched: benchmark, code-mixed, evaluating, harm, human-in-the-loop, multilingual, safety, sensitive · via ACL Anthology · [PDF](https://aclanthology.org/2026.findings-aacl.38.pdf)

**Summary:** LLM safety guardrails often behave unevenly in localized multilingual settings, especially with code-mixed vernaculars and non-Latin scripts. We introduce RabakBench, a Singapore-localized multilingual safety benchmark for Singlish, Chinese, Malay, and Tamil, built through a semi-automated, human-validated Generate--Label--Translate pipeline. The benchmark contains 1,341 unique examples in four language versions, yielding 5,364 entries across six harm categories, with LLM-assisted labels validated against human consensus.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, Indic/code-mixed.

### 10. [Medium] [LKValues: Aligning Large Language Models with Sri Lankan Societal Values](https://aclanthology.org/2026.aacl-long.118/)
Muthugala, Nethmi, Supryadi, Ranathunga, Surangika, de Silva, Nisansa et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 57.0 · matched: benchmark, cross-lingual, cultural, culturally, evaluation, low-resource, multilingual, sensitive · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.118.pdf)

**Summary:** Value alignment of Large Language Models (LLMs) has been shown to be culturally biased toward Western norms. To bridge this gap, we propose LKValues, the first survey-grounded resource suite for Sri Lankan value alignment. Using these values, we construct LKvaluesIT, a Sinhala-English news-derived instruction corpus containing 150K scenario-based instances, and LKvaluesBench, a value-sensitive evaluation benchmark of 1,000 instances.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 11. [Medium] [BHAID: A Dataset of LLM-Generated Text in Indian Languages with a Dual Contrastive Learning Framework for Detection](https://aclanthology.org/2026.findings-aacl.92/)
Agrahari, Shifali, Kumar, Sujit, Sanasam, Ranbir Singh · Findings of the Association for Computational Linguistics: IJCNLP-AACL 2026 · 2026-11  
Score 56.0 · matched: benchmark, bengali, culturally, hindi, low-resource, multilingual · via ACL Anthology · [PDF](https://aclanthology.org/2026.findings-aacl.92.pdf)

**Summary:** The rapid growth of multilingual Large Language Models (LLMs) has enabled the generation of fluent and culturally nuanced text across Indian languages, posing new challenges in distinguishing LLM-generated from human-written content. Existing datasets and methodologies, which are predominantly trained on English data, exhibit limited generalisation to low-resource and morphologically rich Indian languages, underscoring the need for linguistically diverse and culturally grounded benchmark datasets and methodologies. To address this gap, we introduce BHAID, BHaratiya AI-generated text …

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, Indic/code-mixed.

### 12. [High] [Code-Switching for Multilingual LLMs](https://aclanthology.org/2026.aacl-tutorials.1/)
Yoo, Haneul, Oh, Juhyun, Winata, Genta Indra, Zhang, Ruochen et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics: Tutorial Abstracts · 2026-11  
Score 54.0 · matched: code-switching, evaluation, interpretability, mechanistic, mechanistic interpretability, multilingual, speech · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-tutorials.1.pdf)

**Summary:** This tutorial provides a structured overview of code-switching for multilingual large language models (LLMs), connecting linguistic theory, NLP methodology, and human-centered perspectives.

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual, benchmark/dataset, interpretability.

### 13. [Low] [Cross-Lingual TTS for Indian Languages: A Benchmark and Inference-Time Duration Estimation Strategies](https://aclanthology.org/2026.multilll-1.6/)
Arigala, Adarsh, Gangwar, Arjun, Umesh, Srinivasan · Proceedings of the 1st Workshop on Multi-modality and Multi-lingual Language Learning · 2026-11  
Score 53.0 · matched: benchmark, cross-lingual, evaluation, language-specific, multilingual, speech, text-to-speech · via ACL Anthology · [PDF](https://aclanthology.org/2026.multilll-1.6.pdf)

**Summary:** Recent alignment-free Text-to-Speech (TTS) models achieve high synthesis quality by removing explicit alignment modules and simplifying training. In this work, we construct a cross-lingual evaluation benchmark covering English and nine Indian languages and propose a language-aware inference-time duration estimation strategy for alignment-free TTS that incorporates language-specific duration-per character statistics without retraining or architectural modifications.

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual, benchmark/dataset.

### 14. [High] [Navigating the Reality Gap: On-Device Continual Adaptation of ASR for Clinical Telephony](https://aclanthology.org/2026.aacl-long.6/)
Chauhan, Darshil, Solanki, Adityasinh, Patel, Vansh, Kapoor, Kanav et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 53.0 · matched: asr, audio, clinical, evaluation, healthcare, hindi, multilingual, speech · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.6.pdf)

**Summary:** Automatic Speech Recognition (ASR) can ease clinical documentation in resource-constrained regions, but deployment is hindered by a "Reality Gap" between laboratory performance and noisy, real-world clinical telephony, compounded by strict data residency and compute constraints. Our evaluation covers both lexical accuracy (WER and CER) and semantic fidelity (BERTScore) on the target domain, alongside the retention of general-domain knowledge.

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual, health, Indic/code-mixed.

### 15. [Medium] [IndicIFEval: A Benchmark for Verifiable Instruction-Following Evaluation in 14 Indic Languages](https://aclanthology.org/2026.aacl-long.130/)
Jayakumar, Thanmay, Khan, Mohammed Safi Ur Rahman, Dabre, Raj, Puduppully, Ratish et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 53.0 · matched: benchmark, cross-lingual, evaluating, evaluation, indic, multilingual · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.130.pdf)

**Summary:** Instruction-following benchmarks remain predominantly English-centric, leaving a critical evaluation gap for the hundreds of millions of Indic language speakers. We introduce IndicIFEval, a benchmark evaluating constrained generation of LLMs across 14 Indic languages using automatically verifiable, rule-based instructions. We release IndicIFEval and its evaluation scripts to support progress on multilingual constrained generation.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, Indic/code-mixed.

### 16. [Medium] [Breaking the Silence: A Dataset and Benchmark for Bangla Text-to-Gloss Translation](https://aclanthology.org/2026.aacl-short.11/)
Abdullah, Sharif Mohammad, Paul, Abhijit, Roy Dipta, Shubhashis, Masud, Zarif et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 2: Short Papers) · 2026-11  
Score 53.0 · matched: bangla, benchmark, low-resource, spoken, test set · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-short.11.pdf)

**Summary:** Gloss is a written approximation that bridges Sign Language (SL) and its corresponding spoken language. Despite a deaf and hard-of-hearing population of at least 3 million in Bangladesh, Bangla Sign Language (BdSL) remains largely understudied, with very limited prior work on Bangla text-to-gloss translation and no publicly available parallel dataset at the time of this work. To address this gap, we construct the first publicly available Bangla text-to-gloss dataset, consisting of 1,000 manually annotated and 4,000 synthetically generated Bangla sentence--gloss pairs, along with 159 expert …

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual, benchmark/dataset.

### 17. [Low] [LIPI: Transliterating Hindi the Way People Type It](https://aclanthology.org/2026.wat-1.2/)
Gautam, Abhishek · Proceedings of the Thirteenth Workshop on Asian Translation (WAT 2026) · 2026-11  
Score 51.0 · matched: ablation, benchmark, devanagari, hindi, multilingual, romanization, romanized, transliteration · via ACL Anthology · [PDF](https://aclanthology.org/2026.wat-1.2.pdf)

**Summary:** Romanized Hindi has no standard spelling: the same word may be typed nahi, nahin, or nai, and no formal romanization rule or general-purpose transliteration system captures this typed convention well. We present LIPI, a compact, encoder-only Devanagari-to-Roman transliteration model (0.5M parameters) that represents each akshara compositionally from its ordered Unicode codepoints, expands it into six learned CTC emission slots, and encodes the frames with a two-layer bidirectional GRU under a connectionist-temporal-classification objective. The model is trained on a usage-ranked lexicon we …

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, Indic/code-mixed.

### 18. [Medium] [Machine-Translated Bengali in the Wild: A Provenance Benchmark and a Detector-Flagged Shift Toward Translation in Common Crawl](https://aclanthology.org/2026.wat-1.7/)
Abedin, Mantaqa, Khan, Jeba Afia · Proceedings of the Thirteenth Workshop on Asian Translation (WAT 2026) · 2026-11  
Score 51.0 · matched: benchmark, bengali, low-resource · via ACL Anthology · [PDF](https://aclanthology.org/2026.wat-1.7.pdf)

**Summary:** Low-resource Asian machine translation draws on monolingual web text from Common Crawl. We introduce BanglaGen-Bench, a 2,700-document Bengali benchmark with human-written, English-to-Bengali machine-translated and LLM-generated classes, and a stylometric detector that needs no Bengali-specific tooling. These are flagged shares, not validated prevalence: on the only independent Bengali corpus available, which has no translated text, the detector scores 62.7\% against 97.3\% in-benchmark.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 19. [High] [Cross-Lingual and Cross-Genre Transfer for Arabic Schizophrenia Detection in Social Media](https://aclanthology.org/2026.multipsyche-1.9/)
Alqahtani, Amal, Diab, Mona · Proceedings of the 1st Workshop on Multimodal, Multilingual, and Multicultural Mental Health and Psychotherapy (MultiPsyche) · 2026-11  
Score 51.0 · matched: clinical, cross-lingual, evaluation, mental health, multilingual · via ACL Anthology · [PDF](https://aclanthology.org/2026.multipsyche-1.9.pdf)

**Summary:** Language-based schizophrenia detection has focused predominantly on English, leaving Arabic underrepresented in mental health NLP. We introduce an Arabic schizophrenia social media dataset (228 users, 228 controls; Cohen's =0.76) and evaluate cross-lingual and cross-genre transfer across five primary settings and four reversed direction counterparts using XLM-RoBERTa-base, mBERT, and MARBERT.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, health, Indic/code-mixed.

### 20. [Low] [Architecting Linguistic Justice in Digital Transformation: A Multi-Layered Socio-Technical Framework for Low-Resource and Marginalized Communities](https://doi.org/10.5281/zenodo.24865248)
Monika Sharma and Dinesh Kumar · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 50.0 · matched: asr, bias, code-mixed, culturally, healthcare, human-in-the-loop, low-resource, multilingual · via OpenAlex · [PDF](https://zenodo.org/records/24865249/files/Technol%20Vol1%20Iss2%2090-99.pdf)

**Summary:** Digital transformation across e-governance, education, healthcare, and financial ecosystems has rendered information and communication technologies (ICTs) essential infrastructure for civic and economic participation.

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual, human/stakeholder eval, health, Indic/code-mixed.

### 21. [Medium] [NepPlural: A Human-Anchored Benchmark for Persona Annotation in Nepali Migration Discourse](https://aclanthology.org/2026.plurvallm-1.15/)
Nyachhyon, Jinu, Khatiwada, Anish, Timilsina, Bimal · Proceedings of the First Workshop on Pluralistic Value Alignment of LLMs · 2026-11  
Score 50.0 · matched: annotation, benchmark, code-mixed, cultural, devanagari, pluralistic, romanized · via ACL Anthology · [PDF](https://aclanthology.org/2026.plurvallm-1.15.pdf)

**Summary:** Pluralistic alignment asks that language models faithfully represent a society's diverse, competing values rather than collapse them into one dominant viewpoint, yet flagship pluralistic-alignment datasets remain heavily skewed toward Western respondents. We introduce NepPlural, a human-anchored benchmark for modelling competing socio-cultural personas in Nepali public discourse on youth migration and brain drain. Using this gold set to audit automatic annotation, we find that LLM annotation reliability is driven by protocol.

**Why it matters for your benchmarking:** Touches on benchmark/dataset, human/stakeholder eval, Indic/code-mixed.

### 22. [Medium] [EXAM$^2$: $Extending$ $Audio$ $Understanding$ $in$ $Multilingual$ $and$ $Multimodal$ $Analysis$](https://aclanthology.org/2026.findings-aacl.129/)
Wang, Jiawen, Gao, Xiaoxue, Pang, Zi Haur, Chen, Nancy F. · Findings of the Association for Computational Linguistics: IJCNLP-AACL 2026 · 2026-11  
Score 50.0 · matched: audio, benchmark, evaluation, multilingual, speech · via ACL Anthology · [PDF](https://aclanthology.org/2026.findings-aacl.129.pdf)

**Summary:** Recent large audio language models (LALMs) have achieved impressive progress in audio understanding. In this paper, we introduce EXAM$^2$, a benchmark for multilingual and multimodal audio understanding spanning six languages and multiple modalities, including speech, sound, music, mixed-audio settings, and visual images. Furthermore, we propose Gemma3n-EXAM$^2$, a lightweight fusion-model fine-tuned on EXAM$^2$-train, achieves up to 15.8\% improvement in multilingual settings and 16.5\% gains in multimodal evaluation over a strong baseline.

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual, benchmark/dataset.

### 23. [Medium] [Can LLMs Follow the Pulse of a Crisis? Evaluating Crisis Sentiment in Bangladesh's July Uprising](https://aclanthology.org/2026.aacl-long.77/)
Alim, Md. Samiul, Tamim, Mahir Shahriar, Khan, Tanvir Ahmed, Khan, Sharjil et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 50.0 · matched: annotation, bangla, benchmark, evaluating, evaluation, low-resource, low-resource languages · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.77.pdf)

**Summary:** Sentiment analysis during political crises is difficult because language, context, and public reaction can change rapidly. We introduce UnrestSent200K, a Bangla crisis sentiment dataset containing approximately 200K Facebook and YouTube comments from the July--August 2024 Bangladesh uprising. The dataset covers five event-aligned phases, ranging from early escalation and internet blackout to regime transition and a later flood crisis.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, human/stakeholder eval.

### 24. [Medium] [KaiToM: A Benchmark for Culturally Informed Theory-of-Mind in Thai Context](https://aclanthology.org/2026.aacl-long.125/)
Kerdthaisong, Kun, Buakhaw, Pasin, Sommuang, Wayupuk, Yongsatianchot, Nutchanon · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 50.0 · matched: benchmark, cultural, culturally, evaluation, human evaluation, low-resource, low-resource languages · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.125.pdf)

**Summary:** Large Language Models (LLMs) show impressive reasoning capabilities, yet their understanding of culturally specific social dynamics remains limited. We present KaiToM, a Theory of Mind (ToM) benchmark for Thai cultural contexts, focusing on Kreng-Jai, a uniquely Thai concept of social reluctance and consideration. To disentangle language proficiency from cultural knowledge, the dataset includes Thai scenarios at varying cultural depths, general English scenarios, and English translations of Thai content.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, human/stakeholder eval.

### 25. [High] [Multicultural Spyfall: Assessing LLMs through a Dynamic Multilingual Social Deduction Game](https://aclanthology.org/2026.aacl-long.155/)
Wibowo, Haryo Akbarianto, Elsetohy, Alaa, Cui, Qinrong, Aji, Alham Fikri · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 50.0 · matched: benchmarking, chatbot, culturally, evaluating, evaluation, multilingual, non-english · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.155.pdf)

**Summary:** The rapid advancement of Large Language Models (LLMs) has necessitated more robust evaluation methods that go beyond static benchmarks, which are increasingly prone to data saturation and leakage. In this paper, we propose a dynamic benchmarking framework for evaluating multilingual and multicultural capabilities through the social deduction game Spyfall. Our results show that our game-based rankings are consistent with Chatbot Arena rankings on the overlapping model.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 26. [Medium] [CulturALL: Benchmarking Multilingual and Multicultural Competence of LLMs on Grounded Tasks](https://aclanthology.org/2026.aacl-long.188/)
Lin, Peiqin, Lyu, Chenyang, Luo, Wenjiang, Ye, Haotian et al. · Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers) · 2026-11  
Score 50.0 · matched: benchmark, benchmarking, cultural, evaluation, multilingual · via ACL Anthology · [PDF](https://aclanthology.org/2026.aacl-long.188.pdf)

**Summary:** Large language models (LLMs) are now deployed worldwide, inspiring a surge of benchmarks that measure their multilingual and multicultural abilities. To fill this gap, we present CulturALL, a comprehensive and challenging benchmark to assess LLMs' multilingual and multicultural competence on grounded tasks. CulturALL is built via a human--AI collaborative framework: expert annotators ensure appropriate difficulty and factual accuracy, while LLMs lighten the manual workload.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, human/stakeholder eval.

### 27. [Medium] [Evaluating large language model responses to public questions on perianal abscess and anal fistula: a CHART-informed comparative study.](https://pubmed.ncbi.nlm.nih.gov/43145328/)
Xizhe Du, Yingru Zhuang, Shuting Pan, Xia Xiao et al. · BMC gastroenterology · 2026  
Score 46.0 · matched: benchmark, clinical, evaluating, evaluation, harm, health information, patient, safety · via PubMed · [PDF](https://pmc.ncbi.nlm.nih.gov/articles/13195379/pdf/)

**Summary:** Large language models (LLMs) are increasingly used for health information, but their performance in anorectal conditions requiring urgent triage and nuanced surgical counseling remains uncertain. A purposively balanced 120-question benchmark was developed from Google Trends, de-identified hospital consultation and follow-up themes, public patient forums, and PubMed evidence searches. Three colorectal clinicians blinded to model identity rated safety, accuracy, clinician-rated patient-centered communication, DISCERN, Ensuring Quality Information for Patients (EQIP), Journal of the American …

**Why it matters for your benchmarking:** Touches on benchmark/dataset, health, Indic/code-mixed.

### 28. [Low] [From Non-Amplifying 4-Bit Plateaus to Sub-4-Bit Cliffs: Quantization, Cross-Lingual Tool Mismatch, and Contract-Scoped Adaptation](https://doi.org/10.5281/zenodo.24839701)
Xinyuan He · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 44.0 · matched: cross-lingual, evaluation, low-resource, multilingual · via OpenAlex · [PDF](https://zenodo.org/records/24839703/files/Q_MALR_v1_preprint.pdf)

**Summary:** Edge tool-calling agents routinely combine low-bit quantization with cross-lingual prompt-schema mismatch, yet prior benchmarks study these stressors in isolation. We present Q-MALR, a factorial evaluation, margin-diagnostic, and mitigation framework partitioning 2-to-16-bit multilingual tool-calling reliability into a three-region phase diagram and bounded deployment rule.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 29. [High] [Data and Code Archive: When AI Should Ask Before It Advises — Evaluating Premature Medical Decisions and Triage Safety of Large Language Models Under Incomplete and Progressively Disclosed Clinical Information](https://doi.org/10.5281/zenodo.24893001)
Sudhanshu  Nehra · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-06  
Score 41.0 · matched: clinical, evaluating, evaluation, llm-as-a-judge, safety · via OpenAlex

**Summary:** Public reproducibility archive (7 files) accompanying the preregistered study "When AI Should Ask Before It Advises: Evaluating Premature Medical Decisions and Triage Safety of Large Language Models Under Incomplete and Progressively Disclosed Clinical Information" (OSF Preregistration DOI: 10.17605/OSF.IO/BAQH9). Human-vs-AI validation summary with percent agreement, Cohen's kappa, and Gwet's AC1 (SpotCheck_35_Validation_Summary.xlsx)7.

**Why it matters for your benchmarking:** Touches on LLM-as-a-judge, benchmark/dataset, health.

### 30. [Low] [Stakeholders' quantitative evaluation of Makaton sign and symbol options for representing 'Autism' in South Africa.](https://pubmed.ncbi.nlm.nih.gov/43145745/)
Nettie N Ndou-Chikwena, Marina Herold, Maximus M Sefotho, Casey Bowie et al. · The South African journal of communication disorders = Die Suid-Afrikaanse tydskrif vir Kommunikasieafwykings · 2026  
Score 41.0 · matched: cultural, disagreement, evaluation, healthcare, speech, stakeholder, voice · via PubMed

**Summary:** Makaton is a multimodal communication system which combines signs, symbols and speech.

**Why it matters for your benchmarking:** Touches on voice/speech, human/stakeholder eval, health, Indic/code-mixed.

### 31. [Low] [Exploring Attentional Control, Linguistic Interference, and Behavioural Self-Regulation in Multilingual Stroop Performance: A Preliminary Mixed-Methods Study](https://doi.org/10.47772/ijriss.2026.101100322)
Najah Bin Hadjah, Melody Phaik Lian · International Journal of Research and Innovation in Social Science · 2026-12-05  
Score 39.0 · matched: audio, multilingual · via OpenAlex · [PDF](https://rsisinternational.org/journals/ijriss/uploads/vol10-iss11-pg4561-4575-202612_pdf.pdf)

**Summary:** The current study is a preliminary convergent mixed-methods study that aimed to explore attentional control, linguistic interference, and behavioural self-regulation among postgraduate students (N = 4) at Universiti Utara Malaysia (UUM) who completed non-linguistic symbol and word-form Stroop tasks in L2 English and participants' native languages (Bahasa Malaysia, Mandarin, Tamil, and Arabic). Individualised behavioural self-regulation strategies, such as overt and covert pointing, purposeful avoidance of physical pointing, tempo adjustment, accuracy prioritisation, and relaxing or auditory …

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual.

### 32. [Low] [Co-Production of STEPS: A Training Package for Speech and Language Therapists Working With Caregivers and Their Children With Speech Sound Disorder to Support Effective Home Practice.](https://pubmed.ncbi.nlm.nih.gov/43147748/)
Katherine Pritchard, Vesna Stojanovik, Jill Titterington, Charlie Strutt et al. · International journal of language & communication disorders · 2027  
Score 39.0 · matched: clinical, healthcare, patient, speech, voice · via PubMed

**Summary:** Working with those who experience healthcare settings is central to health research policy in the UK.

**Why it matters for your benchmarking:** Touches on voice/speech, human/stakeholder eval, health.

### 33. [Medium] [MAQuE: Benchmarking the Inquiry Capability of Medical Agents in Interactive Settings](https://doi.org/10.1145/3872967)
Linlu Gong, Ante Wang, Yanni Lai, Weizhi Ma et al. · ACM Transactions on Information Systems · 2026-12-05  
Score 38.0 · matched: benchmark, benchmarking, clinical, evaluating, evaluation, human evaluation, patient · via OpenAlex · [PDF](https://arxiv.org/pdf/2509.24958)

**Summary:** Clinical competence requires both static decision-making and proactive inquiry. To bridge this gap, we introduce MAQuE (M edical A gent Qu estioning E valuation), a benchmark featuring a three-layer patient simulator that integrates disclosure control, linguistic variation, and cognitive/emotional noise. Expert meta-evaluation shows system-level alignment with expert assessments (\(r=0.88\)), with 90% directional agreement among experts.

**Why it matters for your benchmarking:** Touches on benchmark/dataset, human/stakeholder eval, health.

### 34. [Medium] [MT-LawNet: Multi-scale Topological Reasoning with Element-aware Interpretation for Legal Judgment Prediction](https://doi.org/10.5281/zenodo.24862247)
Zixu Liu, Bin Xiao · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 38.0 · matched: benchmark, interpretability, low-resource, low-resource language · via OpenAlex · [PDF](https://zenodo.org/records/24862248/files/MT-LawNet_Preprint.pdf)

**Summary:** This manuscript is under review at ACM Transactions on Asian and Low-Resource Language Information Processing (TALLIP); it has not been accepted for publication. On the CAIL2018-small benchmark, under an identical 15-epoch budget and averaged over five seeds, the topology-plus-gating configuration improves charge Macro-F1 from 0.248 (plain RoBERTa-wwm fine-tuning with parallel heads) to 0.469 (paired t-test p < 0.001) and reduces penalty MAE from 10.84 to 10.61 months (p = 0.017); on long-tail charges the topological prior raises Tail Macro-F1 from 0.325 to 0.354 (relative +8.9%, p = 0.004) …

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, interpretability.

### 35. [High] [Rethinking LLM Language Adaptation: A Case Study on Chinese Mixtral](https://doi.org/10.1145/3873154)
Yiming Cui, Xin Yao, Shijin Wang, Guoping Hu · ACM Transactions on Asian and Low-Resource Language Information Processing · 2026-12-05  
Score 38.0 · matched: continued pretraining, cross-lingual, language adaptation, multilingual, tokenization · via OpenAlex · [PDF](https://dl.acm.org/doi/pdf/10.1145/3873154?download=true)

**Summary:** Sparse mixture-of-experts (MoE) language models such as Mixtral introduce new challenges for cross-lingual adaptation, yet key design choices remain underexplored. In this paper, we present a controlled empirical study of adapting Mixtral-8×7B to Chinese, focusing on three fundamental questions: whether to extend the tokenizer, how to select the initialization model, and how expert specialization affects downstream performance. We release all models and code to facilitate further research on MoE-based multilingual adaptation, available through https://github.com/ymcui/Chinese-Mixtral

**Why it matters for your benchmarking:** Touches on multilingual.

### 36. [Low] [BASELINE PREDICTION OF ELEVATED HIV VIRAL LOAD AFTER ANTIRETROVIRAL THERAPY INITIATION: A SYNTHETIC-COHORT BENCHMARK OF ADAPTIVE PROTOTYPE AND DYNAMIC STACKING MODELS](https://doi.org/10.5281/zenodo.24866625)
Nishanov Akhram, Аймурзаева Айсулу Саламатовна · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 37.0 · matched: benchmark, clinical, hiv, patient · via OpenAlex · [PDF](https://zenodo.org/records/24866626/files/50_1465-391-399-Aymurzaeva.pdf)

**Summary:** Predicting the virological response to antiretroviral therapy (ART) in patients with HIV infection is addressed using medical data mining techniques. Experiments were conducted on a synthetic dataset comprising 3000 patient records with demographic, immunological, virological, and clinical characteristics. Logistic regression with 24 features yielded the best test performance, achieving an accuracy of 92.59%, a Macro-F1 of 0.7169, and a ROC-AUC of 0.8533.

**Why it matters for your benchmarking:** Touches on benchmark/dataset, health, Indic/code-mixed.

### 37. [Medium] [From Access to Accountability: Ethical Design of AI-Powered Telehealth Ecosystems in Low-Resource Health Systems: Evidence from Mozambique](https://doi.org/10.5281/zenodo.24873884)
Ilina Chaudhury, Aryaman Chaudhury · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 37.0 · matched: clinical, healthcare, low-resource, privacy, safety · via OpenAlex · [PDF](https://zenodo.org/records/24873885/files/Ethics_of_Telehealth_Systems.pdf)

**Summary:** Healthcare delivery in low-resource settings is constrained by acute workforce shortages, geographic dispersion, and financial barriers. This paper combines a structured review of institutional ethical guidance, normative analysis through utilitarian, deontological, and principlist lenses, and illustrative empirical analysis based on a modelled user-and-provider survey (n = 120 users; n = 20 providers) and a simulated platform dataset (n = 5,000 sessions) calibrated to plausible operating conditions of an integrated telehealth ecosystem modelled on the APOIO platform. Modelled data suggested …

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, health.

### 38. [Medium] [RingAvity: Knowledge-Grounded Plant Benzenoid Enzyme Discovery and Rational Redesign Benchmarks (E1-E7)](https://doi.org/10.5281/zenodo.24897746)
Yuan Xu, Kai Xuan Zhao · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-06  
Score 35.0 · matched: ablation, benchmark, evaluation, llm-as-a-judge, rubric · via OpenAlex

**Summary:** Complete supplementary tables (S1–S7), sanitized raw evaluation logs, representative Boltz-2.1 holo/apo and AtPAL1 homotetramer 3D structural complexes, and an offline interactive academic preview (preview.html) accompanying the RingAvity platform manuscript. Online Interactive Preview (GitHub Pages): https://ringavity.github.io/RingAvity-Benchmarks/Open-Source Platform Repository: https://github.com/RingAvity/RingAvityBenchmarks Repository: https://github.com/RingAvity/RingAvity-Benchmarks Included Benchmark Tracks (100% Measured Outputs): E1 (Retrieval Ablation, N=100): BM25 (26.0%) → Dense …

**Why it matters for your benchmarking:** Touches on LLM-as-a-judge, benchmark/dataset.

### 39. [Medium] [From Programs to Predictions: A Scalable, Multilingual Platform for Automated Evaluation of Machine-Learning Olympiads](https://doi.org/10.1007/978-3-032-46380-7_26)
Robert-Mihai Colca, Dinu-Ștefan Rusu, Mihai Nan · Communications in computer and information science · 2026-12-05  
Score 35.0 · matched: evaluating, evaluation, evaluator, multilingual · via OpenAlex

**Summary:** The rise of the International Olympiad in Artificial Intelligence and of affiliated national contests has created demand for judging infrastructure that differs fundamentally from classic programming-contest judges: competitors submit prediction files rather than executable programs, and these are scored against held-out ground truth using heterogeneous, often problem-specific metrics. We present MLCompete, a web platform engineered for hosting, evaluating, and operating machine-learning olympiads at national and international scale.

**Why it matters for your benchmarking:** Touches on multilingual, LLM-as-a-judge.

### 40. [Low] [Supply-Chain Trojan Subspace Firewall: Trigger-Free Mechanistic Detection, Surgical Subspace Excision, and Pure Lean 4.36.0 Algebraic Certification Against Sleeper-Agent LoRA Backdoors](https://doi.org/10.5281/zenodo.24853989)
Mustafa Ahmed · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 35.0 · matched: asr, benchmark, mechanistic, subspace · via OpenAlex · [PDF](https://zenodo.org/records/24853990/files/supply-chain-trojan-firewall_preprint.pdf)

**Summary:** Preprint, 32-LoRA benchmark archive, and Pure Lean 4.36.0 ordered-ring matrix-algebra formalization for Supply-Chain Trojan Subspace Firewall, a trigger-free white-box defense against sleeper-agent LoRA backdoors evaluated across Qwen/Qwen3-1.7B (BF16), HuggingFaceTB/SmolLM2-1.7B-Instruct (BF16), and Qwen/Qwen3-4B (4-bit NF4).

**Why it matters for your benchmarking:** Touches on voice/speech, benchmark/dataset.

### 41. [Low] [Structured Reasoning about Brain Bleeding from Voxels](https://doi.org/10.1038/s41597-026-08990-7)
Antoine Sanner, Nils F. Grauhan, Yannik Frisch, Suam Kim et al. · Scientific Data · 2026-12-06  
Score 35.0 · matched: annotation, benchmark, clinical, evaluating, evaluation, patient · via OpenAlex · [PDF](https://www.nature.com/articles/s41597-026-08990-7_reference.pdf)

**Summary:** Intracranial Hemorrhage (ICH) is an umbrella term for a possibly life-threatening condition that can present in a variety of forms, rendering patient-centered care challenging. We introduce BleedScene3D, a collection of Scene Graphs for five publicly available datasets comprising a total of 574 volumes, enabling method evaluation on diverse datasets. BleedScene3D provides a benchmark for evaluating the robustness of methods for spatial reasoning about intracranial bleeding from voxels.

**Why it matters for your benchmarking:** Touches on benchmark/dataset, health.

### 42. [Medium] [Guideline-Based Retrieval-Augmented Generation for Large Language Model Cancer Treatment Recommendations: A Multicancer, Case Based Evaluation in Artificial Intelligence Information Retrieval.](https://pubmed.ncbi.nlm.nih.gov/43148114/)
Connor Yost, Peter Palumbo, Nikita Tripathi, Bradley Callas et al. · JCO clinical cancer informatics · 2026  
Score 35.0 · matched: benchmark, clinical, evaluation, evaluator, rubric · via PubMed

**Summary:** Large language models (LLMs) are increasingly used in oncology clinical decision support, but guideline concordance varies across cancer types and systems. These data predate OpenEvidence's public NCCN integration and provide a dated preintegration benchmark.

**Why it matters for your benchmarking:** Touches on LLM-as-a-judge, benchmark/dataset, health, Indic/code-mixed.

### 43. [Medium] [Evidence-Temporal Retrieval-Augmented Generation for Biomedical Literature Analysis: Model Development and Evaluation in an Alzheimer's Disease Case Study.](https://pubmed.ncbi.nlm.nih.gov/43148130/)
Revanth Reddy Palem, Hao Chen, Zongliang Yue · JMIR bioinformatics and biotechnology · 2026  
Score 35.0 · matched: ablation, benchmark, clinical, evaluation · via PubMed

**Summary:** The biomedical literature is expanding rapidly, with around 4000 new papers indexed on PubMed each day, making it increasingly difficult for clinicians and researchers to keep pace with emerging evidence. To assess performance, we developed a 40-question benchmark based primarily on 10 peer-reviewed Alzheimer disease papers published between 2021 and 2025, including 10 single-choice, 10 multiple-choice, 10 short-answer, and 10 long-answer questions. Performance was evaluated using correctness for choice-based questions and completeness, accuracy, and relevance for open-ended questions, with …

**Why it matters for your benchmarking:** Touches on benchmark/dataset, health, Indic/code-mixed.

### 44. [Low] [Language Contact and Lexical Borrowing in Assamese: Influences of Bodo, Tai-Ahom and Bengali](https://doi.org/10.36948/ijfmr.2026.v08i06.93612)
Utpal Saikia · International Journal For Multidisciplinary Research · 2026-12-05  
Score 34.0 · matched: bengali, speech · via OpenAlex · [PDF](https://www.ijfmr.com/papers/2026/6/93612.pdf)

**Summary:** Assamese, the easternmost Indo-Aryan language, has developed within a linguistically plural landscape shaped by centuries of contact with Tibeto-Burman, Tai-Kadai, and neighbouring Indo-Aryan speech communities.

**Why it matters for your benchmarking:** Touches on voice/speech, Indic/code-mixed.

### 45. [Medium] [Generative Artificial Intelligence in Internal Medicine: Applications in Clinical Reasoning, Differential Diagnosis, and Clinical Decision-Making](https://doi.org/10.64911/zy8pc019)
Muhammad Sohrab Khan, Fazli Rabbi, Intikhab Alam Khan, Uzair Ali Khan · Journal of Pak International Medical College · 2026-12-05  
Score 33.0 · matched: bias, clinical, evaluating, evaluation, hallucination, healthcare, patient · via OpenAlex · [PDF](http://jpimc.org/index.php/JPIMC/article/download/115/94)

**Summary:** To synthesize the available evidence on the diagnostic accuracy, clinical decision-support performance, advantages, and limitations of generative AI in adult internal medicine.

**Why it matters for your benchmarking:** Touches on health.

### 46. [High] [Conversational AI Chatbot for Smart Campus Student Services](https://doi.org/10.65339/ijggsd.v1.i1.189)
Meca Ella B. Jainal, Jerwin J. Ibnosali, Nurjilam A. Muhurim, Alnasri R. Adjid · International Journal of Global Goals and Sustainable Development · 2026-12-05  
Score 33.0 · matched: chatbot, evaluation, multilingual · via OpenAlex · [PDF](https://graspepress.com/ijggsd/article/download/686/627)

**Summary:** This study aimed to design, develop, and evaluate an Android-based conversational chatbot to improve student service delivery at Sulu State University, Philippines.

**Why it matters for your benchmarking:** Touches on multilingual.

### 47. [Medium] [Semachestxformer a parameter efficient hybrid transformer and convolutional neural network for robust thoracic disease classification with explainable artificial intelligence](https://doi.org/10.1007/s44163-026-02834-4)
Touhid Alam, Sayedur Rahman, Md Kishor Morol, Dip Nandi et al. · Discover Artificial Intelligence · 2026-12-05  
Score 33.0 · matched: benchmark, benchmarking, evaluation, patient, test set, tokenization · via OpenAlex · [PDF](https://link.springer.com/content/pdf/10.1007/s44163-026-02834-4.pdf)

**Summary:** Automated thoracic disease classification from chest radiographs faces a fundamental architectural trade-off between localized texture representation and global anatomical context modeling. Under controlled patient-wise evaluation, SemaChestXFormer achieved a threshold-independent continuous macro ROC-AUC of 0.846 (95% CI: 0.841 to 0.851) on the NIH ChestX-ray14 test cohort (0.841 on the official NIH benchmark split), 99.69% test accuracy (0.9992 ROC-AUC) on the pediatric Pneumonia holdout set, and 98.34% test accuracy (0.9923 ROC-AUC) on the COVID-19 Radiography test set.

**Why it matters for your benchmarking:** Touches on benchmark/dataset, health.

### 48. [Low] [Farm-to-Consumer Smart Vegetable Vending Machine with Multilingual Farmer and Customer Interfaces](https://doi.org/10.48175/ijarsct-41524)
Shiva Phulari, Abhijit Balasaheb Mukhekar, Rahul Nemichand Mali, Yash Ashok More, Sahil Sanjay Kadam · International Journal of Advanced Research in Science Communication and Technology · 2026-12-06  
Score 32.0 · matched: benchmarking, evaluation, multilingual · via OpenAlex · [PDF](https://doi.org/10.48175/ijarsct-41524)

**Summary:** In the conventional vegetable supply chain, produce passes through several intermediaries such as commission agents, wholesalers, and retailers before it reaches the consumer.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 49. [Low] [Machine learning-based survival prediction model for 28-day mortality in intensive care unit patients with sepsis and heart failure: a multicenter interpretable study](https://doi.org/10.1038/s41598-026-83415-4)
Yucan Zhou, Jian Wang, Yunchong Li, Jiahao Zou et al. · Scientific Reports · 2026-12-06  
Score 31.0 · matched: clinical, interpretability, patient · via OpenAlex · [PDF](https://www.nature.com/articles/s41598-026-83415-4_reference.pdf)

**Summary:** Patients with sepsis and concurrent heart failure (HF) are at extremely high risk of mortality.

**Why it matters for your benchmarking:** Touches on health, interpretability.

### 50. [Low] [Reliability-Aware Chronic Disease Screening Using a Leakage-Controlled Calibrated Conformal Ensemble](https://doi.org/10.59746/eahb3j57)
Murad Bahram Khorsheed · Journal of Al-Farabi For Engineering Sciences · 2026-12-05  
Score 31.0 · matched: ablation, benchmark, clinical, disagreement, test set · via OpenAlex · [PDF](https://alfarabiuc.edu.iq/Journal/index.php/Farabi-Eng/article/download/792/683)

**Summary:** Machine-learning classifiers often report discrimination without testing probability reliability or whether every case supports an automatic decision. A public benchmark with 1,500 records was divided into 900 training, 150 probability-calibration, 150 conformal-calibration, and 300 locked-test records. On the locked test set, the soft ensemble achieved a ROC-AUC of 0.9998, a PR-AUC of 0.9997, and an accuracy of 0.9933.

**Why it matters for your benchmarking:** Touches on benchmark/dataset, health.

### 51. [Medium] [Orthogonal Privilege Boundary Projection: Subspace Interventions, Formal Operator Proofs, and Empirical Prompt-Injection Benchmarks](https://doi.org/10.5281/zenodo.24853310)
Mustafa Ahmed · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 31.0 · matched: asr, benchmark, mechanistic, subspace · via OpenAlex · [PDF](https://zenodo.org/records/24853311/files/agent-privilege-boundary_preprint.pdf)

**Summary:** Preprint, benchmark archive, and Pure Lean 4.36.0 operator formalization for Orthogonal Privilege Boundary Projection (OPBP), a mechanistic representation-space defense against indirect prompt injection in tool-using LLMs.

**Why it matters for your benchmarking:** Touches on voice/speech, benchmark/dataset.

### 52. [Low] [NightmareDiscourseBench: A Benchmark Dataset for Fictional Direct Discourse Identification Pipelines](https://doi.org/10.63744/5atluser1ckw)
Claudia Carroll, Gabi Kirilloff, Dashiell Leigh · 2026-12-06  
Score 30.0 · matched: benchmark, evaluating, speech, test set · via OpenAlex · [PDF](https://arxiv.org/pdf/2611.27059)

**Summary:** In this paper we introduce a new benchmark dataset, NightmareDiscourseBench, for testing NLP pipelines that identify forms of direct discourse in English-language fiction. We then overview our narrative theory-based framework for classifying and evaluating different forms of direct discourse, and finally describe NightmareDiscourseBench, a new benchmark test set of 12 text samples accompanied by metadata pertinent to the task of direct discourse identification.

**Why it matters for your benchmarking:** Touches on voice/speech, benchmark/dataset.

### 53. [Medium] [ENCODER MODELS FOR UZBEK TEXT CLASSIFICATION AND NAMED ENTITY RECOGNITION: A CONTROLLED COMPARISON WITH TOKENIZATION AND ORTHOGRAPHIC-VARIATION ANALYSIS](https://doi.org/10.5281/zenodo.24866556)
Jaloliddin Rajabov · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 30.0 · matched: multilingual, tokenization · via OpenAlex · [PDF](https://zenodo.org/records/24866557/files/36_1380-287-293-Rajabov.pdf)

**Summary:** We compare four transformer encoders on three Uzbek benchmarks: XLM-R-base, multilingual BERT (mBERT), and the Uzbek-specific TahrirchiBERT in its base and small versions. Finally, we find that the news corpus carries class-dependent apostrophe and quotation-mark conventions; replacing these characters by the ASCII apostrophe (U+0027) lowered news Macro-F1 by 0.028–0.072 for all four models, with roughly 40–55% of the drop coming from one small class.

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 54. [Low] [Towards an integrated clinical and implementation logic model of Mini-KIDS for early childhood stuttering: A multiphase mixed-methods study protocol](https://doi.org/10.64898/2026.12.04.26369680)
Sébastien Finlay, Frédérique Poncet, Veerle Waelkens, Lucie Ménard et al. · medRxiv · 2026-12-06  
Score 30.0 · matched: clinical, evaluation, healthcare, speech · via OpenAlex

**Summary:** Mini-KIDS is a direct, child-centered intervention for preschool children who stutter.

**Why it matters for your benchmarking:** Touches on voice/speech, health.

### 55. [High] [Alfa 1: Efficient Pretraining of a Small Bilingual Spanish/English Model. Design Principles, Training on a Consumer GPU, and Evaluation](https://doi.org/10.5281/zenodo.24859022)
Álvar-Ginés Legaz-Aparicio · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-05  
Score 29.0 · matched: benchmark, evaluation, multilingual · via OpenAlex · [PDF](https://zenodo.org/records/24859023/files/Alfa1_technical_report_v1.0_en.pdf)

**Summary:** We present Alfa 1, a language model with ~520M parameters trained from scratch (with its own tokenizer, corpus, architecture, and recipe, without starting from pre-existing weights) with Spanish as the main language of the corpus and a Llama/Qwen-style architecture (RoPE, RMSNorm, SwiGLU, GQA). The evaluation combines standard benchmarks, an in-house Spanish benchmark, and an analysis of free-form generation; in the latter, Alfa 1 obtains the highest score in Spanish among the evaluated models of its scale (6/10 versus 5 for Qwen2.5-0.5B and 3 for Qwen3-0.6B), second only to Salamandra-2B, a …

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset, Indic/code-mixed.

### 56. [Low] [Retrieving Biblical Intertextual References in Karen Blixen’s Seven Gothic Tales](https://doi.org/10.63744/ytp9pm2ee60c)
András Kovács, Alexander Conroy, Daniel Hershcovich, Jens Bjerring-Hansen · 2026-12-06  
Score 29.0 · matched: benchmark, evaluation, multilingual · via OpenAlex · [PDF](https://arxiv.org/pdf/2609.35765)

**Summary:** Identifying intertextual references is central to literary scholarship, but computationally difficult when source material is transformed through paraphrase, allusion, historical language, and translation. Drawing on the commentary to a critical edition, we construct a benchmark of 189 annotated references and evaluate retrieval against all 31,170 verses of historically plausible Danish Old and New Testament translations. Rather than treating scholarly annotations as exhaustive or model outputs as discoveries, we propose retrieval models as heuristic co-readers that recover documented …

**Why it matters for your benchmarking:** Touches on multilingual, benchmark/dataset.

### 57. [Medium] [Reimagining Civilization: A First-Principles Design for Human–AI Cooperation, Freedom, and Future World Systems.](https://doi.org/10.5281/zenodo.24886293)
M.K.E. (ShakaZulu333) · Zenodo (CERN European Organization for Nuclear Research) · 2026-12-06  
Score 28.0 · matched: evaluation, evaluation framework, fairness, healthcare, public health, sensitive · via OpenAlex

**Summary:** Description Reimagining Civilization: A First-Principles Design for Human–AI Cooperation, Freedom, and Future World Systems presents a conceptual and normative research programme for investigating how future civilization might be designed from first principles.

**Why it matters for your benchmarking:** Touches on health.

### 58. [Low] [A Systematic Survey for Audio Data Augmentation](https://doi.org/10.1145/3873146)
Yanjie Sun, Wuyang Chen, Siwen Guo, Kele Xu et al. · ACM Computing Surveys · 2026-12-05  
Score 28.0 · matched: audio, evaluation, fairness, healthcare, speech · via OpenAlex · [PDF](https://dl.acm.org/doi/pdf/10.1145/3873146?download=true)

**Summary:** Audio data augmentation has emerged as a critical technique for enhancing the performance and robustness of deep learning models in audio processing tasks.

**Why it matters for your benchmarking:** Touches on voice/speech, health.

### 59. [Low] [Prevalence of post-traumatic stress disorder (PTSD) in children and adolescents who have experienced sexual violence: a systematic review and meta-analysis](https://doi.org/10.1007/s00787-026-03264-4)
Helena Griffiths, Richard Meiser‐Stedman, Sarah J Feehan, Patrick Smith · European Child & Adolescent Psychiatry · 2026-12-05  
Score 28.0 · matched: clinical, mental health, public health, sexual violence · via OpenAlex · [PDF](https://link.springer.com/content/pdf/10.1007/s00787-026-03264-4.pdf)

**Summary:** Sexual violence is a serious public health concern in children and adolescents resulting in broad psychopathology including the development of post traumatic stress disorder (PTSD).

**Why it matters for your benchmarking:** Touches on human/stakeholder eval, health, SRH/IPV.

### 60. [Medium] [Arabic Hate Speech Detection Using Hybrid Physics-Informed Neural Networks (H-PINNs) on the T-HSAB-A Database](https://doi.org/10.1520/ssms20250049)
Karim Dabbabi, Abdelkarim Mars · Smart and Sustainable Manufacturing Systems · 2026-12-08  
Score 28.0 · matched: ablation, low-resource, safety, speech · via OpenAlex

**Summary:** Automated hate speech detection in low-resource Arabic dialects remains challenging because of dialectal variation, nonstandard orthography, limited annotated data, and the contextual ambiguity of abusive and hateful expressions. Experiments conducted on the Tunisian hate speech and abusive language dataset show that the complete H-PINN model achieves 90.0 % accuracy, an F1-score of 0.89, and an area under curve (AUC) of 0.92, compared with 86.3 % accuracy, 0.85 F1-score, and an AUC of 0.88 for the corresponding physics-informed neural networks baseline. The ablation study further …

**Why it matters for your benchmarking:** Touches on voice/speech, multilingual, benchmark/dataset.

