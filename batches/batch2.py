"""Batch 2 of the CG Sudhi publish queue (keys are sha1(link)[:6])."""

SUMMARIES = {
    "928ca2": (
        "अंबिकापुर के दरिमा एयरपोर्ट से सात जनवरी से हैदराबाद और जगदलपुर के लिए सीधी टिकट बुकिंग शुरू हो जाएगी, जिससे रायपुर में अलग टिकट लेने की परेशानी खत्म होगी। मंगलवार, गुरुवार और शनिवार को चलने वाली यह उड़ान साढ़े चार घंटे में हैदराबाद पहुंचाएगी।",
        "Direct ticket booking from Ambikapur's Darima airport to Hyderabad and Jagdalpur opens on 7 January, ending the need to book a separate leg via Raipur. The flight, operating on Tuesdays, Thursdays and Saturdays, will reach Hyderabad in about four and a half hours.",
    ),
    "2f9347": (
        "सक्ती जिले में वर्ष 2027 के लिए तीन स्थानीय अवकाश घोषित किए गए हैं, जिनमें मकर संक्रांति, दशहरा और दीपावली शामिल हैं। इन दिनों स्कूल-कॉलेज सहित सभी सरकारी दफ्तर बंद रहेंगे।",
        "Sakti district has declared three local holidays for 2027 - Makar Sankranti, Dussehra and Diwali. Schools, colleges and all government offices will remain closed on those days.",
    ),
    "8dfeb4": (
        "रायपुर के सरोना स्टेशन के पास मालगाड़ी के तीन डिब्बे पटरी से उतर गए, जिससे रायपुर-दुर्ग और रायपुर-बिलासपुर रेलखंड पर आवाजाही प्रभावित हुई और कई यात्री ट्रेनें अलग-अलग स्टेशनों पर रोकनी पड़ीं। हादसे में किसी के हताहत होने की खबर नहीं है और डिब्बों को पटरी पर लाने का काम जारी है।",
        "Three wagons of a goods train derailed near Sarona station in Raipur, disrupting traffic on the Raipur-Durg and Raipur-Bilaspur sections and forcing several passenger trains to be halted at different stations. No casualties were reported and work was on to rerail the wagons.",
    ),
    "9cb721": (
        "कुरुद विधायक अजय चंद्राकर की अगुवाई में नवगठित नगर पंचायत करेलीबड़ी-खट्टी में भाजपा की जीत के बाद आभार रैली निकाली गई और विधायक ने एक करोड़ रुपये के विकास कार्यों की घोषणा की। पहले ही चुनाव में मिली जीत को पार्टी ने बड़ी उपलब्धि बताया है।",
        "After the BJP's win in the first election of the newly formed Karelibadi-Khatti nagar panchayat, a thanksgiving rally was taken out in Kurud with MLA Ajay Chandrakar announcing development works worth Rs 1 crore.",
    ),
    "34bd92": (
        "बलौदाबाजार में नए साल के जश्न के दौरान एक नवयुवक की हत्या से शहर में सनसनी फैल गई है और पुलिस की मुस्तैदी के दावों पर सवाल उठ रहे हैं। पुलिस मामले की जांच कर रही है।",
        "The murder of a young man during New Year celebrations has shocked Balodabazar and raised questions about the police's claims of tight security and heavy patrolling in the district.",
    ),
    "3f75af": (
        "बलौदाबाजार जिले में समर्थन मूल्य पर धान खरीदी की धीमी रफ्तार किसानों की चिंता बढ़ा रही है, क्योंकि खरीफ विपणन वर्ष 2026-27 की खरीदी खत्म होने में अब महज 12 दिन बाकी हैं। प्रशासन के सामने बड़ी संख्या में शेष किसानों से धान खरीदने की चुनौती है।",
        "Slow paddy procurement at the minimum support price is worrying farmers in Balodabazar, with only 12 days left in the 2026-27 kharif marketing season. The administration faces the task of buying from the thousands of farmers still waiting.",
    ),
    "0e64de": (
        "नवापारा में रेलवे ओवरब्रिज के निर्माण में देरी से नाराज लोगों ने जनआक्रोश जताया और प्रशासन को 48 घंटे का अल्टीमेटम दिया है। लंबे समय से चल रहे निर्माण कार्य से शहर की यातायात व्यवस्था प्रभावित हो रही है।",
        "Residents of Navapara, angry over delays in building a railway overbridge, staged a protest and gave the administration a 48-hour ultimatum. Traffic in the town has been disrupted by the long-running construction.",
    ),
    "0a135c": (
        "वन विभाग ने एक जनवरी से गुरु घासीदास-तमोर पिंगला टाइगर रिजर्व में जंगल सफारी शुरू कर दी है, जिससे वन्यजीव पर्यटन को बढ़ावा मिलेगा। 130 मिनट की सफारी में पर्यटक बाघों और गुफाओं को देख सकेंगे।",
        "The forest department has started jungle safaris in the Guru Ghasidas-Tamor Pingla tiger reserve from 1 January to boost wildlife tourism. The 130-minute safari takes visitors past tigers and ancient caves.",
    ),
    "157b72": (
        "बिलासपुर में नए रेल नियम लागू हो गए हैं, जिनके तहत एसी कोच का कंबल, चादर या तौलिया घर ले जाने पर दो हजार रुपये का जुर्माना लगेगा। जुर्माना न भरने पर 24 घंटे तक जेल या 10 हजार रुपये तक का जुर्माना हो सकता है और आरपीएफ को कार्रवाई के व्यापक अधिकार मिले हैं।",
        "New railway rules are in force in Bilaspur under which taking an AC coach's blanket, sheet or towel home attracts a Rs 2,000 fine. Failure to pay can mean up to 24 hours in jail or a fine up to Rs 10,000, with the RPF given wider powers to act.",
    ),
    "8d664c": (
        "रायपुर साहित्य उत्सव 2027 से पहले राजनांदगांव में संवाद कार्यक्रम हुआ, जिसमें साहित्यकारों ने साहित्य के मानव कल्याण के उद्देश्य, युवा पीढ़ी को पुस्तकों से जोड़ने और स्थानीय साहित्यिक विरासत पर चर्चा की।",
        "Ahead of the Raipur Sahitya Utsav 2027, writers met in Rajnandgaon to discuss literature's role in human welfare, drawing the young back to books and the region's literary heritage.",
    ),
    "547a8b": (
        "छत्तीसगढ़ में मौसम शुष्क बना हुआ है और दुर्ग में अधिकतम तापमान 31.2 डिग्री सेल्सियस तक पहुंच गया, जबकि अंबिकापुर में न्यूनतम तापमान 8 डिग्री दर्ज हुआ। मौसम विभाग के मुताबिक सात और आठ जनवरी को बारिश का अलर्ट है, जबकि उत्तर भारत से आ रही ठंडी हवाओं का असर तीन दिन तक बना रहेगा।",
        "The weather across Chhattisgarh is dry, with Durg recording a maximum of 31.2 degrees Celsius and Ambikapur a minimum of 8 degrees. The weather office has sounded a rain alert for 7 and 8 January, while cold winds from north India will keep the chill for about three days.",
    ),
    "82596e": (
        "प्रधानमंत्री नरेंद्र मोदी ने 21वें रोजगार मेले में देशभर के 70 हजार से अधिक युवाओं को सरकारी नौकरी के नियुक्ति पत्र दिए, जिनमें छत्तीसगढ़ के 161 युवाओं को भी नियुक्ति पत्र मिले। इस मौके पर केंद्र सरकार ने रोजगार से जुड़ी कई योजनाओं का जिक्र किया।",
        "Prime Minister Narendra Modi handed over appointment letters to more than 70,000 young people at the 21st Rojgar Mela, including 161 from Chhattisgarh. The Centre also highlighted its employment schemes at the event.",
    ),
    "e0db5b": (
        "दुर्ग जिले में छत्तीसगढ़ खेल महोत्सव 2026-27 की शुरुआत हो गई है, जिसमें गिल्ली-डंडा, कबड्डी, खो-खो और कुश्ती जैसी पारंपरिक प्रतियोगिताएं होंगी। पुरुषों के साथ महिला खिलाड़ी भी इन खेलों में हिस्सा लेंगी।",
        "The Chhattisgarh Khel Mahotsav 2026-27 has begun in Durg district with traditional competitions such as gilli-danda, kabaddi, kho-kho and wrestling. Women athletes will compete alongside men.",
    ),
    "81630c": (
        "कांकेर के कलेक्टर और विधायक ने 104 वर्षीय एक महिला का जन्मदिन मनाया और उन्हें सम्मानित किया। जिला प्रशासन ने इसे योजनाओं का लाभ अंतिम व्यक्ति तक पहुंचाने की दिशा में संवेदनशील पहल बताया है।",
        "Kanker's collector and MLA celebrated the 104th birthday of an elderly woman and honoured her. The district administration described it as part of its effort to take welfare schemes to the last person in the queue.",
    ),
    "ced22d": (
        "नए साल 2027 की शुरुआत में छत्तीसगढ़ के सरकारी कर्मचारियों को महंगाई भत्ते में बढ़ोतरी का तोहफा मिल सकता है। कर्मचारी संगठनों को उम्मीद है कि राज्य सरकार जल्द ही डीए बढ़ाने की घोषणा करेगी।",
        "Chhattisgarh government employees may get a dearness allowance hike at the start of 2027. Employees' organisations expect the state government to announce the increase soon.",
    ),
    "626992": (
        "बिलासपुर के सरकंडा क्षेत्र में नौवीं कक्षा की छात्रा से दुष्कर्म का मामला सामने आया है और पीड़िता की मां की शिकायत पर पुलिस ने एक नाबालिग को हिरासत में लिया है। बीएनएस और पॉक्सो एक्ट के तहत केस दर्ज कर जांच की जा रही है।",
        "A case of rape of a Class 9 student has been reported in Sarkanda, Bilaspur, and police have taken a minor into custody on a complaint by the girl's mother. A case has been registered under the BNS and the POCSO Act.",
    ),
    "e218c8": (
        "छत्तीसगढ़ में राशन कार्ड से जुड़े सभी काम अब ऑनलाइन हो गए हैं, जिसमें नया कार्ड बनवाना, नाम जोड़ना या हटाना और मुखिया बदलना शामिल है। साय सरकार की इस सुविधा से लोगों को दफ्तरों के चक्कर नहीं लगाने पड़ेंगे।",
        "All ration-card work in Chhattisgarh has moved online - issuing a new card, adding or removing names and changing the head of the family. The Sai government's move means people no longer need to queue at offices.",
    ),
    "4122f4": (
        "छत्तीसगढ़ सरकार ने नववर्ष पर भारतीय वन सेवा के अधिकारियों को प्रमोशन का तोहफा दिया है, जिसमें 1997 बैच की संजीता गुप्ता पीसीसीएफ और 2002 बैच की सोमा दास एपीसीसीएफ बनेंगी। 2009 और 2013 बैच के अधिकारियों को भी पदोन्नति मिली है।",
        "The Chhattisgarh government has promoted Indian Forest Service officers as a New Year gift: Sanjita Gupta of the 1997 batch becomes PCCF and Soma Das of the 2002 batch APCCF, with officers of the 2009 and 2013 batches also promoted.",
    ),
    "ad8d55": (
        "छत्तीसगढ़ कैबिनेट ने ओडिशा से महानदी जल समझौते पर मुहर लगा दी है, जिससे 10 साल से चल रही अड़चन खत्म होगी। इससे बिलासपुर के किसानों और पांच प्रमुख बैराजों को पूरा पानी मिल सकेगा।",
        "The Chhattisgarh cabinet has approved the Mahanadi water agreement with Odisha, ending a decade-long logjam. Farmers in Bilaspur and five major barrages will now get their full share of water.",
    ),
    "998250": (
        "छत्तीसगढ़ सरकार के डिजिटल नेटवर्क पर रैनसमवेयर हमले के बाद करीब 20 सरकारी विभागों की वेबसाइटें अस्थायी रूप से बंद कर दी गई हैं और हैकर्स ने लॉक किए गए डेटा के बदले 1500 डॉलर की फिरौती मांगी है। सर्ट-इन की टीम मामले की जांच कर रही है।",
        "After a ransomware attack on the Chhattisgarh government's digital network, websites of about 20 departments have been temporarily shut down and hackers have demanded $1,500 to unlock the data. CERT-In is investigating.",
    ),
}

# extra sources clubbed into the entry: key -> [other keys]
MERGE = {
    "8dfeb4": ["7239ce", "79ff27", "58692b", "c827e0"],  # Sarona derailment, all outlets
    "0a135c": ["3832c3"],                                  # tiger reserve safari
    "547a8b": ["490326", "d05540", "99506a"],               # weather round-up
    "82596e": ["3e028e"],                                   # Rojgar Mela
}

# not published: already live, or a repeat of a live article
SKIP = {
    "814698": "same story as live article a051 (sap-era settlement)",
    "7239ce": "merged into 8dfeb4",
    "79ff27": "merged into 8dfeb4",
    "58692b": "merged into 8dfeb4",
    "c827e0": "merged into 8dfeb4",
    "3832c3": "merged into 0a135c",
    "490326": "merged into 547a8b",
    "d05540": "merged into 547a8b",
    "99506a": "merged into 547a8b",
    "3e028e": "merged into 82596e",
    "ba1c5b": "IPS promotions already live (from batch 1)",
    "d5915b": "IPS promotions already live (from batch 1)",
    "11d57c": "IPS promotions already live (from batch 1)",
    "8b76c1": "same story as live article a004 (Birgaon horse-trading)",
    "469626": "same story as live article a002 (Anganwadi training)",
    "88dd98": "Odisha (Sundargarh) crime, not Chhattisgarh news",
}
