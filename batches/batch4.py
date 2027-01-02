"""Batch 4 of the CG Sudhi publish queue (keys are sha1(link)[:6])."""

SUMMARIES = {
    "35354e": (
        "बलरामपुर पुलिस ने वर्ष 2026 का रिपोर्ट कार्ड जारी करते हुए बताया कि हत्या के मामलों में 24 प्रतिशत की कमी आई है। नशे के खिलाफ कार्रवाई में 17.37 करोड़ रुपये के मादक पदार्थ जब्त किए गए।",
        "Balrampur police's 2026 report card records a 24 per cent fall in murder cases, while its drive against drugs led to the seizure of narcotics worth Rs 17.37 crore.",
    ),
    "62b9e9": (
        "कोरबा के झगरहा-कोरकोमा रोड पर अधूरे पुल के पास सड़क के गड्ढे में तेज रफ्तार मारुति वैन गिर जाने से तीन युवक घायल हुए और एक युवक कैबिन में फंस गया, जिसे दो घंटे बाद बाहर निकाला गया।",
        "A speeding Maruti van fell into a pit near an unfinished bridge on the Jhagarha-Korkoma road in Korba, injuring three young men; one trapped in the cabin was freed after two hours of rescue work.",
    ),
    "ae0424": (
        "कबीरधाम में मध्यप्रदेश के बालाघाट से अवैध रूप से धान ले जाती एक पिकअप पकड़ी गई, जिसमें 60 बोरियों में 25 क्विंटल धान मिला। वाहन को जब्त कर मामला दर्ज किया गया है।",
        "In Kabirdham, a pickup carrying paddy illegally from Balaghat in Madhya Pradesh was intercepted, and 25 quintals of paddy was found in 60 sacks. The vehicle was seized and a case registered.",
    ),
    "72d0cd": (
        "रायपुर पुलिस कमिश्नरेट के 2026 के रिपोर्ट कार्ड के मुताबिक हत्या के 44 में से 43 मामले सुलझाए गए और सड़क हादसों में मौतों में कमी आई है। एनडीपीएस के 257 प्रकरणों में 478 आरोपी गिरफ्तार किए गए और 13.44 करोड़ रुपये का माल जब्त हुआ।",
        "Raipur police's 2026 report card shows 43 of 44 murder cases solved and a decline in road accident deaths. It also records 478 arrests in 257 NDPS cases with property worth Rs 13.44 crore seized.",
    ),
    "5a8b67": (
        "धरसींवा जनपद पंचायत में उपाध्यक्ष दिनेश खुंटे के खिलाफ अविश्वास प्रस्ताव पर हाई कोर्ट की रोक के 24 घंटे बाद नया आदेश जारी हुआ है, जिससे शासन-प्रशासन के रुख पर सवाल उठ रहे हैं।",
        "A day after the high court stayed a no-confidence motion against Dharsiwa janpad panchayat vice-president Dinesh Khunte, a fresh order has been issued, raising questions over the administration's stand.",
    ),
    "1b384a": (
        "बिलासपुर में डीएमएफ से 127 करोड़ रुपये के कार्यों को मंजूरी मिली है, जिसमें शिक्षा पर 30 करोड़ और स्वास्थ्य पर 11 करोड़ रुपये खर्च होंगे। हर क्षेत्र में बहुउद्देश्यीय भवन बनाए जाएंगे।",
        "Works worth Rs 127 crore have been approved from DMF funds in Bilaspur, including Rs 30 crore for education and Rs 11 crore for health. Multi-purpose buildings will come up in every block.",
    ),
    "3fe4af": (
        "महानदी जल विवाद पर ट्रिब्यूनल में सुनवाई पूरी हो गई है और फैसला अगली तारीख तक सुरक्षित रखा गया है, जबकि ट्रिब्यूनल का कार्यकाल 13 जनवरी को समाप्त हो रहा है।",
        "The Mahanadi water dispute tribunal has concluded hearings and reserved its verdict, even as its term ends on 13 January.",
    ),
    "36d1a8": (
        "कांकेर के घोटिया में सड़क पर गिरे एक व्यापारी के तीन लाख रुपये से अधिक ईंट भट्ठा मजदूर राधेश्याम मंडावी ने लौटा दिए, जिसके बाद पुलिस ने उन्हें सम्मानित किया।",
        "Radheshyam Mandavi, a brick kiln worker in Ghotiya, Kanker, returned more than Rs 3 lakh a trader had dropped on the road, and was felicitated by police for his honesty.",
    ),
    "e73375": (
        "कोरबा के डोंगानाला की ग्रामीण महिलाएं जंगल की जड़ी-बूटियों से 30 से अधिक औषधियां बनाकर सालाना 45 लाख रुपये और अब तक 26.11 करोड़ रुपये का कारोबार कर चुकी हैं।",
        "Women of Donganala in Korba make more than 30 medicines from forest herbs and now do business worth Rs 45 lakh a year, having turned over Rs 26.11 crore so far.",
    ),
    "c1bcb2": (
        "जांजगीर की पोंडी दलहा सहकारी समिति के तीन कर्मचारियों की बर्खास्तगी दो उच्च अधिकारियों ने रद्द कर दी, फिर भी चार महीने से उनकी बहाली अटकी हुई है और वे दफ्तरों के चक्कर लगा रहे हैं।",
        "Two senior officials cancelled the dismissal of three employees of the Pondi Dalha cooperative society in Janjgir, yet their reinstatement has been pending for four months.",
    ),
    "f964a6": (
        "राजनांदगांव के रेवाडीह में श्री सांई बुनकर समिति से 370 परिवारों ने हाथकरघा उद्योग से आत्मनिर्भरता हासिल की है। वर्दी, गणवेश और साड़ियों के उत्पादन से हर परिवार को 15 से 20 हजार रुपये मासिक कमाई हो रही है।",
        "At Revadih in Rajnandgaon, 370 families have become self-reliant through handloom work with the Sai Bunkar Samiti, earning Rs 15,000-20,000 a month by weaving uniforms and sarees.",
    ),
    "50e4d6": (
        "सर्व आदिवासी समाज ने आरोप लगाया है कि राहुल गांधी ने राजनीतिक लाभ के लिए आदिवासी आंदोलन को हाईजैक करने की कोशिश की है। विधानसभा घेराव के बाद आंदोलन के नेतृत्व और राजनीतिक समर्थन को लेकर विवाद खड़ा हो गया है।",
        "The Sarv Adivasi Samaj has accused Rahul Gandhi of trying to hijack the tribal movement for political gain, amid a row over the leadership of the agitation after the assembly siege.",
    ),
    "2e8782": (
        "सूरजपुर में सर्व आदिवासी समाज ने पदोन्नति, 32 प्रतिशत आरक्षण और पेसा कानून सहित सात सवालों पर सरकार को घेरते हुए राज्यपाल से तत्काल हस्तक्षेप की मांग की है।",
        "In Surguja, the Sarv Adivasi Samaj confronted the government on seven demands including promotions, 32 per cent reservation and the PESA law, and asked the governor to intervene.",
    ),
    "ac0335": (
        "छत्तीसगढ़ हाई कोर्ट ने दिव्यांग आवेदक के बस परमिट आवेदन को लंबित रखने पर नाराजगी जताते हुए क्षेत्रीय परिवहन प्राधिकरण को 30 दिन के भीतर फैसला करने का निर्देश दिया है।",
        "Upset that a disabled applicant's bus permit plea was kept pending, the Chhattisgarh High Court has directed the regional transport authority to decide it within 30 days.",
    ),
    "ff6943": (
        "बिलासपुर के टिकरापारा स्थित मामा-भांजा तालाब की 5.6 एकड़ जमीन का हाई कोर्ट के आदेश पर सीमांकन शुरू होते ही 250 परिवारों में अपनी छत छिनने की दहशत है और लोग हाथों में कागजात लेकर डटे हैं।",
        "Demarcation of 5.6 acres of Mama-Bhanja talab land in Tikrapara, Bilaspur, ordered by the high court, has left 250 families fearing eviction and they are turning up with their documents.",
    ),
    "6c9a01": (
        "कोरबा के ग्राम गीतकुवारी में बांध के पानी के सिंचाई शुल्क में भेदभाव पर सवाल उठाने से नाराज ग्रामीणों ने एक किसान और उसके पिता के साथ मारपीट की, जिससे विवाद गहरा गया है।",
        "In Geetkuwari village of Korba, villagers angered by a question over discrimination in irrigation charges from a dam assaulted a farmer and his father, deepening the dispute.",
    ),
    "1da209": (
        "छत्तीसगढ़ पुलिस मुख्यालय ने 15 अधिकारियों को प्रमोशन देते हुए सूबेदार और सब इंस्पेक्टर रैंक के अफसरों को इंस्पेक्टर बनाया है। नए साल से पहले यह पदोन्नति का तोहफा दिया गया।",
        "Chhattisgarh police headquarters has promoted 15 officers, elevating subedars and sub-inspectors to inspector rank ahead of the new year.",
    ),
    "da37a6": (
        "रायपुर के धनेली नाला के पास ट्रक की चपेट में आने से 33 वर्षीय रमा निर्मलकर की मौत हो गई, जिसके बाद मुआवजे की मांग को लेकर ग्रामीणों ने रिंग रोड-3 पर चक्काजाम कर दिया और जाम लग गया।",
        "Rama Nirmalkar, 33, was killed when a truck hit her near Dhaneli Nala in Raipur, prompting villagers to block Ring Road-3 demanding compensation.",
    ),
}

MERGE = {}

SKIP = {
    "3edea2": "Sarona derailment already live as the merged article a089",
    "1806b5": "Sarona derailment already live as the merged article a089",
    "b07ae0": "tiger reserve safari already live",
    "3eaa3e": "tiger reserve safari already live",
    "c54ee7": "IPS promotion already live",
    "bad4fa": "IPS promotion already live",
    "7e86d5": "IPS promotion already live",
    "08768e": "IFS promotion already live",
    "a67cf5": "rabi crop insurance extension already live",
    "b803b6": "Pedakorma village electricity already live",
    "df5331": "Balodabazar dhaba murder already live",
}
