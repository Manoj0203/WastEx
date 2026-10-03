"""
WASTEX - Location Coordinate Registry
Author: Aravint

Provides precise geo-coordinates (lat, lng) for every major Indian
industrial district and city cluster so the matching engine works for
ANY seller location without an internet connection or API key.
"""

from typing import Optional, Tuple

# ---------------------------------------------------------------------------
# COMPREHENSIVE INDIAN DISTRICT / CITY COORDINATE REGISTRY
# Covers all major industrial belts: Tamil Nadu, Andhra Pradesh, Karnataka,
# Maharashtra, Gujarat, Rajasthan, UP, West Bengal, Odisha, Telangana.
# Format: "district / city name (lowercase)" -> (lat, lng)
# ---------------------------------------------------------------------------

COORDINATES: dict[str, Tuple[float, float]] = {
    # === TAMIL NADU ===
    "chennai": (13.0827, 80.2707),
    "madurai": (9.9252, 78.1198),
    "coimbatore": (11.0168, 76.9558),
    "trichy": (10.7905, 78.7047),
    "tiruchirappalli": (10.7905, 78.7047),
    "salem": (11.6643, 78.1460),
    "tirunelveli": (8.7139, 77.7567),
    "erode": (11.3410, 77.7172),
    "vellore": (12.9165, 79.1325),
    "thoothukudi": (8.7642, 78.1348),
    "tuticorin": (8.7642, 78.1348),
    "dindigul": (10.3624, 77.9695),
    "thanjavur": (10.7870, 79.1378),
    "tiruppur": (11.1075, 77.3398),
    "ranipet": (12.9282, 79.3337),
    "sivakasi": (9.4510, 77.7986),
    "karur": (10.9601, 78.0766),
    "namakkal": (11.2215, 78.1670),
    "hosur": (12.7409, 77.8253),
    "sriperumbudur": (12.9678, 79.9470),
    "ambattur": (13.1143, 80.1548),
    "ennore": (13.2225, 80.3234),
    "manali": (13.1688, 80.2641),
    "ponneri": (13.3419, 80.1951),
    "kancheepuram": (12.8342, 79.7042),
    "cuddalore": (11.7480, 79.7680),
    "nagapattinam": (10.7672, 79.8449),
    "villupuram": (11.9401, 79.4916),
    "puducherry": (11.9139, 79.8145),
    "pondicherry": (11.9139, 79.8145),
    "chengalpattu": (12.6921, 79.9761),
    "tiruvannamalai": (12.2253, 79.0747),
    "krishnagiri": (12.5186, 78.2137),
    "dharmapuri": (12.1277, 78.1580),
    "perambalur": (11.2340, 78.8824),
    "ariyalur": (11.1400, 79.0780),
    "mayiladuthurai": (11.1036, 79.6512),
    "ramanathapuram": (9.3762, 78.8309),
    "virudhunagar": (9.5850, 77.9624),
    "tenkasi": (8.9591, 77.3152),
    "pollachi": (10.6548, 77.0074),

    # === ANDHRA PRADESH ===
    "visakhapatnam": (17.6868, 83.2185),
    "vijayawada": (16.5062, 80.6480),
    "guntur": (16.3067, 80.4365),
    "nellore": (14.4426, 79.9865),
    "kurnool": (15.8281, 78.0373),
    "rajahmundry": (16.9891, 81.7840),
    "kakinada": (16.9891, 82.2475),
    "tirupati": (13.6288, 79.4192),
    "anantapur": (14.6819, 77.6006),
    "kadapa": (14.4753, 78.8242),
    "vizianagaram": (18.1067, 83.3956),
    "eluru": (16.7107, 81.0952),
    "ongole": (15.5057, 80.0499),
    "nandyal": (15.4786, 78.4836),
    "srikakulam": (18.2949, 83.8938),

    # === TELANGANA ===
    "hyderabad": (17.3850, 78.4867),
    "warangal": (17.9784, 79.5941),
    "nizamabad": (18.6725, 78.0942),
    "karimnagar": (18.4386, 79.1288),
    "khammam": (17.2473, 80.1514),
    "mahbubnagar": (16.7488, 78.0000),
    "adilabad": (19.6647, 78.5283),
    "nalgonda": (17.0528, 79.2676),
    "medak": (17.9994, 78.2602),
    "sangareddy": (17.6235, 78.0879),
    "zaheerabad": (17.6815, 77.6088),

    # === KARNATAKA ===
    "bangalore": (12.9716, 77.5946),
    "bengaluru": (12.9716, 77.5946),
    "mysore": (12.2958, 76.6394),
    "mysuru": (12.2958, 76.6394),
    "hubli": (15.3647, 75.1240),
    "dharwad": (15.4589, 75.0078),
    "mangalore": (12.9141, 74.8560),
    "belgaum": (15.8497, 74.4977),
    "belagavi": (15.8497, 74.4977),
    "davanagere": (14.4644, 75.9218),
    "bellary": (15.1394, 76.9214),
    "ballari": (15.1394, 76.9214),
    "gulbarga": (17.3297, 76.8343),
    "kalaburagi": (17.3297, 76.8343),
    "shimoga": (13.9299, 75.5681),
    "shivamogga": (13.9299, 75.5681),
    "tumkur": (13.3379, 77.1173),
    "hassan": (13.0033, 76.1004),
    "mandya": (12.5218, 76.8951),
    "udupi": (13.3409, 74.7421),
    "bidar": (17.9104, 77.5199),
    "raichur": (16.2120, 77.3439),
    "koppal": (15.3502, 76.1537),
    "chitradurga": (14.2251, 76.3981),
    "tumakuru": (13.3379, 77.1173),
    "peenya": (13.0297, 77.5155),
    "bommasandra": (12.8108, 77.6897),
    "doddaballapura": (13.2955, 77.5378),
    "bidadi": (12.8072, 77.3862),
    "malur": (13.0024, 77.9380),
    "chikkaballapur": (13.4355, 77.7315),
    "kolar": (13.1361, 78.1333),

    # === MAHARASHTRA ===
    "mumbai": (19.0760, 72.8777),
    "pune": (18.5204, 73.8567),
    "nagpur": (21.1458, 79.0882),
    "nashik": (19.9975, 73.7898),
    "aurangabad": (19.8762, 75.3433),
    "solapur": (17.6851, 75.9064),
    "kolhapur": (16.7050, 74.2433),
    "thane": (19.2183, 72.9781),
    "navi mumbai": (19.0330, 73.0297),
    "amravati": (20.9320, 77.7523),
    "akola": (20.7096, 77.0029),
    "jalgaon": (21.0077, 75.5626),
    "latur": (18.4088, 76.5604),
    "palghar": (19.6967, 72.7697),
    "raigad": (18.5158, 73.1648),
    "satara": (17.6805, 74.0183),
    "ahmednagar": (19.0952, 74.7495),
    "sangli": (16.8524, 74.5815),
    "chandrapur": (19.9615, 79.2961),
    "dhule": (20.9042, 74.7749),
    "bhandara": (21.1667, 79.6500),
    "gondia": (21.4628, 80.1961),
    "wardha": (20.7453, 78.6022),
    "hingna": (21.0861, 78.8955),
    "butibori": (21.0226, 79.0988),
    "taloja": (19.0527, 73.0860),
    "chakan": (18.7601, 73.8600),
    "ambad": (19.9900, 75.3500),
    "sinnar": (19.8480, 73.9986),
    "shirwal": (17.9645, 73.9806),

    # === GUJARAT ===
    "ahmedabad": (23.0225, 72.5714),
    "surat": (21.1702, 72.8311),
    "vadodara": (22.3072, 73.1812),
    "rajkot": (22.3039, 70.8022),
    "bhavnagar": (21.7645, 72.1519),
    "jamnagar": (22.4707, 70.0577),
    "junagadh": (21.5222, 70.4579),
    "gandhinagar": (23.2156, 72.6369),
    "anand": (22.5645, 72.9289),
    "bharuch": (21.7051, 72.9959),
    "vapi": (20.3718, 72.9056),
    "valsad": (20.5992, 72.9342),
    "morbi": (22.8171, 70.8375),
    "surendranagar": (22.7275, 71.6503),
    "mehsana": (23.5880, 72.3693),
    "navsari": (20.9467, 72.9520),
    "sanand": (22.9832, 72.3797),
    "mundra": (22.8380, 69.7238),
    "dahej": (21.7220, 72.5310),

    # === RAJASTHAN ===
    "jaipur": (26.9124, 75.7873),
    "jodhpur": (26.2389, 73.0243),
    "udaipur": (24.5854, 73.7125),
    "kota": (25.2138, 75.8648),
    "ajmer": (26.4499, 74.6399),
    "bikaner": (28.0229, 73.3119),
    "alwar": (27.5530, 76.6346),
    "bhilwara": (25.3407, 74.6313),
    "pali": (25.7711, 73.3234),
    "sikar": (27.6094, 75.1399),
    "sri ganganagar": (29.9219, 73.8772),
    "neemrana": (27.9825, 76.3900),
    "bhiwadi": (28.2046, 76.8500),

    # === UTTAR PRADESH ===
    "lucknow": (26.8467, 80.9462),
    "kanpur": (26.4499, 80.3319),
    "agra": (27.1767, 78.0081),
    "varanasi": (25.3176, 82.9739),
    "allahabad": (25.4358, 81.8463),
    "prayagraj": (25.4358, 81.8463),
    "meerut": (28.9845, 77.7064),
    "ghaziabad": (28.6692, 77.4538),
    "noida": (28.5355, 77.3910),
    "mathura": (27.4924, 77.6737),
    "moradabad": (28.8386, 78.7733),
    "aligarh": (27.8974, 78.0880),
    "bareilly": (28.3670, 79.4304),
    "saharanpur": (29.9640, 77.5460),
    "gorakhpur": (26.7606, 83.3732),

    # === WEST BENGAL ===
    "kolkata": (22.5726, 88.3639),
    "howrah": (22.5958, 88.2636),
    "durgapur": (23.5204, 87.3119),
    "asansol": (23.6850, 86.9800),
    "siliguri": (26.7271, 88.3953),
    "haldia": (22.0667, 88.0600),
    "kalyani": (22.9750, 88.4344),
    "bardhaman": (23.2527, 87.8615),

    # === ODISHA ===
    "bhubaneswar": (20.2961, 85.8245),
    "cuttack": (20.4625, 85.8828),
    "rourkela": (22.2604, 84.8536),
    "berhampur": (19.3150, 84.7941),
    "sambalpur": (21.4669, 83.9758),
    "jharsuguda": (21.8578, 84.0062),
    "angul": (20.8437, 85.1013),
    "paradip": (20.3167, 86.6167),
    "kalinganagar": (21.0500, 86.2000),

    # === JHARKHAND ===
    "ranchi": (23.3441, 85.3096),
    "jamshedpur": (22.8046, 86.2029),
    "dhanbad": (23.7957, 86.4304),
    "bokaro": (23.6693, 86.1511),

    # === MADHYA PRADESH ===
    "indore": (22.7196, 75.8577),
    "bhopal": (23.2599, 77.4126),
    "jabalpur": (23.1815, 79.9864),
    "gwalior": (26.2183, 78.1828),
    "ujjain": (23.1793, 75.7849),
    "rewa": (24.5362, 81.3032),
    "sagar": (23.8388, 78.7378),
    "pithampur": (22.6112, 75.6932),
    "mandideep": (23.1130, 77.5499),
    "dewas": (22.9676, 76.0534),

    # === PUNJAB & HARYANA ===
    "ludhiana": (30.9010, 75.8573),
    "amritsar": (31.6340, 74.8723),
    "jalandhar": (31.3260, 75.5762),
    "patiala": (30.3398, 76.3869),
    "bathinda": (30.2110, 74.9455),
    "gurugram": (28.4595, 77.0266),
    "gurgaon": (28.4595, 77.0266),
    "faridabad": (28.4089, 77.3178),
    "ambala": (30.3752, 76.7821),
    "panipat": (29.3909, 76.9635),
    "sonipat": (28.9931, 77.0151),
    "rohtak": (28.8955, 76.6066),
    "hisar": (29.1492, 75.7217),
    "karnal": (29.6857, 76.9905),
    "rewari": (28.1835, 76.6178),
    "bawal": (28.0635, 76.5779),
    "manesar": (28.3588, 76.9323),

    # === HIMACHAL PRADESH ===
    "shimla": (31.1048, 77.1734),
    "baddi": (30.9570, 76.7897),
    "solan": (30.9045, 77.0967),
    "dharamshala": (32.2190, 76.3234),

    # === UTTARAKHAND ===
    "dehradun": (30.3165, 78.0322),
    "haridwar": (29.9457, 78.1642),
    "roorkee": (29.8543, 77.8880),
    "rudrapur": (28.9784, 79.3998),
    "pantnagar": (29.0050, 79.4950),
    "sitarganj": (28.9330, 79.7009),

    # === BIHAR ===
    "patna": (25.5941, 85.1376),
    "gaya": (24.7914, 84.9994),
    "bhagalpur": (25.2425, 86.9842),
    "muzaffarpur": (26.1197, 85.3910),
    "hajipur": (25.6858, 85.2082),

    # === CHHATTISGARH ===
    "raipur": (21.2514, 81.6296),
    "bhilai": (21.1938, 81.3509),
    "bilaspur": (22.0797, 82.1409),
    "korba": (22.3595, 82.7501),
    "rajnandgaon": (21.0973, 81.0282),

    # === GOA ===
    "panaji": (15.4909, 73.8278),
    "vasco da gama": (15.3982, 73.8114),
    "margao": (15.2832, 73.9862),
    "ponda": (15.4005, 74.0055),
    "verna": (15.3672, 73.9389),

    # === NORTHEAST ===
    "guwahati": (26.1445, 91.7362),
    "dimapur": (25.9021, 93.7290),
    "imphal": (24.8170, 93.9368),
    "shillong": (25.5788, 91.8933),
    "agartala": (23.8315, 91.2868),
    "aizawl": (23.7307, 92.7173),

    # === KERALA ===
    "kochi": (9.9312, 76.2673),
    "thiruvananthapuram": (8.5241, 76.9366),
    "kozhikode": (11.2588, 75.7804),
    "thrissur": (10.5276, 76.2144),
    "kollam": (8.8932, 76.6141),
    "kannur": (11.8745, 75.3704),
    "malappuram": (11.0510, 76.0711),
    "alappuzha": (9.4981, 76.3388),
    "kottayam": (9.5916, 76.5222),
    "palakkad": (10.7867, 76.6548),
    "kasaragod": (12.4996, 74.9869),
    "pathanamthitta": (9.2648, 76.7870),
    "idukki": (9.9189, 77.1025),

    # === DELHI / NCR ===
    "delhi": (28.7041, 77.1025),
    "new delhi": (28.6139, 77.2090),

    # === JAMMU & KASHMIR ===
    "jammu": (32.7266, 74.8570),
    "srinagar": (34.0837, 74.7973),
    "kathua": (32.3702, 75.5108),
    "samba": (32.5579, 75.1170),

    # === ANDAMAN & NICOBAR ===
    "port blair": (11.6234, 92.7265),
}

_ALIAS_MAP: dict[str, str] = {
    "trichirappalli": "tiruchirappalli",
    "trichirapalli": "tiruchirappalli",
    "trivandrum": "thiruvananthapuram",
    "blr": "bengaluru",
    "mum": "mumbai",
    "del": "delhi",
    "chn": "chennai",
    "bang": "bengaluru",
    "dilli": "delhi",
    "bombay": "mumbai",
    "calcutta": "kolkata",
    "madras": "chennai",
}


def get_coordinates(location: str) -> Optional[Tuple[float, float]]:
    """
    Returns (latitude, longitude) for any Indian city or district.
    Case-insensitive. Handles common aliases and compound names.
    Returns None if location is not found.
    """
    loc = location.strip().lower()
    # direct lookup
    if loc in COORDINATES:
        return COORDINATES[loc]
    # alias lookup
    if loc in _ALIAS_MAP:
        return COORDINATES[_ALIAS_MAP[loc]]
    # partial match: "madurai, tamil nadu" -> "madurai"
    for key in COORDINATES:
        if key in loc or loc.startswith(key):
            return COORDINATES[key]
    return None


def list_all_locations() -> list[str]:
    """Returns a sorted list of all supported location names."""
    return sorted(COORDINATES.keys())
