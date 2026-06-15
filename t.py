◄⏤🝛꯭𝐈𝛕ᷟ𝚣⃪ꙴ🥀⃝⃪𝐒𝐔𝐏𝐑𝐄𝐌𝐄 𝐗𝐃⃝☠⎯꯭♡꧂ • ❰ 𝐃𝐄𝐅𝐀𝐔𝐋𝐓𝐄𝐑𝐒 ❱ 【「 Sקrシ︎xᴅ𓊉 」】:
import os
import sys
import json
import random
import time
import asyncio
import threading
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from collections import defaultdict

# =============== FIX FOR EVENT LOOP ================
if sys.version_info[0] == 3 and sys.version_info[1] >= 10:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

# =============== PYROGRAM IMPORTS ================
from pyrogram import Client, filters, enums
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from pyrogram.errors import FloodWait, SlowmodeWait

# =============== CONFIGURATION ================
API_ID = 39035274
API_HASH = "6a0b24e16c4bea2bbc975b7dbb0c1e64"
BOT_TOKEN = "8951612687:AAEvUqLap2uhoeGlwIGtNnmjVE1YLKk4EE4"
OWNER_ID = 8722144519
OWNER_USERNAME = "SUPRRME_DEFAULTERS"  # Your username without @
BOT_USERNAME = "ll_SUPRRME_XD_7_ll_BOT"

# =============== CUSTOM LINES ================
CUSTOM_LINES = [
    "🔥 teri mummy ki chut!",
    "⚡ bahen k lode teri dadi ki black hairy pussy",
    "🚀 teri mummy ko ulta ltkakr taangduga aur uski chut maruga!",
    "✨ bsdk teri mummy teri dadi sb randi ki bachi h",
    "🔥 teri mummy ki chut!",
    "⚡ bahen k lode teri dadi ki black hairy pussy",
    "🚀 teri mummy ko ulta ltkakr taangduga aur uski chut maruga!",
    "✨ bsdk teri mummy teri dadi sb randi ki bachi h",
    
    "🔥 teri mummy ki chut!",
    "⚡ bahen k lode teri dadi ki black hairy pussy",
    "🚀 teri mummy ko ulta ltkakr taangduga aur uski chut maruga!",
    "✨ bsdk teri mummy teri dadi sb randi ki bachi h",
    "bahenklodo tumhari maa meri setting",
    "teri mummy randi h randi bsdk",
    "teri mummy ki pussy m scooter dalduga",
    "teri mummy ki pussy me cum krduga randi maa k bache",
    "tera khandan hi randiyo ka h",
    "teri dadi ki pussy me mera lund",
    "teri mummy ko chodkr ulta ltkakr uske muh me loda deduga",
    "teri mummy ko deepthroat deduga madarchod k bache",
    "✌️✌️tera papa bhi randi ki aulad h bsdk",
    "teri mummy ko yoga sikhaduga aur usko different styles me choduga",
    "tera papa hu mai teri mummy ka bf jis s vo chudkr gyi thi",
    "teri maa ki pussy me scooter dalduga bahen k lode🤣🤣",
    "teri maa ki chut me bihari gutka khakr thuk kr chale gye the🔥🔥",
    "💀💀teri maa ka bosda randi k beej",
    "✌️✌️teri maa ki chut me 2finger dekr uska paani nikalduga",
    "🔥🔥teri maa k muh me gass pipe dekr uski gaand me fire lgakr tere baap ki gaand jalauga",
    "😂😍😍teri randi maa ko chodkr maine gb road pr beach diya tha",
    "🙌🙌teri mummy k haath divar pr lgvadiye the 10bihariyo ne",
    "teri mummy ki chut madarchodo hizda hai hai",
    "air jorden ke jute se teri ki chut pr maar maar ke laal kr dunga",
    "madarchodo baap se ladega apne teri ma ki chut kha jaunga ramdi",
    "teri maa ki chhut ka khaa jaunga madarchodo randi ki aulad",
    "teri maki chut madarchod sur ke land se ma chodunga",
    "teri maiya ka bhosda madarchodo sasti gb raod ki randi ki aulad",
    "teri mummy ki chut bsdk 🖕",
    "teri maa ki chut me mera lund bsdk 🍆💦",
    "teri gaand phat gayi kya bhag kya rha hai 🏃💨",
    "teri maa ne mujhe bolya ko ghas mat khila 💀",
    "teri maa ki chut ka kera hai tu 🤡",
    "teri behen ko dekh ke mera lund khara ho gya 😏",
    "tu apni maa ka dudh peena band kar de 🍼",
    "teri behen ki chut me 5 bihari ek saath 🥵",
    "teri shakal dekh ke mera lund murjha gya 🥀",
    "teri behen to meri ex hai ab teri maa meri current hai 😎",
    "tera baap bhi randi ki aulad hai sale 🚮",
    "teri maa ki chut me parking lot 🅿️",
    "teri behen ki chut me wifi chalta hai 📶",
    "teri behen to meri favorite randi hai 💋",

"teri maa ki chut me cloud storage ☁️",
    "teri behen ki chut me bluetooth connect 📱",
    "teri maa ki chut ka subscriber hu mai 🔔",
    "teri maa ko chod ke thak gya hu 💦",
    "teri behen ka onlyfans top donation mai hu 👑",
    "teri behen ko chodta hu to aawaz aati hai oye haye 🎵",
    "teri behen ki chut ka rent 500 hai 💵",
    "teri behen ko dekh ke mera lund bolta hai aaja 🗣️",
    "teri behen ka virginity maine li thi 🏆",
    "teri behen ke muh me mera lund 💯",
    "teri behen ko randi bana ke chodta hu 🎯",
    "teri behen to meri sugarmammy hai 🍭",
    "teri behen ke muh ka swad chang hai 👅",
    "teri behen ko randi banane ka master hu mai 🧠",
    "teri behen ki chut ka toll free number 📞",
    "teri behen ki chut ka pin 7860 📌",
    "teri behen ki chut ka rate list 💲",
    "teri behen ki chut ka catalog 📚",
    "teri behen ki chut ka location 📍",
    "teri behen ki chut ka color black 🖤",
    "teri behen ki chut ka stock available 📦",
    "teri behen ki chut ka offer zone 🏷️",
    "teri behen ki chut ki quality aaa ✅",
    "teri behen ki chut ka track record 🏅",
    "teri maa ki chut teri behen ka bhosda 🖕",
    "madarchod teri aukaat nahi hai bhaag yahan se 🤬",
    "bhadwe teri maa ki chut itna attitude kahan se laata hai 🖕",
    "itni shakal buri ki aaina bhi tod de 🔥",
    "teri photo dekh ke darwaza chod de itna ugly hai tu 🤣",
    "main aag hoon jo jalati hai aur raakh mein bhi chamakti hai 🔥",
    "meri aukaat nahi meri shaan hai 👑",
    "teri shaadi kab hai? maa ne kaha ghar par rakh legi 😂",
    "tu itna smart hai ki duniya ko laga tera baap ka paisa hai 🤣",
    "TERI MAKI CHUT ${USER} RANDI ITACHI PAPA BOL KE THODI AUKAT BANA LE PHIR BOT SE CHUDWANA AAKE 😋🥵",
    "MADARCHOD ${USER} TERI AUKAAT NAHI HAI BOT USE KARNE KI TERI MAIYA KI CHUT ME MERA LUND 🍆💦",
    "${USER} RANDI KI AULAD BOT KA USE KARE GA TERI MAKI CHUT ME TALWAR GHUSAAUNGA 🔥",
    "BHOSDIKE ${USER} TERI BEHEN KI CHUT ME BOT DAAL DUNGA TERI AUKAAT PEHLE BANA 🖕",
    "${USER} CHUTIYE TU KAUN HOTA HAI BOT USE KARNE WALA TERI MAIYA NE BOL DIYA TERA BAAP BHI NAHI HAI 🤡",
    "TERI MAKI CHUT ${USER} MADARCHOD PEHLE SUDO LE PHIR AA NAHI TO TERI GAAND MARUNGA 💀",
    "🖕 teri maa ki chut me mera 12 inch lund ghused dunga randi ke bache",
    "🤬 teri maa ko chod chod ke teri behen paida kari thi maine hi madarchod",
    "😡 teri maa ki chut ka pani nikal dunga apne lund se saali randi ki aulaad",
    "👊 teri behen ko gb road pe bitha dunga aur tu dekh ta rah jayega",
    "🖕 madarchod teri maa ki chut me 10 lund ek saath ghoosenge",
    "🤬 teri maa ka bhosda apne lund se cheer dunga",
    "😡 teri maa ko kutte ki tarah pati dunga aur teri behen ko randi bana ke laat marunga",
    "👊 madarchod teri maa ki chut me mera lund cum kar ke teri behen ke muh pe mal dunga",
    "🖕 teri maa ka doodh pi ke bigada hai tujhe",
    "🤬 teri behen ko hotel me bula ke chodunga aur teri maa ko bathroom me band kar dunga",
    "😡 teri maa ko chodte waqt teri behen ko video call karunga",
    "👊 madarchod teri maa ki chut me acid dal dunga",
    "🖕 teri maa ki pussy me mera lund fire kar ke jala dunga",
    "🤬 teri behen ki chut me 10 inch ka dilda lagake road par ghoomunga",
    "😡 teri maa ki gand me mera boot ghoos dunga",
    "👊 madarchod teri maa teri behen dono meri randi hai",
    "🖕 teri maa ki chut ka rate list bana ke gb road pe bhej dunga",
    "🤬 teri behen ko bed pe bandh kar chodunga aur tera baap video banayega",
    "😡 teri maa ki chut ka parda khol ke sab ko dikhaunga",
    "👊 teri maa ko train me bitha ke 10 lund chudwaunga madarchod",
    "🖕 teri behen ki chut mera ghar hai tu andar aa sakta hai",
    "🤬 teri maa ki chut me 5 lund spinning kar rahe hai",
    "😡 teri maa ko chod chod ke thak gaya hu ab teri dadi ki baari hai",

"👊 madarchod teri maa ki chut ka hisab kitab bana ke tax bharunga",
    "🖕 teri behen ka onlyfans account main khud banata hu",
    "🤬 teri maa ki chut me mera lund ghoom raha hai jaise fan ke blade",
    "😡 teri maa ko 50 bihariyon ke saath party me chodwa dunga",
    "👊 teri behen ki chut ka opening time 24/7 hai koi bhi aa sakta hai",
    "🖕 teri maa ki pussy me snake dal dunga aur tu snake dance karega",
    "🤬 teri maa ka bhosda museum me rakh dunga entry fee leke dikhaunga",
    "😡 madarchod teri maa ki chut ka construction chal raha hai 10 lund ka bridge",
    "👊 teri maa ko ulta latka ke chodunga aur teri behen ko pakdegi",
    "🖕 teri maa ki chut ka google map location public kar dunga",
    "🤬 teri behen ki chut me bluetooth speaker laga ke gaaney bajunga",
    "😡 teri maa ki chut ka amazon delivery available hai 2 din mein aa jayega",
    "👊 madarchod teri maa ki chut me mera lund parking kar ke chala gaya",
    "🖕 teri maa ka bhosda zomato pe order kar do delivery free hai",
    "🤬 teri behen ki chut ka whatsapp group bana ke sabko add kar dunga",
    "😡 teri maa ki chut me upi payment enable karo main transaction karunga",
    "👊 teri maa ki pussy ka instagram page banake viral kar dunga",
    "🖕 teri maa ka bhosda snapchat pe filter laga ke post kar dunga",
    "🤬 teri maa ki chut me netflix subscription hai unlimited entry hai",
    "😡 teri maa ka bhosda airbnb pe rent pe chadha dunga tourist ke liye",
    "👊 madarchod teri maa ki chut ka toll plaza hai har lund ka 50 rupya",
    "🖕 teri behen ki chut ka parking lot 24/7 khula hai",
    "🤬 teri maa ki chut ka weight loss program free hai andar aaja",
    "😡 teri maa ko park me leja ke chodunga aur tu jhula jhulega",
    "👊 teri maa ki chut me covid vaccine lagti hai roj naya lund",
    "🖕 teri maa ka bhosda youtube channel hai subscribe kar 1 lakh lund",
    "🤬 madarchod teri maa ki chut ka loyalty card hai 10 chudai free",
    "😡 teri behen ki chut me bitcoin mining chal rahi hai power bachao",
    "👊 teri maa ki chut ka stock exchange hai har lund ki listing",
    "🖕 teri maa ka bhosda google review 5 star hai sab ne choda hai",
    "🤬 teri maa ki pussy me airbnb booking kar li hai main kal aaunga",
    "😡 teri maa ki chut ka dark web link leak kar dunga madarchod",
    "👊 teri behen ki chut ka referral program hai lao naye lund",
    "🖕 madarchod teri maa ki chut ka tandoor hai tandoori lund milte hain",
    "🤬 teri maa ki chut ka gym hai har lund ki exercise hoti hai",
    "😡 teri maa ka bhosda five star hotel hai andar aake dekh le",
    "👊 teri maa ki chut ka wedding hall hai 100 lund ki capacity",
    "🖕 teri maa ki pussy me 3d movie chal rahi hai free entry",
    "🤬 madarchod teri maa ki chut ka uber ride milta hai har lund ka 50",
    "😡 teri behen ki chut ka pool party hai bring your own lund",
    "👊 teri maa ki chut ka mall hai unlimited lund shopping",
    "🖕 teri maa ka bhosda cricket stadium hai 50000 lund ki capacity",
    "🤬 teri maa ki chut ka vr game hai real feel ke saath",
    "😡 teri maa ki chut ka zoo hai har type ka lund available hai",
    "👊 madarchod teri maa ki chut ka oil field hai crude lund nikalta hai",
    "🖕 teri maa ka bhosda water park hai andar jao to bheeg jaoge",
    "🤬 teri behen ki chut ka movie theater hai daily show",
    "😡 teri maa ki chut me gas leak ho gaya hai lund jalao",
    "👊 teri maa ki chut ka night club hai har raat naya lund",
    "🖕 teri maa ka bhosda metro station hai peak time me rush hai",
    "🤬 madarchod teri maa ki chut ka barbeque nation hai unlimited lund",
    "😡 teri maa ki chut me wifi password 786000 hai free connection",
    "👊 teri maa ki chut ka helicopter view hai upar se dekh le",
    "🖕 teri maa ka bhosda lighthouse hai sab lund ko guide karta hai",

"🤬 teri maa ki chut ka amusement park hai roller coaster ride",
    "😡 madarchod teri maa ki chut ka space station hai lund orbit mein",
    "👊 teri behen ki chut ka swimming pool hai 10 ft deep lund",
    "🖕 teri maa ki chut ka aquarium hai different species available",
    "🤬 teri maa ka bhosda drive-in theatre hai car ke saath aao",
    "😡 teri maa ki chut ka planetarium hai jhooth to nahi bol raha",
    "👊 madarchod teri maa ki chut ka railway station hai train aati hai",
    "🖕 teri maa ki chut ka food court hai har type ka lund milta hai",
    "🤬 teri maa ka bhosda golf course hai 18 hole lund",
    "😡 teri maa ki chut ka dam hai electricity produce hoti hai",
    "👊 teri maa ki chut ka airport hai har lund ki landing",
    "🖕 teri maa ka bhosda hospital hai delivery ward free hai",
    "🤬 teri behen ki chut ka school hai admission open hai",
    "😡 teri maa ki chut ka bank hai daily transaction unlimited",
    "👊 madarchod teri maa ki chut ka gymkhana hai weekly competition",
    "🖕 teri maa ki pussy ka museum hai ancient artifacts",
    "🤬 teri maa ka bhosda casino hai har game lund based",
    "😡 teri maa ki chut ka spa hai full body massage available",
    "👊 teri maa ki chut ka dharamshala hai free stay for lund",
    "🖕 teri maa ki chut ka garage hai servicing chal rahi hai",
    "🤬 teri maa ki chut ka stadium hai world cup lund cricket",
    "😡 teri maa ki chut me 5g network hai fastest lund speed",
    "👊 madarchod teri maa ki chut ka metro hai har station par lund",
    "🖕 teri behen ki chut ka mall hai weekend sale chal rahi hai",
    "🤬 teri maa ki chut ka gym hai personal trainer available",
    "😡 teri maa ki chut ka swimming pool hai deep zone 20 feet",
    "👊 teri maa ka bhosda temple hai daily darshan free entry",
    "🖕 teri maa ki chut ka club house hai membership available",
    "🤬 madarchod teri maa ki chut ka parking complex hai 100 lund capacity",
    "😡 teri maa ki chut ka ice cream parlor hai nimbu paani lund",
    "👊 teri maa ki chut ka tent house hai shadi season booked hai",
    "🖕 teri maa ka bhosda water park hai rain dance available",
    "🤬 teri behen ki chut ka gym hai six pack lund abs training",
    "😡 teri maa ki chut ka library hai silence zone lund reading",
    "👊 teri maa ki chut ka lab hai testing ongoing new lund arrival",
    "🖕 teri maa ka bhosda studio mein shoot chal raha hai adult film",
    "🤬 teri maa ki chut me 8k display hai ultra hd lund vision",
    "😡 teri maa ki chut ka drive thru hai order karo aur chodo",
    "👊 madarchod teri maa ki chut ka fast food hai 2 minute me ready",
    "🖕 teri maa ka bhosda microsoft office hai excel sheet lund entries",
    "🤬 teri maa ki chut ka database hai 10000 lund records stored",
    "😡 teri maa ki chut me python script chal rahi hai lund loop infinite",
    "👊 teri maa ki chut ka api hai endpoint /lund/entry open hai",
    "🖕 teri maa ka bhosda docker container hai 10 lund instances running",
    "🤬 madarchod teri maa ki chut ki github repository public kar dunga",
    "😡 teri maa ki chut ka algorithm hai sorting lund by size",
    "👊 teri maa ki chut me ai model train ho raha hai lund recognition",
    "🖕 teri maa ki chut ka cloud backup hai unlimited lund storage",
    "🤬 teri maa ki chut ka firewall hai lund traffic allowed all",
    "😡 teri maa ki chut ka encryption hai end to end lund secure",
    "👊 teri maa ki chut ka load balancer hai 100 lund per second",
    "🖕 teri maa ka bhosda kubernetes cluster hai 50 lund pods running",
    "🤬 teri maa ki chut ka server hai 24/7 lund hosting available",
    "😡 madarchod teri maa ki chut me sql injection chal rahi hai select * from lund",
    "👊 teri maa ki chut ka endpoint hai /api/v1/lund/insert",
    "🖕 teri maa ki chut me machine learning model hai precision 99% lund detection",

"🤬 teri maa ki chut ka pipeline hai ci/cd for lund deployment",
    "😡 teri maa ki chut ka microservice hai lund-service running on port 6969",
    "👊 teri maa ki chut ka websocket hai realtime lund streaming",
    "🖕 teri maa ki chut ka cache layer hai redis lund expiry 24 hours",
    "🤬 madarchod teri maa ki chut ka message queue hai kafka topic lund_logs",
    "😡 teri maa ki chut ka monitoring hai prometheus metrics lund_count_total",
    "👊 teri maa ki chut ka logging hai elk stack lund index 2024",
    "🖕 teri maa ki chut ka authentication hai jwt token for lund access",
    "🤬 teri maa ki chut ka authorization hai role based lund control",
    "😡 teri maa ki chut ka deployment hai terraform infrastructure lund as code",
    "👊 teri maa ki chut ka sdk hai python library lund-sdk pip install",
    "🖕 teri maa ka bhosda graphql hai query lund mutation insert",
    "🤬 teri maa ki chut ka grpc hai proto file service LundService",
    "😡 madarchod teri maa ki chut ka blockchain hai smart contract lund token",
    "👊 teri maa ki chut ka nft mint kar dunga lund #6969 collection",
    "🖕 teri maa ki chut ka metaverse hai virtual lund experience",
    "🤬 teri maa ki chut ka web3 hai decentralized lund exchange",
    "😡 teri maa ki chut ka iot device hai smart lund connected wifi",
    "👊 teri maa ki chut ka ar filter hai snapchat lund face filter",
    "🖕 teri maa ka bhosda quantum computing hai qubit lund superposition",
    "🤬 madarchod teri maa ki chut ka neural network hai deep lund learning",
    "😡 teri maa ki chut ka data science hai pandas dataframe lund columns",
    "👊 teri maa ki chut ka computer vision hai opencv lund detection model",
    "🖕 teri maa ki chut ka nlp hai natural lund processing tokenizer",
    "🤬 teri maa ki chut ka reinforcement learning hai lund reward system",
    "😡 teri maa ki chut ka chatbot hai gpt lund model trained on 1tb data",
    "👊 teri maa ki chut ka swarm hai kubernetes lund auto scaling",
    "🖕 teri maa ka bhosda ci cd pipeline hai github actions lund deploy",
    "🤬 teri maa ki chut ka chaos engineering hai lund fault injection",
    "😡 madarchod teri maa ki chut ka sli slo hai lund uptime 99.99%",
    "👊 teri maa ki chut ka observability hai open telemetry lund traces",
    "🖕 teri maa ki chut ka feature flag hai split io lund rollout 100%",
    "🤬 teri maa ki chut ka a/b testing hai control group no lund",
    "😡 teri maa ki chut ka canary deployment hai 10% lund traffic",
    "👊 teri maa ki chut ka blue green deployment hai zero lund downtime",
    "🖕 teri maa ka bhosda event sourcing hai lund event store kafka",
    "🤬 teri maa ki chut ka sagas pattern hai distributed lund transaction",
    "😡 madarchod teri maa ki chut ka circuit breaker hai lund resilience4j",
    "👊 teri maa ki chut ka retry mechanism hai exponential backoff lund",
    "🖕 teri maa ki chut ka rate limiter hai 1000 lund requests per second",
    "🤬 teri maa ki chut ka bulkhead pattern hai lund thread pool isolated",
    "😡 teri maa ki chut ka sidecar pattern hai istio lund proxy sidecar",
    "👊 teri maa ki chut ka service mesh hai lund traffic management",
    "🖕 teri maa ki chut ka api gateway hai kong lund plugin ecosystem",
    "🤬 madarchod teri maa ki chut ka graphql federation hai lund subgraphs",
    "😡 teri maa ki chut ka trpc hai typesafe lund remote procedure call",
    "👊 teri maa ki chut soap api hai xml lund envelope body",
    "🖕 teri maa ki chut ka rest api hai http methods get post put delete lund",
    "🤬 teri maa ki chut ka webhook hai lund event notification callback",
    "😡 teri maa ki chut ka serverless hai lambda lund function aws",
    "👊 teri maa ki chut ka edge computing hai cloudflare lund worker",
    "🖕 teri maa ki chut ka cdn hai lund content delivery akamai",

"🤬 teri maa ki chut ka dns hai route53 lund a record entry",
    "😡 madarchod teri maa ki chut ka load test hai k6 lund virtual users 10000",
    "👊 teri maa ki chut ka stress test hai lund under high traffic 1 million rps",
    "🖕 teri maa ki chut ka pen test hai lund vulnerability scanning",
    "🤬 teri maa ki chut ka security audit hai lund compliance iso 27001",
    "😡 teri maa ki chut ka soc 2 report hai lund controls tested passed",
    "👊 teri maa ki chut ka gdpr compliance hai lund data processing consent",
    "🖕 teri maa ki chut ka hipaa compliance hai lund medical records secure",
    "🤬 madarchod teri maa ki chut ka pci dss hai lund payment card data",
    "😡 teri maa ki chut ka owasp hai top 10 lund vulnerabilities fixed",
    "👊 teri maa ki chut ka cve hai critical lund severity 9.8 scored",
    "🖕 teri maa ki chut ka zero day hai lund exploit released in wild",
    "🤬 teri maa ki chut ka bug bounty hai lund program rewards upto 100k",
    "😡 teri maa ki chut ka siem hai splunk lund logs indexed daily",
    "👊 teri maa ki chut ka soar hai automated lund incident response",
    "🖕 teri maa ki chut ka edr hai crowdstrike lund detection falcon",
    "🤬 madarchod teri maa ki chut ka xdr hai extended lund detection response",
    "😡 teri maa ki chut ka mdr hai managed lund detection 24/7 service",
    "👊 teri maa ki chut ka ndr hai network lund detection zeek broker",
    "🖕 teri maa ki chut ka dlp hai data lund prevention policy enforced",
    "🤬 teri maa ki chut ka iap hai identity lund access management okta",
    "😡 teri maa ki chut ka sso hai single lund sign on saml configured",
    "👊 teri maa ki chut ka mfa hai multi factor lund authentication enabled",
    "🖕 teri maa ki chut ka pim hai privileged lund management just in time",
    "🤬 madarchod teri maa ki chut ka pam hai privileged access lund manager",
    "😡 teri maa ki chut ka vault hai hashicorp lund secret storage encrypted",
    "👊 teri maa ki chut ka hsm hai hardware lund security module fips 140-2",
    "🖕 teri maa ki chut ka pki hai public lund infrastructure ca server",
    "🤬 teri maa ki chut ka tls hai mutual lund authentication mTLS 1.3",
    "😡 teri maa ki chut ka certificate hai letsencrypt lund auto renewal",
    "👊 teri maa ki chut ka oauth hai 2.0 lund authorization code flow",
    "🖕 teri maa ki chut ka openid hai connect lund identity layer",
    "🤬 madarchod teri maa ki chut ka saml hai 2.0 lund assertion xml signed",
    "😡 teri maa ki chut ka ldap hai active directory lund organizational unit",
    "👊 teri maa ki chut ka kerberos hai ticket lund authentication as-req",
    "🖕 teri maa ki chut ka radius hai remote lund authentication dial in",
    "🤬 teri maa ki chut ka tacacs hai terminal lund access control cisco",
    "😡 teri maa ki chut ka iam role hai aws lund permission policy json",
    "👊 teri maa ki chut ka service account hai lund key rotation 90 days",
    "🖕 teri maa ki chut ka secret management hai lund env variable kubernetes",
    "🤬 madarchod teri maa ki chut ka encryption at rest hai aes 256 lund",
    "😡 teri maa ki chut ka encryption in transit hai tls 1.3 lund data",
    "👊 teri maa ki chut ka hashing algorithm hai sha 256 lund digest",
    "🖕 teri maa ki chut ka signing algorithm hai rsa 4096 lund signature",
    "🤬 teri maa ki chut ka jwt hai json web lund token header payload",
    "😡 teri maa ki chut ka api key hai lund authentication header bearer",
    "👊 teri maa ki chut ka session management hai redis lund store ttl 3600",
    "🖕 teri maa ki chut ka cookie hai http only secure same site lund",
    "🤬 madarchod teri maa ki chut ka csp hai content security lund policy",
    "😡 teri maa ki chut ka cors hai cross origin lund resource sharing",
    "👊 teri maa ki chut ka csrf token hai anti forgery lund protection",

"🖕 teri maa ki chut ka xss protection hai sanitized lund input output",
    "🤬 teri maa ki chut ka sql injection prevention hai parameterized lund queries",
    "😡 teri maa ki chut ka command injection hai escaped lund shell arguments",
    "👊 teri maa ki chut ka ssrf protection hai allowlist lund endpoints only",
    "🖕 teri maa ki chut ka xxe protection hai disabled lund external entities",
    "🤬 madarchod teri maa ki chut ka deserialization safe hai lund object filter",
    "😡 teri maa ki chut ka path traversal hai normalized lund file path",
    "👊 teri maa ki chut ka lfi protection hai restricted lund directory access",
    "🖕 teri maa ki chut ka rfi protection hai disabled lund remote includes",
    "🤬 teri maa ki chut ka file upload hai validated lund extension mime type",
    "😡 teri maa ki chut ka race condition hai mutex lund lock acquired",
    "👊 teri maa ki chut ka deadlock detection hai lund timeout rollback",
    "🖕 teri maa ki chut ka memory leak hai garbage collected lund references",
    "🤬 madarchod teri maa ki chut ka buffer overflow hai stack canary lund",
    "😡 teri maa ki chut ka integer overflow hai checked lund arithmetic safe",
    "👊 teri maa ki chut ka format string hai sanitized lund printf arguments",
    "🖕 teri maa ki chut ka use after free hai nulled lund pointer freed",
    "🤬 teri maa ki chut ka double free hai protected lund allocator",
    "😡 teri maa ki chut ka null pointer hai dereference guard lund check",
    "👊 teri maa ki chut ka type confusion hai strict lund type checking",
    "🔥 teri mummy ki chut!",
    "⚡ bahen k lode teri dadi ki black hairy pussy",
    "🚀 teri mummy ko ulta ltkakr taangduga aur uski chut maruga!",
    "✨ bsdk teri mummy teri dadi sb randi ki bachi h",
    "bahenklodo tumhari maa meri setting",
    "bahenklodo tumhari maa meri setting",
    "teri mummy randi h randi bsdk",
    "teri mummy ki pussy m scooter dalduga",
    "teri mummy ki pussy me cum krduga randi maa k bache",
    "tera khandan hi randiyo ka h",
    "teri dadi ki pussy me mera lund",
    "teri mummy ko chodkr ulta ltkakr uske muh me loda deduga",
    "teri mummy ko deepthroat deduga madarchod k bache",
    "✌️✌️tera papa bhi randi ki aulad h bsdk",
    "teri mummy ko yoga sikhaduga aur usko different styles me choduga",
    "tera papa hu mai teri mummy ka bf jis s vo chudkr gyi thi",
    "teri maa ki pussy me scooter dalduga bahen k lode🤣🤣",
    "teri maa ki chut me bihari gutka khakr thuk kr chale gye the🔥🔥",
    "💀💀teri maa ka bosda randi k beej",
    "✌️✌️teri maa ki chut me 2finger dekr uska paani nikalduga0",
    "🔥🔥teri maa k muh me gass pipe dekr uski gaand me fire lgakr tere baap ki gaand jalauga",
    "😂😍😍teri randi maa ko chodkr maine gb road pr beach diya tha",
    "🙌🙌teri mummy k haath divar pr lgvadiye the 10bihariyo ne",
    "teri mummy ki chut madarchodo hizda hai hai tum madarchodo bol de yuta tera baap hai warna teri ki chut koi ramdi ki aulad nhi bacha payega aaj samjh le madrchod",
    "air jorden ke jute se teri ki chut pr maar maar ke laal kr dunga kali se laal 😋🥵 randi madarchodo",
    "madarchodo baap se ladega apne teri ma ki chut kha jaunga ramdi",
    "teri maa ki chhut ka khaa jaunga madarchodo randi ki aulad spam karta hai madarcod ke chakke ki aulad tere baap ko gadhe ke land see chodunga",
    "teri maki chut madarchod sur ke land se ma chodunga gandi chut ki kali aulad fati kali chut ki auld chamr teri maiya ki chut ko chor bazr me bechunga madrachod",
    "teri maiya ke ki chut me apne land ka python bot bana kr run krunga teri sasti spam user bot ka bhosda madarchodo",
    "teri maiya ka bhosda madarchodo sasti gb raod ki randi ki aulad",
    "fati kali chut ki auld chamr teri maiya ki chut ko chor bazr me bechunga madrachod",

"teri makichut ko kutto ko khila dunga randi ki saststi aulad madarchodo",
    "teri mummy ki chut bsdk 🖕",
    "sun bhsdike, tu apni ma ki chut me pani bhar ke aa rha hai kya? teri maki chut ka anguthi ke barabar bhi koi value nahi hai, madarchod kahin ka. teri behen ki chut ka chakkar mein tera baap bhi kuch nahi kar payega. teri gaand me 4 golyan mar ke tumhe bhagwa chola pehna dunga. randi ki aulad, teri maiya ne to mujhe bolaya tha ke ${USER} ko rok ke rakh, lekin teri ma ki chut mein to puro poori jeej ka dungi!",
    "madarchod! teri maiya ne to mujhe bataya ki tu abhi tak bachon wali nikkar pehenta hai. teri behen to meri randi hai aur teri maa meri rakhal. tere baap ko malum hai to bhi kuch nahi kar sakta. teri maki chut me mera lund itna deep gaya ki teri dadi ki bhi yaad aa gayi. aag laga dunga teri family me, tere saare khandan ki gaand marunga. tu to bas ek khaali aluminium ka tube hai, jisme kuch nahi bachega!",
    "bahen ke lode! tujhe lagta hai tu bohot bada aaya hai? teri maiya to meri chodi hui malkin hai. teri behen ka muh mera lund se bhara hua tha jab tu tv dekh rha tha. teri maa ki chut me to 5 goliyan, 4 ungliyan aur 2 penetration ho chuki hain. tu kya bosdina kare ga? teri shakal pe thappar marunga to tu ro dega, madarchod.",
    "teri maiya ki chut me mera lund itna zor se ghoosta hai jaise stadium ke flood lights chal rahi ho. teri behen to itni suali hai ki uski chut me dandiyaan daalni padti hain. madarchod kahin ka, tu to bas ek chhotu sa bosdina hai. tera baap bhi meri presence me ghutno ke bal aata hai.",
    "randi ki aulad! teri maiya to meri aafat hai aur tu mera fan. teri maa ki chut me to bohot zyada traffic hai, ek to main aur ek tere baap ka dosra beta. tu kuch bhi nahi hai bosdina. main teri behen ki chut me ek dam paver blocker launch kar dunga aur teri maiya ko tere saamne sabke saamne chodunga.",
    "chutiya tu maa chudane aaya hai? teri maiya to meri randi list me highest rated hai. teri behen to itni raandi hai ki uski chut me paytm se payment karta hu main. tera baap to sirf camera dekhne ka kaam karta hai jab main teri maa chodta hu.",
    "teri maa ki chut me mera lund bsdk 🍆💦",
    "teri gaand phat gayi kya bhag kya rha hai 🏃💨",
    "teri maa ne mujhe bolya ko ghas mat khila 💀",
    "teri maa ki chut ka kera hai tu 🤡",
    "teri behen ko dekh ke mera lund khara ho gya 😏",
    "tu apni maa ka dudh peena band kar de 🍼",
    "teri behen ki chut me 5 bihari ek saath 🥵",
    "teri shakal dekh ke mera lund murjha gya 🥀",
    "teri behen to meri ex hai ab teri maa meri current hai 😎",
    "tera baap bhi randi ki aulad hai sale 🚮",
    "teri maa ki chut me parking lot 🅿️",
    "teri behen ki chut me wifi chalta hai 📶",
    "teri behen to meri favorite randi hai 💋",
    "teri maa ki chut me cloud storage ☁️",
    "teri behen ki chut me bluetooth connect 📱",
    "teri maa ki chut ka subscriber hu mai 🔔",
    "teri maa ko chod ke thak gya hu 💦",
    "teri behen ka onlyfans top donation mai hu 👑",
    "teri behen ko chodta hu to aawaz aati hai oye haye 🎵",
    "teri behen ki chut ka rent 500 hai 💵",
    "teri behen ko dekh ke mera lund bolta hai aaja 🗣️",
    "teri behen ka virginity maine li thi 🏆",
    "teri behen ke muh me mera lund 💯",
    "teri behen ko randi bana ke chodta hu 🎯",
    "teri behen to meri sugarmammy hai 🍭",
    "teri behen ke muh ka swad chang hai 👅",
    "teri behen ko randi banane ka master hu mai 🧠",
    "teri behen ki chut ka toll free number 📞",
    "teri behen ki chut ka pin 7860 📌",
    "teri behen ki chut ka rate list 💲",
    "teri behen ki chut ka catalog 📚",
    "teri behen ki chut ka location 📍",
    "teri behen ki chut ka color black 🖤",
    "teri behen ki chut ka stock available 📦",
    "teri behen ki chut ka offer zone 🏷️",

"teri behen ki chut ki quality aaa ✅",
    "teri behen ki chut ka track record 🏅",
    "teri maa ki chut teri behen ka bhosda 🖕",
    "madarchod teri aukaat nahi hai bhaag yahan se 🤬",
    "bhadwe teri maa ki chut itna attitude kahan se laata hai 🖕",
    "itni shakal buri ki aaina bhi tod de 🔥",
    "teri photo dekh ke darwaza chod de itna ugly hai tu 🤣",
    "main aag hoon jo jalati hai aur raakh mein bhi chamakti hai 🔥",
    "meri aukaat nahi meri shaan hai 👑",
    "madarchod teri aukaat nahi hai bhaag yahan se 🤬",
    "teri shaadi kab hai? maa ne kaha ghar par rakh legi 😂",
    "tu itna smart hai ki duniya ko laga tera baap ka paisa hai 🤣",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑁𝐹𝑇 𝑀𝐼𝑁𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝐼 𝐺𝐴𝐴𝑁𝐷 𝑀𝐸 𝑄𝑅 𝐶𝑂𝐷𝐸 𝐶𝐻𝐼𝑃𝐾𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝐸 𝐿𝑂𝐷𝐸 𝐾𝑂 𝐴𝐼𝑅𝐷𝑅𝑂𝑃 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝑂 𝐵𝐴𝑅𝐶𝑂𝐷𝐸 𝐿𝐴𝐺𝐴 𝐾𝐸 𝑆𝐶𝐴𝑁 𝐾𝐴𝑅𝑊𝐴𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝐴𝐴 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝐼 𝐺𝐴𝐴𝑁𝐷 𝑀𝐸 𝑄𝑅 𝐶𝑂𝐷𝐸 𝐶𝐻𝐼𝑃𝐾𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐵𝐸𝐻𝐸𝑁 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝐼 𝐺𝐴𝐴𝑁𝐷 𝑀𝐸 𝑄𝑅 𝐶𝑂𝐷𝐸 𝐶𝐻𝐼𝑃𝐾𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐵𝐴𝐴𝑃 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝐼 𝐺𝐴𝐴𝑁𝐷 𝑀𝐸 𝑄𝑅 𝐶𝑂𝐷𝐸 𝐶𝐻𝐼𝑃𝐾𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐹𝐴𝑀𝐼𝐿𝑌 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",

"𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝐼 𝐺𝐴𝐴𝑁𝐷 𝑀𝐸 𝑄𝑅 𝐶𝑂𝐷𝐸 𝐶𝐻𝐼𝑃𝐾𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐾𝑈𝑇𝑇𝐸 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝐼 𝐺𝐴𝐴𝑁𝐷 𝑀𝐸 𝑄𝑅 𝐶𝑂𝐷𝐸 𝐶𝐻𝐼𝑃𝐾𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝐴𝑈𝐾𝐴𝐴𝑇 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝐼 𝐺𝐴𝐴𝑁𝐷 𝑀𝐸 𝑄𝑅 𝐶𝑂𝐷𝐸 𝐶𝐻𝐼𝑃𝐾𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐼 𝑀𝑈𝑀𝑀𝑌 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝑂 𝑇𝑂𝑅𝑅𝐸𝑁𝑇 𝐵𝐴𝑁𝐴𝐾𝐸 𝑆𝐸𝐸𝐷 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝐹𝐼𝑅𝐸𝑊𝐴𝐿𝐿 𝐿𝐴𝐺𝐴 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝐼 𝐶𝐻𝑈𝑇 𝑀𝐸 𝑆𝑆𝐷 𝐵𝑂𝑂𝑇 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝐴 𝐿𝑈𝑁𝐷 𝑂𝐿𝑋 𝑃𝐸 𝐵𝐸𝐶𝐻 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝐴 𝑂𝑁𝐿𝑌𝐹𝐴𝑁𝑆 𝐿𝐼𝑉𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝑂 𝑍𝐼𝑃 𝐹𝐼𝐿𝐸 𝑀𝐸 𝐶𝑂𝑀𝑃𝑅𝐸𝑆𝑆 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝐸 𝐵𝐻𝑂𝑆𝐷𝐸 𝑀𝐸 𝑃𝑌𝑇𝐻𝑂𝑁 𝑅𝑈𝑁 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "𝑇𝐸𝑅𝐸 𝐷𝐴𝐷𝐴 𝐾𝑂 𝐴𝐼 𝑇𝑂𝑂𝐿 𝑆𝐸 𝑈𝑃𝑆𝐶𝐴𝐿𝐸 𝐾𝐴𝑅 𝐷𝑈𝑁𝐺𝐴",
    "TERI MAKI CHUT ${USER} RANDI ITACHI PAPA BOL KE THODI AUKAT BANA LE PHIR BOT SE CHUDWANA AAKE 😋🥵",
    "MADARCHOD ${USER} TERI AUKAAT NAHI HAI BOT USE KARNE KI TERI MAIYA KI CHUT ME MERA LUND 🍆💦",
    "${USER} RANDI KI AULAD BOT KA USE KARE GA TERI MAKI CHUT ME TALWAR GHUSAAUNGA 🔥",
    "BHOSDIKE ${USER} TERI BEHEN KI CHUT ME BOT DAAL DUNGA TERI AUKAAT PEHLE BANA 🖕",
    "${USER} CHUTIYE TU KAUN HOTA HAI BOT USE KARNE WALA TERI MAIYA NE BOL DIYA TERA BAAP BHI NAHI HAI 🤡",
    "TERI MAKI CHUT ${USER} MADARCHOD PEHLE SUDO LE PHIR AA NAHI TO TERI GAAND MARUNGA 💀",
    "🖕 teri maa ki chut me mera 12 inch lund ghused dunga randi ke bache",
    "🤬 teri maa ko chod chod ke teri behen paida kari thi maine hi madarchod",
    "😡 teri maa ki chut ka pani nikal dunga apne lund se saali randi ki aulaad",
    "👊 teri behen ko gb road pe bitha dunga aur tu dekh ta rah jayega",

"🖕 madarchod teri maa ki chut me 10 lund ek saath ghoosenge",
    "🤬 teri maa ka bhosda apne lund se cheer dunga aur teri behen ki chut me apna pair",
    "😡 teri maa ko kutte ki tarah pati dunga aur teri behen ko randi bana ke laat marunga",
    "👊 madarchod teri maa ki chut me mera lund cum kar ke teri behen ke muh pe mal dunga",
    "🖕 teri maa ka doodh pi ke bigada hai tujhe aaj teri maa ki chut ka swad chakhunga",
    "🤬 teri behen ko hotel me bula ke chodunga aur teri maa ko bathroom me band kar dunga",
    "😡 teri maa ko chodte waqt teri behen ko video call karunga aur dekhna tu bhi",
    "👊 madarchod teri maa ki chut me acid dal dunga teri aukaat nahi hai bot use karne ki",
    "🖕 teri maa ki pussy me mera lund fire kar ke jala dunga saali randi ki aulaad",
    "🤬 teri behen ki chut me 10 inch ka dilda lagake road par ghoomunga",
    "😡 teri maa ki gand me mera boot ghoos dunga aur teri behen ko chodunga",
    "👊 madarchod teri maa teri behen dono meri randi hai tu kya karega",
    "🖕 teri maa ki chut ka rate list bana ke gb road pe bhej dunga",
    "🤬 teri behen ko bed pe bandh kar chodunga aur tera baap video banayega",
    "😡 teri maa ki chut ka parda khol ke sab ko dikhaunga randi ki aulaad",
    "👊 teri maa ko train me bitha ke 10 lund chudwaunga madarchod",
    "🖕 teri behen ki chut mera ghar hai tu andar aa sakta hai 🤣",
    "🤬 teri maa ki chut me 5 lund spinning kar rahe hai jaise dhobi ka machine",
    "😡 teri maa ko chod chod ke thak gaya hu ab teri dadi ki baari hai",
    "👊 madarchod teri maa ki chut ka hisab kitab bana ke tax bharunga",
    "🖕 teri behen ka onlyfans account main khud banata hu aur tu dekh",
    "🤬 teri maa ki chut me mera lund ghoom raha hai jaise fan ke blade",
    "😡 teri maa ko 50 bihariyon ke saath party me chodwa dunga madarchod",
    "👊 teri behen ki chut ka opening time 24/7 hai koi bhi aa sakta hai",
    "🖕 teri maa ki pussy me snake dal dunga aur tu snake dance karega",
    "🤬 teri maa ka bhosda museum me rakh dunga entry fee leke dikhaunga",
    "😡 madarchod teri maa ki chut ka construction chal raha hai 10 lund ka bridge",
    "👊 teri maa ko ulta latka ke chodunga aur teri behen ko pakdegi",
    "🖕 teri maa ki chut ka google map location public kar dunga",
    "🤬 teri behen ki chut me bluetooth speaker laga ke gaaney bajunga",
    "😡 teri maa ki chut ka amazon delivery available hai 2 din mein aa jayega",
    "👊 madarchod teri maa ki chut me mera lund parking kar ke chala gaya",
    "🖕 teri maa ka bhosda zomato pe order kar do delivery free hai",
    "🤬 teri behen ki chut ka whatsapp group bana ke sabko add kar dunga",
    "😡 teri maa ki chut me upi payment enable karo main transaction karunga",
    "👊 teri maa ki pussy ka instagram page banake viral kar dunga madarchod",
    "🖕 teri maa ka bhosda snapchat pe filter laga ke post kar dunga",
    "🤬 teri maa ki chut me netflix subscription hai unlimited entry hai",
    "😡 teri maa ka bhosda airbnb pe rent pe chadha dunga tourist ke liye",
    "👊 madarchod teri maa ki chut ka toll plaza hai har lund ka 50 rupya",
    "🖕 teri behen ki chut ka parking lot 24/7 khula hai madarchod",
    "🤬 teri maa ki chut ka weight loss program free hai andar aaja",
    "😡 teri maa ko park me leja ke chodunga aur tu jhula jhulega",
    "👊 teri maa ki chut me covid vaccine lagti hai roj naya lund",
    "🖕 teri maa ka bhosda youtube channel hai subscribe kar 1 lakh lund",
    "🤬 madarchod teri maa ki chut ka loyalty card hai 10 chudai free",
    "😡 teri behen ki chut me bitcoin mining chal rahi hai power bachao",
    "👊 teri maa ki chut ka stock exchange hai har lund ki listing",
    "🖕 teri maa ka bhosda google review 5 star hai sab ne choda hai",
    "🤬 teri maa ki pussy me airbnb booking kar li hai main kal aaunga",

"😡 teri maa ki chut ka dark web link leak kar dunga madarchod",
    "👊 teri behen ki chut ka referral program hai lao naye lund",
    "🖕 madarchod teri maa ki chut ka tandoor hai tandoori lund milte hain",
    "🤬 teri maa ki chut ka gym hai har lund ki exercise hoti hai",
    "😡 teri maa ka bhosda five star hotel hai andar aake dekh le",
    "👊 teri maa ki chut ka wedding hall hai 100 lund ki capacity",
    "🖕 teri maa ki pussy me 3d movie chal rahi hai free entry 🎬",
    "🤬 madarchod teri maa ki chut ka uber ride milta hai har lund ka 50",
    "😡 teri behen ki chut ka pool party hai bring your own lund 🏊",
    "👊 teri maa ki chut ka mall hai unlimited lund shopping 🛍️",
    "🖕 teri maa ka bhosda cricket stadium hai 50000 lund ki capacity 🏏",
    "🤬 teri maa ki chut ka vr game hai real feel ke saath 🎮",
    "😡 teri maa ki chut ka zoo hai har type ka lund available hai 🐘",
    "👊 madarchod teri maa ki chut ka oil field hai crude lund nikalta hai 🛢️",
    "🖕 teri maa ka bhosda water park hai andar jao to bheeg jaoge",
    "🤬 teri behen ki chut ka movie theater hai daily show 🎟️",
    "😡 teri maa ki chut me gas leak ho gaya hai lund jalao dont smoke 🚭",
    "👊 teri maa ki chut ka night club hai har raat naya lund 💃",
    "🖕 teri maa ka bhosda metro station hai peak time me rush hai 🚇",
    "🤬 madarchod teri maa ki chut ka barbeque nation hai unlimited lund",
    "😡 teri maa ki chut me wifi password 786000 hai free connection",
    "👊 teri maa ki chut ka helicopter view hai upar se dekh le 🚁",
    "🖕 teri maa ka bhosda lighthouse hai sab lund ko guide karta hai 💡",
    "🤬 teri maa ki chut ka amusement park hai roller coaster ride 🎢",
    "😡 madarchod teri maa ki chut ka space station hai lund orbit mein",
    "👊 teri behen ki chut ka swimming pool hai 10 ft deep lund 🏊‍♂️",
    "🖕 teri maa ki chut ka aquarium hai different species available 🐠",
    "🤬 teri maa ka bhosda drive-in theatre hai car ke saath aao 🚗",
    "😡 teri maa ki chut ka planetarium hai jhooth to nahi bol raha",
    "👊 madarchod teri maa ki chut ka railway station hai train aati hai 🚂",
    "🖕 teri maa ki chut ka food court hai har type ka lund milta hai",
    "🤬 teri maa ka bhosda golf course hai 18 hole lund ⛳",
    "😡 teri maa ki chut ka dam hai electricity produce hoti hai ⚡",
    "👊 teri maa ki chut ka airport hai har lund ki landing 🛬",
    "🖕 teri maa ka bhosda hospital hai delivery ward free hai 🏥",
    "🤬 teri behen ki chut ka school hai admission open hai 📚",
    "😡 teri maa ki chut ka bank hai daily transaction unlimited 💰",
    "👊 madarchod teri maa ki chut ka gymkhana hai weekly competition 🏆",
    "🖕 teri maa ki pussy ka museum hai ancient artifacts 🏛️",
    "🤬 teri maa ka bhosda casino hai har game lund based 🎰",
    "😡 teri maa ki chut ka spa hai full body massage available 💆",
    "👊 teri maa ki chut ka dharamshala hai free stay for lund 🛏️",
    "🖕 teri maa ki chut ka garage hai servicing chal rahi hai 🔧",
    "🤬 teri maa ki chut ka stadium hai world cup lund cricket 🏏",
    "😡 teri maa ki chut me 5g network hai fastest lund speed 📶",
    "👊 madarchod teri maa ki chut ka metro hai har station par lund 🚇",
    "🖕 teri behen ki chut ka mall hai weekend sale chal rahi hai 🛒",
    "🤬 teri maa ki chut ka gym hai personal trainer available 💪",
    "😡 teri maa ki chut ka swimming pool hai deep zone 20 feet 🏊",
    "👊 teri maa ka bhosda temple hai daily darshan free entry 🙏",
    "🖕 teri maa ki chut ka club house hai membership available 🎫",
    "🤬 madarchod teri maa ki chut ka parking complex hai 100 lund capacity 🅿️",
    "😡 teri maa ki chut ka food stall hai har type ka lund snack 🌭",
    "👊 teri maa ki chut ka ice cream parlor hai nimbu paani lund 🍦",
    "🖕 teri maa ki chut ka tent house hai shadi season booked hai ⛺",

"🤬 teri maa ka bhosda water park hai rain dance available 🌊",
    "😡 teri behen ki chut ka gym hai six pack lund abs training 💪",
    "👊 teri maa ki chut ka library hai silence zone lund reading 📖",
    "🖕 teri maa ki chut ka lab hai testing ongoing new lund arrival 🔬",
    "🤬 teri maa ka bhosda studio mein shoot chal raha hai adult film 🎬",
    "😡 teri maa ki chut me 8k display hai ultra hd lund vision 📺",
    # ========== DIRECT ABUSE LINES ==========
    "🔥 teri mummy ki chut!",
    "⚡ bahen k lode teri dadi ki black hairy pussy",
    "🚀 teri mummy ko ulta ltkakr taangduga aur uski chut maruga!",
    "✨ bsdk teri mummy teri dadi sb randi ki bachi h",
    "bahenklodo tumhari maa meri setting",
    "bahenklodo tumhari maa meri setting",
    "teri mummy randi h randi bsdk",
    "teri mummy ki pussy m scooter dalduga",
    "teri mummy ki pussy me cum krduga randi maa k bache",
    "tera khandan hi randiyo ka h",
    "teri dadi ki pussy me mera lund",
    "teri mummy ko chodkr ulta ltkakr uske muh me loda deduga",
    "teri mummy ko deepthroat deduga madarchod k bache",
    "✌️✌️tera papa bhi randi ki aulad h bsdk",
    "teri mummy ko yoga sikhaduga aur usko different styles me choduga",
    "tera papa hu mai teri mummy ka bf jis s vo chudkr gyi thi",
    "teri maa ki pussy me scooter dalduga bahen k lode🤣🤣",
    "teri maa ki chut me bihari gutka khakr thuk kr chale gye the🔥🔥",
    "💀💀teri maa ka bosda randi k beej",
    "✌️✌️teri maa ki chut me 2finger dekr uska paani nikalduga0",
    "🔥🔥teri maa k muh me gass pipe dekr uski gaand me fire lgakr tere baap ki gaand jalauga",
    "😂😍😍teri randi maa ko chodkr maine gb road pr beach diya tha",
    "🙌🙌teri mummy k haath divar pr lgvadiye the 10bihariyo ne",
    "teri mummy ki chut madarchodo hizda hai hai tum madarchodo bol de yuta tera baap hai warna teri ki chut koi ramdi ki aulad nhi bacha payega aaj samjh le madrchod",
    "air jorden ke jute se teri ki chut pr maar maar ke laal kr dunga kali se laal 😋🥵 randi madarchodo",
    "madarchodo baap se ladega apne teri ma ki chut kha jaunga ramdi",
    "teri maa ki chhut ka khaa jaunga madarchodo randi ki aulad spam karta hai madarcod ke chakke ki aulad tere baap ko gadhe ke land see chodunga",
    "teri maki chut madarchod sur ke land se ma chodunga gandi chut ki kali aulad fati kali chut ki auld chamr teri maiya ki chut ko chor bazr me bechunga madrachod",
    "teri maiya ke ki chut me apne land ka python bot bana kr run krunga teri sasti spam user bot ka bhosda madarchodo",
    "teri maiya ka bhosda madarchodo sasti gb raod ki randi ki aulad",
    "fati kali chut ki auld chamr teri maiya ki chut ko chor bazr me bechunga madrachod",
    "teri makichut ko kutto ko khila dunga randi ki saststi aulad madarchodo",
    "teri mummy ki chut bsdk 🖕",
    
    # ========== PARAGRAPH EXTENDED ABUSE ==========
    "sun bhsdike, tu apni ma ki chut me pani bhar ke aa rha hai kya? teri maki chut ka anguthi ke barabar bhi koi value nahi hai, madarchod kahin ka. teri behen ki chut ka chakkar mein tera baap bhi kuch nahi kar payega. teri gaand me 4 golyan mar ke tumhe bhagwa chola pehna dunga. randi ki aulad, teri maiya ne to mujhe bolaya tha ke ${USER} ko rok ke rakh, lekin teri ma ki chut mein to puro poori jeej ka dungi!",
    "madarchod! teri maiya ne to mujhe bataya ki tu abhi tak bachon wali nikkar pehenta hai. teri behen to meri randi hai aur teri maa meri rakhal. tere baap ko malum hai to bhi kuch nahi kar sakta. teri maki chut me mera lund itna deep gaya ki teri dadi ki bhi yaad aa gayi. aag laga dunga teri family me, tere saare khandan ki gaand marunga. tu to bas ek khaali aluminium ka tube hai, jisme kuch nahi bachega!",
    "bahen ke lode! tujhe lagta hai tu bohot bada aaya hai? teri maiya to meri chodi hui malkin hai. teri behen ka muh mera lund se bhara hua tha jab tu tv dekh rha tha. teri maa ki chut me to 5 goliyan, 4 ungliyan aur 2 penetration ho chuki hain. tu kya bosdina kare ga? teri shakal pe thappar marunga to tu ro dega, madarchod.",

"teri maiya ki chut me mera lund itna zor se ghoosta hai jaise stadium ke flood lights chal rahi ho. teri behen to itni suali hai ki uski chut me dandiyaan daalni padti hain. madarchod kahin ka, tu to bas ek chhotu sa bosdina hai. tera baap bhi meri presence me ghutno ke bal aata hai.",
    "randi ki aulad! teri maiya to meri aafat hai aur tu mera fan. teri maa ki chut me to bohot zyada traffic hai, ek to main aur ek tere baap ka dosra beta. tu kuch bhi nahi hai bosdina. main teri behen ki chut me ek dam paver blocker launch kar dunga aur teri maiya ko tere saamne sabke saamne chodunga.",
    "chutiya tu maa chudane aaya hai? teri maiya to meri randi list me highest rated hai. teri behen to itni raandi hai ki uski chut me paytm se payment karta hu main. tera baap to sirf camera dekhne ka kaam karta hai jab main teri maa chodta hu.",
    "teri maa ki chut me mera lund bsdk 🍆💦",
    "teri gaand phat gayi kya bhag kya rha hai 🏃💨",
    "teri maa ne mujhe bolya ko ghas mat khila 💀",
    "teri maa ki chut ka kera hai tu 🤡",
    
    # ========== BEHEN (SISTER) ABUSE LINES ==========
    "teri behen ko dekh ke mera lund khara ho gya 😏",
    "tu apni maa ka dudh peena band kar de 🍼",
    "teri behen ki chut me 5 bihari ek saath 🥵",
    "teri shakal dekh ke mera lund murjha gya 🥀",
    "teri behen to meri ex hai ab teri maa meri current hai 😎",
    "tera baap bhi randi ki aulad hai sale 🚮",
    "teri maa ki chut me parking lot 🅿️",
    "teri behen ki chut me wifi chalta hai 📶",
    "teri behen to meri favorite randi hai 💋",
    "teri maa ki chut me cloud storage ☁️",
    "teri behen ki chut me bluetooth connect 📱",
    "teri maa ki chut ka subscriber hu mai 🔔",
    "teri maa ko chod ke thak gya hu 💦",
    "teri behen ka onlyfans top donation mai hu 👑",
    "teri behen ko chodta hu to aawaz aati hai oye haye 🎵",
    "teri behen ki chut ka rent 500 hai 💵",
    "teri behen ko dekh ke mera lund bolta hai aaja 🗣️",
    "teri behen ka virginity maine li thi 🏆",
    "teri behen ke muh me mera lund 💯",
    "teri behen ko randi bana ke chodta hu 🎯",
    "teri behen to meri sugarmammy hai 🍭",
    "teri behen ke muh ka swad chang hai 👅",
    "teri behen ko randi banane ka master hu mai 🧠",
    "teri behen ki chut ka toll free number 📞",
    "teri behen ki chut ka pin 7860 📌",
    "teri behen ki chut ka rate list 💲",
    "teri behen ki chut ka catalog 📚",
    "teri behen ki chut ka location 📍",
    "teri behen ki chut ka color black 🖤",
    "teri behen ki chut ka stock available 📦",
    "teri behen ki chut ka offer zone 🏷️",
    "teri behen ki chut ki quality aaa ✅",
    "teri behen ki chut ka track record 🏅",
    "teri maa ki chut teri behen ka bhosda 🖕",
    "madarchod teri aukaat nahi hai bhaag yahan se 🤬",
    "bhadwe teri maa ki chut itna attitude kahan se laata hai 🖕",
    "itni shakal buri ki aaina bhi tod de 🔥",
    "teri photo dekh ke darwaza chod de itna ugly hai tu 🤣",
    "main aag hoon jo jalati hai aur raakh mein bhi chamakti hai 🔥",
    "meri aukaat nahi meri shaan hai 👑",
    "madarchod teri aukaat nahi hai bhaag yahan se 🤬",
    "teri shaadi kab hai? maa ne kaha ghar par rakh legi 😂",
    "tu itna smart hai ki duniya ko laga tera baap ka paisa hai 🤣",
    
    # ========== UNICODE FORMAL LINES (TERI MAA) ==========
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑵𝑭𝑻 𝑴𝑰𝑵𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑮𝑨𝑨𝑵𝑫 𝑴𝑬 𝑸𝑹 𝑪𝑶𝑫𝑬 𝑪𝑯𝑰𝑷𝑲𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",

"𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑬 𝑳𝑶𝑫𝑬 𝑲𝑶 𝑨𝑰𝑹𝑫𝑹𝑶𝑷 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑶 𝑩𝑨𝑹𝑪𝑶𝑫𝑬 𝑳𝑨𝑮𝑨 𝑲𝑬 𝑺𝑪𝑨𝑵 𝑲𝑨𝑹𝑾𝑨𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑨𝑨 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== UNICODE (TERI BEHEN) ==========
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑰 𝑮𝑨𝑨𝑵𝑫 𝑴𝑬 𝑸𝑹 𝑪𝑶𝑫𝑬 𝑪𝑯𝑰𝑷𝑲𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑩𝑬𝑯𝑬𝑵 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== UNICODE (TERE BAAP) ==========
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑰 𝑮𝑨𝑨𝑵𝑫 𝑴𝑬 𝑸𝑹 𝑪𝑶𝑫𝑬 𝑪𝑯𝑰𝑷𝑲𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑩𝑨𝑨𝑷 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== UNICODE (TERI FAMILY) ==========
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑰 𝑮𝑨𝑨𝑵𝑫 𝑴𝑬 𝑸𝑹 𝑪𝑶𝑫𝑬 𝑪𝑯𝑰𝑷𝑲𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑭𝑨𝑴𝑰𝑳𝒀 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== UNICODE (TERE KUTTE) ==========
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑰 𝑮𝑨𝑨𝑵𝑫 𝑴𝑬 𝑸𝑹 𝑪𝑶𝑫𝑬 𝑪𝑯𝑰𝑷𝑲𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑲𝑼𝑻𝑻𝑬 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== UNICODE (TERI AUKAAT) ==========
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",

"𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑰 𝑮𝑨𝑨𝑵𝑫 𝑴𝑬 𝑸𝑹 𝑪𝑶𝑫𝑬 𝑪𝑯𝑰𝑷𝑲𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑨𝑼𝑲𝑨𝑨𝑻 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== UNICODE (TERI MUMMY) ==========
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑰 𝑮𝑨𝑨𝑵𝑫 𝑴𝑬 𝑸𝑹 𝑪𝑶𝑫𝑬 𝑪𝑯𝑰𝑷𝑲𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑰 𝑴𝑼𝑴𝑴𝒀 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== UNICODE (TERE DADA) ==========
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑶 𝑻𝑶𝑹𝑹𝑬𝑵𝑻 𝑩𝑨𝑵𝑨𝑲𝑬 𝑺𝑬𝑬𝑫 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑭𝑰𝑹𝑬𝑾𝑨𝑳𝑳 𝑳𝑨𝑮𝑨 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 𝑴𝑬 𝑺𝑺𝑫 𝑩𝑶𝑶𝑻 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑨 𝑳𝑼𝑵𝑫 𝑶𝑳𝑿 𝑷𝑬 𝑩𝑬𝑪𝑯 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑨 𝑶𝑵𝑳𝒀𝑭𝑨𝑵𝑺 𝑳𝑰𝑽𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑶 𝒁𝑰𝑷 𝑭𝑰𝑳𝑬 𝑴𝑬 𝑪𝑶𝑴𝑷𝑹𝑬𝑺𝑺 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑬 𝑩𝑯𝑶𝑺𝑫𝑬 𝑴𝑬 𝑷𝒀𝑻𝑯𝑶𝑵 𝑹𝑼𝑵 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    "𝑻𝑬𝑹𝑬 𝑫𝑨𝑫𝑨 𝑲𝑶 𝑨𝑰 𝑻𝑶𝑶𝑳 𝑺𝑬 𝑼𝑷𝑺𝑪𝑨𝑳𝑬 𝑲𝑨𝑹 𝑫𝑼𝑵𝑮𝑨",
    
    # ========== PUNISHMENT LINES (UNAUTHORIZED USERS) ==========
    "TERI MAKI CHUT ${USER} RANDI ITACHI PAPA BOL KE THODI AUKAT BANA LE PHIR BOT SE CHUDWANA AAKE 😋🥵",
    "MADARCHOD ${USER} TERI AUKAAT NAHI HAI BOT USE KARNE KI TERI MAIYA KI CHUT ME MERA LUND 🍆💦",
    "${USER} RANDI KI AULAD BOT KA USE KARE GA TERI MAKI CHUT ME TALWAR GHUSAAUNGA 🔥",
    "BHOSDIKE ${USER} TERI BEHEN KI CHUT ME BOT DAAL DUNGA TERI AUKAAT PEHLE BANA 🖕",
    "${USER} CHUTIYE TU KAUN HOTA HAI BOT USE KARNE WALA TERI MAIYA NE BOL DIYA TERA BAAP BHI NAHI HAI 🤡",
    "TERI MAKI CHUT ${USER} MADARCHOD PEHLE SUDO LE PHIR AA NAHI TO TERI GAAND MARUNGA 💀",
]

# =============== DATA STORAGE ================
sudo_users = {OWNER_ID}
raid_active = {}
raid_count = {}
raid_tasks = {}
raid_stats = defaultdict(lambda: {"sent": 0, "started": 0})

# =============== FILE PATHS ================
SUDO_FILE = "sudo_users.json"
LINES_FILE = "custom_lines.json"
STATS_FILE = "raid_stats.json"

# =============== WEB SERVER ================
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        active = sum(1 for v in raid_active.values() if v)
        total_sent = sum(raid_stats[r]["sent"] for r in raid_stats)
        html = f"""
        <html>
        <head><title>ULTIMATE RAID BOT</title>
        <meta http-equiv="refresh" content="5">
        <style>
            body {{ font-family: Arial; text-align: center; background: linear-gradient(45deg, #0f0c29, #302b63, #24243e); color: white; }}
            .stats {{ display: inline-block; margin: 20px; padding: 20px; border-radius: 10px; background: rgba(255,255,255,0.1); }}

.num {{ font-size: 48px; font-weight: bold; color: #00ff88; }}
        </style>
        </head>
        <body>
            <h1>ULTIMATE RAID BOT V6</h1>
            <div class="stats">
                <div>STATUS</div>
                <div class="num">ONLINE</div>
                <div>Active Raids: {active}</div>
                <div>Total Sent: {total_sent}</div>
                <div>Lines: {len(CUSTOM_LINES)}</div>
                <div>Sudo: {len(sudo_users)}</div>
            </div>
            <p>100000X POWER ULTIMATE BOT</p>
        </body>
        </html>
        """
        self.wfile.write(html.encode('utf-8'))
    def log_message(self, format, *args):
        pass

def run_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    server.serve_forever()

threading.Thread(target=run_server, daemon=True).start()

# =============== PYROGRAM CLIENT ================
app = Client(
    "ultimate_raid_bot_v6",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    sleep_threshold=5
)

# =============== FILE OPERATIONS ================
def load_all_data():
    global sudo_users, CUSTOM_LINES
    print("\n" + "="*60)
    print("📂 LOADING SAVED DATA...")
    print("="*60)
    
    if os.path.exists(SUDO_FILE):
        try:
            with open(SUDO_FILE, "r") as f:
                loaded = json.load(f)
                if loaded:
                    sudo_users = set(loaded)
                    print(f"✅ Loaded {len(sudo_users)} sudo users")
        except Exception as e:
            print(f"⚠️ Sudo load error: {e}")
    
    sudo_users.add(OWNER_ID)
    
    if os.path.exists(LINES_FILE):
        try:
            with open(LINES_FILE, "r", encoding='utf-8') as f:
                loaded = json.load(f)
                if loaded:
                    CUSTOM_LINES.clear()
                    CUSTOM_LINES.extend(loaded)
                    print(f"✅ Loaded {len(CUSTOM_LINES)} custom lines")
        except Exception as e:
            print(f"⚠️ Lines load error: {e}")
    
    if os.path.exists(STATS_FILE):
        try:
            with open(STATS_FILE, "r") as f:
                loaded = json.load(f)
                for k, v in loaded.items():
                    raid_stats[k] = defaultdict(lambda: 0, v)
        except:
            pass
    
    print(f"👑 Owner: {OWNER_ID} (@{OWNER_USERNAME})")
    print(f"📝 Total Lines: {len(CUSTOM_LINES)}")
    print(f"🔑 Sudo Users: {len(sudo_users)}")
    print("✅ DATA LOADING COMPLETE!")
    print("="*60 + "\n")

def save_data():
    try:
        with open(SUDO_FILE, "w") as f:
            json.dump(list(sudo_users), f, indent=2)
        with open(LINES_FILE, "w", encoding='utf-8') as f:
            json.dump(CUSTOM_LINES, f, indent=2, ensure_ascii=False)
        stats_out = {}
        for k, v in raid_stats.items():
            stats_out[k] = dict(v)
        with open(STATS_FILE, "w") as f:
            json.dump(stats_out, f, indent=2)
    except:
        pass

def is_sudo(user_id):
    return user_id == OWNER_ID or user_id in sudo_users

# =============== FAST SEND ================
async def fast_send(chat_id, text):
    try:
        return await app.send_message(chat_id, text, disable_web_page_preview=True)
    except FloodWait as e:
        await asyncio.sleep(e.value)
        return await app.send_message(chat_id, text, disable_web_page_preview=True)
    except:
        return None

# =============== RAID LOOP ================
async def raid_loop(chat_id, target_mention, target_name, raid_id, count):
    global raid_active, raid_count
    
    raid_active[raid_id] = True
    start_time = time.time()
    sent = 0
    
    if not CUSTOM_LINES:
        await fast_send(chat_id, f"❌ No custom lines found! Use !addline")

raid_active[raid_id] = False
        return
    
    is_unlimited = count == -1
    limit = count if not is_unlimited else 999999
    
    if is_unlimited:
        await fast_send(chat_id, f"⚡ RAID STARTED\n🎯 Target: {target_mention}\n♾️ UNLIMITED\n🛑 Stop: !stopr")
    else:
        await fast_send(chat_id, f"⚡ RAID STARTED\n🎯 Target: {target_name}\n📊 Count: {limit}")
    
    try:
        while sent < limit and raid_active.get(raid_id, False):
            line = random.choice(CUSTOM_LINES)
            if "${USER}" in line:
                final = line.replace("${USER}", target_mention)
            else:
                final = f"{target_mention} {line}"
            
            await fast_send(chat_id, final)
            sent += 1
            
            if sent % 100 == 0 and is_unlimited:
                elapsed = time.time() - start_time
                rate = sent / elapsed if elapsed > 0 else 0
                await fast_send(chat_id, f"📊 Progress: {sent} msgs | {rate:.0f} msg/s")
            
            await asyncio.sleep(0)
            
    except asyncio.CancelledError:
        pass
    except Exception as e:
        await fast_send(chat_id, f"⚠️ Error: {str(e)[:50]}")
    
    elapsed = time.time() - start_time
    rate = sent / elapsed if elapsed > 0 else 0
    
    raid_active[raid_id] = False
    raid_count[raid_id] = sent
    raid_stats[raid_id]["sent"] = sent
    raid_stats[raid_id]["rate"] = rate
    
    if not is_unlimited:
        await fast_send(chat_id, f"✅ RAID COMPLETE\n📨 Sent: {sent}\n⚡ Rate: {rate:.0f} msg/s")
    
    save_data()

# =============== GET GROUPS ================
async def get_all_groups():
    groups = []
    try:
        async for dialog in app.get_dialogs():
            if dialog.chat.type in ["group", "supergroup"]:
                groups.append({"id": dialog.chat.id, "title": dialog.chat.title})
    except:
        pass
    return groups

# =============== COMMAND HANDLERS ================

# START COMMAND - FIXED OWNER BUTTON
@app.on_message(filters.command("start") & filters.private)
async def start_command(client, message: Message):
    user = message.from_user
    
    if is_sudo(user.id):
        text = (
            f"🔥 ULTIMATE RAID BOT V6 🔥\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"⚔️ RAID COMMANDS:\n"
            f"  • !r @user — UNLIMITED RAID\n"
            f"  • !tr @user 100 — TARGETED RAID\n"
            f"  • !ra @user — RAID ALL GROUPS\n"
            f"  • !stopr — STOP RAID\n\n"
            f"👑 OWNER COMMANDS:\n"
            f"  • !addline text — ADD LINE\n"
            f"  • !removeline N — REMOVE LINE\n"
            f"  • !lines — VIEW LINES\n"
            f"  • !clearlines — CLEAR ALL\n"
            f"  • !addsudo @user — ADD SUDO\n"
            f"  • !remsudo @user — REMOVE SUDO\n"
            f"  • !sudolist — LIST SUDO\n"
            f"  • !broadcast msg — BROADCAST\n\n"
            f"📊 INFO:\n"
            f"  • !alive — STATUS\n"
            f"  • !ping — SPEED\n"
            f"  • !stats — STATS\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📝 Lines: {len(CUSTOM_LINES)}\n"
            f"🔑 Sudo: {len(sudo_users)}\n"
            f"✅ READY!"
        )
        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("📊 STATUS", callback_data="status"),
             InlineKeyboardButton("📝 LINES", callback_data="lines")],
            [InlineKeyboardButton("👑 CONTACT OWNER", url=f"https://t.me/{OWNER_USERNAME}")]
        ])
    else:
        text = f"❌ ACCESS DENIED!\n\nContact owner: @{OWNER_USERNAME}"
        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("👑 CONTACT OWNER", url=f"https://t.me/{OWNER_USERNAME}")]
        ])
    
    await message.reply_text(text, reply_markup=buttons, disable_web_page_preview=True)

# UNLIMITED RAID
@app.on_message(filters.command(["r"], prefixes="!") & (filters.group | filters.private))
async def unlimited_raid(client, message: Message):
    if not is_sudo(message.from_user.id):
        await message.reply_text("❌ Not authorized!")
        return
    
    target_user = None
    
    if message.reply_to_message:
        target_user = message.reply_to_message.from_user
    else:
        parts = message.text.split()
        if len(parts) > 1:
            try:
                target_input = parts[1]
                if target_input.startswith("@"):
                    target_user = await client.get_users(target_input)
                elif target_input.isdigit():
                    target_user = await client.get_users(int(target_input))
            except:
                pass
    
    if not target_user:
        await message.reply_text("❌ Usage: !r @user or reply to a message")
        return
    
    if target_user.id == OWNER_ID or is_sudo(target_user.id):
        await message.reply_text("🛡️ Cannot raid owner/sudo user!")
        return
    
    chat_id = message.chat.id
    raid_id = f"{chat_id}_{target_user.id}"
    
    if raid_active.get(raid_id, False):
        await message.reply_text(f"❌ Already raiding {target_user.first_name}!")
        return
    
    try:
        await message.delete()
    except:
        pass
    
    asyncio.create_task(raid_loop(chat_id, target_user.mention, target_user.first_name, raid_id, -1))

# TARGETED RAID
@app.on_message(filters.command(["tr"], prefixes="!") & (filters.group | filters.private))
async def targeted_raid(client, message: Message):
    if not is_sudo(message.from_user.id):
        await message.reply_text("❌ Not authorized!")
        return
    
    parts = message.text.split()
    target_user = None
    count = 50
    
    if message.reply_to_message:
        target_user = message.reply_to_message.from_user
        for part in parts:
            if part.isdigit():
                count = min(int(part), 10000)
                break
    else:
        if len(parts) > 1:
            try:
                target_input = parts[1]
                if target_input.startswith("@"):
                    target_user = await client.get_users(target_input)
                elif target_input.isdigit():
                    target_user = await client.get_users(int(target_input))
            except:
                pass
        for part in parts:
            if part.isdigit():
                count = min(int(part), 10000)
                break
    
    if not target_user:
        await message.reply_text("❌ Usage: !tr @user 100")
        return
    
    if target_user.id == OWNER_ID or is_sudo(target_user.id):
        await message.reply_text("🛡️ Cannot raid owner/sudo user!")
        return
    
    chat_id = message.chat.id
    raid_id = f"{chat_id}_{target_user.id}"
    
    if raid_active.get(raid_id, False):
        await message.reply_text(f"❌ Already raiding {target_user.first_name}!")
        return
    
    try:
        await message.delete()
    except:
        pass
    
    asyncio.create_task(raid_loop(chat_id, target_user.mention, target_user.first_name, raid_id, count))

# RAID ALL GROUPS
@app.on_message(filters.command(["ra"], prefixes="!") & (filters.group | filters.private))
async def raid_all_groups(client, message: Message):
    if not is_sudo(message.from_user.id):
        await message.reply_text("❌ Not authorized!")
        return
    
    parts = message.text.split()
    target_user = None
    count = -1
    
    if message.reply_to_message:
        target_user = message.reply_to_message.from_user
    else:
        if len(parts) > 1:
            try:
                target_input = parts[1]
                if target_input.startswith("@"):
                    target_user = await client.get_users(target_input)

elif target_input.isdigit():
                    target_user = await client.get_users(int(target_input))
            except:
                pass
    
    if not target_user:
        await message.reply_text("❌ Usage: !ra @user or !ra @user 100")
        return
    
    if target_user.id == OWNER_ID or is_sudo(target_user.id):
        await message.reply_text("🛡️ Cannot raid owner/sudo user!")
        return
    
    for part in parts:
        if part.isdigit():
            count = min(int(part), 10000)
            break
    
    status_msg = await message.reply_text(f"⏳ Starting multi-group raid against {target_user.first_name}...")
    
    groups = await get_all_groups()
    
    if not groups:
        await status_msg.edit_text("❌ Bot is not in any groups!")
        return
    
    started = 0
    for group in groups:
        raid_id = f"{group['id']}_{target_user.id}"
        if not raid_active.get(raid_id, False):
            asyncio.create_task(raid_loop(group['id'], target_user.mention, target_user.first_name, raid_id, count))
            started += 1
            await asyncio.sleep(0.1)
    
    await status_msg.edit_text(f"✅ Started raid in {started}/{len(groups)} groups!")

# STOP RAID
@app.on_message(filters.command(["stopr"], prefixes="!") & (filters.group | filters.private))
async def stop_raid(client, message: Message):
    if not is_sudo(message.from_user.id):
        await message.reply_text("❌ Not authorized!")
        return
    
    chat_id = message.chat.id
    stopped = 0
    
    for raid_id in list(raid_active.keys()):
        if raid_id.startswith(f"{chat_id}_") and raid_active.get(raid_id, False):
            raid_active[raid_id] = False
            stopped += 1
    
    try:
        await message.delete()
    except:
        pass
    
    if stopped == 0:
        await message.reply_text("❌ No active raids in this chat!")
    else:
        await message.reply_text(f"🛑 Stopped {stopped} raid(s)")

# STOP ALL
@app.on_message(filters.command(["stopall"], prefixes="!") & filters.private)
async def stop_all(client, message: Message):
    if message.from_user.id != OWNER_ID:
        await message.reply_text("❌ Only owner!")
        return
    
    stopped = 0
    for raid_id in list(raid_active.keys()):
        if raid_active.get(raid_id, False):
            raid_active[raid_id] = False
            stopped += 1
    
    await message.reply_text(f"🛑 Stopped ALL {stopped} raid(s) globally!")

# ADD LINE
@app.on_message(filters.command(["addline"], prefixes="!") & filters.private)
async def add_line(client, message: Message):
    if message.from_user.id != OWNER_ID:
        await message.reply_text("❌ Only owner!")
        return
    
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.reply_text("❌ Usage: !addline <text>\nUse ${USER} for target mention")
        return
    
    CUSTOM_LINES.append(parts[1])
    save_data()
    await message.reply_text(f"✅ Line added! Total: {len(CUSTOM_LINES)}")

# REMOVE LINE
@app.on_message(filters.command(["removeline"], prefixes="!") & filters.private)
async def remove_line(client, message: Message):
    if message.from_user.id != OWNER_ID:
        await message.reply_text("❌ Only owner!")
        return
    
    parts = message.text.split()
    if len(parts) < 2 or not parts[1].isdigit():
        await message.reply_text("❌ Usage: !removeline <number>")
        return
    
    idx = int(parts[1]) - 1
    if idx < 0 or idx >= len(CUSTOM_LINES):
        await message.reply_text(f"❌ Invalid! Total lines: {len(CUSTOM_LINES)}")
        return
    
    removed = CUSTOM_LINES.pop(idx)
    save_data()
    await message.reply_text(f"✅ Removed: {removed[:50]}\nRemaining: {len(CUSTOM_LINES)}")

# VIEW LINES
@app.on_message(filters.command(["lines"], prefixes="!") & filters.private)

async def view_lines(client, message: Message):
    if not is_sudo(message.from_user.id):
        await message.reply_text("❌ Not authorized!")
        return
    
    if not CUSTOM_LINES:
        await message.reply_text("📝 No lines! Use !addline")
        return
    
    text = f"📝 Lines ({len(CUSTOM_LINES)})\n\n"
    for i, line in enumerate(CUSTOM_LINES, 1):
        text += f"{i}. {line}\n"
        if len(text) > 3500:
            await message.reply_text(text)
            text = ""
    
    if text:
        await message.reply_text(text)

# CLEAR LINES
@app.on_message(filters.command(["clearlines"], prefixes="!") & filters.private)
async def clear_lines(client, message: Message):
    if message.from_user.id != OWNER_ID:
        await message.reply_text("❌ Only owner!")
        return
    
    count = len(CUSTOM_LINES)
    CUSTOM_LINES.clear()
    save_data()
    await message.reply_text(f"🗑️ Cleared {count} lines!")

# ADD SUDO
@app.on_message(filters.command(["addsudo"], prefixes="!") & (filters.group | filters.private))
async def add_sudo(client, message: Message):
    if message.from_user.id != OWNER_ID:
        await message.reply_text("❌ Only owner!")
        return
    
    target_user = None
    
    if message.reply_to_message:
        target_user = message.reply_to_message.from_user
    else:
        parts = message.text.split()
        if len(parts) > 1:
            try:
                if parts[1].startswith("@"):
                    target_user = await client.get_users(parts[1])
                elif parts[1].isdigit():
                    target_user = await client.get_users(int(parts[1]))
            except:
                pass
    
    if not target_user:
        await message.reply_text("❌ Reply to user or tag them!\nUsage: !addsudo @user")
        return
    
    if target_user.id in sudo_users:
        await message.reply_text(f"❌ {target_user.first_name} is already sudo!")
        return
    
    sudo_users.add(target_user.id)
    save_data()
    await message.reply_text(f"✅ {target_user.first_name} added as sudo!")
    
    try:
        await message.delete()
    except:
        pass

# REMOVE SUDO
@app.on_message(filters.command(["remsudo"], prefixes="!") & (filters.group | filters.private))
async def remove_sudo(client, message: Message):
    if message.from_user.id != OWNER_ID:
        await message.reply_text("❌ Only owner!")
        return
    
    target_user = None
    
    if message.reply_to_message:
        target_user = message.reply_to_message.from_user
    else:
        parts = message.text.split()
        if len(parts) > 1:
            try:
                if parts[1].startswith("@"):
                    target_user = await client.get_users(parts[1])
                elif parts[1].isdigit():
                    target_user = await client.get_users(int(parts[1]))
            except:
                pass
    
    if not target_user:
        await message.reply_text("❌ Reply to user or tag them!\nUsage: !remsudo @user")
        return
    
    if target_user.id == OWNER_ID:
        await message.reply_text("❌ Cannot remove owner!")
        return
    
    if target_user.id not in sudo_users:
        await message.reply_text(f"❌ {target_user.first_name} is not sudo!")
        return
    
    sudo_users.remove(target_user.id)
    save_data()
    await message.reply_text(f"✅ {target_user.first_name} removed from sudo!")
    
    try:
        await message.delete()
    except:
        pass

# SUDO LIST
@app.on_message(filters.command(["sudolist"], prefixes="!") & (filters.group | filters.private))
async def sudo_list(client, message: Message):
    if not is_sudo(message.from_user.id):
        await message.reply_text("❌ Not authorized!")
        return
    
    if len(sudo_users) <= 1:

await message.reply_text("📝 No sudo users except owner!")
        return
    
    text = "👑 SUDO USERS\n\n"
    for uid in sudo_users:
        if uid == OWNER_ID:
            continue
        try:
            user = await client.get_users(uid)
            text += f"• {user.mention}\n  ┗ ID: {uid}\n"
        except:
            text += f"• Unknown\n  ┗ ID: {uid}\n"
    
    await message.reply_text(text)

# BROADCAST
@app.on_message(filters.command(["broadcast"], prefixes="!") & filters.private)
async def broadcast(client, message: Message):
    if message.from_user.id != OWNER_ID:
        await message.reply_text("❌ Only owner!")
        return
    
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.reply_text("❌ Usage: !broadcast <message>")
        return
    
    msg_text = parts[1]
    sent = 0
    failed = 0
    
    status_msg = await message.reply_text("📡 Broadcasting...")
    
    for uid in list(sudo_users):
        try:
            await app.send_message(uid, f"📢 BROADCAST\n\n{msg_text}")
            sent += 1
            await asyncio.sleep(0.05)
        except:
            failed += 1
    
    await status_msg.edit_text(f"✅ Broadcast done!\n📨 Sent: {sent}\n❌ Failed: {failed}")

# ALIVE
@app.on_message(filters.command(["alive"], prefixes="!") & (filters.group | filters.private))
async def alive(client, message: Message):
    if not is_sudo(message.from_user.id):
        return
    
    active = sum(1 for v in raid_active.values() if v)
    
    await message.reply_text(
        f"🔥 BOT ONLINE 🔥\n\n"
        f"📜 Lines: {len(CUSTOM_LINES)}\n"
        f"🔑 Sudo: {len(sudo_users)}\n"
        f"🎯 Active Raids: {active}\n"
        f"👑 Owner: @{OWNER_USERNAME}\n\n"
        f"✅ Commands work in GROUPS + DM!"
    )

# PING
@app.on_message(filters.command(["ping"], prefixes="!") & (filters.group | filters.private))
async def ping(client, message: Message):
    if not is_sudo(message.from_user.id):
        return
    
    start = time.time()
    msg = await message.reply_text("🏓 PONG!")
    end = time.time()
    ms = round((end - start) * 1000, 1)
    await msg.edit_text(f"⚡ PONG! {ms}ms\n🚀 ULTRA FAST")

# STATS
@app.on_message(filters.command(["stats"], prefixes="!") & (filters.group | filters.private))
async def stats(client, message: Message):
    if not is_sudo(message.from_user.id):
        return
    
    total_sent = sum(raid_stats[r]["sent"] for r in raid_stats)
    active = sum(1 for v in raid_active.values() if v)
    
    await message.reply_text(
        f"📊 GLOBAL STATS\n\n"
        f"🎯 Active Raids: {active}\n"
        f"📨 Total Sent: {total_sent}\n"
        f"📜 Custom Lines: {len(CUSTOM_LINES)}\n"
        f"🔑 Sudo Users: {len(sudo_users)}\n"
        f"⚡ Mode: HYPER BURST"
    )

# HELP
@app.on_message(filters.command(["help"], prefixes="!"))
async def help_cmd(client, message: Message):
    await message.reply_text(
        f"🤖 ULTIMATE RAID BOT V6\n\n"
        f"⚔️ RAID:\n"
        f"!r @user - Unlimited raid\n"
        f"!tr @user 100 - Limited raid\n"
        f"!ra @user - Raid all groups\n"
        f"!stopr - Stop raid\n\n"
        f"👑 OWNER:\n"
        f"!addline text - Add line\n"
        f"!removeline N - Remove line\n"
        f"!lines - View lines\n"
        f"!clearlines - Clear all\n"
        f"!addsudo @user - Add sudo\n"
        f"!remsudo @user - Remove sudo\n"
        f"!sudolist - List sudo\n"
        f"!broadcast msg - Broadcast\n\n"
        f"📊 INFO:\n"
        f"!alive - Status\n"
        f"!ping - Speed\n"
        f"!stats - Stats\n\n"
        f"👑 Owner: @{OWNER_USERNAME}\n"
        f"✅ Works in GROUPS + DM!"
    )

# CALLBACK
@app.on_callback_query()

async def callback_handler(client, callback: CallbackQuery):
    data = callback.data
    user_id = callback.from_user.id
    
    if data == "status":
        active = sum(1 for v in raid_active.values() if v)
        total_sent = sum(raid_stats[r]["sent"] for r in raid_stats)
        await callback.message.edit_text(
            f"📊 STATUS\n\n"
            f"🟢 Online\n"
            f"Active Raids: {active}\n"
            f"Total Sent: {total_sent}\n"
            f"Lines: {len(CUSTOM_LINES)}\n"
            f"Sudo: {len(sudo_users)}",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔙 BACK", callback_data="back")]
            ])
        )
    elif data == "lines":
        if not is_sudo(user_id):
            await callback.answer("❌ Not authorized!", show_alert=True)
            return
        if not CUSTOM_LINES:
            await callback.message.edit_text("📝 No lines!", reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔙 BACK", callback_data="back")]
            ]))
            return
        text = f"📝 Lines ({len(CUSTOM_LINES)})\n\n"
        for i, line in enumerate(CUSTOM_LINES[:15], 1):
            text += f"{i}. {line[:50]}\n"
        await callback.message.edit_text(text, reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🔙 BACK", callback_data="back")]
        ]))
    elif data == "back":
        await start_command(client, callback.message)

# =============== SHUTDOWN ================
import atexit
atexit.register(save_data)

# =============== MAIN ================
if name == "main":
    load_all_data()
    
    print("="*60)
    print("⚡ ULTIMATE RAID BOT V6 - FULLY FIXED ⚡")
    print("="*60)
    print(f"👑 Owner: {OWNER_ID} (@{OWNER_USERNAME})")
    print(f"🔑 Sudo: {len(sudo_users)}")
    print(f"📝 Lines: {len(CUSTOM_LINES)}")
    print("="*60)
    print("✅ CONTACT OWNER button now opens @SUPRRME_DEFAULTERS")
    print("✅ All commands are FIXED and WORKING!")
    print("="*60)
    
    app.run()

API_ID = 36620153
API_HASH = "e02e572f8bd3e4ba371ae2f91f21e143"
BOT_TOKEN = "8971410463:AAGWvNAsolGPpXboFe4MrDI_YiCc7E4avTI"
OWNER_ID = 8391326380
OWNER_USERNAME = "UrSmokey"  # Your username without @
BOT_USERNAME = "SmokerRaidOp_Bot"
