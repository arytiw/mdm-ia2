"""Core pipeline: language ID -> intent/entities -> retrieval or tool -> confidence gate -> grounded answer."""
import math
import os
import re
from collections import Counter

from kb import KB, GLOSSARY, MANDI_SAMPLE, MANDI_SAMPLE_DATE, LOCATIONS

LANGS = {"en": "English", "hi": "हिन्दी", "mr": "मराठी"}
HELPLINE = "Kisan Call Centre 1800-180-1551"

MARATHI_MARKERS = {"आहे", "काय", "माझ्या", "माझी", "माझे", "किती", "आहेत", "करावे", "कसे", "मला", "पडत", "पडली", "पडले", "पिवळी", "पिवळे", "कापसाची", "कापसाच्या"}
STOP = set("the a an is are of to in for my what how do does can i me about on at and or please tell much money get give should when where which who will would farmers farmer after kaise milega tell talk more info some any it its this that there from with be been".split())

MSG = {
    "refuse": {
        "en": "I am not sure about this, so I will not guess. Please call the " + HELPLINE + " or visit your local KVK.",
        "hi": "मुझे इसका पक्का जवाब नहीं पता, इसलिए मैं अंदाजा नहीं लगाऊँगा। कृपया किसान कॉल सेंटर 1800-180-1551 पर फोन करें या अपने कृषि विज्ञान केंद्र जाएँ।",
        "mr": "मला याचे खात्रीशीर उत्तर माहीत नाही, म्हणून मी अंदाज लावणार नाही. कृपया किसान कॉल सेंटर 1800-180-1551 वर फोन करा किंवा तुमच्या कृषि विज्ञान केंद्रात जा.",
    },
    "dosage": {
        "en": "I cannot give pesticide or chemical dosages. A wrong dose can harm your crop and health. Please ask your local KVK or agriculture officer, or call " + HELPLINE + ".",
        "hi": "मैं कीटनाशक या रसायन की मात्रा नहीं बता सकता। गलत मात्रा से फसल और सेहत को नुकसान हो सकता है। कृपया अपने कृषि विज्ञान केंद्र या कृषि अधिकारी से पूछें, या किसान कॉल सेंटर 1800-180-1551 पर फोन करें।",
        "mr": "मी कीटकनाशक किंवा रसायनाचे प्रमाण सांगू शकत नाही. चुकीच्या प्रमाणामुळे पीक आणि आरोग्याला हानी होऊ शकते. कृपया तुमच्या कृषि विज्ञान केंद्र किंवा कृषी अधिकाऱ्याला विचारा, किंवा किसान कॉल सेंटर 1800-180-1551 वर फोन करा.",
    },
    "repeat": {
        "en": "I could not hear that clearly. Please say your question again.",
        "hi": "मैं साफ नहीं सुन पाया। कृपया अपना सवाल दोबारा बोलें।",
        "mr": "मला नीट ऐकू आले नाही. कृपया तुमचा प्रश्न पुन्हा सांगा.",
    },
    "ask_crop": {
        "en": "Which crop are you asking about? Please tell me the crop name.",
        "hi": "आप किस फसल के बारे में पूछ रहे हैं? कृपया फसल का नाम बताएँ।",
        "mr": "तुम्ही कोणत्या पिकाबद्दल विचारत आहात? कृपया पिकाचे नाव सांगा.",
    },
    "source": {"en": "Source", "hi": "स्रोत", "mr": "स्रोत"},
    "price": {
        "en": "{crop} price in {mandi} mandi is about {p} rupees per quintal (data as of {d}).",
        "hi": "{mandi} मंडी में {crop} का भाव लगभग {p} रुपये प्रति क्विंटल है (आँकड़े {d} तक के)।",
        "mr": "{mandi} मंडईत {crop} चा भाव सुमारे {p} रुपये प्रति क्विंटल आहे ({d} पर्यंतची माहिती).",
    },
    "weather": {
        "en": "Weather in {loc} (as of {d}): about {tmin} to {tmax} degrees Celsius today, rain expected {rain} mm.",
        "hi": "{loc} का मौसम ({d} तक): आज तापमान लगभग {tmin} से {tmax} डिग्री सेल्सियस, बारिश {rain} मिमी होने की संभावना।",
        "mr": "{loc} चे हवामान ({d} पर्यंत): आज तापमान सुमारे {tmin} ते {tmax} अंश सेल्सिअस, पाऊस {rain} मिमी अपेक्षित.",
    },
    "crops": {
        "en": {}, "hi": {"cotton": "कपास", "onion": "प्याज", "soybean": "सोयाबीन", "tur": "तुअर", "wheat": "गेहूं", "tomato": "टमाटर"},
        "mr": {"cotton": "कापूस", "onion": "कांदा", "soybean": "सोयाबीन", "tur": "तूर", "wheat": "गहू", "tomato": "टोमॅटो"},
    },
}


def tokenize(text):
    return [t for t in re.findall(r"[^\s,.?!।;:()\"'/]+", text.lower()) if t]


def detect_language(text, selected="en"):
    if not re.search(r"[ऀ-ॿ]", text):
        return "en"
    toks = set(tokenize(text))
    return "mr" if toks & MARATHI_MARKERS else ("hi" if selected != "mr" else "mr")


def to_english_terms(text):
    """Glossary-based normalisation of local-language terms (handles simple inflections via prefix match)."""
    out = []
    for t in tokenize(text):
        if t in GLOSSARY:
            out.append(GLOSSARY[t])
            continue
        hit = next((GLOSSARY[k] for k in GLOSSARY if len(k) >= 3 and t.startswith(k)), None)
        out.append(hit or t)
    return out


INTENT_WORDS = {
    "price": {"price", "mandi", "rate", "rates", "bhav", "msp", "sell", "selling", "quintal", "cost"},
    "weather": {"weather", "rain", "rainfall", "temperature", "forecast", "humidity", "tomorrow"},
    "scheme": {"scheme", "yojana", "insurance", "loan", "kcc", "pmkisan", "kisan", "credit", "subsidy", "pm", "installment", "pmfby", "bima", "eligible", "eligibility", "claim"},
    "advice": {"monitor", "pests", "sow", "store", "stored", "grow", "field", "trap", "yellow", "leaves", "pest", "disease", "sowing", "storage", "soil", "fertilizer", "crop", "seed", "insect", "bollworm", "aphid", "harvest", "irrigation", "rot", "test", "health"},
}
DOSAGE_WORDS = {"dose", "dosage", "quantity", "ml", "litre", "liter", "gram", "grams", "pesticide", "insecticide", "fungicide", "herbicide", "spray", "कीटनाशक", "मात्रा", "डोस", "फवारणी", "छिड़काव"}
CROPS = {"cotton", "soybean", "onion", "tur", "wheat", "tomato", "banana", "rice", "maize", "potato", "sugarcane", "groundnut", "gram"}


def classify(terms):
    tset = set(terms)
    if (tset & CROPS) and not (tset & (INTENT_WORDS["price"] | INTENT_WORDS["weather"] | INTENT_WORDS["scheme"])):
        return "advice"
    scores = {k: len(tset & v) for k, v in INTENT_WORDS.items()}
    if tset & {"price", "mandi"}:
        scores["price"] += 2
    if tset & {"weather", "rain"}:
        scores["weather"] += 2
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "other"


def extract_entities(terms):
    tset = set(terms)
    crop = next((c for c in CROPS if c in tset), None)
    loc = next((l for l in LOCATIONS if l in tset), None)
    return {"crop": crop, "location": loc}


# ---------------- Retrieval: BM25 + metadata-aware boost ----------------
class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.docs = [Counter(d) for d in docs]
        self.len = [len(d) for d in docs]
        self.avg = sum(self.len) / len(self.len)
        df = Counter()
        for d in self.docs:
            df.update(d.keys())
        n = len(docs)
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self.k1, self.b = k1, b

    def score(self, q, i):
        s, d = 0.0, self.docs[i]
        for t in set(q):
            if t in d:
                f = d[t]
                s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
        return s


APPROVED = [c for c in KB if c["approved"]]
_INDEX = BM25([tokenize(c["keywords"] + " " + c["en"]) for c in APPROVED])


def retrieve(terms, entities, k=3):
    q = [t for t in terms if t not in STOP and re.search("[a-z]", t)]  # keep only terms normalised to English
    rows = []
    for i, c in enumerate(APPROVED):
        s = _INDEX.score(q, i)
        if entities["crop"] and c["crop"] and c["crop"] != entities["crop"]:
            s *= 0.2  # metadata filter: wrong crop
        elif entities["crop"] and c["crop"] == entities["crop"]:
            s *= 1.15
        doc_terms = set(tokenize(c["keywords"] + " " + c["en"]))
        content = [t for t in q if t not in INTENT_WORDS["price"]]
        cov = len(set(content) & doc_terms) / max(1, len(set(content)))
        rows.append({"chunk": c, "bm25": round(s, 2), "coverage": round(cov, 2)})
    rows.sort(key=lambda r: r["bm25"], reverse=True)
    return rows[:k]


# ---------------- Live-data tools ----------------
def mandi_tool(entities):
    crop, loc = entities["crop"], entities["location"]
    if not crop:
        return {"status": "missing", "missing": "crop"}
    if loc and (crop, loc) in MANDI_SAMPLE:
        return {"status": "ok", "crop": crop, "mandi": loc, "price": MANDI_SAMPLE[(crop, loc)], "date": MANDI_SAMPLE_DATE,
                "source": "Mandi price tool (sample data; swap for Agmarknet/e-NAM)"}
    options = [m for (c, m) in MANDI_SAMPLE if c == crop]
    if options and not loc:
        m = options[0]
        return {"status": "ok", "crop": crop, "mandi": m, "price": MANDI_SAMPLE[(crop, m)], "date": MANDI_SAMPLE_DATE,
                "source": "Mandi price tool (sample data; swap for Agmarknet/e-NAM)"}
    return {"status": "no_data"}


def weather_tool(entities, timeout=6):
    loc = entities["location"] or "pune"
    lat, lon = LOCATIONS[loc]
    try:
        import requests
        r = requests.get("https://api.open-meteo.com/v1/forecast", timeout=timeout, params={
            "latitude": lat, "longitude": lon, "timezone": "Asia/Kolkata", "forecast_days": 1,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum"})
        r.raise_for_status()
        d = r.json()["daily"]
        return {"status": "ok", "loc": loc, "tmax": d["temperature_2m_max"][0], "tmin": d["temperature_2m_min"][0],
                "rain": d["precipitation_sum"][0], "date": d["time"][0], "source": "Open-Meteo forecast API"}
    except Exception:
        return {"status": "unavailable"}


# ---------------- Generation ----------------
def llm_answer(question, chunk, lang):
    """Optional grounded generation. Uses Claude if ANTHROPIC_API_KEY is set; otherwise None."""
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=key)
        prompt = (
            "You are an agricultural assistant for Indian farmers. Answer ONLY from the EVIDENCE below, in 2-3 short, simple "
            f"spoken-style sentences in {LANGS[lang]}. If the evidence does not answer the question, reply exactly: INSUFFICIENT. "
            "Never give pesticide dosages.\n\nEVIDENCE (" + chunk["source"] + "):\n" + chunk["en"] + "\n\nQUESTION: " + question)
        msg = client.messages.create(model=os.environ.get("AGRI_LLM_MODEL", "claude-sonnet-5-5"), max_tokens=300,
                                     messages=[{"role": "user", "content": prompt}])
        text = msg.content[0].text.strip()
        return None if text.startswith("INSUFFICIENT") else text
    except Exception:
        return None


COVERAGE_MIN, BM25_MIN = 0.5, 1.2


def answer_query(text, lang_choice="en", asr_conf=1.0, use_llm=True):
    lang = detect_language(text, lang_choice)
    terms = to_english_terms(text)
    intent = classify(terms)
    ents = extract_entities(terms)
    trace = {"language": lang, "normalized": " ".join(terms), "intent": intent, "entities": ents, "asr_confidence": asr_conf}

    def out(decision, reason, answer, sources=(), conf=0.0, extra=None):
        trace.update(extra or {})
        return {"decision": decision, "reason": reason, "answer": answer, "sources": list(sources),
                "confidence": round(conf, 2), "lang": lang, "trace": trace}

    if asr_conf < 0.5:
        return out("ask_repeat", "LOW_ASR_CONFIDENCE", MSG["repeat"][lang], conf=asr_conf)
    if set(terms) & DOSAGE_WORDS or any(w in text for w in ("कीटनाशक", "मात्रा", "डोस")):
        return out("refuse", "DOSAGE_BLOCKED", MSG["dosage"][lang])
    if intent == "other":
        return out("refuse", "OUT_OF_SCOPE", MSG["refuse"][lang])

    crop_name = lambda c: MSG["crops"][lang].get(c, c)
    if intent == "price":
        r = mandi_tool(ents)
        trace["tool"] = r
        if r["status"] == "missing":
            return out("ask_repeat", "MISSING_CROP", MSG["ask_crop"][lang])
        if r["status"] != "ok":
            return out("refuse", "NO_PRICE_DATA", MSG["refuse"][lang])
        a = MSG["price"][lang].format(crop=crop_name(r["crop"]), mandi=r["mandi"].title(), p=r["price"], d=r["date"])
        return out("answer", "TOOL_PRICE", a, [r["source"]], 0.9)
    if intent == "weather":
        r = weather_tool(ents)
        trace["tool"] = r
        if r["status"] != "ok":
            return out("refuse", "WEATHER_UNAVAILABLE", MSG["refuse"][lang])
        a = MSG["weather"][lang].format(loc=r["loc"].title(), d=r["date"], tmin=r["tmin"], tmax=r["tmax"], rain=r["rain"])
        return out("answer", "TOOL_WEATHER", a, [r["source"]], 0.9)

    hits = retrieve(terms, ents)
    trace["retrieval"] = [{"id": h["chunk"]["id"], "bm25": h["bm25"], "coverage": h["coverage"]} for h in hits]
    top = hits[0]
    if top["bm25"] < BM25_MIN or top["coverage"] < COVERAGE_MIN:
        return out("refuse", "LOW_EVIDENCE", MSG["refuse"][lang], conf=top["coverage"])
    c = top["chunk"]
    conf = min(1.0, 0.5 * min(1, top["bm25"] / 6) + 0.5 * top["coverage"])
    gen = llm_answer(text, c, lang) if use_llm else None
    body = gen or c[lang]
    a = f"{body} ({MSG['source'][lang]}: {c['source']})"
    return out("answer", "RAG_LLM" if gen else "RAG_EXTRACTIVE", a, [f"{c['source']} — {c['publisher']}, {c['date']}"], conf)
