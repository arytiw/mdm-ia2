"""Small approved knowledge base (SAMPLE DATA for the mini app).

Every chunk carries source, publisher, crop, state, date, licence and an
approval flag, mirroring Module 5 of the blueprint. Replace with real,
licence-checked documents (ICAR, KVK, scheme circulars) for production.
"""

KB = [
    {
        "id": "cotton-yellow-1", "type": "advice", "crop": "cotton", "state": "maharashtra",
        "source": "Cotton Crop Advisory (sample)", "publisher": "State Agricultural University",
        "date": "2025-07-10", "licence": "sample", "approved": True, "dosage": False,
        "keywords": "cotton yellow yellowing leaves leaf nutrient nitrogen magnesium deficiency waterlogging",
        "en": "Yellowing of cotton leaves is commonly caused by nitrogen or magnesium deficiency, waterlogging or sucking pests. Check drainage first and look under the leaves for insects. Soil testing helps confirm the nutrient problem.",
        "hi": "कपास की पत्तियों का पीला पड़ना अक्सर नाइट्रोजन या मैग्नीशियम की कमी, जलभराव या रस चूसने वाले कीटों से होता है। पहले खेत में पानी निकासी देखें और पत्तियों के नीचे कीट जाँचें। मिट्टी की जाँच से पोषक तत्व की कमी पक्की होती है।",
        "mr": "कापसाची पाने पिवळी पडणे हे बहुतेकदा नत्र किंवा मॅग्नेशियमची कमतरता, पाणी साचणे किंवा रस शोषणाऱ्या किडींमुळे होते. आधी शेतातील पाण्याचा निचरा तपासा आणि पानांखाली कीड पाहा. माती परीक्षणाने अन्नद्रव्यांची कमतरता निश्चित होते.",
    },
    {
        "id": "cotton-pest-1", "type": "advice", "crop": "cotton", "state": "maharashtra",
        "source": "Cotton Pest Management Advisory (sample)", "publisher": "State Agricultural University",
        "date": "2025-08-01", "licence": "sample", "approved": True, "dosage": False,
        "keywords": "cotton pest bollworm jassid aphid whitefly insect monitoring trap",
        "en": "Monitor cotton fields weekly for jassids, aphids, whiteflies and bollworm. Pheromone traps and yellow sticky traps help detect pests early. Spray only when pest numbers cross the advisory threshold, and consult your local KVK.",
        "hi": "कपास के खेत में हर सप्ताह जैसिड, माहू, सफेद मक्खी और बॉलवर्म की निगरानी करें। फेरोमोन ट्रैप और पीले चिपचिपे ट्रैप से कीट जल्दी पकड़ में आते हैं। कीट संख्या सीमा पार करने पर ही छिड़काव करें और अपने कृषि विज्ञान केंद्र से सलाह लें।",
        "mr": "कापसाच्या शेतात दर आठवड्याला तुडतुडे, मावा, पांढरी माशी आणि बोंडअळी यांची पाहणी करा. कामगंध सापळे आणि पिवळे चिकट सापळे वापरल्यास कीड लवकर समजते. कीडीची संख्या मर्यादा ओलांडली तरच फवारणी करा आणि स्थानिक कृषी विज्ञान केंद्राचा सल्ला घ्या.",
    },
    {
        "id": "soybean-sow-1", "type": "advice", "crop": "soybean", "state": "maharashtra",
        "source": "Soybean Production Guide (sample)", "publisher": "ICAR institute",
        "date": "2025-05-20", "licence": "sample", "approved": True, "dosage": False,
        "keywords": "soybean sowing time seed treatment monsoon rainfall germination",
        "en": "Sow soybean after the monsoon has set in and the soil has received good rain, usually when about 75 to 100 mm has fallen. Use certified seed and treat it before sowing. Avoid sowing in standing water.",
        "hi": "सोयाबीन की बुवाई मानसून आने और अच्छी बारिश के बाद करें, आमतौर पर लगभग 75 से 100 मिमी वर्षा होने पर। प्रमाणित बीज का उपयोग करें और बुवाई से पहले बीज उपचार करें। जमे हुए पानी में बुवाई न करें।",
        "mr": "सोयाबीनची पेरणी मान्सून सुरू झाल्यावर आणि चांगला पाऊस झाल्यावर करा, साधारणपणे सुमारे ७५ ते १०० मिमी पाऊस झाल्यावर. प्रमाणित बियाणे वापरा आणि पेरणीपूर्वी बीजप्रक्रिया करा. साचलेल्या पाण्यात पेरणी करू नका.",
    },
    {
        "id": "onion-store-1", "type": "advice", "crop": "onion", "state": "maharashtra",
        "source": "Onion Storage Bulletin (sample)", "publisher": "ICAR institute",
        "date": "2025-03-12", "licence": "sample", "approved": True, "dosage": False,
        "keywords": "onion storage curing ventilation rot bulbs post harvest",
        "en": "Cure onions in the shade for a few days after harvest until the outer skin and neck are dry. Store only healthy bulbs in a well-ventilated structure and remove rotting bulbs regularly. Avoid storing wet bulbs.",
        "hi": "प्याज की कटाई के बाद उसे छाया में कुछ दिन तक सुखाएँ जब तक बाहरी छिलका और गर्दन सूख न जाए। केवल स्वस्थ प्याज को हवादार जगह में रखें और सड़ते प्याज को समय-समय पर निकालते रहें। गीला प्याज भंडारित न करें।",
        "mr": "कांदा काढणीनंतर काही दिवस सावलीत सुकवा, म्हणजे बाहेरील साल आणि मान कोरडी होईल. फक्त निरोगी कांदे हवेशीर जागेत साठवा आणि कुजणारे कांदे वेळोवेळी काढून टाका. ओले कांदे साठवू नका.",
    },
    {
        "id": "scheme-pmkisan", "type": "scheme", "crop": "", "state": "all",
        "source": "PM-KISAN Operational Guidelines (sample)", "publisher": "Government of India",
        "date": "2025-01-15", "licence": "public", "approved": True, "dosage": False,
        "keywords": "pm kisan pmkisan samman nidhi scheme income support installment 6000 eligible farmer registration ekyc",
        "en": "PM-KISAN gives eligible farmer families income support of 6000 rupees a year in three instalments of 2000 rupees, paid directly to the bank account. Registration and e-KYC are needed. Check eligibility and status on the official PM-KISAN portal or at your Common Service Centre.",
        "hi": "पीएम-किसान योजना में पात्र किसान परिवारों को साल में 6000 रुपये की आय सहायता तीन किस्तों में, यानी 2000 रुपये प्रति किस्त, सीधे बैंक खाते में मिलती है। पंजीकरण और ई-केवाईसी जरूरी है। पात्रता और स्थिति पीएम-किसान पोर्टल या नजदीकी कॉमन सर्विस सेंटर पर जाँचें।",
        "mr": "पीएम-किसान योजनेत पात्र शेतकरी कुटुंबांना वर्षाला ६००० रुपयांची उत्पन्न मदत दोन हजार रुपयांच्या तीन हप्त्यांत थेट बँक खात्यात मिळते. नोंदणी आणि ई-केवायसी आवश्यक आहे. पात्रता आणि स्थिती अधिकृत पीएम-किसान पोर्टलवर किंवा जवळच्या सामायिक सेवा केंद्रावर तपासा.",
    },
    {
        "id": "scheme-pmfby", "type": "scheme", "crop": "", "state": "all",
        "source": "PMFBY Operational Guidelines (sample)", "publisher": "Government of India",
        "date": "2025-02-01", "licence": "public", "approved": True, "dosage": False,
        "keywords": "pmfby fasal bima crop insurance premium claim loss enrol deadline scheme",
        "en": "Pradhan Mantri Fasal Bima Yojana gives crop insurance against yield loss from natural calamities, pests and diseases. Farmers pay a low fixed premium and enrolment must be completed before the notified cut-off date for each season. Report crop loss quickly through the official helpline or your insurer.",
        "hi": "प्रधानमंत्री फसल बीमा योजना प्राकृतिक आपदा, कीट और रोग से उपज के नुकसान पर फसल बीमा देती है। किसान को कम निश्चित प्रीमियम देना होता है और हर मौसम की अधिसूचित अंतिम तारीख से पहले नामांकन पूरा करना होता है। फसल नुकसान की सूचना आधिकारिक हेल्पलाइन या बीमा कंपनी को जल्दी दें।",
        "mr": "प्रधानमंत्री पीक विमा योजना नैसर्गिक आपत्ती, कीड आणि रोगांमुळे होणाऱ्या उत्पादन नुकसानीवर पीक विमा देते. शेतकऱ्याला कमी निश्चित हप्ता भरावा लागतो आणि प्रत्येक हंगामाच्या अधिसूचित अंतिम तारखेपूर्वी नोंदणी पूर्ण करावी लागते. पिकाच्या नुकसानीची माहिती अधिकृत हेल्पलाइन किंवा विमा कंपनीला लवकर द्या.",
    },
    {
        "id": "scheme-kcc", "type": "scheme", "crop": "", "state": "all",
        "source": "Kisan Credit Card Guidelines (sample)", "publisher": "Government of India / banks",
        "date": "2025-02-10", "licence": "public", "approved": True, "dosage": False,
        "keywords": "kisan credit card kcc loan credit interest bank farmer short term",
        "en": "The Kisan Credit Card gives farmers short-term credit for cultivation and related needs at a concessional interest rate. You can apply at a bank branch or cooperative bank with land records and identity documents. Ask your bank for the current limit and interest terms.",
        "hi": "किसान क्रेडिट कार्ड से किसानों को खेती और संबंधित जरूरतों के लिए रियायती ब्याज पर अल्पकालीन ऋण मिलता है। भूमि रिकॉर्ड और पहचान पत्र के साथ बैंक शाखा या सहकारी बैंक में आवेदन करें। मौजूदा सीमा और ब्याज की शर्तें बैंक से पूछें।",
        "mr": "किसान क्रेडिट कार्डमुळे शेतकऱ्यांना शेती आणि संबंधित गरजांसाठी सवलतीच्या व्याजदराने अल्पमुदतीचे कर्ज मिळते. जमिनीच्या नोंदी आणि ओळखपत्रांसह बँक शाखा किंवा सहकारी बँकेत अर्ज करा. सध्याची मर्यादा आणि व्याजाच्या अटी बँकेकडून विचारून घ्या.",
    },
    {
        "id": "soil-test-1", "type": "advice", "crop": "", "state": "all",
        "source": "Soil Health Card Scheme Note (sample)", "publisher": "Government of India",
        "date": "2025-04-05", "licence": "public", "approved": True, "dosage": False,
        "keywords": "soil test health card nutrients fertilizer recommendation sample",
        "en": "A soil test shows the nutrient status of your field so that fertilizer can be applied as needed. Collect soil from several spots in the field and submit it to the nearest soil testing lab or KVK. The Soil Health Card lists recommendations for your crops.",
        "hi": "मिट्टी की जाँच से खेत में पोषक तत्वों की स्थिति पता चलती है ताकि जरूरत के अनुसार खाद दी जा सके। खेत के कई स्थानों से मिट्टी लेकर नजदीकी मिट्टी जाँच प्रयोगशाला या कृषि विज्ञान केंद्र में जमा करें। मृदा स्वास्थ्य कार्ड में आपकी फसलों के लिए सिफारिशें होती हैं।",
        "mr": "माती परीक्षणामुळे शेतातील अन्नद्रव्यांची स्थिती समजते, त्यामुळे गरजेनुसार खत देता येते. शेतातील अनेक ठिकाणची माती घेऊन जवळच्या माती परीक्षण प्रयोगशाळेत किंवा कृषि विज्ञान केंद्रात जमा करा. मृदा आरोग्य पत्रिकेत तुमच्या पिकांसाठी शिफारसी असतात.",
    },
]

# Glossary: local-language / alias terms -> canonical English terms (Module 4)
GLOSSARY = {
    "कपास": "cotton", "कापूस": "cotton", "कापसाच्या": "cotton", "कापसाची": "cotton", "कापसाचे": "cotton",
    "सोयाबीन": "soybean", "सोयाबीनची": "soybean", "प्याज": "onion", "कांदा": "onion", "कांद्याचे": "onion",
    "पीली": "yellow", "पीला": "yellow", "पीले": "yellow", "पिवळी": "yellow", "पिवळे": "yellow", "पिवळा": "yellow",
    "पत्ती": "leaves", "पत्तियां": "leaves", "पत्तियाँ": "leaves", "पत्तियों": "leaves", "पाने": "leaves", "पानं": "leaves",
    "कीट": "pest", "कीड": "pest", "किडी": "pest", "रोग": "disease",
    "भाव": "price", "दर": "price", "कीमत": "price", "बाजार": "price", "मंडी": "mandi", "बाजारभाव": "price",
    "मौसम": "weather", "हवामान": "weather", "बारिश": "rain", "पाऊस": "rain", "बारिश": "rain",
    "योजना": "scheme", "बीमा": "insurance", "विमा": "insurance", "कर्ज": "loan", "ऋण": "loan",
    "बुवाई": "sowing", "पेरणी": "sowing", "भंडारण": "storage", "साठवण": "storage", "साठवू": "storage",
    "मिट्टी": "soil", "माती": "soil", "खाद": "fertilizer", "खत": "fertilizer",
    "पुणे": "pune", "नागपुर": "nagpur", "नागपूर": "nagpur", "नाशिक": "nashik", "लातूर": "latur", "अकोला": "akola",
    "औरंगाबाद": "aurangabad", "जळगाव": "jalgaon", "सोलापूर": "solapur",
    "गेहूं": "wheat", "गहू": "wheat", "टमाटर": "tomato", "टोमॅटो": "tomato", "तूर": "tur", "तुअर": "tur",
    "पीएम": "pm", "किसान": "kisan", "कापस": "cotton", "सोयाबीन": "soybean", "कितना": "how", "किती": "how",
}

# Sample mandi prices (Rs/quintal). In production this tool calls Agmarknet / e-NAM.
MANDI_SAMPLE = {
    ("onion", "pune"): 1450, ("onion", "nashik"): 1380, ("onion", "solapur"): 1320,
    ("cotton", "akola"): 7050, ("cotton", "nagpur"): 7120, ("cotton", "jalgaon"): 7000,
    ("soybean", "latur"): 4620, ("soybean", "nagpur"): 4580, ("soybean", "akola"): 4600,
    ("tur", "latur"): 7300, ("wheat", "pune"): 2480, ("tomato", "pune"): 1800,
}
MANDI_SAMPLE_DATE = "2026-11-24"

LOCATIONS = {  # lat, lon for Open-Meteo
    "pune": (18.52, 73.86), "nagpur": (21.15, 79.09), "nashik": (19.99, 73.79),
    "latur": (18.40, 76.56), "akola": (20.71, 77.00), "aurangabad": (19.88, 75.34),
    "jalgaon": (21.00, 75.57), "solapur": (17.66, 75.91),
}
