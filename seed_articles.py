"""Seed the append-only article archive (data/articles.jsonl).

Run: python3 seed_articles.py

Existing records are never modified or removed: only article IDs not already
present in data/articles.jsonl are appended. This preserves every article
that has ever been published on the site.

Each record stores the article's full Hindi headline, its original publication
date/time (IST), a single-paragraph Hindi and English summary derived from
the full article text, and all source page URLs. An article is only
published once one image with publisher credit has been attached.
"""

import json
import os

ARTICLES = [
    {
        "id": "a001",
        "published_at": "2027-01-02T09:57:36+05:30",
        "headline_hi": "372 दिन के आंदोलन के बाद सरकार की पहल, रतनपुर पहुंचे शिक्षा विभाग के अधिकारी, रायपुर में अभ्यर्थियों से होगी पहली बैठक",
        "summary_hi": "सहायक शिक्षकों के 2,300 रिक्त पदों पर नियुक्ति की मांग को लेकर 372 दिनों से आंदोलन कर रहे डीएड अभ्यर्थियों के मामले में शिक्षा विभाग ने पहल की है। रायपुर से दिल्ली तक पदयात्रा शुरू करने के बीच विभाग के अधिकारी रतनपुर पहुंचकर अभ्यर्थियों से बातचीत कर रहे हैं और एक प्रतिनिधिमंडल को रायपुर लाया जा रहा है, जहां पहली बैठक के बाद शिक्षा मंत्री गजेन्द्र यादव से मुलाकात प्रस्तावित है। इससे पहले अभ्यर्थी छह दिनों में 130 किलोमीटर पैदल चलकर बिलासपुर पहुंचे थे, जहां उन्होंने हाईकोर्ट के सामने दंडवत होकर न्याय की गुहार लगाई थी; उनका कहना है कि इन रिक्त पदों में 1,600 से अधिक आदिवासी अभ्यर्थियों के लिए हैं।",
        "summary_en": "The Education Department has initiated talks with D.Ed. candidates who have been protesting for 372 days demanding appointments to 2,300 vacant assistant teacher posts. As the candidates began a march from Raipur towards Delhi, department officials reached Ratanpur to speak with them, and a delegation is being brought to Raipur for a first round of talks followed by a proposed meeting with Education Minister Gajendra Yadav. Earlier, the candidates walked 130 kilometres over six days to Bilaspur and staged a protest in front of the High Court, saying that more than 1,600 of the vacant posts are reserved for tribal candidates.",
        "sources": [
            {
                "name": "Vistaar News",
                "url": "https://vistaarnews.com/chhattisgarh/raipur/raipur-chhattisgarh-education-department-officials-meet-ded-candidates-in-ratanpur-first-round-talks-in-raipur/",
                "published_at": "2027-01-02T13:01:17+05:30"
            },
            {
                "name": "Dainik Bhaskar",
                "url": "https://www.bhaskar.com/g/local/chhattisgarh/bilaspur/news/bilaspur-ded-candidates-protest-mahamaya-temple-education-minister-140172133.html",
                "published_at": "2027-01-02T09:57:36+05:30"
            },
            {
                "name": "Lalluram",
                "url": "https://lalluram.com/bilaspur-news-update-justice-march-by-d-ed-candidates-reaches-ratanpur-mahamaya-temple-read-more/",
                "published_at": "2027-01-02T10:10:32+05:30"
            }
        ]
    },
    {
        "id": "a002",
        "published_at": "2027-01-02T13:01:11+05:30",
        "headline_hi": "CG Anganwadi News: अब टीचर की तरह बच्चों को पढ़ाएंगी आंगनबाड़ी कार्यकर्ता, 99 हजार को मिलेगी ट्रेनिंग",
        "summary_hi": "छत्तीसगढ़ के 52,474 आंगनबाड़ी केंद्रों की 99 हजार कार्यकर्ताओं और सहायिकाओं को अब शिक्षकों जैसा प्रशिक्षण मिलेगा। सत्र 2027-28 से 12वीं पास कर्मियों के लिए 450 घंटे का सर्टिफिकेट कोर्स और कम योग्यता वालों के लिए 900 घंटे का डिप्लोमा कोर्स शुरू होगा, जिसका पाठ्यक्रम राज्य शिक्षा अनुसंधान एवं प्रशिक्षण परिषद (SCERT) तैयार कर रही है।",
        "summary_en": "Around 99,000 Anganwadi workers and helpers across 52,474 centres in Chhattisgarh will now receive teacher-like training. From the 2027-28 session, Class 12 pass personnel will undergo a 450-hour certificate course while those with lower qualifications will take a 900-hour diploma course, with the curriculum being prepared by the State Council of Educational Research and Training (SCERT).",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/raipur-cg-anganwadi-news-anganwadi-workers-will-now-teach-children-like-teachers-99-thousand-will-get-training-8488114",
                "published_at": "2027-01-02T13:01:11+05:30"
            }
        ]
    },
    {
        "id": "a004",
        "published_at": "2027-01-02T09:27:36+05:30",
        "headline_hi": "बीरगांव निगम: क्रॉस वोटिंग की आशंका पर कांग्रेस ने की अपने 24 पार्षदों की बाड़ाबंदी",
        "summary_hi": "बीरगांव नगर निगम में सभापति चुनाव से पहले क्रॉस वोटिंग और ‘हॉर्स ट्रेडिंग’ की आशंका के बीच कांग्रेस ने अपने 24 पार्षदों को सुरक्षित रखा है। जिलाध्यक्ष ने आरोप लगाया कि बीजेपी पार्षदों से संपर्क कर रही है और बताया कि ये पार्षद 4 जनवरी को लौटेंगे।",
        "summary_en": "Ahead of the chairman election in the Birgaon municipal corporation, the Congress has kept its 24 corporators under guard amid fears of cross-voting and horse-trading. The district party president alleged that the BJP was contacting the corporators and said they would return on 4 January.",
        "sources": [
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/birgaon-corporation-congress-barricades-its-24-councilors-on-fear-of-cross-voting-2027-01-02",
                "published_at": "2027-01-02T12:48:34+05:30"
            },
            {
                "name": "Dainik Bhaskar",
                "url": "https://www.bhaskar.com/g/local/chhattisgarh/raipur/news/birgaon-congress-corporators-horse-trading-fear-raipur-politics-140171980.html",
                "published_at": "2027-01-02T09:27:36+05:30"
            }
        ]
    },
    {
        "id": "a005",
        "published_at": "2027-01-02T12:40:00+05:30",
        "headline_hi": "Private School Fee Hike: छत्तीसगढ़ में निजी स्कूल बढ़ाना चाहते हैं फीस, 500 से ज्यादा स्कूलों ने मांगी अनुमति",
        "summary_hi": "नए शिक्षा सत्र से पहले रायपुर के 500 से अधिक निजी स्कूलों ने फीस बढ़ाने की अनुमति के लिए जिला शिक्षा अधिकारी कार्यालय में आवेदन जमा किए हैं और आवेदनों की संख्या बढ़ने की संभावना है। नियमों के तहत स्कूल अपनी 10 सदस्यीय फीस निर्धारण समिति से प्रस्ताव पारित कराकर वर्ष में अधिकतम 8 प्रतिशत तक फीस बढ़ा सकते हैं, जिसमें शिक्षा विभाग के केवल दो प्रतिनिधि होते हैं। अभिभावकों को चिंता है कि ट्यूशन फीस के अलावा प्रवेश शुल्क, बस किराया और अन्य शुल्क भी बढ़ेंगे, खासकर एक से अधिक बच्चों वाले परिवारों पर इसका बोझ ज्यादा पड़ेगा।",
        "summary_en": "More than 500 private schools in Raipur have submitted applications to the District Education Officer's office seeking permission to raise fees for the upcoming academic session, and more applications are expected. Under the rules, schools can increase fees by up to 8 per cent a year after passing a proposal in their 10-member fee determination committee, which includes only two representatives of the Education Department. Parents are concerned that admission charges, bus fares and other levies will also rise, hitting families with more than one child especially hard.",
        "sources": [
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/raipur-news/cg-private-school-fee-hike-21402368",
                "published_at": "2027-01-02T12:40:00+05:30"
            }
        ]
    },
    {
        "id": "a006",
        "published_at": "2027-01-02T12:38:26+05:30",
        "headline_hi": "सीजी: सड़क हादसे में घायल 5 साल की बच्ची के लिए कलेक्टर बनीं मददगार, अपने सरकारी वाहन से पहुंचाया अस्पताल",
        "summary_hi": "सारंगढ़-बिलाईगढ़ जिले में सड़क दुर्घटना में घायल पांच वर्षीय ख्वाहिश बर्मन की मदद के लिए कलेक्टर पद्मिनी भोई साहू ने तुरंत अपना वाहन रुकवाया और बच्ची को सरकारी गाड़ी से जिला अस्पताल सारंगढ़ पहुंचाया। कलेक्टर वहां रुककर चिकित्सकों से प्राथमिक उपचार कराया और बेहतर इलाज के लिए मेडिकल कॉलेज रायगढ़ में उपचार की व्यवस्था सुनिश्चित कराई।",
        "summary_en": "In Sarangarh-Bilaigarh district, Collector Padmini Bhoi Sahu stopped her vehicle to help five-year-old Khwahish Barman, who was injured in a road accident, and took the child to the district hospital in her official car. She stayed there to arrange first aid from doctors and ensured further treatment at the medical college in Raigarh.",
        "sources": [
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/collector-helps-5-year-old-girl-injured-in-road-accident-takes-her-to-hospital-in-her-official-vehicle-2027-01-02",
                "published_at": "2027-01-02T12:38:26+05:30"
            }
        ]
    },
    {
        "id": "a007",
        "published_at": "2027-01-02T09:47:21+05:30",
        "headline_hi": "महानदी जल विवाद की सुनवाई पूरी, 6 जनवरी को फैसला संभव",
        "summary_hi": "छत्तीसगढ़ और ओडिशा के बीच एक दशक से चल रहे महानदी जल विवाद पर महानदी जल विवाद न्यायाधिकरण ने शुक्रवार को अंतिम सुनवाई पूरी कर फैसला सुरक्षित रख लिया है, जो 6 जनवरी को आ सकता है। दोनों राज्यों ने 28 दिसंबर को केंद्रीय गृह मंत्री अमित शाह और जल शक्ति मंत्री सीआर पाटिल की मौजूदगी में समझौते पर हस्ताक्षर किए थे और सीडब्ल्यूसी की विस्तारित तकनीकी समिति की रिपोर्ट स्वीकार की है। छत्तीसगढ़ को करीब 70 फीसदी पानी मिलने की उम्मीद है, जबकि ओडिशा ने गैर-मानसून अवधि में 17.40 लाख एकड़ फुट पानी की मांग की है; न्यायाधिकरण का कार्यकाल 13 जनवरी को समाप्त हो रहा है।",
        "summary_en": "The Mahanadi Water Disputes Tribunal has completed its final hearing in the decade-long dispute between Chhattisgarh and Odisha and reserved its verdict, which is likely on 6 January. Both states signed an agreement on 28 December in the presence of Union Home Minister Amit Shah and Water Resources Minister C. R. Patil, accepting the report of the CWC's extended technical committee. Chhattisgarh expects around 70 per cent of the water, while Odisha has demanded 17.40 lakh acre-feet for the non-monsoon period; the tribunal's term ends on 13 January.",
        "sources": [
            {
                "name": "Vistaar News",
                "url": "https://vistaarnews.com/chhattisgarh/raipur/raipur-mahanadi-water-dispute-tribunal-completes-final-hearing-verdict-likely-on-january-6-2027/",
                "published_at": "2027-01-02T12:35:27+05:30"
            },
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/raipur/verdict-on-the-mahanadi-water-dispute-to-be-delivered-on-january-6-2027-01-02",
                "published_at": "2027-01-02T09:47:21+05:30"
            }
        ]
    },
    {
        "id": "a008",
        "published_at": "2027-01-02T12:28:14+05:30",
        "headline_hi": "धान किसानों को तोहफा अब हर एकड़ पर मिलेंगे 13839 रुपये, जानिए छत्तीसगढ़ में किन्हें और कैसे मिलेगी यह रकम",
        "summary_hi": "प्राकृतिक आपदा से धान की पूरी फसल नष्ट होने वाले किसानों को छत्तीसगढ़ सरकार ने कृषक उन्नति योजना के तहत 13,839 रुपये प्रति एकड़ आदान सहायता देने का प्रावधान किया है, भले ही वे उपज मंडी या खरीदी केंद्र पर बेच न पाए हों। पात्रता के लिए फसल का शत-प्रतिशत नष्ट होना, एग्रीस्टैक पंजीयन या डिजिटल क्रॉप सर्वे से रकबे का सरकारी सत्यापन और जिला कलेक्टर द्वारा अधिकृत अधिकारी का प्रमाण-पत्र आवश्यक है; आवेदन धान उपार्जन पोर्टल, सहकारी समिति या लैम्प्स के माध्यम से जमा किए जा सकते हैं। एक ही खसरे पर धान बेचने के बाद दोबारा यह लाभ नहीं मिलेगा और खरीफ विपणन वर्ष 2026-27 के लिए 27.50 लाख किसानों को लाभ पहुंचाने का अनुमान है।",
        "summary_en": "The Chhattisgarh government has extended input assistance of Rs 13,839 per acre under the Krishak Unnati Yojana to farmers whose entire paddy crop was destroyed by a natural calamity, even if they could not sell any produce at a mandi or procurement centre. Eligibility requires total crop loss, verification of the cultivated area through AgriStack registration or digital crop survey, and a certificate from an officer authorised by the district collector; applications can be filed through the paddy procurement portal, cooperative societies or LAMPS. The benefit cannot be claimed again on the same land parcel where paddy was sold, and the state estimates 27.50 lakh farmers will benefit in the 2026-27 marketing year.",
        "sources": [
            {
                "name": "IBC24 News",
                "url": "https://www.ibc24.in/chhattisgarh/raipur/chhattisgarh-paddy-crop-loss-13839-per-acre-krishak-unnati-yojana-3876759.html",
                "published_at": "2027-01-02T12:28:14+05:30"
            }
        ]
    },
    {
        "id": "a009",
        "published_at": "2027-01-02T12:27:34+05:30",
        "headline_hi": "राहुल गांधी के छत्तीसगढ़ दौरे से पहले गरमाई सियासत : BJP विधायक पुरंदर मिश्रा ने दागे सवाल, बोले- पहले बताएं गोत्र, जाति, पिता और दादा का नाम",
        "summary_hi": "कांग्रेस नेता राहुल गांधी के संभावित छत्तीसगढ़ दौरे को लेकर राजनीति गरम हो गई है। भाजपा विधायक पुरंदर मिश्रा ने पूछा है कि राहुल गांधी को राज्य आने की क्या जरूरत है और कांग्रेस आदिवासियों को आपस में लड़ाकर क्या हासिल करना चाहती है; उन्होंने कहा कि दौरे से पहले वह अपना गोत्र, जाति, पिता और दादा का नाम बताएं। जनवरी 2027 के पहले सप्ताह में रायपुर में जनसभा की संभावना है, हालांकि तारीख और स्थान की आधिकारिक घोषणा नहीं हुई है, जबकि प्रदेश कांग्रेस ने 42 विधानसभा क्षेत्रों में कार्यक्रम प्रभारियों की नियुक्ति कर दी है।",
        "summary_en": "Politics has heated up ahead of Congress leader Rahul Gandhi's likely visit to Chhattisgarh. BJP MLA Purandar Mishra asked why Gandhi needs to come to the state and what the Congress wants to achieve by pitting tribals against each other, saying he should first disclose his gotra, caste, father's and grandfather's names. A public rally in Raipur is possible in the first week of January 2027, though the date and venue have not been officially announced, while the state Congress has appointed programme in-charges in 42 assembly segments.",
        "sources": [
            {
                "name": "Lalluram",
                "url": "https://lalluram.com/ahead-of-rahul-gandhis-visit-bjp-mla-purandar-mishra-raises-questions/",
                "published_at": "2027-01-02T12:27:34+05:30"
            }
        ]
    },
    {
        "id": "a010",
        "published_at": "2027-01-02T12:16:27+05:30",
        "headline_hi": "दुर्ग के ठेंगाभाट में मंडई मेले में पुरानी रंजिश को लेकर खूनी संघर्ष, महिला समेत पांच घायल; एक गंभीर",
        "summary_hi": "दुर्ग जिले के ग्राम ठेंगाभाट में नववर्ष पर आयोजित मंडई मेले के दौरान पुरानी रंजिश को लेकर कुल्हाड़ी और लाठियों से हिंसक संघर्ष हुआ, जिसमें एक महिला समेत पांच लोग घायल हुए और एक की हालत गंभीर बताई गई है।",
        "summary_en": "A violent clash over an old enmity broke out with axes and sticks during the Mandai fair held on the new year at Thengabhat village in Durg district, leaving five people including a woman injured; one of the injured is reported to be in serious condition.",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/durg-durg-clash-at-madai-fair-leaves-five-injured-woman-critical-after-axe-and-stick-attack-8488100",
                "published_at": "2027-01-02T12:16:27+05:30"
            }
        ]
    },
    {
        "id": "a011",
        "published_at": "2027-01-02T09:34:54+05:30",
        "headline_hi": "छत्तीसगढ़ के पूर्व मंत्री और BJP विधायक की मां का निधन, AIIMS में ली आखिरी सांस, राजनीतिक जगत में शोक की लहर",
        "summary_hi": "अंतागढ़ विधानसभा क्षेत्र से भाजपा विधायक विक्रम देव उसेंडी की मां सोमबती उसेंडी का शनिवार सुबह रायपुर के अखिल भारतीय आयुर्विज्ञान संस्थान (AIIMS) में निधन हो गया। उनका अंतिम संस्कार आज दोपहर 2 बजे कांकेर जिले के अंतागढ़ क्षेत्र स्थित गृह ग्राम बोंदानार में होगा। मुख्यमंत्री विष्णु देव साय समेत राजनीतिक और सामाजिक क्षेत्र के लोगों ने शोक व्यक्त किया है।",
        "summary_en": "Somabati Usendi, mother of BJP MLA Vikram Deo Usendi from the Antagarh assembly constituency, passed away on Saturday morning at the All India Institute of Medical Sciences (AIIMS) in Raipur. Her last rites will be held at 2 pm today at her native village Bondanar in the Antagarh area of Kanker district. Chief Minister Vishnu Deo Sai and leaders from political and social circles have expressed grief.",
        "sources": [
            {
                "name": "IBC24 News",
                "url": "https://www.ibc24.in/chhattisgarh/raipur/chhattisgarh-bjp-mla-vikram-deo-usendi-mother-somabati-usendi-death-3876751.html",
                "published_at": "2027-01-02T12:16:14+05:30"
            },
            {
                "name": "Lalluram",
                "url": "https://lalluram.com/bjp-mla-vikram-usendi-mother-som-bati-passes-away-aiims-raipur-last-rites-today/",
                "published_at": "2027-01-02T09:34:54+05:30"
            }
        ]
    },
    {
        "id": "a012",
        "published_at": "2027-01-02T11:43:53+05:30",
        "headline_hi": "PM Modi Rojgar Mela 2027: नए साल में युवाओं की हुई बल्ले-बल्ले, PM मोदी ने दी बड़ी सौगात, 71 हजार युवाओं को नौकरी के साथ मिला करोड़ों का तोहफा!",
        "summary_hi": "प्रधानमंत्री नरेंद्र मोदी ने 21वें रोजगार मेले के तहत वीडियो कॉन्फ्रेंसिंग से देशभर के 71 हजार से अधिक युवाओं को नियुक्ति पत्र वितरित किए और प्रधानमंत्री विकसित भारत रोजगार योजना के अंतर्गत करीब 3,900 करोड़ रुपये की प्रोत्साहन राशि जारी की। रायपुर के एम्स में आयोजित कार्यक्रम में केंद्रीय राज्य मंत्री तोखन साहू उपस्थित रहे और छत्तीसगढ़ के 161 युवाओं को डाक, रेलवे व सीआरपीएफ समेत केंद्रीय विभागों में नियुक्ति मिली। पीएम मोदी ने कहा कि ग्रुप-सी व ग्रुप-डी भर्तियों से इंटरव्यू समाप्त कर दिया गया है और योजना के 16 महीनों में 50 लाख नए रोजगार बने हैं।",
        "summary_en": "Prime Minister Narendra Modi distributed appointment letters to over 71,000 young people across the country via video conferencing at the 21st Employment Fair and released around Rs 3,900 crore in incentives under the PM Viksit Bharat Rojgar Yojana. At the Raipur AIIMS venue, Union Minister of State Tokhan Sahu attended and 161 youths from Chhattisgarh received appointments in central departments including the Postal Department, Railways and CRPF. Modi said interviews have been scrapped for Group C and D recruitments and that 50 lakh new jobs have been created in the scheme's 16 months.",
        "sources": [
            {
                "name": "Bansal News",
                "url": "https://bansalnews.com/country/pm-modi-rojgar-mela-71000-government-jobs-3900-crore-pm-vbry-scheme-zhg-12978755",
                "published_at": "2027-01-02T12:14:58+05:30"
            },
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/pm-narendra-modi-to-hold-virtual-discussion-read-here-today-programs-2027-01-02",
                "published_at": "2027-01-02T11:43:53+05:30"
            }
        ]
    },
    {
        "id": "a013",
        "published_at": "2027-01-02T12:14:58+05:30",
        "headline_hi": "CG High Court Transfer: हाईकोर्ट में बड़ा प्रशासनिक फेरबदल! रजिस्ट्रार जनरल समेत 3 अधिकारियों का हुआ ट्रांसफर, देखें किसे मिली कौनसी पोस्ट?",
        "summary_hi": "छत्तीसगढ़ हाईकोर्ट में प्रशासनिक फेरबदल हुआ है। रजिस्ट्रार जनरल रजनीश श्रीवास्तव को ओएसडी नियुक्त किया गया है, राम कुमार तिवारी को प्रभारी रजिस्ट्रार जनरल की जिम्मेदारी सौंपी गई है, और रायपुर के जिला एवं सत्र न्यायाधीश बलराम प्रसाद वर्मा का स्थानांतरित कर हाईकोर्ट में ओएसडी बनाया गया है। तीनों को नई जिम्मेदारियां संभालने के निर्देश दिए गए हैं।",
        "summary_en": "An administrative reshuffle has taken place in the Chhattisgarh High Court. Registrar General Rajneesh Srivastava has been appointed OSD, Ram Kumar Tiwari has been given charge as Registrar General, and Raipur District and Sessions Judge Balram Prasad Verma has been transferred and made OSD at the High Court. All three officers have been directed to take up their new assignments.",
        "sources": [
            {
                "name": "Bansal News",
                "url": "https://bansalnews.com/chhattisgarh/raipur/chhattisgarh-high-court-transfer-rajnish-srivastava-ram-kumar-tiwari-balram-verma-zhg-12978592",
                "published_at": "2027-01-02T12:14:58+05:30"
            }
        ]
    },
    {
        "id": "a014",
        "published_at": "2027-01-02T11:50:51+05:30",
        "headline_hi": "मां भंगाराम के दरबार में मेला : नौ परगना की प्रमुख आराध्य देवी के दर्शन को उमड़ेगा लोगों का हुजूम",
        "summary_hi": "कोंडागांव जिले के केशकाल से टाटामारी जाने वाले मार्ग पर स्थित नौ परगना की प्रमुख आराध्य देवी मां भंगाराम के दरबार में 2 जनवरी शनिवार को वार्षिक मेले का आयोजन होगा। भादों जातरा में महिलाओं का प्रवेश वर्जित रहता है, जबकि वार्षिक मेले में ऐसा कोई प्रतिबंध नहीं है, इसलिए परिवार के सभी सदस्य एक साथ दर्शन-पूजन कर सकेंगे। मेले के दूसरे दिन कांकेर में मेला लगेगा और इसके बाद आसपास के ग्रामीण अंचलों में मेलों का सिलसिला शुरू होगा।",
        "summary_en": "An annual fair will be held on Saturday, 2 January, at the shrine of Maa Bhangaram, the chief deity of the nine parganas, located on the Keshkal–Tatamari road in Kondagaon district. Unlike the Bhadon Jatra, where women are barred from entering, there is no such restriction at the annual fair, so whole families can worship together. A fair will be held at Kanker the next day, followed by a series of fairs in surrounding rural areas.",
        "sources": [
            {
                "name": "Haribhoomi",
                "url": "https://www.haribhoomi.com/state-local/chhattishgarh/news/maa-bhangaram-mela-keshkal-nine-pargana-devi-temple-darshan-bhakti-festival-128631",
                "published_at": "2027-01-02T11:50:51+05:30"
            }
        ]
    },
    {
        "id": "a015",
        "published_at": "2027-01-02T11:49:21+05:30",
        "headline_hi": "सुकमा में बड़ा बदलाव: नक्सल प्रभाव से बाहर निकला गोगुंडा, CRPF DG ने किया दौरा, ग्रामीणों को मिली विकास योजनाओं की सौगात",
        "summary_hi": "सुकमा जिले के गोगुंडा हिल, जो कभी माओवादियों का गढ़ माना जाता था, में अब विकास योजनाओं की पहुंच बढ़ रही है। सीआरपीएफ महानिदेशक ज्ञानेंद्र प्रताप सिंह एक दिवसीय दौरे पर पहुंचे और प्रधानमंत्री आवास योजना के 10 हितग्राहियों को 40-40 हजार रुपये की पहली किस्त, व्यक्तिगत डबरी के लिए 2 लाख रुपये का स्वीकृति पत्र, सामुदायिक नाडेप के लिए 12 हजार रुपये तथा एनआरएलएम ‘बिहान’ के तहत महिला स्व-सहायता समूहों को 5.40 लाख रुपये की सहायता वितरित की। पुलिस के ‘निवा दुवाड़ ते’ कार्यक्रम के तहत टीवी व स्पीकर जैसी सामुदायिक सामग्री भी दी गई।",
        "summary_en": "Gogunda hill in Sukma district, once considered a Maoist stronghold, is now seeing faster delivery of development schemes. CRPF Director General Gyanendra Pratap Singh visited on a one-day trip and distributed benefits including the first instalment of Rs 40,000 each to 10 PM Awas Yojana beneficiaries, a Rs 2 lakh sanction letter for an individual pond, Rs 12,000 for a community soak pit, and Rs 5.40 lakh to women's self-help groups under NRLM 'Bihan'. Community equipment such as televisions and speakers was also handed over under the police's 'Niva Duwar Te' programme.",
        "sources": [
            {
                "name": "Haribhoomi",
                "url": "https://www.haribhoomi.com/state-local/chhattishgarh/news/sukma-gogunda-crpf-dg-visit-development-schemes-naxal-affected-village-2027-128630",
                "published_at": "2027-01-02T11:49:21+05:30"
            }
        ]
    },
    {
        "id": "a016",
        "published_at": "2027-01-02T11:29:43+05:30",
        "headline_hi": "अनिल कपूर बनकर कारोबारी को लगाया फोन, 10 लाख ठगे:रायपुर में बायोमास ब्रिकेट खरीदने फोटो और कोटेशन मंगवाया, अकाउंट-रजिस्ट्रेशन के नाम पर वसूले पैसे",
        "summary_hi": "रायपुर उरला औद्योगिक क्षेत्र के कारोबारी जय किशन सचदेव को साइबर ठगों ने ‘मेजर अनिल कपूर’ और ‘अकाउंटेंट कुलदीप सिंह’ बनकर 10 लाख रुपये का चूना लगाया। ठगों ने बायोमास ब्रिकेट की खरीद के बहाने फोटो व कोटेशन मंगवाया, फर्जी परचेज ऑर्डर भेजा और पेमेंट रजिस्ट्रेशन के नाम पर पहले 5 रुपये डलवाकर भरोसा जीता, फिर अलग-अलग खातों में 10 लाख रुपये जमा करा लिए।",
        "summary_en": "Cyber fraudsters impersonating 'Major Anil Kapoor' and 'accountant Kuldeep Singh' cheated businessman Jay Kishan Sachdev of the Urla industrial area in Raipur out of Rs 10 lakh. Posing as buyers of biomass briquettes, they asked for photos and a quotation, sent a fake purchase order, first got Rs 5 transferred to build trust in the name of payment registration, and then had Rs 10 lakh deposited into different accounts.",
        "sources": [
            {
                "name": "Dainik Bhaskar",
                "url": "https://www.bhaskar.com/g/local/chhattisgarh/raipur/news/raipur-url-fraud-biomass-briquette-businessman-cheated-140172813.html",
                "published_at": "2027-01-02T11:50:15+05:30"
            },
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/raipur-raipur-cyber-fraud-first-took-5-rupees-then-cheated-raipur-businessman-of-10-lakh-rupees-via-fake-order-8488085",
                "published_at": "2027-01-02T11:29:43+05:30"
            }
        ]
    },
    {
        "id": "a016b",
        "published_at": "2027-01-02T11:02:13+05:30",
        "headline_hi": "Bastar News Update : 5 साल में भी पूरा नहीं हुआ इंद्रावती का खड़गघाट पुल… पर्यटन स्थलों पर नए साल का मना जश्न… अंतरराज्यीय गांजा तस्करी का खुलासा",
        "summary_hi": "बस्तर संभाग की ताजा खबरों में इंद्रावती नदी पर खड़गघाट पुल पांच वर्ष बीतने के बावजूद पूरा नहीं हो पाया है, जिससे क्षेत्रवासियों को आवागमन में परेशानी हो रही है। दूसरी ओर नए साल पर पर्यटन स्थलों पर श्रद्धालुओं व सैलानियों ने जश्न मनाया, और पुलिस ने अंतरराज्यीय गांजा तस्करी के एक मामले का खुलासा किया है।",
        "summary_en": "In the latest Bastar division updates, the Khadagghat bridge over the Indravati river remains incomplete even after five years, causing hardship to local residents. Meanwhile, tourists and devotees celebrated the new year at tourist sites, and police uncovered an inter-state ganja smuggling case.",
        "sources": [
            {
                "name": "Lalluram",
                "url": "https://lalluram.com/bastar-news-update-khadagghat-bridge-over-indravati-river-remains-incomplete-even-after-5-years-read-more/",
                "published_at": "2027-01-02T11:02:13+05:30"
            }
        ]
    },
    {
        "id": "a017",
        "published_at": "2027-01-02T11:44:50+05:30",
        "headline_hi": "नया साल और बदलता जिला धमतरी : क्या 2027 में रेल की सीटी के साथ पर्यटन, उद्योग और विकास की नई कहानी लिख पाएगा जिला",
        "summary_hi": "नववर्ष 2027 धमतरी जिले के लिए रेल कनेक्टिविटी, पर्यटन, स्वास्थ्य, शिक्षा, सड़क और औद्योगिक विकास की नई संभावनाएं लेकर आ सकता है। कलेक्टर अबिनाश मिश्रा के मार्गदर्शन में विभिन्न विभाग परियोजनाओं को समय पर पूरा करने में जुटे हैं। रेलवे स्टेशन व रैक पॉइंट के निर्माण के बाद 15 से 20 जनवरी के बीच ट्रायल प्रस्तावित है; थेमली आइलैंड, महानदी कॉरिडोर और कुरुद-नगरी तक सुविधाओं के विस्तार से जिले की तस्वीर बदलने की उम्मीद है, हालांकि असली चुनौती योजनाओं को धरातल पर उतारकर आम लोगों तक पहुंचाना होगा।",
        "summary_en": "The new year 2027 could bring new possibilities for Dhamtari district in rail connectivity, tourism, health, education, roads and industry. Departments are working to complete projects on schedule under Collector Abinash Mishra's guidance. A railway trial is proposed between 15 and 20 January after completion of the station and rack point, while expansion of facilities to Themli Island, the Mahanadi corridor, Kurud and Nagari is expected to transform the district; the real challenge will be delivering these schemes on the ground to ordinary people.",
        "sources": [
            {
                "name": "Haribhoomi",
                "url": "https://www.haribhoomi.com/state-local/chhattishgarh/news/dhamtari-railway-tourism-industry-development-themli-island-mahanadi-corridor-128628",
                "published_at": "2027-01-02T11:44:50+05:30"
            }
        ]
    },
    {
        "id": "a018",
        "published_at": "2027-01-02T11:31:18+05:30",
        "headline_hi": "बिलासपुर में 3.50 करोड़ के 30 बंगले हो गए 'भूतिया', 13 साल से वीरान पड़े सरकारी आवास",
        "summary_hi": "बिलासपुर में सरकारी अधिकारियों के रहने के लिए करीब 3.50 करोड़ रुपये खर्च कर बनाए गए 30 बंगले 13 साल से वीरान पड़े हैं और भूतिया खंडहर में तब्दील हो चुके हैं। 2013 में बनकर तैयार हुए इन आवासों में आज तक कोई अधिकारी रहने नहीं पहुंचा।",
        "summary_en": "Thirty government bungalows built at a cost of about Rs 3.50 crore for officers in Bilaspur have lain vacant for 13 years and turned into dilapidated ruins. Completed in 2013, not a single officer has ever moved into these residences.",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/bilaspur-bilaspur-30-government-bungalows-worth-rs-3-crore-50-lakh-lying-abandoned-for-13-years-8488089",
                "published_at": "2027-01-02T11:31:18+05:30"
            }
        ]
    },
    {
        "id": "a020",
        "published_at": "2027-01-02T11:21:25+05:30",
        "headline_hi": "ट्यूशन जाने निकली 9वीं की छात्रा से दुष्कर्म : बहला-फुसलाकर ले गया घर, फिर बनाया हवस का शिकार, हिरासत में नाबालिग",
        "summary_hi": "बिलासपुर के सरकंडा थाना क्षेत्र में 30 दिसंबर 2026 को ट्यूशन जाने निकली नवीं कक्षा की छात्रा को एक नाबालिग बहला-फुसलाकर अपने घर ले गया और उसके साथ दुष्कर्म किया। शिकायत के बाद पुलिस ने भारतीय न्याय संहिता की धारा 64(2)(m) और पॉक्सो एक्ट की धाराओं के तहत मामला दर्ज किया, आरोपी को हिरासत में लेकर किशोर न्याय बोर्ड के समक्ष पेश किया और बोर्ड के आदेश पर बाल संप्रेक्षण गृह भेज दिया गया।",
        "summary_en": "In Bilaspur's Sarkanda police station area, a Class 9 student on her way to tuition on 30 December 2026 was lured to a minor's home and raped. Police registered a case under Section 64(2)(m) of the Bharatiya Nyaya Sanhita and relevant POCSO Act sections, detained the accused, produced him before the Juvenile Justice Board and sent him to a child observation home on the board's orders.",
        "sources": [
            {
                "name": "Lalluram",
                "url": "https://lalluram.com/student-raped-while-on-her-way-to-tuition-in-bilaspur/",
                "published_at": "2027-01-02T11:21:25+05:30"
            }
        ]
    },
    {
        "id": "a021",
        "published_at": "2027-01-02T11:12:26+05:30",
        "headline_hi": "गन्ना किसानों को नए साल का तोहफा, भोरमदेव शक्कर कारखाने ने 24.55 करोड़ का बोनस किया जारी",
        "summary_hi": "कबीरधाम जिले के रामहेपुर स्थित भोरमदेव सहकारी शक्कर कारखाने ने गन्ना किसानों को नए साल पर 24.55 करोड़ रुपये का बोनस जारी कर दिया है। यह राशि सहकारी कारखाने के माध्यम से किसानों के खातों में पहुंचाई जा रही है और पिछले सीजन की गन्ना आपूर्ति के आधार पर तय की गई है।",
        "summary_en": "The Bhoramdev cooperative sugar factory at Ramhepur in Kabirdham district has released a bonus of Rs 24.55 crore for sugarcane farmers on the occasion of the new year. The amount is being credited to farmers' accounts through the cooperative factory based on their cane supplies in the previous season.",
        "sources": [
            {
                "name": "Lalluram",
                "url": "https://lalluram.com/new-years-gift-for-sugarcane-farmers-bhoramdev-sugar-factory-has-released-a-bonus-of-24-55-crore/",
                "published_at": "2027-01-02T11:12:26+05:30"
            },
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/kawardha-news/bhoramdev-sugar-factory-24-crore-bonus-to-sugarcane-farmers-21402334",
                "published_at": "2027-01-02T12:00:00+05:30"
            }
        ]
    },
    {
        "id": "a023",
        "published_at": "2027-01-02T11:01:50+05:30",
        "headline_hi": "बिलासपुर में तेंदुआ-बाइसन की मौत पर बड़ी कार्रवाई, डिप्टी रेंजर समेत दो निलंबित, रेंजर को नोटिस",
        "summary_hi": "बिलासपुर वन मंडल के बेलगहना वन परिक्षेत्र के कुरदर परिसर में बाइसन और तेंदुए की मौत के मामले में वन विभाग ने सख्त कार्रवाई की है। डिप्टी रेंजर समेत दो कर्मियों को निलंबित किया गया है और रेंजर को नोटिस जारी किया गया है।",
        "summary_en": "The Forest Department has taken strict action over the deaths of a bison and a leopard at the Kudrar complex of the Belghana forest range in Bilaspur division. Two personnel including a Deputy Ranger have been suspended and a notice has been issued to the Range Officer.",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/bilaspur-cg-leopard-bison-death-deputy-ranger-among-two-suspended-ranger-gets-notice-8488079",
                "published_at": "2027-01-02T11:01:50+05:30"
            }
        ]
    },
    {
        "id": "a024",
        "published_at": "2027-01-02T10:51:50+05:30",
        "headline_hi": "छत्तीसगढ़ मंत्रालय: साइबर हमले के खतरे के बीच बायोमेट्रिक हाजिरी बंद करने की मांग",
        "summary_hi": "साइबर हमले और डेटा चोरी की आशंका के बीच छत्तीसगढ़ मंत्रालय कर्मचारी संघ ने मुख्य सचिव विकास शील को पत्र लिखकर बायोमेट्रिक हाजिरी प्रणाली तुरंत बंद करने की मांग की है। मेंटेनेंस के कारण सरकारी वेबसाइट व अटेंडेंस पोर्टल 4 जनवरी तक बंद हैं और संघ ने पुरानी रजिस्टर व्यवस्था बहाल करने का आग्रह किया है।",
        "summary_en": "Amid fears of a cyber attack and data theft, the Chhattisgarh Secretariat Employees' Association has written to Chief Secretary Vikas Sheel demanding that biometric attendance be discontinued immediately. Government websites and the attendance portal are shut for maintenance until 4 January, and the association has asked for the old register system to be restored.",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/raipur-cg-mantralaya-news-demand-to-stop-biometric-attendance-amid-cyber-attack-threat-in-raipur-8488076",
                "published_at": "2027-01-02T10:51:50+05:30"
            },
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/raipur-news/chhattisgarh-mantralaya-biometric-attendance-system-data-security-21402002",
                "published_at": "2027-01-02T11:00:00+05:30"
            }
        ]
    },
    {
        "id": "a025",
        "published_at": "2027-01-02T10:40:00+05:30",
        "headline_hi": "छत्तीसगढ़ में धान खरीदी का बड़ा अपडेट, 1.52 लाख ज्यादा किसानों ने बेचा धान, 69 लाख टन खरीदी पूरी",
        "summary_hi": "खरीफ विपणन वर्ष 2026-27 में 30 दिसंबर तक छत्तीसगढ़ में 14 लाख 22 हजार 576 किसानों से 69 लाख 5 हजार 706 मीट्रिक टन धान खरीदी गई, जो पिछले वर्ष की समान अवधि से 1 लाख 52 हजार 917 अधिक किसान और 1 लाख 33 हजार 871 टन अधिक है। लघु व सीमांत किसानों की हिस्सेदारी लगभग 95 प्रतिशत रही, 33 में से 22 जिलों में खरीदी बढ़ी और अवैध धान के विरुद्ध कार्रवाई में 2 लाख 7 हजार 283 क्विंटल धान जब्त हुआ। महासमुंद सबसे अधिक 4 लाख 76 हजार 424 टन के साथ अग्रणी रहा।",
        "summary_en": "In the 2026-27 Kharif marketing year, up to 30 December Chhattisgarh procured 69 lakh 5 thousand 706 metric tonnes of paddy from 14 lakh 22 thousand 576 farmers — 1 lakh 52 thousand 917 more farmers and 1 lakh 33 thousand 871 tonnes more than the same period last year. Small and marginal farmers accounted for nearly 95 per cent of sellers, procurement rose in 22 of 33 districts, and 2 lakh 7 thousand 283 quintals of illegal paddy were seized. Mahasamund led with 4 lakh 76 thousand 424 tonnes.",
        "sources": [
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/raipur-news/chhattisgarh-paddy-procurement-69-lakh-mt-15-lakh-more-farmers-21402091",
                "published_at": "2027-01-02T10:40:00+05:30"
            }
        ]
    },
    {
        "id": "a026",
        "published_at": "2027-01-02T10:37:00+05:30",
        "headline_hi": "CG Cyber Attack: क्या सरकारी डेटा भी सुरक्षित नहीं? 20 वेबसाइटें बंद, जांच में जुटी केंद्रीय एजेंसी",
        "summary_hi": "छत्तीसगढ़ के सरकारी सर्वरों पर साइबर हमले के बाद मंत्रालय से जुड़े करीब 20 विभागों की वेबसाइटें एहतियातन बंद कर दी गई हैं और हैकर्स ने डेटा वापस देने के बदले 1,000 से 1,500 डॉलर फिरौती मांगी है। केंद्रीय भारतीय कंप्यूटर आपातकालीन प्रतिक्रिया टीम (CERT-In) जांच व रिकवरी में जुटी है। स्वास्थ्य की जनआरोग्य प्रणाली, SOTTO, कौशल विकास और विधानसभा के डिजिटल सिस्टम प्रभावित बताए गए हैं, जबकि रेलटेल क्लाउड पर संचालित ई-ऑफिस प्रणाली सुरक्षित रही।",
        "summary_en": "Following a cyber attack on Chhattisgarh government servers, websites of about 20 departments linked to the Secretariat have been shut as a precaution, and hackers are reportedly demanding a ransom of USD 1,000 to 1,500 to return data. The central agency CERT-In has taken up the investigation and recovery. Digital systems of the Health Department's Jan Arogya portal, SOTTO, Skill Development and the Assembly were affected, while the e-Office system hosted on the RailTel cloud remained safe.",
        "sources": [
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/raipur-news/chhattisgarh-government-cyber-attack-20-websites-down-21402009",
                "published_at": "2027-01-02T10:37:00+05:30"
            }
        ]
    },
    {
        "id": "a027",
        "published_at": "2027-01-02T10:30:54+05:30",
        "headline_hi": "न्यू ईयर 2027: वीकेंड में बना रहे हैं घूमने का प्लान, तो छत्तीसगढ़ के इन 20 फेमस पर्यटन स्थलों का करें सैर",
        "summary_hi": "नए साल के वीकेंड पर छत्तीसगढ़ के 20 प्रमुख पर्यटन स्थलों की सैर की जा सकती है। इनमें सरगुजा का ‘छत्तीसगढ़ का शिमला’ मैनापाट (उल्टा पानी व जलजली), धमतरी का गंगरेल डैम ‘मिनी गोवा’ और 1923 में बना माडमसिल्ली साइफन बांध, रायपुर के पास जतमई-घटारानी झरने, कवर्धा की चिल्फी घाटी, चैतुरगढ़, कोरबा का बुका लेक व सतरेंगा और अन्य प्राकृतिक व ऐतिहासिक स्थल शामिल हैं। सर्दियों में राज्य की घाटियां, झरने और झीलें अपने सौंदर्य पर होती हैं।",
        "summary_en": "Twenty prominent tourist destinations in Chhattisgarh are suggested for the new-year weekend. They include Mainapat, 'the Shimla of Chhattisgarh' in Surguja (known for its uphill-flowing water and Jaljali), Gangrel Dam 'Mini Goa' and the 1923 Madamsilli siphon dam in Dhamtari, the Jatmai–Ghatarani waterfalls near Raipur, Chilfi valley in Kawardha, Chaiturgarh, and Buka Lake and Satrenga in Korba. The state's valleys, waterfalls and lakes are at their scenic best in winter.",
        "sources": [
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/new-year-2027-chhattisgarh-tourist-places-explore-famous-tourist-places-in-chhattisgarh-2027-01-02",
                "published_at": "2027-01-02T10:30:54+05:30"
            }
        ]
    },
    {
        "id": "a028",
        "published_at": "2027-01-02T08:40:59+05:30",
        "headline_hi": "रायपुर में रेल हादसा, मालगाड़ी के इंजन समेत 3 डिब्बे पटरी से उतरे, रायपुर-दुर्ग रेलखंड पर कई ट्रेनें प्रभावित",
        "summary_hi": "शनिवार सुबह करीब 5 बजे रायपुर-दुर्ग रेलखंड पर सरोना बाईपास के पास एक मालगाड़ी के दो इंजन समेत तीन डिब्बे पटरी से उतर गए। प्रारंभिक जानकारी के अनुसार मालगाड़ी रेड सिग्नल पार करने के दौरान हादसे का शिकार हुई और डब्ल्यूएजी-12 इंजन समेत कई डिब्बे पटरी से उतरे; हादसे में किसी के हताहत होने की जानकारी नहीं मिली है। घटना बाइपास लाइन पर हुई, जिससे मुंबई-हावड़ा मुख्य मार्ग का परिचालन प्रभावित नहीं हुआ, हालांकि कई ट्रेनें देरी से चलीं और रेलवे ने राहत व ट्रैक बहाली का काम शुरू कर दिया है। रायपुर रेल मंडल के डीआरएम मौके पर पहुंचकर स्थिति का जायजा ले रहे हैं।",
        "summary_en": "At around 5 am on Saturday, three wagons along with the engines of a goods train derailed near the Sarona bypass on the Raipur–Durg section. Preliminary information suggests the train passed a red signal before the accident, in which a WAG-12 locomotive and several wagons came off the tracks; no casualties have been reported. Because the incident occurred on the bypass line, the main Mumbai–Howrah route was not blocked, though several trains were delayed and railway teams began restoration work. The Divisional Railway Manager of Raipur visited the site to assess the situation.",
        "sources": [
            {
                "name": "Lalluram",
                "url": "https://lalluram.com/raipur-train-derailment-3-wagons-of-a-goods-train-derail-rail-traffic-on-mumbai-howrah-route-affected/",
                "published_at": "2027-01-02T08:40:59+05:30"
            },
            {
                "name": "Dainik Bhaskar",
                "url": "https://www.bhaskar.com/g/local/chhattisgarh/raipur/news/raipur-sarona-train-derailment-mumbai-howrah-route-disrupted-140171940.html",
                "published_at": "2027-01-02T09:19:18+05:30"
            },
            {
                "name": "Navpradesh",
                "url": "https://navpradesh.com/several-wagons-along-with-two-locomotives-of-a-freight-train-derailed-on-the-sarona-bypass-rail-operations-affected/",
                "published_at": "2027-01-02T09:31:32+05:30"
            },
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/raipur-goods-train-derail-several-trains-delayed-rail-traffic-on-mumbai-howrah-route-affected-2027-01-02",
                "published_at": "2027-01-02T09:34:42+05:30"
            },
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/raipur-goods-train-wagon-derails-near-sarona-station-cg-several-trains-affected-indian-railways-8488032",
                "published_at": "2027-01-02T10:19:07+05:30"
            },
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/raipur-news/raipur-sarona-goods-train-engine-derailed-rail-traffic-21401267",
                "published_at": "2027-01-02T09:00:00+05:30"
            }
        ]
    },
    {
        "id": "a029",
        "published_at": "2027-01-02T10:17:29+05:30",
        "headline_hi": "रायपुर-भिलाई में सांस लेना मुश्किल! AQI 300 के पार, छत्तीसगढ़ में 60% प्रदूषण फैला रहे उद्योग",
        "summary_hi": "स्वच्छ वायु सर्वेक्षण-2026 में रायपुर देश में छठवें स्थान पर रहा, लेकिन ताजा आंकड़ों में रायपुर (360), भिलाई (315) और दुर्ग (301) का वायु गुणवत्ता सूचकांक ‘बहुत खराब’ श्रेणी में पहुंच गया है। प्रदेश में 55-60 प्रतिशत प्रदूषण उद्योगों और 15-20 प्रतिशत वाहनों से हो रहा है। विशेषज्ञों ने इलेक्ट्रिक वाहनों को करमुक्त करने की सलाह दी है।",
        "summary_en": "Raipur ranked sixth in the country in the Clean Air Survey 2026, but fresh readings put Raipur (360), Bhilai (315) and Durg (301) in the 'very poor' air quality category. Industries account for 55–60 per cent of the state's pollution and vehicles for 15–20 per cent. Experts have suggested tax exemptions for electric vehicles.",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/raipur-difficult-to-breathe-in-raipur-bhilai-aqi-crosses-300-industries-causing-60-percent-pollution-in-chhattisgarh-8488064",
                "published_at": "2027-01-02T10:17:29+05:30"
            }
        ]
    },
    {
        "id": "a030",
        "published_at": "2027-01-02T10:08:02+05:30",
        "headline_hi": "छत्तीसगढ़: जगदलपुर में बर्ड फ्लू की दस्तक से कोंडागांव अलर्ट, पोल्ट्री फार्मों से लिए गए 24 सैंपल",
        "summary_hi": "पड़ोसी जिले जगदलपुर के शासकीय कुक्कुट पालन केंद्र में मुर्गियों में बर्ड फ्लू की पुष्टि के बाद कोंडागांव प्रशासन सतर्क हो गया है। कलेक्टर नूपुर राशि पन्ना के निर्देश पर पशु चिकित्सा विभाग ने पोल्ट्री फार्मों और चिकन दुकानों से 24 नमूने (12 सीरम, 6 ट्रैकियल व 6 क्लोकल) एकत्र किए हैं। फिलहाल जिले में संक्रमण के लक्षण नहीं मिले हैं और विभाग स्थिति पर पैनी नजर रख रहा है।",
        "summary_en": "Kondagaon authorities are on alert after bird flu was confirmed in chickens at a government poultry farm in neighbouring Jagdalpur. On the instructions of Collector Noopur Rashi Panna, the Veterinary Department collected 24 samples (12 serum, 6 tracheal and 6 cloacal) from poultry farms and chicken shops. No signs of infection have been found in the district so far, and the department is monitoring the situation closely.",
        "sources": [
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/kondagaon-on-alert-following-the-arrival-of-bird-flu-in-jagdalpur-24-samples-collected-2027-01-02",
                "published_at": "2027-01-02T10:08:02+05:30"
            }
        ]
    },
    {
        "id": "a031",
        "published_at": "2027-01-02T09:51:33+05:30",
        "headline_hi": "CG Anganwadi: 8 करोड़ बजट, 3 साल में एक रुपया खर्च नहीं; 20 लाख बच्चों की दवा अटकी",
        "summary_hi": "छत्तीसगढ़ के 51 हजार आंगनबाड़ी केंद्रों में पिछले तीन वर्षों से प्राथमिक चिकित्सा किट की खरीदी नहीं हो पाई है, जिससे 20 लाख बच्चों का प्राथमिक इलाज अटका हुआ है। हर वर्ष 7 से 8 करोड़ रुपये का बजट मिलने के बावजूद खर्च शून्य रहा और दो वर्षों में 16 करोड़ रुपये लैप्स हो गए।",
        "summary_en": "First-aid medicine kits have not been purchased for the past three years at 51,000 Anganwadi centres in Chhattisgarh, leaving primary treatment for 20 lakh children stalled. Despite an annual budget of Rs 7–8 crore, not a rupee was spent and Rs 16 crore lapsed over two years.",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/raipur-cg-anganwadi-news-8-crore-budget-not-a-single-rupee-spent-for-3-years-medicine-for-20-lakh-children-stuck-8488055",
                "published_at": "2027-01-02T09:51:33+05:30"
            }
        ]
    },
    {
        "id": "a032",
        "published_at": "2027-01-02T09:49:35+05:30",
        "headline_hi": "बिलासपुर में जी राम जी योजना लागू, फिर भी मनरेगा का 11 करोड़ भुगतान अटका, मजदूरी के भी 24.74 लाख बाकी",
        "summary_hi": "बिलासपुर जिले के चारों ब्लॉकों में मनरेगा के तहत कराए गए निर्माण कार्यों में इस्तेमाल सामग्री का करीब 11 करोड़ रुपये भुगतान अटक गया है और मजदूरी के 24.74 लाख रुपये भी बाकी हैं। जी राम जी योजना लागू होने के बावजूद आपूर्तिकर्ताओं को छह महीने से अधिक समय से भुगतान नहीं मिला है।",
        "summary_en": "Payments of around Rs 11 crore for material used in MGNREGA works across all four blocks of Bilaspur district are stuck, along with Rs 24.74 lakh in pending wages. Even after the implementation of the G Ram G scheme, suppliers have been waiting for more than six months for their dues.",
        "sources": [
            {
                "name": "Nai Dunia",
                "url": "https://www.naidunia.com/chhattisgarh/bilaspur-cg-mgnrega-payment-stuck-rs-11-crore-material-bill-pending-suppliers-waiting-for-6-months-8488049",
                "published_at": "2027-01-02T09:49:35+05:30"
            }
        ]
    },
    {
        "id": "a034",
        "published_at": "2027-01-02T09:42:02+05:30",
        "headline_hi": "छत्तीसगढ़: प्रदेश में अब जमीन पर 50% ज्यादा निर्माण की मिलेगी अनुमति, आवासीय और शैक्षणिक भूखंडों का एफएआर बढ़ा",
        "summary_hi": "छत्तीसगढ़ सरकार ने राज्य भूमि विकास नियम, 1984 में संशोधन कर आवासीय व शैक्षणिक भूखंडों का फ्लोर एरिया रेशियो (एफएआर) 1.00 से बढ़ाकर 1.50 कर दिया है। इससे 10 हजार वर्गफीट जमीन पर 15 हजार वर्गफीट तक निर्माण संभव होगा, जिससे अधिक आवास, किफायती फ्लैट और स्कूल-कॉलेजों में अतिरिक्त कक्षाएं, प्रयोगशालाएं व पुस्तकालय बन पाएंगे।",
        "summary_en": "The Chhattisgarh government has amended the State Land Development Rules, 1984 to raise the Floor Area Ratio (FAR) for residential and educational plots from 1.00 to 1.50. This allows up to 15,000 sq ft of construction on a 10,000 sq ft plot, paving the way for more homes, affordable flats, and extra classrooms, laboratories and libraries in schools and colleges.",
        "sources": [
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/raipur/permission-will-now-be-granted-for-50-more-construction-on-land-in-the-state-2027-01-02",
                "published_at": "2027-01-02T09:42:02+05:30"
            }
        ]
    },
    {
        "id": "a035",
        "published_at": "2027-01-02T09:16:13+05:30",
        "headline_hi": "छत्तीसगढ़ के किसानों को राहत: रबी फसल बीमा की तारीख बढ़ी. 20 जिलों में जानें कब तक कर सकेंगे पंजीयन",
        "summary_hi": "छत्तीसगढ़ में रबी फसल बीमा के लिए पंजीयन की अंतिम तारीख बढ़ा दी गई है और किसान 31 जनवरी तक अपना पंजीयन करा सकेंगे। यह राहत प्रदेश के 20 जिलों के किसानों को मिली है, जिन्हें समय पर बीमा कवरेज न मिलने की शिकायत थी।",
        "summary_en": "The deadline for Rabi crop insurance registration in Chhattisgarh has been extended, allowing farmers to register until 31 January. The relief applies to farmers in 20 districts of the state who faced difficulties in getting timely insurance coverage.",
        "sources": [
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/raipur/relief-for-farmers-in-chhattisgarh-deadline-for-rabi-crop-insurance-extended-find-out-the-registration-2027-01-02",
                "published_at": "2027-01-02T09:16:13+05:30"
            },
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/raipur-news/rabi-crop-insurance-registration-date-extended-31-january-21401017",
                "published_at": "2027-01-02T10:30:00+05:30"
            }
        ]
    },
    {
        "id": "a036",
        "published_at": "2027-01-02T08:31:33+05:30",
        "headline_hi": "नए साल में बिलासपुर-मडगांव स्पेशल ट्रेन को मिला विस्तार:गोवा जाने वाले यात्रियों को राहत, 16 जनवरी को बिलासपुर से चलेगी, 18 को वापसी",
        "summary_hi": "गोवा जाने वाले यात्रियों के लिए रेलवे ने बिलासपुर-मडगांव विशेष ट्रेन का संचालन बढ़ा दिया है। विस्तारित सेवा 16 जनवरी को बिलासपुर से रवाना होगी और 18 जनवरी को वापसी होगी, जिससे यात्रियों को अतिरिक्त सुविधा मिलेगी।",
        "summary_en": "The Railways has extended the run of the Bilaspur–Madgaon special train for passengers travelling to Goa. The extended service will depart from Bilaspur on 16 January and return on 18 January, providing additional connectivity for travellers.",
        "sources": [
            {
                "name": "Dainik Bhaskar",
                "url": "https://www.bhaskar.com/g/local/chhattisgarh/bilaspur/news/bilaspur-madgaon-special-train-extension-goa-railway-update-140171666.html",
                "published_at": "2027-01-02T08:31:33+05:30"
            },
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/good-news-for-travelers-heading-to-goa-railways-has-extended-the-run-of-the-bilaspur-madgaon-special-train-2027-01-02",
                "published_at": "2027-01-02T10:46:08+05:30"
            }
        ]
    },
    {
        "id": "a040",
        "published_at": "2027-01-01T10:06:49+05:30",
        "headline_hi": "'क्या संविधान और देश उनके परिवार की सम्पत्ति है', बीजेपी MP का राहुल पर हमला, कहा- 15 दिसंबर की घटना साजिश",
        "summary_hi": "बस्तर के भाजपा सांसद महेश कश्यप ने 15 दिसंबर की विधानसभा घटना को लेकर कांग्रेस, वामपंथियों और राहुल गांधी पर तीखा हमला किया। उन्होंने कहा कि आंदोलन के दौरान हुई घटनाएं जनजातीय समाज की भावनाओं का प्रतिनिधित्व नहीं करतीं, बल्कि लोकतंत्र को कलंकित करने की साजिश थीं, और संविधान की किताब जेब में रखने वालों से पूछा कि क्या संविधान और देश उनके परिवार की सम्पत्ति है। कश्यप ने आरोप लगाया कि कांग्रेस शासनकाल में जनजातीय कल्याण योजनाएं पशुपालन/वेटनरी विभाग से जोड़ी गईं, जबकि वाजपेयी ने 1999 में अलग जनजातीय कार्य मंत्रालय बनाया, और बस्तर में 75 पीवीटीजी जनजातियों के लिए 24 हजार करोड़ व धरती आबा अभियान के तहत 79 हजार करोड़ रुपये की योजनाओं का जिक्र किया।",
        "summary_en": "Bastar BJP MP Mahesh Kashyap launched a sharp attack on the Congress, leftists and Rahul Gandhi over the 15 December Assembly incident, saying the events did not represent tribal sentiments but were a conspiracy to defame democracy. Asking those who carry a copy of the Constitution in their pocket whether the Constitution and the country are their family's property, he alleged that tribal welfare schemes were kept under the animal husbandry/veterinary department during Congress rule, whereas Atal Bihari Vajpayee created a separate Tribal Affairs Ministry in 1999. He also cited Rs 24,000 crore for 75 PVTG communities in Bastar and Rs 79,000 crore under the Dharti Aaba campaign.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/bastar-mp-mahesh-kashyap-attacks-rahul-gandhi-terms-legislative-assembly-incident-conspiracy/articleshow/137229114.cms",
                "published_at": "2027-01-01T21:48:52+05:30"
            },
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/bastar-mp-mahesh-kashyap-attack-congress-assembly-incident-2027-01-01",
                "published_at": "2027-01-01T10:06:49+05:30"
            },
            {
                "name": "Dainik Bhaskar",
                "url": "https://www.bhaskar.com/local/chhattisgarh/raipur/news/bastar-bjp-mp-mahesh-kashyap-statement-rahul-gandhi-tribal-politics-140171442.html",
                "published_at": "2027-01-02T07:30:33+05:30"
            }
        ]
    },
    {
        "id": "a041",
        "published_at": "2027-01-01T16:10:49+05:30",
        "headline_hi": "भारी पड़ा देर रात तक नए साल का जश्न, तेज रफ्तार कार नाले में गिरी, युवक-युवती की मौके पर मौत, दो घायल",
        "summary_hi": "नए साल के जश्न के बाद देर रात रायपुर के चौखरा नाले के पास तेज रफ्तार कार रास्ता भटककर नाले में गिर गई, जिसमें एक युवक और एक युवती की मौके पर मौत हो गई तथा पीछे बैठे दो दोस्त घायल होकर बच निकले। पुलिस ने मामला दर्ज कर जांच शुरू की है।",
        "summary_en": "Late at night after new-year celebrations, a speeding car near the Chokhara drain in Raipur lost its way and fell into the nala, killing one young man and one woman on the spot while two friends sitting in the rear survived with injuries. Police have registered a case and begun an investigation.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/new-year-celebration-turns-tragic-speeding-car-falls-into-drain-young-man-and-woman-die-on-the-spot/articleshow/137221947.cms",
                "published_at": "2027-01-01T16:10:49+05:30"
            },
            {
                "name": "Dainik Bhaskar",
                "url": "https://www.bhaskar.com/local/chhattisgarh/raipur/news/raipur-car-accident-chokhara-nala-death-news-140170887.html",
                "published_at": "2027-01-02T05:17:29+05:30"
            },
            {
                "name": "Patrika",
                "url": "https://www.patrika.com/raipur-news/new-year-celebrations-turn-to-mourning-in-raipur-after-car-falls-into-chhokra-nala-21393374",
                "published_at": "2027-01-02T08:00:00+05:30"
            }
        ]
    },
    {
        "id": "a042",
        "published_at": "2027-01-01T23:04:51+05:30",
        "headline_hi": "8,24,33,330 कैश, 12 किलो गोल्ड, 2026 जवानों ने माओवादियों के खजाने को खोजा, खत्म हुए 4 दशक पुरानी समस्या",
        "summary_hi": "बीजापुर पुलिस के अनुसार मार्च 2026 में छत्तीसगढ़ की करीब चार दशक पुरानी नक्सलवाद समस्या समाप्त हो गई और वर्ष 2026 माओवाद उन्मूलन की दृष्टि से उपलब्धिपूर्ण रहा। जिले में 195 माओवादियों ने सरेंडर किया, 102 गिरफ्तार हुए और 13 एनकाउंटर में मारे गए; 68 डंपों से 284 हथियार व 250 आईईडी बरामद हुए। सर्चिंग में सुरक्षाबलों को 8,24,33,330 रुपये नकद और 12.34 किलोग्राम सोना मिला, जबकि 1,484 चलित थाने लगाए गए और 16 नए कैंप स्थापित किए गए।",
        "summary_en": "According to Bijapur police, Chhattisgarh's four-decade-long Naxalism problem ended in March 2026, making the year a landmark in Maoist eradication. In the district, 195 Maoists surrendered, 102 were arrested and 13 were killed in encounters; 68 dumps yielded 284 weapons and 250 IEDs. During searches, security forces found Rs 8,24,33,330 in cash and 12.34 kg of gold, while 1,484 mobile police stations were held and 16 new camps established.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/cash-and-12-kg-of-gold-2026-security-personnel-uncover-maoists-treasure-naxalism-dealt-a-blow/articleshow/137230440.cms",
                "published_at": "2027-01-01T23:04:51+05:30"
            }
        ]
    },
    {
        "id": "a043",
        "published_at": "2027-01-01T21:26:18+05:30",
        "headline_hi": "Kondagaon Traffic Fine: कोंडागांव में ई-चालान की शुरुआत, दो वाहन चालकों पर 11 हजार का जुर्माना",
        "summary_hi": "सड़क दुर्घटनाओं में कमी और यातायात नियमों के पालन के लिए कोंडागांव पुलिस ने नए साल से जिले के सभी थाना क्षेत्रों में ई-चालान व्यवस्था शुरू कर दी है। पुलिस अधीक्षक पंकज चंद्रा के निर्देशन में पीओएस मशीन से बिना बीमा व मॉडिफाइड साइलेंसर लगी बाइक चलाने वाले पीयूष सोनी पर 7 हजार और तेज गति से ट्रक चलाने वाले ग्वालियर निवासी अशोक शर्मा पर 4 हजार रुपये का चालान किया गया।",
        "summary_en": "To curb road accidents and enforce traffic rules, Kondagaon police launched e-challans across all police station areas of the district from the new year. Under SP Pankaj Chandra, a POS machine was used to fine Piyush Soni Rs 7,000 for riding an uninsured bike with a modified silencer and Gwalior resident Ashok Sharma Rs 4,000 for rash and fast driving.",
        "sources": [
            {
                "name": "Navpradesh",
                "url": "https://navpradesh.com/kondagaon-traffic-fine/",
                "published_at": "2027-01-01T21:26:18+05:30"
            }
        ]
    },
    {
        "id": "a044",
        "published_at": "2027-01-01T21:17:45+05:30",
        "headline_hi": "Sugarcane Farmers Protest: किसानों के गन्ना बोनस को लेकर युवा कांग्रेस ने बुलंद की आवाज़, ₹95.95 प्रति क्विंटल की राशि तत्काल दे नहीं तो होगा आंदोलन: वाल्मिकी वर्मा",
        "summary_hi": "भारतीय युवा कांग्रेस ने भोरमदेव सहकारी शक्कर कारखाना, रामहेपुर में गन्ना किसानों को ₹95.95 प्रति क्विंटल बोनस देने की घोषणा के बावजूद भुगतान न करने के विरुद्ध मोर्चा खोला है। कवर्धा विधानसभा अध्यक्ष वाल्मिकी वर्मा और समन्वयक अश्वनी वर्मा ने इसे किसानों के साथ अन्याय व विश्वासघात बताया और तत्काल भुगतान की मांग करते हुए आंदोलन की चेतावनी दी; किसानों की समस्या पूर्व मुख्यमंत्री भूपेश बघेल के कबीरधाम आगमन पर भी रखी गई।",
        "summary_en": "The Indian Youth Congress has launched a protest over the non-payment of the announced sugarcane bonus of Rs 95.95 per quintal at the Bhoramdev cooperative sugar factory in Ramhepur. Kawardha assembly president Valmiki Verma and coordinator Ashwini Verma called it an injustice and betrayal of farmers, demanded immediate payment and warned of an agitation; farmers' issues were also raised during former Chief Minister Bhupesh Baghel's visit to Kabirdham.",
        "sources": [
            {
                "name": "Navpradesh",
                "url": "https://navpradesh.com/sugarcane-farmers-protest/",
                "published_at": "2027-01-01T21:17:45+05:30"
            }
        ]
    },
    {
        "id": "a045",
        "published_at": "2027-01-01T21:11:00+05:30",
        "headline_hi": "9 बाघ, 18 गुफाएं, 130 मिनट का रोमांच, देश के तीसरे सबसे बड़े टाइगर रिजर्व में शुरू हुई जंगल सफारी, नए साल में मिली सौगात",
        "summary_hi": "नए साल के पहले दिन वन मंत्री केदार कश्यप ने गुरु घासीदास-तमोर पिंगला टाइगर रिजर्व में जंगल सफारी का ऑनलाइन शुभारंभ किया। 2,829.38 वर्ग किलोमीटर में फैला यह देश का 56वां व छत्तीसगढ़ का चौथा और क्षेत्रफल के अनुसार तीसरा सबसे बड़ा टाइगर रिजर्व है, जहां 9 बाघ और प्राचीन शैलचित्रों वाली 18 गुफाएं हैं। 30 किलोमीटर की सफारी लगभग 130 मिनट में पूरी होगी; शुरुआत में चार जिप्सियां चलेंगी और स्थानीय युवाओं को चालक व गाइड के रूप में रोजगार मिलेगा।",
        "summary_en": "On the first day of the new year, Forest Minister Kedar Kasyap virtually launched a jungle safari in the Guru Ghasidas–Tamor Pingla Tiger Reserve. Spread over 2,829.38 sq km, it is India's 56th and Chhattisgarh's fourth tiger reserve and the country's third largest by area, home to 9 tigers and 18 caves with ancient rock art. The 30-km safari takes about 130 minutes, will initially run with four gypsies, and provides local youths employment as drivers and guides.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/9-tigers-18-caves-130-minutes-of-thrill-jungle-safari-begun-in-country-third-largest-tiger-reserve/articleshow/137228335.cms",
                "published_at": "2027-01-01T21:11:00+05:30"
            }
        ]
    },
    {
        "id": "a046",
        "published_at": "2027-01-01T20:55:09+05:30",
        "headline_hi": "नए साल के पहले सप्ताह में कड़ाके की ठंड, मौसम विभाग ने बताया अपडेट, तापमान में होगी 3 डिग्री की गिरावट",
        "summary_hi": "मौसम विभाग ने नए साल के पहले सप्ताह छत्तीसगढ़ में कड़ाके की ठंड का अनुमान जताया है। अगले कुछ दिनों में प्रदेश के कई हिस्सों में न्यूनतम तापमान में करीब 3 डिग्री की गिरावट आने की संभावना है और उत्तरी व ऊपरी इलाकों में ठंड और तेज होगी।",
        "summary_en": "The Meteorological Department has forecast severe cold across Chhattisgarh in the first week of the new year. Minimum temperatures are expected to fall by around 3 degrees in several parts of the state over the coming days, intensifying the chill in northern and upper regions.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/what-will-weather-be-like-in-chhattisgarh-for-the-new-year-bitter-cold-expected/articleshow/137226670.cms",
                "published_at": "2027-01-01T20:55:09+05:30"
            }
        ]
    },
    {
        "id": "a047",
        "published_at": "2027-01-01T19:36:00+05:30",
        "headline_hi": "आजादी के बाद पहली बार नए साल में मिली इतनी बड़ी खुशी, झूम उठे पेदाकोरमा गांव के लोग, जानें कहानी",
        "summary_hi": "नक्सलवाद खत्म होने के बाद बीजापुर जिले के पेदाकोरमा गांव में 31 दिसंबर को आजादी के बाद पहली बार ग्रिड से बिजली पहुंची। माओवादी गतिविधियों के कारण रुके इस काम को पूरा करने के लिए करीब 10 किलोमीटर विद्युत लाइन बिछाई गई और 550 खंभे लगाए गए। जिलाधिकारी विश्वदीप के अनुसार 17 हैंडपंप, 129 घरों को नल पानी, 19 किलोमीटर की सड़क और 199 पीएम आवास स्वीकृत किए गए हैं; 150 घरों में रहने वाली लगभग 735 मुरिया जनजाति की आबादी अब रात में पढ़ाई व सुरक्षित आवागमन कर पाएगी।",
        "summary_en": "After Naxalism ended, the village of Pedakorma in Bijapur district received grid electricity for the first time since independence on 31 December. Maoist activity had stalled the project; about 10 km of power lines and 550 poles were installed to complete it. District Collector Vishwadeep said 17 handpumps, tap connections for 129 homes, a 19-km road and 199 PM Awas houses have been sanctioned. The roughly 735 residents of the 150-household Muria tribal village can now study and move about safely at night.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/first-time-since-independence-electricity-pedakorma-village-in-bijapur-start-of-new-year-villagers-overjoyed/articleshow/137225439.cms",
                "published_at": "2027-01-01T19:36:00+05:30"
            }
        ]
    },
    {
        "id": "a048",
        "published_at": "2027-01-01T18:06:51+05:30",
        "headline_hi": "महिलाओं के आईडिया से बदल गया पूरा गांव, मिला देश में तीसरा स्थान, मंदरौद ने ऐसे लिखी रोजगार की नई कहानी",
        "summary_hi": "छत्तीसगढ़ के मंदरौद गांव को महिलाओं के नवाचार और सामूहिक प्रयासों से रोजगार व विकास के क्षेत्र में देश में तीसरा स्थान मिला है। महिलाओं के आईडियों ने गांव की तस्वीर बदल दी और स्थानीय स्तर पर नई आजीविका के अवसर पैदा हुए।",
        "summary_en": "Mandarod village in Chhattisgarh has secured third place in the country for employment and development through the innovations and collective efforts of its women. Their ideas transformed the village and created new local livelihood opportunities.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/village-transformed-by-women-ideas-mandraud-secures-third-place-in-the-country/articleshow/137224645.cms",
                "published_at": "2027-01-01T18:06:51+05:30"
            }
        ]
    },
    {
        "id": "a049",
        "published_at": "2027-01-01T17:30:54+05:30",
        "headline_hi": "कौन हैं 'MARS गैंग' के 4 अधिकारी जिन पर सरकार को कंट्रोल करने का आरोप, 2 IPS और 2 IAS शामिल",
        "summary_hi": "पूर्व मुख्यमंत्री भूपेश बघेल ने 15 दिसंबर की विधानसभा घटना की सुरक्षा चूक के लिए चार वरिष्ठ नौकरशाहों को जिम्मेदार ठहराया है और उन्हें ‘एमएआरएस गैंग’ का नाम दिया है। इनमें दो आईपीएस और दो आईएएस अधिकारी — मुकेश कुमार बंसल, अमरेश मिश्रा, राहुल भगत और सुबोध कुमार सिंह — शामिल हैं। बघेल ने पूछा कि प्रदर्शनकारियों को वाहन देने का निर्देश किसने दिया और तीन मंत्रियों विजय शर्मा, केदार कश्यप व रामविचार नेताम के कॉल रिकॉर्ड की जांच मांगी, साथ ही आरोप लगाया कि सुझाए गए आदेश में देरी के कारण प्रदर्शनकारी विधानसभा परिसर में घुस पाए।",
        "summary_en": "Former Chief Minister Bhupesh Baghel has held four senior bureaucrats responsible for the security lapse during the 15 December Assembly incident, calling them the 'MARS gang'. The group comprises two IPS and two IAS officers: Mukesh Kumar Bansal, Amresh Mishra, Rahul Bhagat and Subodh Kumar Singh. Baghel asked who ordered vehicles to be provided to protesters, demanded call records of three ministers — Vijay Sharma, Kedar Kasyap and Ramvichar Netam — and alleged that a delayed order allowed protesters to enter the Assembly complex.",
        "sources": [
            {
                "name": "Navbharat Times",
                "url": "https://navbharattimes.indiatimes.com/state/chhattisgarh/raipur/who-are-the-4-officials-of-the-mars-gang-accused-of-controlling-government-2-ips-and-2-ias-officers/articleshow/137223737.cms",
                "published_at": "2027-01-01T17:30:54+05:30"
            }
        ]
    },
    {
        "id": "a050",
        "published_at": "2027-01-01T10:42:03+05:30",
        "headline_hi": "बीजापुर: नक्सलियों के छिपाए डंप तक पहुंची पुलिस, बोड़गा के जंगल से एक टन लोहे के खंभे-पाइप किए बरामद",
        "summary_hi": "बीजापुर जिले के भैरमगढ़ क्षेत्र के बोड़गा जंगल में पुलिस को नक्सलियों का छिपा हुआ डंप मिला, जिससे करीब एक टन लोहे के खंभे और पाइप बरामद किए गए। सुरक्षाबलों ने सूचना के आधार पर यह कार्रवाई की और मौके से बरामद सामग्री को जब्त कर आगे की जांच जारी रखी है।",
        "summary_en": "Police reached a hidden Maoist dump in the Bodga forest of the Bhairamgarh area in Bijapur district and seized about one tonne of iron poles and pipes. Acting on a tip-off, security forces recovered the material and launched a further investigation.",
        "sources": [
            {
                "name": "Amar Ujala",
                "url": "https://www.amarujala.com/chhattisgarh/bijapur/naxalite-dump-discovered-in-the-bodga-forest-of-bhairamgarh-one-tonne-of-iron-poles-and-pipes-seized-bijapur-news-c-1-1-noi1491-5096607-2027-01-01",
                "published_at": "2027-01-01T10:42:03+05:30"
            }
        ]
    }
]
