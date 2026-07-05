# Master data/assumptions for the rebuilt Arman Arai Canadian Elopement Cost Model
# All figures CAD.

MARKUP = 0.15          # user-confirmed COGS markup
ROUND_TO = 1000         # user-confirmed rounding rule (ceiling)

# Photography + Videography + Planning FEE (Arman's own service value, NOT a vendor cost)
# Scales by tier: Tier I = 1 shoot day, Tier II = 2 shoot days (3-day trip), Tier III = 3 shoot days (4-day trip)
FEE = {
    "Photography coverage":               {"T1": 4500, "T2": 6000, "T3": 7500,
        "note": "Core day $4,500 + $1,500 per additional shoot day (T2=+1 day, T3=+2 days)"},
    "Videography / cinematic film":       {"T1": 2500, "T2": 3500, "T3": 4500,
        "note": "Core edit $2,500 + $1,000 per additional day of footage"},
    "Planning & pre-trip curation":       {"T1": 2000, "T2": 2800, "T3": 3500,
        "note": "Scales with number of vendors/logistics to coordinate"},
    "Day-of coordination":                {"T1": 800,  "T2": 1200, "T3": 1800,
        "note": "Scales with vendors/days managed on-site"},
    "Post-production & delivery":         {"T1": 700,  "T2": 900,  "T3": 1200,
        "note": "Scales with footage volume and edit length"},
}
FEE_TOTAL = {t: sum(v[t] for v in FEE.values()) for t in ("T1", "T2", "T3")}

# New standard COGS items (couple-level, per engagement)
ATTIRE_TUX  = {"T1": 250, "T2": 250, "T3": 300}
ATTIRE_DRESS = {"T1": 300, "T2": 350, "T3": 350}
ATTIRE_TOTAL = {t: ATTIRE_TUX[t] + ATTIRE_DRESS[t] for t in ("T1", "T2", "T3")}
INSURANCE = {"T1": 150, "T2": 225, "T3": 325}
ALBUM = {"T1": 300, "T2": 900, "T3": 900}  # T1 = standard album, T2/T3 = Italian leather heirloom

# Trip length assumptions (nights for accommodation, days for dining/transport = nights+1)
NIGHTS = {"T1": 0, "T2": 2, "T3": 3}
DAYS = {"T1": 1, "T2": 3, "T3": 4}

# Per-province data. Officiant/H&M/Florals/Permits/Legal text preserved from the original
# (not flagged as wrong). Nightly/daily rates derived from the ORIGINAL Tier II figures
# (which were already on a 2-night basis) so nothing shifts without a reason.
PROVINCES = {
    "Ontario": {
        "title": "ARMAN ARAI  |  ONTARIO  —  ELOPEMENT CURATION COST SHEET",
        "season": "Best Season: Sept–Oct (fall colour) | May–Jun (quiet green) | Winter for cozy cabin vibes",
        "signature": "🗡 Signature Experience:  Float plane into Algonquin backcountry  |  $800–$1,000/person RT | Operator: Algonquin Air Service or Muskoka Air",
        "legal": "⚖  Legal:  Marriage licence: $150–$200. Apply online at ontario.ca. 2 witnesses required. No residency requirement.",
        "nightly_rate": 600, "daily_dining": 335, "daily_transport": 135,
        "accom_notes": "Arowhon Pines Algonquin $400–800/night; Sherwood Inn Lake Joseph $350–650/night; Muskoka Airbnb $600–1,200/night",
        "activity_t1": 158, "activity_t1_note": "Muskoka River Adventures (muskokariveradventures.ca): guided river tour ~$79/pp ($158/couple). Budget alt: Algonquin Outfitters canoe rental $40/day + $22 park day pass.",
        "activity_t2": 1800, "activity_t3": 3000,
        "activity_t23_note": "Algonquin Air Service (algonquinair.com) ~$800-1,000/pp RT float plane to backcountry lake; Muskoka Air alt.",
        "officiant": {"T1": 500, "T2": 500, "T3": 500}, "officiant_note": "Independent ON officiant $400–600; mountain/remote add $150–$300 travel",
        "hm": {"T1": 420, "T2": 450, "T3": 450}, "hm_note": "On-location Muskoka H&M artist $350–550; premium $700–900",
        "florals": {"T1": 300, "T2": 400, "T3": 500}, "florals_note": "Local Muskoka florist; bouquet + boutonniere $350–500",
        "dining_t1": 220, "dining_t1_note": "Private chef via TakeAChef.com avg $899/booking; $150–$225/person; cottage delivery possible",
        "dining_t23_note": "Daily rate $335 (private chef ceremony day + casual dining other days) via TakeAChef.com",
        "transport_t23_note": "SUV rental + driver or own vehicle, $135/day",
        "permits": {"T1": 175, "T2": 200, "T3": 200}, "permits_note": "ON marriage licence $150–$200; provincial park day-use included",
        "flight_rt": 310, "his_nightly": 130, "his_daily_meal": 90,
        "vendor_strategy": ["📦 VOLUME / DIRECT VENDOR STRATEGY:  Algonquin Air Service, Arowhon Pines",
                             "5+ bookings → 10% off float plane + lodge rates"],
    },
    "Quebec": {
        "title": "ARMAN ARAI  |  QUEBEC  —  ELOPEMENT CURATION COST SHEET",
        "season": "Best Season: May–Oct | Dec for Old Quebec magic",
        "signature": "🗡 Signature Experience:  Charlevoix fjord cruise + Nordic spa evening  |  Cruise: $120–$300/person | Spa: $100–$200/person | Mont Tremblant Nordic: $85/person",
        "legal": "⚖  Legal:  20-day publication notice MANDATORY. No licence (DEC-50 form via officiant). Most complex province legally. Book officiant first.",
        "nightly_rate": 500, "daily_dining": 270, "daily_transport": 120,
        "accom_notes": "Fairmont Le Manoir Richelieu $450–900/night; Charlevoix boutique $300–600/night; Old Quebec hotel $350–700/night",
        "activity_t1": 150, "activity_t1_note": "Calèches Québec (calechesquebec.com): horse-drawn carriage through Old Quebec, 90-min $150/carriage (price is PER CARRIAGE, not per person). 40-min option $80/carriage. Runs year-round; winter countryside sleigh ride $175/hr.",
        "activity_t2": 500, "activity_t3": 1500,
        "activity_t23_note": "Hautes-Gorges fjord boat tour (Croisières AML / Sepaq) $120–300/person; Charlevoix nordic spa $100–200/person; Montmorency via ferrata ~$120+tax/person",
        "officiant": {"T1": 600, "T2": 600, "T3": 600}, "officiant_note": "QC officiant via Directeur de l'état civil; $500–$800 including DEC-50 paperwork & 20-day notice management",
        "hm": {"T1": 420, "T2": 400, "T3": 400}, "hm_note": "Quebec City H&M artist $350–500; premium $600–850",
        "florals": {"T1": 280, "T2": 350, "T3": 450}, "florals_note": "Old Quebec florist; wild foliage styling $300–500",
        "dining_t1": 250, "dining_t1_note": "Farm-table dinner Charlevoix or private chef $400–700/person; TakeAChef avg $850/booking QC",
        "dining_t23_note": "Daily rate $270 (farm-table/private chef ceremony day + casual dining other days)",
        "transport_t23_note": "Car rental + driver; Quebec City walkable; Charlevoix 90 min drive, $120/day",
        "permits": {"T1": 80, "T2": 300, "T3": 300}, "permits_note": "20-day notice filing (officiant handles); no separate marriage licence in QC",
        "flight_rt": 120, "his_nightly": 110, "his_daily_meal": 90,
        "vendor_strategy": ["📦 VOLUME / DIRECT VENDOR STRATEGY:  Fairmont Le Manoir Richelieu, Nordic spa partners",
                             "5+ bookings → 8–12% preferred rate card"],
    },
    "Canadian Rockies": {
        "title": "ARMAN ARAI  |  CANADIAN ROCKIES  —  ELOPEMENT CURATION COST SHEET",
        "season": "Best Season: Jun–Sep alpine | Feb–Mar winter ice & empty lakes",
        "signature": "🗡 Signature Experience:  Helicopter alpine landing (Marvel Pass / Mt Charles Stewart)  |  OPERATOR: Alpine Helicopters (403) 678-4802 Canmore | ~$3,200 for 3 seats (couple + Arman), 1 hr on mountain",
        "legal": "⚖  Legal:  Licence: $50–$100, issued same day at any Alberta registry office. No residency. Banff: Parks Canada permit required.",
        "nightly_rate": 800, "daily_dining": 500, "daily_transport": 170,
        "accom_notes": "Rimrock Resort Banff $500–1,200/night; Buffalo Mountain Lodge $450–900/night; Canmore boutique inn $300–700/night",
        "activity_t1": 398, "activity_t1_note": "Banff Trail Riders (horseback.com): 1-hr Bow River ride $199/pp ($398/couple); 2-hr ride $237/pp. Ceremony at Vermilion Lakes ($0, no permit) or Grassi Lakes before/after. Boundary Ranch Kananaskis: similar pricing.",
        "activity_t2": 3200, "activity_t3": 6000,
        "activity_t23_note": "CALL DIRECTLY: Alpine Helicopters (403) 678-4802. 3 seats (couple + Arman) ~$3,200 mid. Ask for photographer rate card. Alt: Rockies Heli Canada.",
        "officiant": {"T1": 800, "T2": 900, "T3": 900}, "officiant_note": "Banff/Canmore specialist officiant. Regular Calgary: $300–500. Banff premium: $800–1,200. Martha's Heli Hikes: $800 (guide + officiant combo)",
        "hm": {"T1": 500, "T2": 500, "T3": 500}, "hm_note": "Canmore on-location H&M $400–650; premium Banff stylists $700–1,000",
        "florals": {"T1": 320, "T2": 450, "T3": 600}, "florals_note": "Canmore florist; alpine wildflower bouquet $400–600",
        "dining_t1": 250, "dining_t1_note": "Gourmet picnic (Provesta, Canmore) $600–900 for 2; private chef dinner Canmore $1,000–1,800; Wild Flour Bakery for custom cake",
        "dining_t23_note": "Daily rate $500 (gourmet picnic/private chef ceremony day + casual dining other days)",
        "transport_t23_note": "Private SUV Canmore, $170/day; shuttle to Moraine forbidden after 2023 (Parks Canada ban)",
        "permits": {"T1": 100, "T2": 200, "T3": 250}, "permits_note": "Parks Canada elopement permit: $0–100; Kananaskis no Parks Canada permit; AB marriage licence $50–$100 same day",
        "flight_rt": 450, "his_nightly": 150, "his_daily_meal": 100,
        "vendor_strategy": ["📦 VOLUME / DIRECT VENDOR STRATEGY:  Alpine Helicopters (Canmore)",
                             "5+ bookings/yr → negotiate 10–15% rate card. They charge everyone same rack rate; volume = leverage"],
    },
    "BC Interior": {
        "title": "ARMAN ARAI  |  BC INTERIOR  —  ELOPEMENT CURATION COST SHEET",
        "season": "Best Season: Jul–Sep alpine flying | Dec–Mar snow & sled",
        "signature": "🗡 Signature Experience:  Glacier heli-drop (Whistler Blackcomb / Purcells)  |  Multiple operators: Whistler Heli, Golden Skyward | $2,500–$4,500 for 3 seats | Gondola alt: $200–$400/person",
        "legal": "⚖  Legal:  Licence: ~$100 via Service BC. 2 witnesses. No waiting period. Heli landing permits via operator.",
        "nightly_rate": 1000, "daily_dining": 400, "daily_transport": 170,
        "accom_notes": "Nita Lake Lodge Whistler $600–1,400/night; Elevate Retreats $800–1,500; Okanagan Mission Hill winery suite $400–900/night",
        "activity_t1": 110, "activity_t1_note": "Sea to Sky Gondola (seatoskygondola.com): ~$55/pp incl. suspension bridge ($110/couple). Ceremony at summit. Alt: Joffre Lakes ($15 Rec Sites BC reservation) self-guided hike to 3 turquoise glacial lakes.",
        "activity_t2": 3500, "activity_t3": 6000,
        "activity_t23_note": "Whistler Heli: ~$3,500–5,000 for 3 seats glacier drop; Blackcomb Helicopters (604) 938-1700; Okanagan alt: gondola $200–400/person",
        "officiant": {"T1": 650, "T2": 700, "T3": 700}, "officiant_note": "BC authorised officiant $600–1,000; Whistler wedding specialists at premium",
        "hm": {"T1": 480, "T2": 500, "T3": 500}, "hm_note": "Whistler on-location H&M $450–700",
        "florals": {"T1": 320, "T2": 500, "T3": 600}, "florals_note": "Whistler or Kelowna florist $450–650",
        "dining_t1": 250, "dining_t1_note": "Private chef Whistler avg $1,200+ (resort market premium); Mission Hill winery dinner $150–200/person; Nita Lake Lodge dining",
        "dining_t23_note": "Daily rate $400 (private chef ceremony day + casual dining other days)",
        "transport_t23_note": "Car rental or lodge transfer, $170/day; Sea to Sky drive from Vancouver included in planning",
        "permits": {"T1": 100, "T2": 250, "T3": 300}, "permits_note": "BC marriage licence $100 (ServiceBC); Crown land heli landing via operator permit",
        "flight_rt": 480, "his_nightly": 150, "his_daily_meal": 100,
        "vendor_strategy": ["📦 VOLUME / DIRECT VENDOR STRATEGY:  Whistler Heli, Nita Lake Lodge, Okanagan wineries",
                             "5+ bookings → 10% on heli + lodge"],
    },
    "The North": {
        "title": "ARMAN ARAI  |  THE NORTH  —  ELOPEMENT CURATION COST SHEET",
        "season": "Best Season: Aug–Apr aurora & fall tundra | Jun–Jul midnight sun",
        "signature": "🗡 Signature Experience:  Aurora viewing camp + dog sled arrival  |  Aurora Village (auroravillage.com): $145–$180/person/night | Dog sled: $150–$800 | Bush plane: $500–$900",
        "legal": "⚖  Legal:  Yukon licence: $50–$75 via Vital Statistics. NWT: similar. Remote access = flex days needed (weather).",
        "nightly_rate": 800, "daily_dining": 335, "daily_transport": 150,
        "accom_notes": "Blachford Lake Lodge (fly-in): from $700/night incl. meals; Aurora Village camp: $300–600/night; Yellowknife hotel (base): $200–350/night",
        "activity_t1": 300, "activity_t1_note": "Aurora Dream Tours (auroradreamtours.com): 1-hr dogsled $150/pp ($300/couple), incl. round-trip hotel transport. Alt: Tugáh Northern Experiences (tugah.com) aurora viewing $75/pp (2.5 hrs).",
        "activity_t2": 1200, "activity_t3": 3000,
        "activity_t23_note": "Aurora Village guided viewing $145–350/person/night (auroravillage.com); dog sled $400–800; bush plane to Tombstone tundra $500–900",
        "officiant": {"T1": 700, "T2": 700, "T3": 700}, "officiant_note": "Yellowknife/Whitehorse officiant $600–1,000; Indigenous ceremony option available",
        "hm": {"T1": 500, "T2": 500, "T3": 500}, "hm_note": "Yellowknife H&M $400–600; limited availability — book first",
        "florals": {"T1": 400, "T2": 450, "T3": 550}, "florals_note": "Yukon/NWT florist; seasonal wildflower or winter dried $400–650",
        "dining_t1": 300, "dining_t1_note": "Lodge meals often included; private chef rare — plan farm-table dinner in lodge; budget $400–700 top-up",
        "dining_t23_note": "Daily rate $335; lodge meals often included, top-up for special dinners",
        "transport_t23_note": "Lodge shuttle; charter flights to remote areas extra, $150/day budgeted",
        "permits": {"T1": 75, "T2": 150, "T3": 200}, "permits_note": "Yukon marriage licence $50–75; NWT similar; no residency required",
        "flight_rt": 600, "his_nightly": 150, "his_daily_meal": 130,
        "vendor_strategy": ["📦 VOLUME / DIRECT VENDOR STRATEGY:  Aurora Village, Blachford Lake Lodge",
                             "5+ bookings → 10% off guided aurora packages",
                             "⚠ FLEX DAYS MANDATORY — budget 1 extra day for weather/aurora wait nights."],
    },
    "Atlantic Canada": {
        "title": "ARMAN ARAI  |  ATLANTIC CANADA  —  ELOPEMENT CURATION COST SHEET",
        "season": "Best Season: Jun–Oct | Late May–Jun for icebergs off NL",
        "signature": "🗡 Signature Experience:  Iceberg boat tour + lighthouse ceremony  |  Twillingate boat: $60–$80/person | Fogo Island Inn add-on: $1,500+HST | Cabot Trail base: $800–$1,200 2 nights",
        "legal": "⚖  Legal:  NS: Access Nova Scotia offices. NL: Vital Statistics. Fogo: ferry schedule matters. PEI simple and quick.",
        "nightly_rate": 700, "daily_dining": 400, "daily_transport": 170,
        "accom_notes": "Fogo Island Inn: $2,799/person/night incl. meals (3-night min). Alt: Cabot Trail lodges $250–600/night; Saltbox Suites NL $250–450/night",
        "activity_t1": 190, "activity_t1_note": "Capt. Marks Whale & Seal Cruise (whaleandsealcruise.com, Bay St. Lawrence, NS): $95/pp ($190/couple). NL alt: O'Brien's Boat Tours (St. John's) whale + puffin + iceberg, similar range. Iceberg season May–Jul; best whales Aug–Sept (NS).",
        "activity_t2": 500, "activity_t3": 2000,
        "activity_t23_note": "Iceberg boat tour Twillingate $60–80/person; Fogo Island elopement add-on $1,500+HST; Cabot Trail whale/gannet tour $80–120/person; lighthouse ceremony $0–300",
        "officiant": {"T1": 550, "T2": 600, "T3": 600}, "officiant_note": "NS officiant via Access NS; NL via Vital Statistics; $400–800; ferry to Fogo Island important",
        "hm": {"T1": 450, "T2": 500, "T3": 500}, "hm_note": "Limited supply in Atlantic — book very early; H&M $400–600; Halifax has best supply",
        "florals": {"T1": 300, "T2": 450, "T3": 550}, "florals_note": "Atlantic Coast florist; sea-grass and wildflower aesthetic $400–600",
        "dining_t1": 250, "dining_t1_note": "Just-caught seafood dinner at inn $120–200/person; Fogo Island kitchen world-class (included in room rate); private chef in Halifax $700–1,200",
        "dining_t23_note": "Daily rate $400 (seafood dinner ceremony day + casual dining other days)",
        "transport_t23_note": "Car rental essential; ferry to Fogo (ferry.ca) $80–150 RT per person; $170/day budgeted",
        "permits": {"T1": 120, "T2": 200, "T3": 200}, "permits_note": "NS: Access Nova Scotia offices for licence; NL: Vital Statistics; no residency required",
        "flight_rt": 380, "his_nightly": 120, "his_daily_meal": 90,
        "vendor_strategy": ["📦 VOLUME / DIRECT VENDOR STRATEGY:  Fogo Island Inn, Cabot Trail lodges",
                             "Direct relationship → $1,500 addon stays, plus photography partner listing on their site"],
    },
    "BC Coast": {
        "title": "ARMAN ARAI  |  BC COAST  —  ELOPEMENT CURATION COST SHEET",
        "season": "Best Season: Jun–Sep sun | Nov–Feb storm season (iconic for Tofino)",
        "signature": "🗡 Signature Experience:  Seaplane fly-in (Tofino or Great Bear Rainforest)  |  Nimmo Bay transfer: $2,299/person RT from Port Hardy | Tofino Air Charter: $400–$800/person",
        "legal": "⚖  Legal:  Same as BC Interior. Nimmo Bay: lodge arranges. Pacific Rim permits: light for personal ceremonies.",
        "nightly_rate": 900, "daily_dining": 500, "daily_transport": 150,
        "accom_notes": "Nimmo Bay Resort: $2,799/person/night incl. meals (3-night min). Alt: Wickaninnish Inn Tofino $600–1,400/night; Long Beach Lodge $500–1,200/night",
        "activity_t1": 338, "activity_t1_note": "The Whale Centre Tofino (tofinowhalecentre.com): whale watching $169/pp ($338/couple), 2.5 hrs. Alt: Tofino Sea Kayaking (tofinoseakayaking.com) harbour tour $80/pp (2.5 hrs) for a quieter, more private option.",
        "activity_t2": 2000, "activity_t3": 6000,
        "activity_t23_note": "Nimmo Bay seaplane transfer (Port Hardy → Lodge): $2,299/person RT. Tofino Air Charter: $400–800/person. Harbour Air floatplane: $350–600/person from Vancouver",
        "officiant": {"T1": 650, "T2": 700, "T3": 700}, "officiant_note": "BC authorised officiant $600–1,000; Wickaninnish Inn has in-house elopement coordinator",
        "hm": {"T1": 500, "T2": 550, "T3": 550}, "hm_note": "Tofino H&M artists $450–700; Wickaninnish in-house spa team available",
        "florals": {"T1": 350, "T2": 500, "T3": 600}, "florals_note": "Tofino or Vancouver Island florist; driftwood + wildflower $450–700",
        "dining_t1": 280, "dining_t1_note": "Private chef Tofino (Wolf in the Fog area) $1,200–1,800 for 2; Nimmo Bay meals included in room rate; Wickaninnish The Pointe Restaurant: ~$200/person 5-course",
        "dining_t23_note": "Daily rate $500 (private chef ceremony day + casual dining other days)",
        "transport_t23_note": "Car rental Vancouver to Tofino (5 hrs) + ferry; or float plane direct, $150/day budgeted",
        "permits": {"T1": 100, "T2": 150, "T3": 200}, "permits_note": "BC marriage licence $100; Pacific Rim ceremony permit: light for personal ceremonies",
        "flight_rt": 480, "his_nightly": 150, "his_daily_meal": 100,
        "vendor_strategy": ["📦 VOLUME / DIRECT VENDOR STRATEGY:  Nimmo Bay Resort, Tofino Air, Wickaninnish Inn",
                             "5+ bookings → Nimmo: ~10% on lodge rate ($280/person/night savings); Wick: preferred elopement photographer listing"],
    },
}

PROVINCE_ORDER = ["Ontario", "Quebec", "Canadian Rockies", "BC Interior", "The North", "Atlantic Canada", "BC Coast"]
