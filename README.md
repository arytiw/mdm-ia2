# Kisan Voice Assistant: GenAI Tool-Based Mini Application

A scaled-down, runnable version of the "Voice-First Multilingual Agricultural Assistant" blueprint
(Hindi, Marathi, English). It answers crop-advice, scheme, mandi-price and weather questions with
source citations, and **refuses instead of guessing**.

## Pipeline (maps to blueprint modules)
| Step | Implementation | Module |
|---|---|---|
| Voice in | `st.audio_input` + faster-whisper (optional), ASR confidence | 1, 2 |
| Language ID, intent, entities | script/marker-word detection, keyword intent classifier, crop/location extraction | 3 |
| Glossary translation | Hindi/Marathi crop, pest, scheme and place terms -> English terms (`GLOSSARY` in `kb.py`) | 4 |
| Knowledge base | approved, metadata-tagged chunks (source, publisher, crop, state, date, licence) | 5 |
| Retrieval | hand-written BM25 + crop metadata filter and coverage score | 6, 7 |
| Tools | mandi price (sample data, swap for Agmarknet/e-NAM), weather (Open-Meteo live) | 8 |
| Generation | grounded Claude prompt if `ANTHROPIC_API_KEY` set; otherwise extractive answer from the source text | 9 |
| Confidence gate | ASR confidence, BM25 + coverage thresholds, intent scope, dosage block -> answer / ask_repeat / refuse + reason code | 10 |
| Voice out | gTTS (hi/mr/en) | 11 |
| Evaluation | `eval.py`: decision, intent, retrieval and refusal accuracy | 13 |

## Run
```
pip install -r requirements.txt
streamlit run app.py          # UI
python eval.py                # evaluation report
```
Optional: `export ANTHROPIC_API_KEY=...` for LLM-worded grounded answers.

## Safety behaviour
- Pesticide/chemical dosage questions are always refused with a referral (Kisan Call Centre 1800-180-1551 / KVK).
- Out-of-scope or low-evidence questions get a polite "I don't know" plus next step.
- Live data always shows a "data as of" date; if the weather service is unreachable the app refuses instead of guessing.
- The knowledge base and mandi prices are **sample data**; replace with licence-checked sources before real use.

## Limitations / future work
Keyword intent classifier (replace with a trained encoder), BM25 only (add BGE-M3 embeddings + reranker),
tiny KB, no WhatsApp integration, no image diagnosis.
