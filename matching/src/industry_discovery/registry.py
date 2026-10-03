"""
WASTEX - Built-in Industry Registry
Author: Aravint

This registry contains real Indian industries organized by the type of
recovered resource they consume.  It is used when the live database has
no registered buyers for a given resource, ensuring the demo always
produces live, meaningful matches regardless of DB population.

Each entry contains exactly the fields needed by the evaluator and
ranker, mirroring the BuyerInput database model schema.
"""

from typing import Any

# ---------------------------------------------------------------------------
# INDUSTRY REGISTRY
# Key: recovered_resource (lowercase, normalised)
# Value: list of potential buyer industry profiles
# ---------------------------------------------------------------------------

INDUSTRY_REGISTRY: dict[str, list[dict[str, Any]]] = {
    # ♻️ E-WASTE & ELECTRONICS RECYCLING
    "e-waste scrap": [
        {
            "id": "IND-EW-001", "company_name": "TES-AMM India Pvt. Ltd.",
            "industry": "E-Waste Dismantling & Precious Metals", "location_district": "Kanchipuram",
            "location_state": "Tamil Nadu", "monthly_capacity": 50000.0,
            "buying_price_per_ton": 140000.0, "sustainability_rating": 4.8,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Radioactive material",
            "accepted_resources": ["E-Waste Scrap", "Printed Circuit Boards", "Electronic Waste"]
        },
        {
            "id": "IND-EW-002", "company_name": "Attero Recycling Pvt. Ltd.",
            "industry": "Electronic Waste Processing", "location_district": "Bangalore",
            "location_state": "Karnataka", "monthly_capacity": 100000.0,
            "buying_price_per_ton": 135000.0, "sustainability_rating": 4.6,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Heavy chemical contamination",
            "accepted_resources": ["E-Waste Scrap", "Printed Circuit Boards", "Li-ion Battery Scrap"]
        },
        {
            "id": "IND-EW-003", "company_name": "E-Parisaraa Eco-Recycling",
            "industry": "E-Waste Precious Metal Extraction", "location_district": "Chennai",
            "location_state": "Tamil Nadu", "monthly_capacity": 40000.0,
            "buying_price_per_ton": 150000.0, "sustainability_rating": 4.7,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Hazardous bio-waste",
            "accepted_resources": ["E-Waste Scrap", "Printed Circuit Boards", "Copper/Gold Bullion"]
        }
    ],

    # ♻️ METAL SCRAP & SMELTING
    "metal scrap": [
        {
            "id": "IND-MS-001", "company_name": "Tata Steel Recycling",
            "industry": "Ferrous Metal Smelting & Recycling", "location_district": "Chennai",
            "location_state": "Tamil Nadu", "monthly_capacity": 500000.0,
            "buying_price_per_ton": 45000.0, "sustainability_rating": 4.5,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Non-metallic debris > 10%",
            "accepted_resources": ["Metal Scrap", "Steel Melt", "Iron Briquettes"]
        },
        {
            "id": "IND-MS-002", "company_name": "Hindalco Industries Ltd.",
            "industry": "Aluminum & Non-Ferrous Recycling", "location_district": "Renukoot",
            "location_state": "Uttar Pradesh", "monthly_capacity": 300000.0,
            "buying_price_per_ton": 160000.0, "sustainability_rating": 4.4,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Oil contamination > 5%",
            "accepted_resources": ["Metal Scrap", "Aluminum Swarf", "Aluminum Ingots"]
        },
        {
            "id": "IND-MS-003", "company_name": "Jindal Steel & Power",
            "industry": "Steel Melting & Rolling Mill", "location_district": "Bellary",
            "location_state": "Karnataka", "monthly_capacity": 400000.0,
            "buying_price_per_ton": 48000.0, "sustainability_rating": 4.3,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Explosive residue",
            "accepted_resources": ["Metal Scrap", "Steel Scrap", "Cast Iron Shavings"]
        }
    ],


    # ── BIOMASS / WOOD DERIVATIVES ──────────────────────────────────────────
    "biomass pellets": [
        {
            "id": "IND-BP-001", "company_name": "Sakthi Power Corporation Ltd.",
            "industry": "Thermal Power Generation", "location_district": "Erode",
            "location_state": "Tamil Nadu", "monthly_capacity": 50000.0,
            "buying_price_per_ton": 110.0, "sustainability_rating": 4.2,
            "max_distance_km": 200.0, "strict_reject_criteria": "Moisture >12%",
            "accepted_resources": ["Biomass Pellets", "Agro Residue Pellets"],
        },
        {
            "id": "IND-BP-002", "company_name": "Orient Paper & Industries",
            "industry": "Pulp & Paper / Boiler Fuel", "location_district": "Rajahmundry",
            "location_state": "Andhra Pradesh", "monthly_capacity": 80000.0,
            "buying_price_per_ton": 115.0, "sustainability_rating": 3.8,
            "max_distance_km": 300.0, "strict_reject_criteria": "Moisture >15%; Ash >10%",
            "accepted_resources": ["Biomass Pellets", "Boiler Fuel"],
        },
        {
            "id": "IND-BP-003", "company_name": "Arkaya Energy Pvt. Ltd.",
            "industry": "Biomass Power Plant", "location_district": "Coimbatore",
            "location_state": "Tamil Nadu", "monthly_capacity": 30000.0,
            "buying_price_per_ton": 125.0, "sustainability_rating": 4.7,
            "max_distance_km": 150.0, "strict_reject_criteria": "Halogenated fire retardants",
            "accepted_resources": ["Biomass Pellets", "Wood Chips"],
        },
        {
            "id": "IND-BP-004", "company_name": "Chettinad Cement Corporation",
            "industry": "Cement Manufacturing / Kiln Fuel", "location_district": "Karur",
            "location_state": "Tamil Nadu", "monthly_capacity": 200000.0,
            "buying_price_per_ton": 105.0, "sustainability_rating": 3.5,
            "max_distance_km": 400.0, "strict_reject_criteria": "Heavy metals",
            "accepted_resources": ["Biomass Pellets", "Waste Derived Fuel", "Boiler Fuel"],
        },
        {
            "id": "IND-BP-005", "company_name": "KCP Ltd. Sugar Division",
            "industry": "Sugar Plant / Boiler Fuel", "location_district": "Vijayawada",
            "location_state": "Andhra Pradesh", "monthly_capacity": 40000.0,
            "buying_price_per_ton": 108.0, "sustainability_rating": 3.9,
            "max_distance_km": 250.0, "strict_reject_criteria": "Moisture >18%",
            "accepted_resources": ["Biomass Pellets", "Bagasse Pellets"],
        },
        {
            "id": "IND-BP-006", "company_name": "TNPL - Tamil Nadu Newsprint",
            "industry": "Paper & Board Manufacturing", "location_district": "Kagithapuram",
            "location_state": "Tamil Nadu", "monthly_capacity": 100000.0,
            "buying_price_per_ton": 118.0, "sustainability_rating": 4.1,
            "max_distance_km": 300.0, "strict_reject_criteria": "CCA treated wood",
            "accepted_resources": ["Biomass Pellets", "Wood Chips", "Pulp Fiber"],
        },
        {
            "id": "IND-BP-007", "company_name": "Green Energy India Ltd.",
            "industry": "Biomass Gasification Plant", "location_district": "Salem",
            "location_state": "Tamil Nadu", "monthly_capacity": 25000.0,
            "buying_price_per_ton": 130.0, "sustainability_rating": 4.9,
            "max_distance_km": 120.0, "strict_reject_criteria": "Toxic glues; Halogenated materials",
            "accepted_resources": ["Biomass Pellets", "Wood Chaff", "Agro Residue"],
        },
        {
            "id": "IND-BP-008", "company_name": "Madurai Textiles Processing Unit",
            "industry": "Textile Dyeing / Industrial Boiler", "location_district": "Madurai",
            "location_state": "Tamil Nadu", "monthly_capacity": 15000.0,
            "buying_price_per_ton": 100.0, "sustainability_rating": 3.3,
            "max_distance_km": 80.0, "strict_reject_criteria": "Moisture >20%",
            "accepted_resources": ["Biomass Pellets", "Boiler Fuel"],
        },
    ],

    # ── ACTIVATED CARBON ────────────────────────────────────────────────────
    "activated carbon": [
        {
            "id": "IND-AC-001", "company_name": "Jacobi Carbons India Pvt. Ltd.",
            "industry": "Water Treatment / Filtration", "location_district": "Chennai",
            "location_state": "Tamil Nadu", "monthly_capacity": 5000.0,
            "buying_price_per_ton": 750.0, "sustainability_rating": 4.5,
            "max_distance_km": 500.0, "strict_reject_criteria": "Heavy metals; Low iodine value",
            "accepted_resources": ["Activated Carbon"],
        },
        {
            "id": "IND-AC-002", "company_name": "Haycarb India Ltd.",
            "industry": "Air & Water Purification", "location_district": "Mysore",
            "location_state": "Karnataka", "monthly_capacity": 3000.0,
            "buying_price_per_ton": 780.0, "sustainability_rating": 4.8,
            "max_distance_km": 600.0, "strict_reject_criteria": "Moisture >5%",
            "accepted_resources": ["Activated Carbon", "Coconut Shell Carbon"],
        },
        {
            "id": "IND-AC-003", "company_name": "Pharma Grade Chemicals Ltd.",
            "industry": "Pharmaceutical / API Manufacturing", "location_district": "Hyderabad",
            "location_state": "Telangana", "monthly_capacity": 1000.0,
            "buying_price_per_ton": 820.0, "sustainability_rating": 4.3,
            "max_distance_km": 800.0, "strict_reject_criteria": "Non-pharmaceutical grade",
            "accepted_resources": ["Activated Carbon"],
        },
    ],

    # ── RECYCLED HDPE / PLASTIC PELLETS ─────────────────────────────────────
    "recycled hdpe pellets": [
        {
            "id": "IND-PE-001", "company_name": "Supreme Industries Ltd.",
            "industry": "Plastic Pipe Manufacturing", "location_district": "Hosur",
            "location_state": "Tamil Nadu", "monthly_capacity": 200000.0,
            "buying_price_per_ton": 65000.0, "sustainability_rating": 3.7,
            "max_distance_km": 300.0, "strict_reject_criteria": "Contamination >2%",
            "accepted_resources": ["Recycled HDPE Pellets", "Regrind HDPE"],
        },
        {
            "id": "IND-PE-002", "company_name": "LLDPE Packaging Solutions",
            "industry": "Packaging & Films", "location_district": "Pune",
            "location_state": "Maharashtra", "monthly_capacity": 100000.0,
            "buying_price_per_ton": 62000.0, "sustainability_rating": 3.5,
            "max_distance_km": 500.0, "strict_reject_criteria": "Food grade required",
            "accepted_resources": ["Recycled HDPE Pellets"],
        },
        {
            "id": "IND-PE-003", "company_name": "Nilkamal Ltd.",
            "industry": "Plastic Furniture / Moulding", "location_district": "Surat",
            "location_state": "Gujarat", "monthly_capacity": 300000.0,
            "buying_price_per_ton": 63000.0, "sustainability_rating": 3.9,
            "max_distance_km": 1000.0, "strict_reject_criteria": "Mixed plastic only",
            "accepted_resources": ["Recycled HDPE Pellets", "PP Pellets"],
        },
    ],

    # ── COMMERCIAL COMPOST ───────────────────────────────────────────────────
    "commercial compost": [
        {
            "id": "IND-CC-001", "company_name": "Coromandel International",
            "industry": "Fertilizer Distribution", "location_district": "Secunderabad",
            "location_state": "Telangana", "monthly_capacity": 500000.0,
            "buying_price_per_ton": 38.0, "sustainability_rating": 4.0,
            "max_distance_km": 500.0, "strict_reject_criteria": "Heavy metal contamination",
            "accepted_resources": ["Commercial Compost", "Organic Compost"],
        },
        {
            "id": "IND-CC-002", "company_name": "Krishi Rasayan Agro Pvt. Ltd.",
            "industry": "Agriculture / Soil Amendment", "location_district": "Madurai",
            "location_state": "Tamil Nadu", "monthly_capacity": 100000.0,
            "buying_price_per_ton": 42.0, "sustainability_rating": 4.3,
            "max_distance_km": 200.0, "strict_reject_criteria": "pH <5 or >9",
            "accepted_resources": ["Commercial Compost"],
        },
    ],

    # ── ANIMAL FEED / PROTEIN MEAL ───────────────────────────────────────────
    "animal feed": [
        {
            "id": "IND-AF-001", "company_name": "Suguna Foods Pvt. Ltd.",
            "industry": "Poultry & Animal Feed", "location_district": "Coimbatore",
            "location_state": "Tamil Nadu", "monthly_capacity": 200000.0,
            "buying_price_per_ton": 145.0, "sustainability_rating": 3.8,
            "max_distance_km": 300.0, "strict_reject_criteria": ">48h old; Mycotoxin contamination",
            "accepted_resources": ["Animal Feed", "Spent Grain Feed"],
        },
        {
            "id": "IND-AF-002", "company_name": "Hatsun Agro Product Ltd.",
            "industry": "Dairy / Animal Nutrition", "location_district": "Chennai",
            "location_state": "Tamil Nadu", "monthly_capacity": 50000.0,
            "buying_price_per_ton": 150.0, "sustainability_rating": 4.1,
            "max_distance_km": 400.0, "strict_reject_criteria": "Spoilage; Aflatoxin",
            "accepted_resources": ["Animal Feed", "Protein Meal"],
        },
    ],

    # ── BIO-ETHANOL ──────────────────────────────────────────────────────────
    "bio-ethanol": [
        {
            "id": "IND-ET-001", "company_name": "EID Parry Sugar Mills Ltd.",
            "industry": "Sugar / Ethanol Blending", "location_district": "Nellikuppam",
            "location_state": "Tamil Nadu", "monthly_capacity": 2000000.0,
            "buying_price_per_ton": 285.0, "sustainability_rating": 4.2,
            "max_distance_km": 400.0, "strict_reject_criteria": "Methanol contamination",
            "accepted_resources": ["Bio-ethanol", "Fermentation Ethanol"],
        },
        {
            "id": "IND-ET-002", "company_name": "Bharat Petroleum Corporation",
            "industry": "Petroleum Refining / Fuel Blending", "location_district": "Mumbai",
            "location_state": "Maharashtra", "monthly_capacity": 5000000.0,
            "buying_price_per_ton": 295.0, "sustainability_rating": 3.6,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Purity <99%",
            "accepted_resources": ["Bio-ethanol"],
        },
    ],

    # ── BAMBOO CHARCOAL ──────────────────────────────────────────────────────
    "bamboo charcoal": [
        {
            "id": "IND-BC-001", "company_name": "Nature's Essence Cosmetics",
            "industry": "Personal Care / Cosmetics", "location_district": "Bangalore",
            "location_state": "Karnataka", "monthly_capacity": 2000.0,
            "buying_price_per_ton": 285.0, "sustainability_rating": 4.9,
            "max_distance_km": 800.0, "strict_reject_criteria": "Heavy metals; Moisture >5%",
            "accepted_resources": ["Bamboo Charcoal"],
        },
        {
            "id": "IND-BC-002", "company_name": "Agni Energy Solutions",
            "industry": "BBQ / Industrial Charcoal Distributor", "location_district": "Pune",
            "location_state": "Maharashtra", "monthly_capacity": 10000.0,
            "buying_price_per_ton": 270.0, "sustainability_rating": 3.8,
            "max_distance_km": 1000.0, "strict_reject_criteria": "Ash content >5%",
            "accepted_resources": ["Bamboo Charcoal", "Wood Charcoal"],
        },
    ],

    # ── PROTEIN POWDER / WHEY ────────────────────────────────────────────────
    "protein powder": [
        {
            "id": "IND-PP-001", "company_name": "Amul Dairy (GCMMF)",
            "industry": "Dairy / Nutritional Products", "location_district": "Anand",
            "location_state": "Gujarat", "monthly_capacity": 50000.0,
            "buying_price_per_ton": 1150.0, "sustainability_rating": 4.5,
            "max_distance_km": 1000.0, "strict_reject_criteria": "Spoilage; Lactose contamination",
            "accepted_resources": ["Protein Powder", "Whey Protein Concentrate"],
        },
    ],

    # ── LANDSCAPE MULCH ──────────────────────────────────────────────────────
    "landscape mulch": [
        {
            "id": "IND-LM-001", "company_name": "GreenScapes Landscaping Co.",
            "industry": "Landscaping / Horticulture", "location_district": "Bangalore",
            "location_state": "Karnataka", "monthly_capacity": 20000.0,
            "buying_price_per_ton": 47.0, "sustainability_rating": 4.4,
            "max_distance_km": 150.0, "strict_reject_criteria": "Pesticide contamination",
            "accepted_resources": ["Landscape Mulch", "Wood Bark"],
        },
        {
            "id": "IND-LM-002", "company_name": "CPWD - Central PWD",
            "industry": "Government Horticulture / Highway Planting", "location_district": "Delhi",
            "location_state": "Delhi", "monthly_capacity": 100000.0,
            "buying_price_per_ton": 44.0, "sustainability_rating": 3.7,
            "max_distance_km": 200.0, "strict_reject_criteria": "Pesticide contamination",
            "accepted_resources": ["Landscape Mulch"],
        },
    ],

    # ── PULP & PAPER FIBER ───────────────────────────────────────────────────
    "pulp & paper fiber": [
        {
            "id": "IND-PF-001", "company_name": "JK Paper Ltd.",
            "industry": "Paper Manufacturing", "location_district": "Rayagada",
            "location_state": "Odisha", "monthly_capacity": 400000.0,
            "buying_price_per_ton": 96.0, "sustainability_rating": 3.9,
            "max_distance_km": 1000.0, "strict_reject_criteria": "High rot/decay; Contamination",
            "accepted_resources": ["Pulp & Paper Fiber", "Wood Chips"],
        },
    ],

    # ── PARTICLEBOARD ────────────────────────────────────────────────────────
    "particleboard": [
        {
            "id": "IND-PB-001", "company_name": "Greenply Industries Ltd.",
            "industry": "Wood Panel Manufacturing", "location_district": "Kolkata",
            "location_state": "West Bengal", "monthly_capacity": 50000.0,
            "buying_price_per_ton": 76.0, "sustainability_rating": 3.6,
            "max_distance_km": 800.0, "strict_reject_criteria": "CCA treatment; Waterlogged",
            "accepted_resources": ["Particleboard", "Wood Chips"],
        },
    ],

    # ── SILICA / ASH ADDITIVE ────────────────────────────────────────────────
    "silica / ash additive": [
        {
            "id": "IND-SA-001", "company_name": "Ultratech Cement Ltd.",
            "industry": "Cement / Concrete Additive", "location_district": "Gulbarga",
            "location_state": "Karnataka", "monthly_capacity": 1000000.0,
            "buying_price_per_ton": 140.0, "sustainability_rating": 3.8,
            "max_distance_km": 1500.0, "strict_reject_criteria": "Pesticide contamination",
            "accepted_resources": ["Silica / Ash Additive", "Rice Husk Ash", "Fly Ash"],
        },
    ],

    # ── PLA BIOPLASTIC ───────────────────────────────────────────────────────
    "pla bioplastic": [
        {
            "id": "IND-PL-001", "company_name": "Ecogreen Bioplastics Pvt. Ltd.",
            "industry": "Eco-packaging Manufacturing", "location_district": "Bangalore",
            "location_state": "Karnataka", "monthly_capacity": 5000.0,
            "buying_price_per_ton": 880.0, "sustainability_rating": 5.0,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Spoilage; Starch purity <90%",
            "accepted_resources": ["PLA Bioplastic", "Starch Biopolymer"],
        },
    ],

    # ── ECO-FRIENDLY PACKAGING ───────────────────────────────────────────────
    "eco-friendly packaging": [
        {
            "id": "IND-EP-001", "company_name": "Huhtamaki India Ltd.",
            "industry": "Fiber-based Packaging", "location_district": "Thane",
            "location_state": "Maharashtra", "monthly_capacity": 50000.0,
            "buying_price_per_ton": 240.0, "sustainability_rating": 4.6,
            "max_distance_km": 500.0, "strict_reject_criteria": "Fermented/Rotten raw material",
            "accepted_resources": ["Eco-friendly Packaging", "Sugarcane Fiber Board"],
        },
    ],

    # ── MARINE COLLAGEN ──────────────────────────────────────────────────────
    "marine collagen": [
        {
            "id": "IND-MC-001", "company_name": "Sami Labs Limited",
            "industry": "Nutraceuticals / Health Supplements", "location_district": "Bangalore",
            "location_state": "Karnataka", "monthly_capacity": 500.0,
            "buying_price_per_ton": 1900.0, "sustainability_rating": 4.8,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Putrefaction; Heavy metals",
            "accepted_resources": ["Marine Collagen", "Fish Collagen Hydrolysate"],
        },
    ],

    # ── BOILER FUEL ──────────────────────────────────────────────────────────
    "boiler fuel": [
        {
            "id": "IND-BF-001", "company_name": "Loyal Textile Mills Ltd.",
            "industry": "Textile Processing / Steam Boiler", "location_district": "Coimbatore",
            "location_state": "Tamil Nadu", "monthly_capacity": 30000.0,
            "buying_price_per_ton": 38.0, "sustainability_rating": 3.2,
            "max_distance_km": 100.0, "strict_reject_criteria": "Halogenated fire retardants",
            "accepted_resources": ["Boiler Fuel", "Biomass Pellets", "MDF Trim"],
        },
    ],

    # ── CALCIUM SUPPLEMENT ───────────────────────────────────────────────────
    "calcium supplement": [
        {
            "id": "IND-CS-001", "company_name": "Vinayak Ingredients India Pvt. Ltd.",
            "industry": "Food / Pharmaceutical Additives", "location_district": "Ahmedabad",
            "location_state": "Gujarat", "monthly_capacity": 5000.0,
            "buying_price_per_ton": 143.0, "sustainability_rating": 4.2,
            "max_distance_km": 1500.0, "strict_reject_criteria": "Egg white residue; Salmonella",
            "accepted_resources": ["Calcium Supplement", "Calcium Carbonate"],
        },
    ],

    # ── ABRASIVE BLASTING MEDIA ──────────────────────────────────────────────
    "abrasive blasting media": [
        {
            "id": "IND-ABM-001", "company_name": "Keltrol Enterprises",
            "industry": "Surface Finishing / Blasting", "location_district": "Faridabad",
            "location_state": "Haryana", "monthly_capacity": 20000.0,
            "buying_price_per_ton": 190.0, "sustainability_rating": 3.5,
            "max_distance_km": 1000.0, "strict_reject_criteria": "High oil content; Oversized particles",
            "accepted_resources": ["Abrasive Blasting Media", "Nut Shell Grit"],
        },
    ],

    # ── BONE MEAL FERTILIZER ─────────────────────────────────────────────────
    "bone meal fertilizer": [
        {
            "id": "IND-BMF-001", "company_name": "IFFCO - Indian Farmers Fertiliser",
            "industry": "Fertilizer Manufacturing", "location_district": "Kandla",
            "location_state": "Gujarat", "monthly_capacity": 1000000.0,
            "buying_price_per_ton": 115.0, "sustainability_rating": 4.0,
            "max_distance_km": 2000.0, "strict_reject_criteria": "Prion risk material; BSE risk",
            "accepted_resources": ["Bone Meal Fertilizer", "Phosphate Supplement"],
        },
    ],

    # ── BIOPLASTICS ADDITIVE ─────────────────────────────────────────────────
    "bioplastics additive": [
        {
            "id": "IND-BA-001", "company_name": "Kaneka Biodegradable Polymer India",
            "industry": "Biopolymer Manufacturing", "location_district": "Pune",
            "location_state": "Maharashtra", "monthly_capacity": 2000.0,
            "buying_price_per_ton": 480.0, "sustainability_rating": 4.9,
            "max_distance_km": 1500.0, "strict_reject_criteria": "High sulfur; Heavy metals",
            "accepted_resources": ["Bioplastics Additive", "Lignin Derivative"],
        },
    ],

    # ── ANIMAL BEDDING ───────────────────────────────────────────────────────
    "animal bedding": [
        {
            "id": "IND-AB-001", "company_name": "Suguna Poultry Farm Ltd.",
            "industry": "Poultry Farming / Animal Husbandry", "location_district": "Coimbatore",
            "location_state": "Tamil Nadu", "monthly_capacity": 30000.0,
            "buying_price_per_ton": 45.0, "sustainability_rating": 3.5,
            "max_distance_km": 200.0, "strict_reject_criteria": "Toxic glues; Heavy metals",
            "accepted_resources": ["Animal Bedding", "Wood Chaff/Bedding", "Sawdust Bedding"],
        },
        {
            "id": "IND-AB-002", "company_name": "Heritage Foods Dairy Division",
            "industry": "Dairy / Cattle Farming", "location_district": "Madurai",
            "location_state": "Tamil Nadu", "monthly_capacity": 10000.0,
            "buying_price_per_ton": 48.0, "sustainability_rating": 3.8,
            "max_distance_km": 100.0, "strict_reject_criteria": "Chemical treatment",
            "accepted_resources": ["Animal Bedding", "Livestock Bedding"],
        },
        {
            "id": "IND-AB-003", "company_name": "Karnataka Milk Federation (KMF)",
            "industry": "Dairy Cooperative / Cattle Sheds", "location_district": "Bangalore",
            "location_state": "Karnataka", "monthly_capacity": 50000.0,
            "buying_price_per_ton": 44.0, "sustainability_rating": 3.6,
            "max_distance_km": 400.0, "strict_reject_criteria": "Moisture >30%; Toxic glues",
            "accepted_resources": ["Animal Bedding", "Wood Shavings"],
        },
    ],

    # ── WOOD CHAFF / BEDDING ─────────────────────────────────────────────────
    "wood chaff/bedding": [
        {
            "id": "IND-WC-001", "company_name": "Suguna Poultry Farm Ltd.",
            "industry": "Poultry Farming", "location_district": "Coimbatore",
            "location_state": "Tamil Nadu", "monthly_capacity": 30000.0,
            "buying_price_per_ton": 30.0, "sustainability_rating": 3.4,
            "max_distance_km": 150.0, "strict_reject_criteria": "Thorny species mix",
            "accepted_resources": ["Wood Chaff/Bedding", "Animal Bedding"],
        },
    ],

    # ── CEMENT KILN FUEL ─────────────────────────────────────────────────────
    "cement kiln fuel": [
        {
            "id": "IND-CK-001", "company_name": "Chettinad Cement Corporation",
            "industry": "Cement Manufacturing", "location_district": "Karur",
            "location_state": "Tamil Nadu", "monthly_capacity": 500000.0,
            "buying_price_per_ton": 28.0, "sustainability_rating": 3.2,
            "max_distance_km": 400.0, "strict_reject_criteria": "Halogenated fire retardants; Heavy metals",
            "accepted_resources": ["Cement Kiln Fuel", "Boiler Fuel", "Biomass Pellets"],
        },
        {
            "id": "IND-CK-002", "company_name": "Ultratech Cement Ltd.",
            "industry": "Cement Manufacturing", "location_district": "Gulbarga",
            "location_state": "Karnataka", "monthly_capacity": 800000.0,
            "buying_price_per_ton": 30.0, "sustainability_rating": 3.5,
            "max_distance_km": 600.0, "strict_reject_criteria": "Moisture >20%",
            "accepted_resources": ["Cement Kiln Fuel", "Waste Derived Fuel"],
        },
    ],

    # ── ORIENTED STRAND BOARD ────────────────────────────────────────────────
    "oriented strand board": [
        {
            "id": "IND-OSB-001", "company_name": "Greenply Industries Ltd.",
            "industry": "Wood Panel Manufacturing", "location_district": "Kolkata",
            "location_state": "West Bengal", "monthly_capacity": 80000.0,
            "buying_price_per_ton": 85.0, "sustainability_rating": 3.7,
            "max_distance_km": 1000.0, "strict_reject_criteria": "Waterlogged; CCA treatment",
            "accepted_resources": ["Oriented Strand Board", "Plywood Offcuts", "Wood Chips"],
        },
    ],

    # ── PARTICLEBOARD ADDITIVE ───────────────────────────────────────────────
    "particleboard additive": [
        {
            "id": "IND-PA-001", "company_name": "Greenply Industries Ltd.",
            "industry": "Wood Panel / MDF Manufacturing", "location_district": "Kolkata",
            "location_state": "West Bengal", "monthly_capacity": 100000.0,
            "buying_price_per_ton": 148.0, "sustainability_rating": 3.8,
            "max_distance_km": 1000.0, "strict_reject_criteria": "CCA treatment; Waterlogged",
            "accepted_resources": ["Particleboard Additive", "Particleboard", "Resin Mix"],
        },
        {
            "id": "IND-PA-002", "company_name": "Century Plyboards India Ltd.",
            "industry": "Plywood & Board Manufacturing", "location_district": "Kolkata",
            "location_state": "West Bengal", "monthly_capacity": 200000.0,
            "buying_price_per_ton": 145.0, "sustainability_rating": 3.6,
            "max_distance_km": 1200.0, "strict_reject_criteria": "Heavy metals; Chemical contamination",
            "accepted_resources": ["Particleboard Additive", "Wood Fiber"],
        },
    ],
}



def get_candidate_industries(recovered_resource: str) -> list[dict]:
    """
    Returns all candidate industries from the built-in registry that
    can accept the given recovered_resource.

    Matching is case-insensitive and supports partial matching so that
    variant spellings (e.g. 'Biomass Pellets' vs 'biomass pellets')
    all resolve correctly.
    """
    resource_lower = recovered_resource.strip().lower()

    # Exact key match
    if resource_lower in INDUSTRY_REGISTRY:
        return INDUSTRY_REGISTRY[resource_lower]

    # Partial match: e.g. "recycled hdpe" matches "recycled hdpe pellets"
    for key, industries in INDUSTRY_REGISTRY.items():
        if resource_lower in key or key in resource_lower:
            return industries

    # Cross-check accepted_resources inside each industry
    results = []
    for industries in INDUSTRY_REGISTRY.values():
        for ind in industries:
            for ar in ind.get("accepted_resources", []):
                if resource_lower in ar.lower() or ar.lower() in resource_lower:
                    results.append(ind)
                    break

    return results


def list_supported_resources() -> list[str]:
    """Returns a list of all resources the registry has buyers for."""
    return list(INDUSTRY_REGISTRY.keys())
