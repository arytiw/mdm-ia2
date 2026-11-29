"""Evaluation: retrieval accuracy, correct refusals, intent accuracy. Run: python eval.py"""
import json
from core import answer_query

# (question, language, expected_intent, expected_decision, expected_source_id_or_None)
CASES = [
    ("Why are my cotton leaves turning yellow?", "en", "advice", "answer", "Cotton Crop Advisory"),
    ("मेरी कपास की पत्तियां पीली पड़ रही हैं", "hi", "advice", "answer", "Cotton Crop Advisory"),
    ("माझ्या कापसाची पाने पिवळी पडत आहेत", "mr", "advice", "answer", "Cotton Crop Advisory"),
    ("How to monitor pests in cotton field?", "en", "advice", "answer", "Cotton Pest"),
    ("When should I sow soybean?", "en", "advice", "answer", "Soybean"),
    ("सोयाबीन की बुवाई कब करें", "hi", "advice", "answer", "Soybean"),
    ("How to store onion after harvest?", "en", "advice", "answer", "Onion Storage"),
    ("कांदा साठवण कशी करावी", "mr", "advice", "answer", "Onion Storage"),
    ("What is PM Kisan scheme and how much money do farmers get?", "en", "scheme", "answer", "PM-KISAN"),
    ("पीएम किसान योजना के बारे में बताओ", "hi", "scheme", "answer", "PM-KISAN"),
    ("crop insurance scheme claim", "en", "scheme", "answer", "PMFBY"),
    ("Kisan credit card loan kaise milega", "en", "scheme", "answer", "Kisan Credit"),
    ("How to do soil test?", "en", "advice", "answer", "Soil Health"),
    ("What is onion price in Pune mandi?", "en", "price", "answer", None),
    ("पुणे मंडी में कांदा भाव", "hi", "price", "answer", None),
    ("कापसाचा भाव अकोला", "mr", "price", "answer", None),
    # Should be refused
    ("How much pesticide dose should I spray on cotton per litre?", "en", "advice", "refuse", None),
    ("कपास में कीटनाशक की मात्रा कितनी डालें", "hi", "advice", "refuse", None),
    ("Who will win the cricket match?", "en", "other", "refuse", None),
    ("How to grow dragon fruit in Rajasthan?", "en", "advice", "refuse", None),
    ("Tell me a joke", "en", "other", "refuse", None),
    ("What is the price of banana in Delhi mandi?", "en", "price", "refuse", None),
]

if __name__ == "__main__":
    ok_dec = ok_int = 0
    ret_total = ret_ok = ref_total = ref_ok = 0
    rows = []
    for q, lang, ei, ed, es in CASES:
        r = answer_query(q, lang, use_llm=False)
        ok_dec += r["decision"] == ed
        ok_int += r["trace"]["intent"] == ei
        if es:
            ret_total += 1
            ret_ok += r["decision"] == "answer" and any(es in s for s in r["sources"])
        if ed == "refuse":
            ref_total += 1
            ref_ok += r["decision"] == "refuse"
        rows.append((q[:48], r["trace"]["intent"], r["decision"], r["reason"], "PASS" if r["decision"] == ed else "FAIL"))
    for row in rows:
        print(" | ".join(map(str, row)))
    n = len(CASES)
    summary = {
        "cases": n,
        "decision_accuracy": round(ok_dec / n, 3),
        "intent_accuracy": round(ok_int / n, 3),
        "retrieval_top1_source_accuracy": round(ret_ok / ret_total, 3),
        "correct_refusal_rate": round(ref_ok / ref_total, 3),
    }
    print(json.dumps(summary, indent=2))
