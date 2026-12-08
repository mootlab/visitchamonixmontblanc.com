# Content for visitchamonixmontblanc.com
# Edit this file, then run:  python3 _src/build.py   (rewrites index.html)
# Info checked: December 2026. Prices/hours change — the page tells visitors to verify.

UPDATED = "December 2026"
SEASON = "Winter 2026–27"
INSTAGRAM = "visitchamonix"

# ── HOTELS ──────────────────────────────────────────────────────────────
# (name, area key, stars or "", "from" price per night or "", short note)
AREAS = {
    "centre": "Chamonix centre",
    "praz": "Les Praz · Les Bois · Lavancher",
    "argentiere": "Argentière · Le Tour · Vallorcine",
    "houches": "Les Houches · Les Bossons · Servoz",
    "altitude": "At altitude",
}

HOTELS = [
    ("Hôtel Mont-Blanc", "centre", "5", "300", "The grand dame of Chamonix, home of Le Matafan restaurant"),
    ("Le Hameau Albert 1er", "centre", "5", "197", "Relais & Châteaux, Michelin-starred Albert 1er and La Maison Carrier"),
    ("Hôtel Le Morgane", "centre", "4", "113", "Elegant and intimate, close to the Aiguille du Midi lift"),
    ("Heliopic Hotel & Spa", "centre", "4", "110", "At the foot of the Aiguille du Midi, spa, Akashon restaurant"),
    ("Park Hotel Suisse & Spa", "centre", "4", "134", "Opposite the tourist office, 50 m from the ski shuttles"),
    ("Chalet Hôtel Le Prieuré & Spa", "centre", "4", "", "Big chalet-hotel with spa, near the centre"),
    ("Cosmiques Hôtel", "centre", "4", "81", "Minimalist mountain-refuge design, opened 2021"),
    ("Alpina Eclectic Hotel & Spa", "centre", "", "113", "Design hotel in the heart of town"),
    ("Lykke Slow Hotel & Spa", "centre", "", "113", "Ex-Mercure, contemporary, 24-hour reception"),
    ("Big Sky Hotel & Spa", "centre", "", "99", "Modern rooms with spa"),
    ("La Folie Douce Hotel", "centre", "", "", "Lively hotel at the Savoy nursery slopes, dorms to family rooms"),
    ("Hôtel Pointe Isabelle", "centre", "3", "", "Central, with good-value daily lunch specials"),
    ("Grand Hotel des Alpes", "centre", "", "", "Hotel in the town centre"),
    ("Hôtel Le Faucigny", "centre", "", "", "Boutique hotel in the historic heart"),
    ("Hôtel de l'Arve", "centre", "", "90", "Riverside, in the centre"),
    ("Hôtel Le Chamonix", "centre", "", "88", "Simple hotel in the centre"),
    ("Les Aiglons Hotel", "centre", "", "109", "Modern hotel in town"),
    ("Hôtel La Croix Blanche", "centre", "", "", "Central location"),
    ("Hotel Richemond", "centre", "", "", "Run by the same family for three generations"),
    ("Hôtel La Verticale", "centre", "", "", "Small hotel in the centre"),
    ("Hotel PlanB", "centre", "", "", "Kids' corner, mini bowling, big communal tables"),
    ("Hôtel L'Oustalet", "centre", "", "", "Hotel in Chamonix"),
    ("Hotel Gourmets & Italy", "centre", "", "", "Near the centre, Italian touch"),
    ("Chalet Hôtel La Sapinière", "centre", "", "139", "Traditional chalet-hotel"),
    ("Hôtel Les Lanchers", "centre", "", "86", "Good value"),
    ("Auberge du Manoir", "centre", "", "", "Charming small hotel"),
    ("Hôtel des Lacs", "centre", "", "", "About 1.5 km from the centre"),
    ("Hôtel Le Vert", "centre", "", "", "Bar, Sunday roast in season"),
    ("Hôtel La Chaumière Mountain Lodge", "centre", "", "78", "Budget-friendly lodge"),
    ("Auberge du Bois Prin", "praz", "", "", "Savoyard chalet on the sunny side, facing Mont Blanc"),
    ("Arveyron Open House", "praz", "", "", "Bois du Bouchet, mountain views from every room"),
    ("Hôtel Eden", "praz", "", "", "Les Praz, near the Flégère lift and the train"),
    ("Hôtel Le Labrador", "praz", "", "", "By the Chamonix golf course"),
    ("Hôtel Jeu de Paume", "praz", "", "154", "Chalet-hotel in the sunny hamlet of Lavancher"),
    ("Excelsior Chamonix Hôtel & Spa", "praz", "", "", "Les Tines, panoramic Mont Blanc views"),
    ("Les Grands Montets Hotel & Spa", "argentiere", "4", "128", "At the foot of the Grands Montets and cross-country trails"),
    ("Hôtel La Couronne", "argentiere", "3", "", "In Argentière village, 800 m from the station"),
    ("Hôtel Le Dahu", "argentiere", "2", "", "Simple and friendly, Argentière"),
    ("Hôtel du Buet", "argentiere", "", "", "Vallorcine, quiet end of the valley"),
    ("RockyPop Hotel", "houches", "", "", "Colourful, fun, playpark and arcade — great for families"),
    ("Hôtel du Bois", "houches", "3", "", "Indoor pool and sauna, Le Caprice restaurant"),
    ("Hotel Les Campanules", "houches", "", "67", "Great value chalet-hotel"),
    ("Hôtel La Barme", "houches", "", "", "A few steps from the Les Houches slopes"),
    ("Auberge du Montagny", "houches", "", "145", "Charming farmhouse hotel"),
    ("Ibis Styles Les Houches", "houches", "", "", "150 m from the Bellevue cable car"),
    ("Hôtel Aiguille du Midi", "houches", "", "96", "Les Bossons, family-run, garden and free pool"),
    ("Auberge des Gorges de la Diosaz", "houches", "", "", "Servoz, at the entrance of the valley"),
    ("Refuge du Montenvers (Terminal Neige)", "altitude", "", "", "1,913 m above the Mer de Glace — reachable only by the cog train"),
]

# ── B&B / GUESTHOUSES / GÎTES ───────────────────────────────────────────
# Official = listed by the Chamonix valley tourist office (Dec 2026)
BNB_OFFICIAL = [
    ("La Crèmerie Balmat", "Chamonix", "Chambre d'hôtes, quiet chalet 5 min from the centre, open all year"),
    ("Gîte Le Chalet", "Chamonix", "Gîte"),
    ("Gîte le Chamoniard Volant", "Chamonix", "Gîte / dorms"),
    ("Gîte le Nouveau Grassonnet", "Argentière", "Gîte"),
    ("Chalet le Vieux Grassonnet", "Argentière", "Chalet"),
    ("Chalet Viñales", "Les Houches", "Chalet"),
    ("Chalet Refuge Michel Fagot", "Les Houches", "Refuge-style gîte"),
    ("Gîte Méandres – Tupilak", "Les Houches", "Gîte"),
    ("Gîte Mermoud", "Vallorcine", "Gîte"),
    ("Gîte Saint Louis", "Vallorcine", "Gîte"),
    ("Chalet La Loriaz", "Vallorcine", "Mountain chalet"),
]
BNB_OTHER = [
    ("B&B Chalet Les Frênes", "Les Bossons", "Views of Mont Blanc and the Aiguille du Midi"),
    ("Chambre d'hôtes Refuge Margot", "Chamonix", "Family room, very well rated"),
    ("TellaMaison", "Chamonix", "Chambres d'hôtes"),
    ("L'Ore du Bois – Maison d'hôtes", "Les Houches", "Very well rated guesthouse"),
    ("Chalet Mountain Vibes", "Les Houches", "Recently renovated, garden and sun terrace"),
    ("The Guest House", "Vallorcine", "Small guesthouse"),
]
BNB_SEARCH = [
    ("Official tourist office list", "https://en.chamonix.com/listing/98536"),
    ("Airbnb — Chamonix", "https://www.airbnb.com/s/Chamonix-Mont-Blanc--France/homes"),
    ("Booking.com — B&Bs", "https://www.booking.com/searchresults.html?ss=Chamonix-Mont-Blanc&nflt=ht_id%3D208"),
    ("Gîtes de France", "https://www.gites-de-france.com/fr/chamonix"),
    ("Chambres-hotes.fr", "https://www.chambres-hotes.fr/chambres-hotes_chamonix-mont-blanc_32548.html"),
]

# ── RESTAURANTS ─────────────────────────────────────────────────────────
# (name, where, what, hours or "")
DINE_FINE = [
    ("Albert 1er", "Le Hameau Albert 1er, 38 route du Bouchet", "Michelin-starred, family-run since 1903",
     "Dinner only, Fri–Tue 19:15–21:00 · winter season 4 Dec 2026 – 10 Apr 2027"),
    ("Le Matafan", "Hôtel Mont-Blanc, 62 allée du Majestic", "Refined but relaxed, menu changes every two weeks",
     "Daily 12:00–14:00 and 19:00–21:30"),
    ("Auberge du Bois Prin", "69 chemin de l'Hermine", "Garden-led cooking, Emmanuel Renaut's tasting menu", "Tasting menu two days a week — book"),
    ("La Maison Carrier", "Albert 1er complex", "Chic Savoyard chalet, the pike quenelles are famous", ""),
    ("L'Heliopic Akashon", "Foot of the Aiguille du Midi", "French gastronomy with Italian touches, terrace", "Dinner 19:00–22:00"),
    ("La Fruitière", "La Folie Douce Hotel", "Gourmet regional and Savoyard cuisine", "Every evening 19:00–23:00"),
    ("Le Comptoir des Alpes", "Hôtel Le Morgane", "Modern Franco-Italian", "Open every day"),
    ("L'Atmosphère", "Centre, by the river Arve", "Classic French, river-view room, good set menus", "Lunch & dinner daily, all year — book"),
    ("Le Cap Horn", "Centre", "Gault&Millau-listed restaurant", ""),
    ("La Cabane des Praz", "Les Praz (by the golf)", "Modern French and Savoyard in a wooden cabin", "Daily 12:00–23:00 · great lunch menu"),
]
DINE_SAVOY = [
    ("La Calèche", "Centre", "The classic: fondue, raclette, tartiflette", ""),
    ("Le Monchu", "Place Balmat", "Fondue and pierrade overlooking the square", ""),
    ("Malabar Princess", "Centre", "All about cheese: fondue and raclette", ""),
    ("La Boccalette", "Centre", "All-day service, popular Savoyard set menu", ""),
    ("La Tablée", "Centre", "Traditional chalet-style restaurant", ""),
    ("La Table du Refuge", "Chamonix Sud", "Simple, inventive local cooking and sharing plates", ""),
    ("Restaurant de l'Hôtel Aiguille du Midi", "Les Bossons", "Family-run, traditional; garden terrace in summer", "Lunch & dinner — book"),
    ("Le Refuge des Loups", "Les Houches, opposite the Bellevue lift", "Fondue, boudin, entrecôte", ""),
]
DINE_QUICK = {
    "Burgers & hot dogs": [
        ("Poco Loco", "Main street", "A Chamonix institution: huge burgers with crunchy bread, tiny room"),
        ("La Maison de Burgers", "Rue Paccard & Av. Ravanel le Rouge", "Bacon cheeseburger & fries, good value"),
        ("Roster", "50 m from the train station", "Order at the counter, eat in"),
        ("MBC Microbrewery", "Centre", "Burgers, wings, ribs and home-brewed beer; kitchen open late"),
        ("Bighorn Bistro", "Centre", "American bar, ribs and tenders, happy hour"),
        ("Cool Cats", "Centre", "Hot dogs: meat, veggie, vegan — outdoor seats only"),
    ],
    "Pizza & Italian": [
        ("Casa Valerio", "Centre", "Wood-fired pizza by award-winning pizzaiolos — book"),
        ("The Dainty Pizza", "Chamonix Sud", "Slow-dough pizza, eat in or takeaway"),
        ("Neapolis", "Galerie Alpina", "Pizzeria with a terrace on the Arve"),
        ("Joia by Pizzeria du Moulin", "Rue du Moulin", "Sicilian-style pizza and pasta"),
        ("Little Boxes", "Opposite the bus station", "Quick bite and drinks"),
        ("Le Stone", "Argentière", "Post-ski pizza and beer"),
        ("Pizzeria Lou Vio", "Les Houches (church)", "Takeaway pizza"),
    ],
    "Asian, Indian & takeaway": [
        ("Satsuki", "Centre", "Japanese, great lunch deals and sushi platters"),
        ("Yumidori", "Centre", "Refined sushi, eat in or takeaway"),
        ("Tanpopo", "Near the train station", "Gyoza and ramen"),
        ("Annapurna", "Centre", "Traditional curry house (two restaurants)"),
        ("Gandhi", "Les Houches, St Antoine", "Family-run Indian"),
        ("Thai to Go", "Centre", "Pad thai and green curry, fast"),
        ("ELA", "Centre", "Mediterranean takeaway: falafel, hummus"),
    ],
    "Cheap lunch & healthy": [
        ("Moo", "Centre", "Locals' favourite lunch deal with salad buffet"),
        ("Chambre Neuf", "Opposite the station", "Fixed-price lunch, lively après-ski"),
        ("Bistrot des Sports", "Centre", "Historic bistro, lunch specials"),
        ("Green Gorilla", "Centre", "Poke bowls and wraps"),
        ("Sesame", "Centre", "Veggie Mediterranean, falafel bowls"),
        ("Arctic Cafe", "Centre", "Bowls, toasts and juices"),
    ],
    "Bakeries, brunch & sweets": [
        ("L'Al'pain", "Centre", "Bread, sandwiches and cakes"),
        ("Au Mont Chou", "Centre", "Filled croissants made to order"),
        ("Pin-Pin Levain", "Chamonix Sud", "Sourdough — often sells out"),
        ("Deli 131", "Chamonix Sud", "Brunch, eggs Benedict"),
        ("Cafe Bluebird", "Opposite the Aiguille du Midi lift", "Full English and bacon rolls"),
        ("Chalet 4810", "Centre", "Stylish tea room"),
        ("Les Petits Gourmands", "Centre", "Historic tea room, outdoor tables"),
        ("Gateau & Cacao", "Centre", "Chocolates and macarons"),
    ],
}

# ── ACTIVITIES ──────────────────────────────────────────────────────────
# kids: "all" | "3+" | "5+" | "8+" | "12+" | "adults"
WINTER = [
    ("⛷️", "Skiing & snowboarding", "all",
     "Five ski areas — Brévent-Flégère (sunny, views of Mont Blanc), Grands Montets (freeride, glacier), Balme-Le Tour "
     "(gentle, great for families), Les Houches (forest runs) and the Planards/Savoy nursery slopes in town. "
     "Season 2026–27: La Flégère opened 28 Nov; Brévent and Balme from 12 Dec; new Argentière–Lognan gondola at the Grands Montets. "
     "One pass, “Chamonix Le Pass”, covers Grands Montets, Balme and Brévent-Flégère; under 5s ski free.",
     "https://en.chamonix.com/activities/winter/skiing"),
    ("🧒", "Ski school for kids", "3+",
     "ESF and private schools run Piou-Piou clubs for little ones on the Planards, Savoy, Chosalets and Vormaine nursery slopes. "
     "Book lessons early for Christmas and February holidays.", ""),
    ("🏔️", "Vallée Blanche", "adults",
     "The legendary 20 km off-piste descent from the Aiguille du Midi across the glaciers to the Mer de Glace. "
     "Only with a mountain guide, good level required. Not before 19 December this season.", ""),
    ("🥾", "Snowshoeing", "5+",
     "Marked snowshoe trails in the forests and at Vallorcine/Le Tour, or guided outings. Easy, quiet, magical.", ""),
    ("🐕", "Dog sledding", "all",
     "Mushers take families through snowy forests — kids love meeting the dogs.", "https://en.chamonix.com/dog-sledging"),
    ("⛸️", "Ice skating", "all",
     "Covered rink at the Richard Bozon centre (home of the Chamonix hockey team) with skate hire and family sessions.", ""),
    ("🎿", "Cross-country & biathlon", "5+",
     "50 km of groomed Nordic trails; the Bois du Bouchet loop is in town. Try laser-rifle biathlon.", ""),
    ("🛷", "Sledging & Luge Alpine Coaster", "3+",
     "Sledge run at the Bois du Bouchet, and the 1.3 km rail coaster at the Planards runs all year (kids 3–7 ride with an adult).", ""),
    ("🧊", "Mer de Glace ice cave", "5+",
     "Cog train to Montenvers + new gondola + ice cave carved every year. Ice cave closed until 18 Dec 2026, reopens for the winter season. "
     "Adult ~€50, child ~€42, family €154.", "https://en.chamonix.com/activities/practical-information-about-the-lifts/mer-de-glace-et-train-du-montenvers"),
    ("🏊", "Indoor pool & spa", "all",
     "Richard Bozon centre: 25 m indoor pool, kids' pool and water slide — perfect bad-weather plan.", ""),
]
SUMMER = [
    ("🥾", "Hiking", "all", "From flat riverside walks to Lac Blanc — see our hike guide below.", ""),
    ("🚣", "Rafting on the Arve", "8+",
     "8–10 km of class III glacial river between Les Praz and Les Houches. Gentler intro rafting at Passy for kids 7+. "
     "The Compagnie des Guides' white-water base is next to the tennis courts.", ""),
    ("🪂", "Tandem paragliding", "5+",
     "Take off from Planpraz (Brévent) and land in town, with Mont Blanc in front of you. No experience needed; from age 5 with some providers.", ""),
    ("🧗", "Via ferrata & climbing", "12+",
     "Les Evettes (Flégère) is an aerial balcony facing Mont Blanc — minimum height 1.50 m. Curalla at Passy suits beginners. "
     "Rent the kit in town or go with a guide.", ""),
    ("🌲", "Tree-top adventure park", "4+", "Les Gaillands, by the lake: rope courses and zip lines from age 4.", ""),
    ("💦", "Canyoning & hydrospeed", "12+", "Jump, slide and abseil in the Barberine canyon at Vallorcine, or surf the Arve on a hydrospeed board.", ""),
    ("🚵", "Mountain biking", "8+", "Trails all over the valley, e-bike rental in town; Les Houches and Vallorcine have bike-friendly lifts.", ""),
    ("🎾", "Tennis", "all", "Public courts at Tennis de Chamonix Mont-Blanc, in town next to the white-water base — book by the hour.", ""),
    ("⛳", "Golf", "8+", "18-hole Chamonix golf course at Les Praz, facing the Mont Blanc massif.", ""),
    ("🏊", "Swimming", "all", "Outdoor 50 m pool in summer at Richard Bozon, lakes at Les Gaillands (picnic) and Passy (beach, mini golf, go-karts).", ""),
    ("🏃", "Trail running & UTMB", "adults", "Chamonix is the world capital of trail running — UTMB week fills the town at the end of August.", ""),
    ("🏔️", "Climbing Mont Blanc", "adults",
     "4,808 m. Only with a certified guide, after acclimatisation and a training climb — usually a 3–6 day programme. "
     "Check conditions with the Office de Haute Montagne.", ""),
]

# ── ICONIC EXCURSIONS ───────────────────────────────────────────────────
ICONS = [
    ("Aiguille du Midi", "3,842 m", "Under 3: not allowed · under 5: not recommended",
     "The cable car climbs 2,800 m in 20 minutes, the biggest vertical rise of any cable car in the world. At the top: "
     "terraces facing Mont Blanc, “Step into the Void” (a glass box over 1,000 m of air), the Tube gallery and a 4D cinema at the base station. "
     "Allow 2–3 hours, take warm clothes and sunglasses. Adult return about €59–83 (dynamic pricing, book early).",
     "https://en.chamonix.com/activities/practical-information-about-the-lifts/aiguille-du-midi-cable-car"),
    ("Montenvers & Mer de Glace", "1,913 m", "Great for families (ice cave from ~5)",
     "The red cog-railway, running since 1908, climbs through the forest to France's largest glacier. A new gondola takes you down to the ice cave "
     "(a few stairs remain). The glacier has shrunk dramatically — signs on the way show where the ice was in past years. "
     "Includes the Glaciorium exhibition and the historic Refuge du Montenvers.",
     "https://en.chamonix.com/activities/practical-information-about-the-lifts/mer-de-glace-et-train-du-montenvers"),
    ("Panoramic Mont Blanc", "3,466 m", "Min. age 4 · not for young children",
     "Summer only (from late June): from the top of the Aiguille du Midi, little gondolas glide 5 km over the glaciers to Pointe Helbronner in Italy. "
     "About 50 minutes of pure wow. Adult return €122.",
     "https://en.chamonix.com/activities/practical-information-about-the-lifts/panoramic-mont-blanc-cable-car"),
    ("Brévent & Flégère", "2,525 m", "All ages",
     "The sunny side of the valley, straight opposite Mont Blanc. Gondola from the centre to Planpraz, cable car to the summit of Le Brévent. "
     "Paragliders take off here; La Flégère is the start of the Lac Blanc hike.", ""),
    ("Tramway du Mont-Blanc", "2,372 m", "All ages",
     "France's highest rack railway, from Saint-Gervais/Le Fayet (30 min drive) up to Bellevue and the Nid d'Aigle glacier.", ""),
    ("Skyway Monte Bianco", "3,466 m", "All ages (altitude!)",
     "The Italian side: rotating cabins from Courmayeur to Punta Helbronner. 30–35 min drive through the Mont Blanc tunnel.", ""),
]

# ── HIKES ───────────────────────────────────────────────────────────────
# (name, start, time, level, kids, text)
HIKES = [
    ("Paradis des Praz & Petit Balcon", "From town / Les Praz", "1–2 h", "Easy", "all",
     "Stream, horses, playgrounds — the perfect stroller-friendly family walk. Easy walks at Les Gaillands and the Bois du Bouchet too."),
    ("Lac Bleu from Plan de l'Aiguille", "Aiguille du Midi mid-station", "30–60 min", "Easy", "5+",
     "A short walk from the lift to a little lake with glacier views. Great taster of high mountains."),
    ("Le Chapeau & the Mer de Glace view", "Le Lavancher", "45 min each way", "Easy", "5+",
     "Short climb to a buvette and belvedere over the glacier's old tongue."),
    ("Grand Balcon Sud", "La Flégère → Planpraz", "2 h 30", "Moderate", "8+",
     "Balcony trail facing Mont Blanc the whole way. Great first day to get used to the altitude."),
    ("Grand Balcon Nord", "Plan de l'Aiguille → Montenvers", "2 h 30–3 h", "Moderate", "8+",
     "High traverse under the Aiguilles, ending above the Mer de Glace. Ride the train down."),
    ("Lac Blanc", "La Flégère lift", "1 h 30 up", "Moderate", "8+",
     "Chamonix's most famous hike: turquoise lake with Mont Blanc reflected in it, ibex around. Swimming and dogs are not allowed (nature reserve). "
     "Return via the Chéserys lakes for a longer loop (hard, ~7–8 h from Argentière)."),
    ("Aiguillette des Posettes", "Col des Montets / Le Tour", "about 5 h loop", "Moderate", "10+",
     "Panoramic ridge towards Switzerland, wildflowers in July, quieter than Lac Blanc."),
]

# ── DAY TRIPS ───────────────────────────────────────────────────────────
# (place, time by car, kids, text)
TRIPS = [
    ("Courmayeur & Skyway (Italy)", "30–35 min", "all",
     "Through the Mont Blanc tunnel (toll). Italian lunch, pedestrian centre, Skyway. Tunnel: night closures possible; long autumn closures planned again in 2027 and 2028."),
    ("Saint-Gervais & Megève", "30–40 min", "all", "Thermal baths, Tramway du Mont-Blanc, and the chic village of Megève."),
    ("Lac de Passy", "25 min", "all", "Mountain lake with beach, mini golf, go-karts and a view of Mont Blanc."),
    ("Pré-Saint-Didier thermal baths (Italy)", "40 min", "all", "Outdoor hot pools facing the mountains — magic in winter."),
    ("Emosson Dam & Vallorcine (Switzerland)", "45 min", "all", "Huge dam with turquoise lake, dinosaur footprints, exhibitions (summer)."),
    ("Martigny (Switzerland)", "50 min", "all", "Fondation Gianadda art museum and Roman ruins."),
    ("Aosta (Italy)", "1 h", "all", "Roman town, wine bars and fontina cheese."),
    ("Geneva", "1 h", "all", "The lake, the Jet d'Eau, old town, chocolate. Also reachable by train via Saint-Gervais (~2 h)."),
    ("Annecy", "1 h 15", "all", "The “Venice of the Alps”: canals, old town, castle and one of the cleanest lakes in Europe. Full day."),
    ("Yvoire & Lake Geneva", "1 h 30", "all", "Flower-filled medieval village on the lake."),
    ("Montreux", "1 h 30", "all", "Lakeside promenade and Château de Chillon."),
]

# ── HISTORY ─────────────────────────────────────────────────────────────
HISTORY = [
    ("1760", "A prize for the summit", "Geneva naturalist Horace-Bénédict de Saussure offers a reward to whoever first reaches the top of Mont Blanc."),
    ("1786", "First ascent", "On 8 August, at 6:23 pm, two men from Chamonix — doctor Michel-Gabriel Paccard and crystal hunter Jacques Balmat — reach the summit. Modern mountaineering is born."),
    ("1787", "De Saussure follows", "Guided by Balmat, Saussure climbs with a large team and takes scientific measurements at the top."),
    ("1808", "First woman", "Marie Paradis, a young woman from Chamonix, reaches the summit."),
    ("1821", "Compagnie des Guides", "The guides' company is founded — today still the oldest and largest in the world."),
    ("1838", "Henriette d'Angeville", "The second woman on top, and the first to plan and lead her own ascent."),
    ("1908", "The Montenvers train", "The red cog railway reaches the Mer de Glace and opens the glacier to everyone."),
    ("1924", "First Winter Olympics", "Chamonix hosts the very first Winter Olympic Games."),
    ("1955", "Aiguille du Midi cable car", "A feat of engineering lifts visitors to 3,842 m."),
    ("1965", "Mont Blanc tunnel", "11.6 km under the massif link Chamonix to Courmayeur in Italy."),
    ("2024", "New Mer de Glace gondola", "A new lift replaces hundreds of steps to reach the shrinking glacier."),
    ("2026", "New Mont Blanc Museum", "A new museum in Chamonix tells the story of the mountain and its people."),
]
