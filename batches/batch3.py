"""Batch 3 of the CG Sudhi publish queue (keys are sha1(link)[:6])."""

SUMMARIES = {
    "3d5f7b": (
        "छत्तीसगढ़ हाई कोर्ट के छह नए जजों की शपथ में देरी से वरिष्ठता प्रभावित होने की आशंका पर एक सीनियर एडवोकेट ने राज्यपाल को पत्र लिखकर हस्तक्षेप की मांग की है।",
        "Apprehending that a delay in administering oath to six new Chhattisgarh High Court judges will upset seniority, a senior advocate has written to the governor seeking intervention.",
    ),
    "ef786e": (
        "कोरबा के मोरगा में 2.78 करोड़ रुपये की लागत से 33 केवी उपकेंद्र बन रहा है, जिसके नए साल में शुरू होने से वनांचल के दर्जनों गांवों को लो वोल्टेज की समस्या से राहत मिलेगी।",
        "A 33 kV substation is being built at Morga in Korba at a cost of Rs 2.78 crore; once it starts this new year, dozens of forest villages will be freed from low-voltage problems.",
    ),
    "7bc2cd": (
        "छत्तीसगढ़ की साय सरकार ने एक जनवरी से 31 मार्च 2027 तक पूरे प्रदेश में राष्ट्रीय सुरक्षा अधिनियम (एनएसए) लागू कर दिया है, जिसके तहत सभी 33 जिलों के कलेक्टरों को विशेष अधिकार दिए गए हैं। कानून-व्यवस्था को लेकर यह सख्त कदम उठाया गया है।",
        "The Sai government has enforced the National Security Act across Chhattisgarh from 1 January to 31 March 2027, giving collectors of all 33 districts special powers. The government described it as a firm step on law and order.",
    ),
    "38243f": (
        "दुर्ग की नेवई पुलिस ने बैकुंठधाम मंदिर के पास गांजा बेचने की फिराक में खड़े दो युवकों साहस नायक (20) और शुभमदीप (25) को गिरफ्तार किया है। उनके पास से 2.76 किलो गांजा और एक बाइक जब्त की गई है।",
        "Nevai police in Durg arrested Sahas Nayak, 20, and Shubhamdeep, 25, who were waiting to sell ganja near Baikunthdham temple. Police seized 2.76 kg of ganja and a motorcycle.",
    ),
    "74383d": (
        "बीजापुर के इंद्रावती टाइगर रिजर्व में एक जनवरी से बाघ संरक्षण के लिए 'डुआल थानम' अभियान शुरू हुआ है, जिसके तहत तीन महीनों में 173 गांवों में 1,038 चौपाल लगाकर गोंडी और हल्बी में संवाद किया जाएगा।",
        "The 'Dual Thanam' campaign for tiger conservation began on 1 January in Bijapur's Indravati tiger reserve. Over three months, 1,038 village chaupals will be held in 173 villages, in Gondi and Halbi.",
    ),
    "fdc40a": (
        "कोरबा में साल के आखिरी दिन दो सड़क हादसों में चार लोग घायल हुए, जिनमें तीन की हालत गंभीर है, जबकि 2026 में जिले में सड़क हादसों में 400 से अधिक लोगों की मौत हुई। आंकड़े सड़क सुरक्षा पर सवाल खड़े कर रहे हैं।",
        "Two road accidents on the last day of the year left four people injured in Korba, three of them seriously, while more than 400 people died in road accidents in the district during 2026.",
    ),
    "2583ac": (
        "छत्तीसगढ़ माध्यमिक शिक्षा मंडल की 10वीं और 12वीं की प्रैक्टिकल परीक्षाएं एक से 20 जनवरी तक होंगी और अंक 31 जनवरी तक ऑनलाइन अपलोड करने होंगे। देरी या गलती पर पोर्टल दोबारा खुलवाने के लिए स्कूलों को प्रतिदिन एक हजार रुपये जुर्माना देना होगा।",
        "CGBSE practical exams for Classes 10 and 12 will run from 1 to 20 January, with marks to be uploaded online by 31 January. Schools that delay or err and need the portal reopened will pay a Rs 1,000 penalty per day.",
    ),
}

MERGE = {}
SKIP = {}
