#!/usr/bin/env python3
"""Build data/incoming/batch-N.json from data/fetched.json entries.

Each entry needs a hand-written one-paragraph Hindi summary and the same
in English. Entries are addressed by their position in the dated, newest
first list that this script prints with --list.

Usage:
  python3 make_batch.py --list            # show indices to summarise
  python3 make_batch.py --batch 1         # write data/incoming/batch-1.json
"""

import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
FETCHED = os.path.join(ROOT, "data", "fetched.json")
INCOMING = os.path.join(ROOT, "data", "incoming")

# index -> (summary_hi, summary_en)
SUMMARIES = {
    1: (
        "सारंगढ़-बिलाईगढ़ जिले के भीखमपुरा स्थित महादेव नगर की सपेरा बस्ती की महिलाएं अब सांपों का खेल दिखाने की जगह करघे पर कपड़े बुनकर आत्मनिर्भरता की नई इबारत लिख रही हैं। दो पीढ़ियां मिलकर इस बदलाव को आगे बढ़ा रही हैं, जिससे परिवारों की आमदनी और बच्चों की पढ़ाई दोनों को नया आधार मिला है।",
        "In the sap-era (snake charmer) settlement of Mahadev Nagar in Bheekhampura, Sarangarh-Bilaigarh district, women have moved from showing snake tricks to weaving cloth on handlooms. Two generations are driving the shift, giving families steadier incomes and children a firmer footing in school.",
    ),
    2: (
        "राजनांदगांव जेल में योगाचार्य डॉ. रामभगत सोनकर बंदियों को नियमित योग और प्राणायाम सिखा रहे हैं। इससे कैदियों का मानसिक तनाव घट रहा है, दिनचर्या में अनुशासन आ रहा है और रिहाई के बाद समाज में लौटने की तैयारी को बल मिल रहा है।",
        "At Rajnandgaon jail, yoga instructor Dr Rambhagat Sonkar teaches inmates yoga and pranayama every day. Officials say it is easing mental stress, bringing discipline to the daily routine and preparing prisoners to return to society after release.",
    ),
    3: (
        "कोंडागांव जिले के बड़ेराजपुर ब्लॉक की ग्राम पंचायत छिंदली में सामाजिक कुरीतियों के खिलाफ महिलाओं और पुरुषों की विशेष ग्रामसभा हुई। सभा में फिजूलखर्ची और नशे पर रोक लगाने का संकल्प लिया गया, जबकि उल्लंघन करने पर पांच हजार रुपये जुर्माने का प्रावधान तय किया गया।",
        "A joint gram sabha of men and women in Chindli village of Baderajpur block, Kondagaon district, resolved to curb wasteful spending and alcohol in the village. The sabha fixed a Rs 5,000 penalty for violations and pressed for a drug-free, better educated village.",
    ),
    4: (
        "छत्तीसगढ़ में जनगणना 2027 की तैयारी तेज हो गई है और परिवार अपनी जानकारी घर बैठे सेल्फ एन्यूमरेशन से दर्ज करा सकेंगे। स्व-गणना की प्रक्रिया पूरी होने के बाद 25 जनवरी से 28 फरवरी तक प्रगणक घर-घर जाकर उन परिवारों का विवरण लेंगे जिन्होंने ऑनलाइन जानकारी नहीं दी है।",
        "Preparation for Census 2027 has picked up in Chhattisgarh, with families able to record their details at home through self-enumeration. Once that window closes, enumerators will visit households from 25 January to 28 February to collect details from those who did not register online.",
    ),
    5: (
        "छत्तीसगढ़ में 2300 रिक्त सहायक शिक्षक पदों पर नियुक्ति की मांग को लेकर आंदोलनरत डीएड अभ्यर्थियों की शिक्षा मंत्री के साथ हुई बैठक बेनतीजा रही और अभ्यर्थियों ने दिल्ली न्याय यात्रा जारी रखने की बात कही है। इधर प्रशासन ने अभ्यर्थियों को मनाने के लिए कलेक्टर और एसपी को मौके पर भेजा है, जबकि मंत्री गजेंद्र यादव के साथ नियुक्ति को लेकर बैठक होनी है।",
        "A meeting between DEd candidates and the education minister over 2,300 vacant assistant teacher posts ended without a result, and the candidates said their 'Delhi nyay yatra' will continue. The district collector and superintendent of police were sent to placate them, and a further meeting on appointments is due with minister Gajendra Yadav.",
    ),
    6: (
        "भिलाई-चरोदा नगर निगम के नवनिर्वाचित 40 पार्षदों और महापौर सुजीत बघेल ने शपथ ली, लेकिन समारोह में सम्मान को लेकर हंगामा हो गया। पूर्व मुख्यमंत्री भूपेश बघेल ने आयुक्त को फटकार लगाते हुए कहा कि यही प्रजातंत्र है।",
        "The newly elected mayor Sujeet Baghel and 40 councillors of Bhilai-Charoda municipal corporation took oath, but the ceremony was disrupted by a row over protocol. Former chief minister Bhupesh Baghel rebuked the commissioner at the event.",
    ),
    7: (
        "छत्तीसगढ़ में ओबीसी समाज को 27 प्रतिशत आरक्षण देने की मांग पर विचार के लिए गठित 35 सदस्यीय कमेटी की पहली बैठक नवा रायपुर के सर्किट हाउस में उपमुख्यमंत्री अरुण साव की अध्यक्षता में शुरू हुई। कमेटी समाज की मांगों पर विचार कर सरकार को सुझाव देगी।",
        "The 35-member committee set up to consider 27 per cent reservation for the OBC community in Chhattisgarh held its first meeting at the circuit house in Nava Raipur, chaired by deputy chief minister Arun Sao. The panel will examine the community's demands and recommend a way forward to the government.",
    ),
    9: (
        "बिलासपुर में 2300 सहायक शिक्षक पदों पर नियुक्ति की मांग कर रहे डीएड अभ्यर्थियों का आंदोलन महामाया देवी मंदिर तक पहुंचा, जहां अभ्यर्थियों ने जमीन पर लेटकर देवी के दरबार में अपनी मांग रखी। इसके बाद शिक्षा मंत्री ने उन्हें बुलावा भेजा है और रायपुर में बैठक तय की गई है।",
        "In Bilaspur, DEd candidates demanding appointment against 2,300 assistant teacher posts took their protest to the Mahamaya Devi temple and lay on the ground before the shrine. The education minister then summoned them for a meeting in Raipur.",
    ),
    10: (
        "रायपुर में एक कारोबारी से 'अनिल कपूर' बनकर फोन करने वाले ठग ने अकाउंट रजिस्ट्रेशन के नाम पर पहले पांच रुपये जमा कराए और फिर कई ट्रांजैक्शन के जरिए कुल 10 लाख रुपये खाते से निकाल लिए। पुलिस मामले की जांच कर रही है।",
        "A fraudster who called a Raipur businessman posing as actor Anil Kapoor got him to deposit Rs 5 as an account-registration step, then drained about Rs 10 lakh through a series of transactions. Police are investigating.",
    ),
    11: (
        "बिलासपुर के पचपेड़ी क्षेत्र निवासी आशीष साहू से पांच टन सरिया सप्लाई करने का झांसा देकर दो लाख 60 हजार 100 रुपये ठग लिए गए। रकम लेने के बाद माल नहीं भेजा गया और फोन बंद कर दिया गया, जिस पर पुलिस ने रायपुर के सेल्स मैनेजर रोहित कुमार के खिलाफ केस दर्ज किया है।",
        "Ashish Sahu of Pachpedi in Bilaspur was cheated of Rs 2.60 lakh on the promise of five tonnes of steel bars that never arrived, after which the seller switched off his phone. Police have booked a Raipur-based sales manager, Rohit Kumar.",
    ),
    12: (
        "अंबिकापुर में पूर्व उप मुख्यमंत्री टीएस सिंहदेव ने सरकार पर तीन मोर्चों पर हमला बोला और कहा कि सरकार डर से नहीं चल रही है। उन्होंने विधानसभा की घटना को सरकार की गंभीर लापरवाही बताते हुए एनएसए लगाने को दादागिरी कहा।",
        "Former deputy chief minister TS Singhdeo attacked the state government on three counts in Ambikapur, saying it survives on fear rather than confidence. He called the assembly incident a serious failure of the government and described the use of the NSA as bullying.",
    ),
    13: (
        "नवा रायपुर के राखी थाना पुलिस ने शादी का झांसा देकर दुर्ग की एक युवती का शोषण करने और वीडियो वायरल करने की धमकी देकर 10 लाख रुपये मांगने के आरोप में सजल जैन (29) को गिरफ्तार किया है। आरोपी जाति का हवाला देकर शादी से मुकर गया था।",
        "Police at Rakhi police station in Nava Raipur have arrested Sajal Jain, 29, for allegedly exploiting a woman from Durg on the promise of marriage and then demanding Rs 10 lakh by threatening to circulate a video. The accused is said to have backed out of the marriage citing caste.",
    ),
    14: (
        "छत्तीसगढ़ सरकार ने नए साल पर गन्ना किसानों को बड़ी सौगात देते हुए 24.55 करोड़ रुपये की बोनस राशि उनके खातों में जारी कर दी है। किसान अपने बैंक खाते या सहकारी शक्कर कारखाने से भुगतान की जानकारी जांच सकते हैं।",
        "The Chhattisgarh government released Rs 24.55 crore in bonus to sugarcane farmers as a New Year gift, credited directly to their accounts. Farmers can check the payment through their bank accounts or the cooperative sugar mill.",
    ),
    15: (
        "विधायक पुरंदर मिश्रा के बयान पर पूर्व मुख्यमंत्री भूपेश बघेल ने तीखा पलटवार किया और कहा कि 'नया मुल्ला ज्यादा प्याज खा रहा है'। इससे छत्तीसगढ़ की सियासत में नया विवाद खड़ा हो गया है।",
        "Former chief minister Bhupesh Baghel hit back sharply at MLA Purandar Mishra's remarks, saying the 'new mullah is eating more onions'. The exchange has opened a fresh political row in Chhattisgarh.",
    ),
    16: (
        "सक्ती में नववर्ष 2027 के मौके पर न्यूज चैनल INH 24×7 के नए साल के कैलेंडर का विमोचन किया गया। कार्यक्रम में जांजगीर-चांपा सांसद कमलेश जांगड़े और जैजैपुर विधायक बालेश्वर साहू समेत कई जनप्रतिनिधियों ने शिरकत कर नए साल की शुभकामनाएं दीं।",
        "News channel INH 24x7 launched its New Year calendar at a function in Sakti attended by Janjgir-Champa MP Kamlesh Jangde, Jaijaipur MLA Baleshwar Sahu and other public representatives, who wished residents for 2027.",
    ),
    17: (
        "सरकार की ओर से बनाई गई कमेटी पर सर्व आदिवासी समाज ने सवाल उठाते हुए आरोप लगाया है कि उनकी मांगों पर चर्चा नहीं हो रही है। संगठन अब आंदोलन की अगली रणनीति बनाने की तैयारी में है।",
        "The Sarv Adivasi Samaj has questioned the government committee, alleging that its demands are not being discussed. The organisation is now preparing the next phase of its agitation.",
    ),
    18: (
        "रायपुर के पंडित रविशंकर शुक्ल विश्वविद्यालय में फॉरेंसिक साइंस और एमकॉम जैसे नए विभाग तो खुल गए, लेकिन नियमित प्रोफेसरों की भर्ती नहीं हो पाई है। अतिथि शिक्षकों पर निर्भर पढ़ाई से शोध प्रभावित हो रहा है, जबकि कुलपति का कहना है कि शासन से मंजूरी का इंतजार है।",
        "Pandit Ravishankar Shukla University in Raipur has opened new departments such as forensic science and MCom, but recruitment of regular professors is stuck. Teaching carried on by guest faculty is hurting research, while the vice-chancellor says approval from the government is awaited.",
    ),
    19: (
        "बालोद में जिला कलेक्ट्रेट और जिला पंचायत कार्यालय से महज 200 से 300 मीटर की दूरी पर तेंदुआ ट्रैप कैमरे में कैद हुआ है, जबकि इसी इलाके में भालू की मौजूदगी भी दर्ज हुई है। एक दिन पहले तेंदुए ने बछड़े का शिकार किया था, जिसके बाद वन विभाग ने लोगों से सतर्क रहने और सुबह-शाम अकेले बाहर न निकलने की अपील की है।",
        "A leopard has been caught on a trap camera barely 200-300 metres from the collectorate and district panchayat offices in Balod, and a bear has also been recorded in the same patch of forest. The leopard had killed a calf a day earlier, prompting the forest department to ask residents to stay alert and avoid venturing out alone at dawn and dusk.",
    ),
    20: (
        "रायपुर के कलिंगा विश्वविद्यालय केंद्र पर विभागीय टीईटी के दौरान एक शिक्षक का टैबलेट ढाई घंटे में छह बार बदला गया और 10 बार हैंग हुआ, जिससे डेढ़ घंटा बर्बाद हुआ। सिलेबस से बाहर सवाल पूछे जाने और तकनीकी गड़बड़ी को लेकर शिक्षक संघ ने सभी अभ्यर्थियों को 10 प्रतिशत बोनस अंक देने की मांग की है।",
        "At the Kalinga University centre in Raipur, a teacher's tablet for the departmental TET had to be replaced six times in two and a half hours and hung ten times, wasting 90 minutes. Citing out-of-syllabus questions and technical failures, the teachers' association has demanded 10 per cent bonus marks for all candidates.",
    ),
    21: (
        "छत्तीसगढ़ के स्वास्थ्य विभाग ने सरकारी अस्पतालों में 177 नए चिकित्सा अधिकारियों की नियुक्ति के आदेश जारी कर दिए हैं, जिनमें एनएचएम के तहत 77 और एफआरयू अस्पतालों के लिए 100 डॉक्टर शामिल हैं। इनकी तैनाती जिला अस्पतालों, सीएचसी और शहरी आयुष्मान आरोग्य मंदिरों में होगी, जिससे इलाज की सुविधाएं बढ़ेंगी।",
        "Chhattisgarh's health department has issued orders appointing 177 new medical officers in government hospitals, including 77 under the National Health Mission and 100 for first referral unit hospitals. They will be posted in district hospitals, community health centres and urban Ayushman Arogya Mandirs.",
    ),
    25: (
        "पंडरिया विधानसभा क्षेत्र की विधायक भावना बोहरा की पहल पर गन्ना पेराई वर्ष 2025-26 का बोनस जारी हो गया है और पण्डरिया सहकारी शक्कर कारखाने के 8,049 किसानों के खाते में कुल 11.66 करोड़ रुपये पहुंच गए हैं। 95.95 रुपये प्रति क्विंटल की दर से यह राशि जारी की गई है।",
        "Acting on the initiative of Pandariya MLA Bhavna Bohra, the 2025-26 sugarcane bonus has been released, with Rs 11.66 crore reaching the accounts of 8,049 farmers of the Pandariya cooperative sugar mill. The bonus was paid at Rs 95.95 per quintal.",
    ),
    26: (
        "कवर्धा जिले के पंडरिया थाना क्षेत्र के ग्राम बांधा में बीती रात तेज रफ्तार स्कार्पियो ने पैदल चल रहे तीन लोगों को टक्कर मार दी, जिससे एक युवक की मौत हो गई और दो लोग घायल हो गए हैं। पुलिस ने मामला दर्ज कर जांच शुरू कर दी है।",
        "A speeding Scorpio hit three pedestrians in village Bandha of Pandariya police station area in Kawardha district late on Saturday night, killing one young man and injuring two others. Police have registered a case and begun investigating.",
    ),
    27: (
        "छत्तीसगढ़ में धान खरीदी की अंतिम तारीख को लेकर सियासत तेज हो गई है और पूर्व मुख्यमंत्री भूपेश बघेल ने मीडिया के सामने कहा कि खरीदी 15 जनवरी नहीं, बल्कि चार जनवरी से ही बंद हो जाएगी। भाजपा सरकार पर किसानों का धान नहीं खरीदने का आरोप लगाते हुए कांग्रेस ने मुद्दा गरमा दिया है।",
        "A political row has erupted over the last date for paddy procurement in Chhattisgarh, with former chief minister Bhupesh Baghel telling the media that procurement will close from 4 January rather than 15 January. The Congress has accused the BJP government of not buying farmers' paddy.",
    ),
    28: (
        "रायपुर के डॉ. सुनील दत्त मिश्रा को नव भारत साहित्य परिषद का राष्ट्रीय अध्यक्ष मनोनीत किया गया है। विशाखापत्तनम में आयोजित कार्यक्रम में न्यू इंडिया मिशन के राष्ट्रीय अध्यक्ष रवि चाणक्य ने उनके नाम की घोषणा की, जिससे साहित्य जगत में उत्साह है।",
        "Dr Sunil Dutt Mishra of Raipur has been nominated national president of the Nav Bharat Sahitya Parishad. Ravi Chankya, national president of the New India Mission, announced the appointment at a programme in Visakhapatnam.",
    ),
    29: (
        "बीजापुर जिले के नक्सल प्रभावित पेड़ाकोरमा गांव में आजादी के 79 साल बाद पहली बार ग्रिड से बिजली पहुंची है और नए साल की पूर्व संध्या पर गांव में बल्ब जले। 10 किलोमीटर लाइन बिछाकर और 550 खंभे लगाकर गांव को बिजली से जोड़ा गया।",
        "For the first time in 79 years since independence, grid electricity has reached Pedakorma village in Naxal-affected Bijapur district, with bulbs lit on New Year's Eve. The village was connected by laying 10 km of line and erecting 550 poles.",
    ),
    31: (
        "रामानुजगंज के प्रोफेसर मोहम्मद आकिफ से कथित मारपीट का वीडियो वायरल होने के बाद गढ़वा के एसपी ने चार पुलिसकर्मियों को निलंबित कर दिया है। मामले की जांच जारी है।",
        "After a video of the alleged assault on Professor Mohammad Akif of Ramanujganj went viral, the Garhwa superintendent of police suspended four policemen. An inquiry is under way.",
    ),
    32: (
        "अंतागढ़ के वरिष्ठ भाजपा विधायक विक्रम देव उसेंडी की माता सोमबती उसेंडी का एम्स में निधन हो गया है। मुख्यमंत्री विष्णुदेव साय ने शोक जताते हुए परिवार के प्रति संवेदना व्यक्त की है।",
        "Somwati Usendi, mother of senior BJP MLA Vikram Dev Usendi from Antagarh, died at AIIMS. Chief minister Vishnu Deo Sai expressed condolences to the family.",
    ),
    33: (
        "शबरी नदी के गुप्तेश्वर पिकनिक हादसे में लापता एएसआई उमा नायक की तलाश लगातार जारी है, लेकिन अब तक कोई सुराग नहीं मिला है। परिजनों ने उनकी जानकारी देने वाले को एक लाख रुपये का इनाम देने की घोषणा की है।",
        "The search continues for ASI Uma Nayak, missing since the Gupteshwar picnic accident on the Shabari river, without a trace so far. Her family has announced a Rs 1 lakh reward for information.",
    ),
    34: (
        "छत्तीसगढ़ कर्मचारी चयन मंडल ने वर्ष 2027 का वार्षिक परीक्षा कैलेंडर जारी कर दिया है, जिसमें भर्ती और प्रवेश परीक्षाओं की तारीखें शामिल हैं। सरकारी नौकरी की तैयारी कर रहे अभ्यर्थी कैलेंडर से अपनी परीक्षा की तैयारी की योजना बना सकते हैं।",
        "The Chhattisgarh Staff Selection Board has released its annual exam calendar for 2027, listing dates for recruitment and entrance tests. Aspirants preparing for government jobs can plan their schedule around it.",
    ),
    35: (
        "प्रधानमंत्री फसल बीमा योजना के तहत रबी फसल वर्ष 2026-27 के पंजीयन की अंतिम तिथि बढ़ा दी गई है, जिससे किसानों को राहत मिली है। राष्ट्रीय फसल बीमा पोर्टल पर अब तक 87,928 आवेदन दर्ज हो चुके हैं।",
        "The last date for registering rabi crops under the Pradhan Mantri Fasal Bima Yojana for 2026-27 has been extended, giving farmers relief. So far 87,928 applications have been filed on the national crop insurance portal.",
    ),
    36: (
        "बलौदाबाजार में एक ढाबा मालिक ने कथित तौर पर खाना 'टेस्टी नहीं' कहने पर एक युवक की हत्या कर दी। पुलिस ने आरोपी के खिलाफ मामला दर्ज कर जांच शुरू कर दी है।",
        "A dhaba owner in Balodabazar allegedly killed a young man after he said the food was not tasty. Police have registered a case and are investigating.",
    ),
    37: (
        "अभनपुर में सरपंच और पंच समिति ने अपने पैसों से गांव के स्कूलों को 40 कंप्यूटर वितरित कर ग्रामीण बच्चों को डिजिटल शिक्षा से जोड़ने की सराहनीय पहल की है। इससे गांव के विद्यार्थियों को तकनीकी शिक्षा का लाभ मिलेगा।",
        "In Abhanpur, a sarpanch and panch committee have distributed 40 computers to village schools from their own funds, connecting rural children to digital education. Students will now have access to technical learning.",
    ),
    38: (
        "नए साल पर राज्य शासन ने भारतीय पुलिस सेवा के तीन वरिष्ठ अधिकारियों कल्लूरी शिवराम प्रसाद, प्रदीप गुप्ता और विवेकानंद को विशेष पुलिस महानिदेशक के वेतनमान पर प्रमोट किया है। इसके बाद छत्तीसगढ़ में अब सात डीजी हो गए हैं।",
        "The state government promoted three senior IPS officers - Kalluri Shivram Prasad, Pradeep Gupta and Vivekanand - to the special director general pay scale on New Year. Chhattisgarh now has seven DGs.",
    ),
    39: (
        "नगरीय निकाय आम निर्वाचन 2026 के बाद बिलासपुर में पहले महापौर और अध्यक्ष तथा पार्षद शपथ लेंगे, उसके बाद स्पीकर और उपाध्यक्ष का चुनाव होगा। नगर निगम, नगर पालिका परिषद और नगर पंचायतों में पहले सम्मिलन की प्रक्रिया तय कर दी गई है।",
        "After the 2026 urban body elections, Bilaspur will first administer oath to the mayor, president and councillors, with the speaker and deputy speaker elected afterwards. The procedure for the first meeting of corporations, councils and panchayats has been fixed.",
    ),
    40: (
        "दंतेवाड़ा जिले में नक्सलमुक्ति के बाद नए साल पर पर्यटन स्थलों पर उल्लास देखने को मिल रहा है और किरंदुल के पास मलांगीर जलप्रपात में सैलानियों का हुजूम उमड़ा। रायपुर, भिलाई से लेकर ओडिशा तक के पर्यटक यहां पहुंच रहे हैं।",
        "With Naxal violence receding in Dantewada district, tourist spots are buzzing again and the Malangir waterfall near Kirandul drew a big holiday crowd. Visitors came from Raipur and Bhilai as well as neighbouring Odisha.",
    ),
    41: (
        "छत्तीसगढ़ में परिसीमन की प्रक्रिया शुरू हो गई है और परिसीमन आयोग ने विधानसभा अध्यक्ष डॉ. रमन सिंह से पांच विधायकों के नाम मांगे हैं। प्रस्तावित बदलाव के बाद राज्य में विधानसभा की 135 और लोकसभा की 17 सीटें होने की संभावना है, जिसके लिए कांग्रेस ने 11 नेताओं की समिति बनाई है।",
        "The delimitation process has begun in Chhattisgarh, with the delimitation commission asking Speaker Dr Raman Singh for the names of five MLAs. The proposed changes could take the assembly to 135 seats and the Lok Sabha tally to 17; the Congress has set up an 11-member committee on it.",
    ),
}

# additional sources to clump into an entry: index -> [other indices]
MERGE = {
    5: [22],     # DEd candidates: minister meeting + collector/SP reaching out
    19: [30],    # Balod leopard
    21: [23, 24],  # 177 new doctors
    38: [42],    # IPS promotions
}

# entries not to publish: duplicates of articles already live on the site
SKIP = {
    8: "same event as published article a028 (Sarona derailment)",
}


def key_for(link):
    """Stable short key for an item, so batches never depend on position."""
    return hashlib.sha1(link.encode("utf-8")).hexdigest()[:6]


def published_links():
    """Source URLs already live or waiting in the store / incoming batches."""
    links = set()
    store = os.path.join(ROOT, "data", "articles.jsonl")
    if os.path.exists(store):
        with open(store, encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    for src in json.loads(line).get("sources", []):
                        links.add(src.get("url"))
    skip_file = os.path.join(ROOT, "data", "skipped.json")
    if os.path.exists(skip_file):
        with open(skip_file, encoding="utf-8") as fh:
            links.update(json.load(fh).keys())
    for path in sorted(__import__("glob").glob(os.path.join(INCOMING, "*.json"))):
        with open(path, encoding="utf-8") as fh:
            for rec in json.load(fh):
                for src in rec.get("sources", []):
                    links.add(src.get("url"))
    return links


def dated_items():
    with open(FETCHED, encoding="utf-8") as fh:
        items = [i for i in json.load(fh) if i.get("published_at")]
    items.sort(key=lambda i: i["published_at"], reverse=True)
    return items


def load_spec(path):
    """Load a batch spec module: SUMMARIES / MERGE / SKIP."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("batch_spec", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SUMMARIES, getattr(mod, "MERGE", {}), getattr(mod, "SKIP", {})


def make(batch_no, first_id=51, spec_path=None):
    items = dated_items()
    by_key = {key_for(i["link"]): i for i in items}
    summaries, merge, skip = SUMMARIES, MERGE, SKIP
    if spec_path:
        summaries, merge, skip = load_spec(spec_path)
    records = []
    n = first_id
    for key in list(summaries):
        if isinstance(key, int):
            item = items[key - 1]
            key = key_for(item["link"])
        else:
            item = by_key.get(key)
            if item is None:
                print(f"  WARN key {key} no longer in the feed window, skipped")
                continue
        key = key_for(item["link"])
        if key in skip:
            print(f"  skip {key} {skip[key]}")
            continue
        sources = [{"name": item["source"], "url": item["link"]}]
        for other in merge.get(key, []):
            o = by_key.get(other) if isinstance(other, str) else items[other - 1]
            if o:
                sources.append({"name": o["source"], "url": o["link"]})
        hi, en = summaries[key if key in summaries else idx]
        records.append({
            "id": f"a{n:03d}",
            "headline_hi": item["title"],
            "published_at": item["published_at"],
            "summary_hi": hi,
            "summary_en": en,
            "sources": sources,
        })
        n += 1
    os.makedirs(INCOMING, exist_ok=True)
    path = os.path.join(INCOMING, f"batch-{batch_no}.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(records, fh, ensure_ascii=False, indent=1)
    print(f"wrote {path}: {len(records)} records ({n - first_id} ids, a{first_id:03d}-a{n - 1:03d})")


def show(pending_only=True):
    items = dated_items()
    done = published_links() if pending_only else set()
    shown = 0
    for n, item in enumerate(items, 1):
        if item["link"] in done:
            continue
        shown += 1
        print(f"key {key_for(item['link'])} | {item['source']} | {item['published_at'][:16]} | "
              f"img={'Y' if item.get('image_url_feed') else 'n'}")
        print(f"  T: {item['title'][:180]}")
        print(f"  D: {(item.get('description') or '')[:230]}")
    print(f"-- {shown} dated items still unpublished --")


if __name__ == "__main__":
    if "--list" in sys.argv:
        show()
    else:
        batch = 1
        if "--batch" in sys.argv:
            batch = int(sys.argv[sys.argv.index("--batch") + 1])
        first = 51
        if "--first-id" in sys.argv:
            first = int(sys.argv[sys.argv.index("--first-id") + 1])
        spec = None
        if "--spec" in sys.argv:
            spec = sys.argv[sys.argv.index("--spec") + 1]
        make(batch, first, spec)
