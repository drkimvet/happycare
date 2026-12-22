"""Invariants for the public ER card and attending skill. No Plumb text. No PHI."""

from __future__ import annotations

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
CARD = (ROOT / "clinical" / "er_safety_card.md").read_text(encoding="utf-8")
SKILL = (ROOT / ".cursor" / "skills" / "midtown-attending" / "SKILL.md").read_text(encoding="utf-8")
LAND = (ROOT / "clinical" / "vet_ai_landscape.md").read_text(encoding="utf-8")
BRIEF = (ROOT / "clinical" / "resident_brief.py").read_text(encoding="utf-8")
SYLL = (ROOT / "clinical" / "five_minute_syllabus.md").read_text(encoding="utf-8")
NAVLE_SYLL = (ROOT / "clinical" / "navle_mosby_syllabus.md").read_text(encoding="utf-8")
VERIF = (ROOT / "clinical" / "source_verification.md").read_text(encoding="utf-8")
MACRO = (ROOT / "clinical" / "vetspire_macros.md").read_text(encoding="utf-8")


class PublicCardInvariants(unittest.TestCase):
    def test_license_line_on_all_user_facing_docs(self):
        for name, text in ("card", CARD), ("skill", SKILL), ("landscape", LAND), ("navle", NAVLE_SYLL):
            self.assertIn("replaces a veterinary license", text, msg=name)

    def test_never_invent_doses(self):
        for text in (CARD, SKILL, LAND):
            self.assertIn("confirm", text.lower())
            self.assertIn("plumb", text.lower())

    def test_card_has_species_gates(self):
        for needle in (
            "lily",
            "xylitol",
            "acetaminophen",
            "sago",
            "phosphine",
            "hamster",
            "azotemic",
        ):
            self.assertIn(needle, CARD.lower(), msg=needle)

    def test_phosphine_not_phosgene_as_fact(self):
        self.assertIn("phosphine", CARD.lower())
        self.assertIn("not phosgene", CARD.lower())

    def test_three_nac_families_not_mixed(self):
        self.assertIn("do not mix", CARD.lower())
        self.assertIn("acetaminophen", CARD.lower())
        self.assertIn("xylitol", CARD.lower())
        self.assertIn("hepatic", CARD.lower())

    def test_abdomen_not_drained_without_paired_cr(self):
        self.assertIn("fluid and serum creatinine and potassium", CARD.lower())

    def test_uop_not_pad(self):
        self.assertIn("not oliguria", CARD.lower())
        self.assertIn("pad", CARD.lower())

    def test_no_dexsp_no_nsaid_on_azotemic_cat(self):
        self.assertIn("no nsaid", CARD.lower())
        self.assertIn("no dexsp", CARD.lower())

    def test_cefazolin_cri_not_default(self):
        self.assertIn("cefazolin cri", CARD.lower())

    def test_charcoal_does_not_bind_xylitol(self):
        self.assertIn("charcoal", CARD.lower())
        self.assertIn("xylitol", CARD.lower())

    def test_four_rodenticide_families(self):
        for family in ("anticoagulant", "bromethalin", "cholecalciferol", "zinc phosphide"):
            self.assertIn(family, CARD.lower(), msg=family)

    def test_cattle_ketosis_no_acidemia(self):
        self.assertIn("no acidemia", CARD.lower())

    def test_peritoneal_iodine_not_standard(self):
        self.assertIn("povidone-iodine peritoneal lavage is not standard", CARD.lower())

    def test_decompressible_gets_consent(self):
        self.assertIn("referral", CARD.lower())
        self.assertIn("decompression", CARD.lower())

    def test_no_owner_phi_patterns(self):
        blob = "\n".join((CARD, SKILL, LAND, BRIEF, SYLL, NAVLE_SYLL, VERIF, MACRO))
        self.assertNotRegex(blob, r"\bVIN\s+\d{4,}\b")
        self.assertNotRegex(blob, r"Wlsdb840")
        self.assertNotRegex(blob, r"ykim", re.I)
        # Case nicknames stay out of the committed card so a repo clone is not a chart.
        self.assertNotRegex(blob, r"\bMoMo\b")
        self.assertNotRegex(blob, r"\bWillie\b")

    def test_no_plumb_monograph_dump(self):
        # A public APAP historical load may be named as a family, but the card
        # must not grow into a stolen formulary table of many mg/kg lines.
        mgkg = re.findall(r"\b\d+(?:\.\d+)?\s*mg/kg\b", CARD.lower())
        self.assertLessEqual(len(mgkg), 3, msg=mgkg)

    def test_skill_forbids_product_logins(self):
        self.assertIn("do not login", SKILL.lower())
        self.assertIn("vin", SKILL.lower())
        self.assertIn("do not impersonate", SKILL.lower())

    def test_pubmed_is_named_and_numbers_are_not_mixed(self):
        self.assertIn("ncbi pubmed", SKILL.lower())
        self.assertIn("pmid", SKILL.lower())
        self.assertIn("citation count", SKILL.lower())
        self.assertIn("author institution", SKILL.lower())
        self.assertIn("ncbi pubmed", VERIF.lower())
        self.assertIn("pubmed weight", VERIF.lower())
        self.assertIn("human ≠ dog ≠ cat ≠ rodent ≠ horse", VERIF.lower())
        self.assertIn("citation count", VERIF.lower())
        self.assertIn("nih icite", VERIF.lower())
        self.assertIn("pmid 23122180", VERIF.lower())
        self.assertIn("ncbi pubmed", NAVLE_SYLL.lower())
        self.assertIn("pmid 23122180", CARD.lower())
        self.assertIn("citations / journal / affiliation, not recency", CARD.lower())
        self.assertNotIn("58.07", CARD)
        self.assertNotIn("58.07", SKILL)

    def test_skill_does_not_steer_attending_to_instinct(self):
        self.assertIn("does not open instinct", SKILL.lower())
        self.assertIn("do not recommend opening it", SKILL.lower())
        self.assertIn("associate professor", SKILL.lower())
        self.assertIn("veterinary clinical sciences", SKILL.lower())
        self.assertIn("small animal medicine & surgery", SKILL.lower())
        self.assertIn("long island university college of veterinary medicine", SKILL.lower())
        self.assertIn("dvm, phd, ffcp", SKILL.lower())
        self.assertIn("둘 중 하나가 면허를 대신하지는 않습니다", SKILL)

    def test_landscape_admits_plumb_moat(self):
        self.assertIn("will not out-plumb plumb", LAND.lower())
        self.assertIn("instinct attending", LAND.lower())
        self.assertIn("openvet", LAND.lower())
        self.assertIn("scribblevet", LAND.lower())

    def test_official_syllabus_not_a_book_mirror(self):
        self.assertIn("wiley.com", SYLL.lower())
        self.assertNotIn("booksvets", SYLL.lower())
        self.assertIn("do not fetch pdfs from third-party book mirrors", SYLL.lower())
        self.assertIn("978-1-119-51317-9", SYLL)
        self.assertIn("do not pirate mosby", NAVLE_SYLL.lower())
        self.assertIn("gene leftovers 285–298 are closed", NAVLE_SYLL.lower())
        self.assertIn("canine hypothyroidism", NAVLE_SYLL.lower())
        self.assertIn("levothyroxine on tt4-alone", NAVLE_SYLL.lower())

    def test_verification_log_flags_outdated_and_unit_traps(self):
        self.assertIn("tartaric", VERIF.lower())
        self.assertIn("µg/kg", VERIF)
        self.assertIn("no chapter dump", VERIF.lower())
        self.assertIn("dropped", VERIF.lower())
        self.assertIn("not a work item", VERIF.lower())
        self.assertIn("addisonian crisis", VERIF.lower())
        self.assertIn("dka", VERIF.lower())
        self.assertIn("30 minutes", VERIF.lower())
        self.assertIn("oral diazepam", VERIF.lower())
        self.assertIn("forman", VERIF.lower())
        self.assertIn("hepatic lipidosis", VERIF.lower())
        self.assertIn("radiolucent", VERIF.lower())
        self.assertIn("vinyl", VERIF.lower())
        self.assertIn("not lily", VERIF.lower())
        self.assertIn("shock type", VERIF.lower())
        self.assertIn("cardiogenic", VERIF.lower())
        self.assertIn("urethral obstruction", VERIF.lower())
        self.assertIn("uroabdomen", VERIF.lower())
        self.assertIn("tamponade", VERIF.lower())
        self.assertIn("diuretics are contraindicated", VERIF.lower())
        self.assertIn("pneumothorax", VERIF.lower())
        self.assertIn("glide sign", VERIF.lower())
        self.assertIn("pyothorax", VERIF.lower())
        self.assertIn("anaerobic", VERIF.lower())
        self.assertIn("hemoabdomen", VERIF.lower())
        self.assertIn("universal donor", VERIF.lower())
        self.assertIn("same household is not the same localization", VERIF.lower())
        self.assertIn("below the typical toxic threshold", VERIF.lower())
        self.assertIn("12-hour npo", VERIF.lower())
        self.assertIn("anaphylaxis", VERIF.lower())
        self.assertIn("shock organ", VERIF.lower())
        self.assertIn("not pathognomonic", VERIF.lower())
        self.assertIn("imha", VERIF.lower())
        self.assertIn("4 drops", VERIF.lower())
        self.assertIn("central pallor", VERIF.lower())
        self.assertIn("head trauma", VERIF.lower())
        self.assertIn("corticosteroids are contraindicated", VERIF.lower())
        self.assertIn("cushing", VERIF.lower())
        self.assertIn("gdv deepening", VERIF.lower())
        self.assertIn("double-bubble", VERIF.lower())
        self.assertIn("orogastric", VERIF.lower())
        self.assertIn("sepsis / sirs", VERIF.lower())
        self.assertIn("organ dysfunction", VERIF.lower())
        self.assertIn("high-dose corticosteroids", VERIF.lower())
        self.assertIn("name the space before the syringe", VERIF.lower())
        self.assertIn("open-mouth", VERIF.lower())
        self.assertIn("new-onset asthma", VERIF.lower())
        self.assertIn("bloody diarrhea is a **syndrome**", VERIF.lower())
        self.assertIn("not recommended in mild to moderate", VERIF.lower())
        self.assertIn("non-hemorrhagic diarrhea", VERIF.lower())
        self.assertIn("eclampsia", VERIF.lower())
        self.assertIn("oral calcium during pregnancy", VERIF.lower())
        self.assertIn("not for subcutaneous", VERIF.lower())
        self.assertIn("dystocia", VERIF.lower())
        self.assertIn("placental separation", VERIF.lower())
        self.assertIn("obstructive dystocia", VERIF.lower())
        self.assertIn("laryngeal paralysis", VERIF.lower())
        self.assertIn("radiographs are not diagnostic", VERIF.lower())
        self.assertIn("tracheotomy", VERIF.lower())
        self.assertIn("puppy hypoglycemia", VERIF.lower())
        self.assertIn("do not harvest printed 25%", VERIF.lower())
        self.assertIn("not an insulinoma puppy", VERIF.lower())
        self.assertIn("transfusion reaction", VERIF.lower())
        self.assertIn("stop the bag first", VERIF.lower())
        self.assertIn("no universal donor", VERIF.lower())
        self.assertIn("vestibular", VERIF.lower())
        self.assertIn("peripheral vs central before home", VERIF.lower())
        self.assertIn("stop metronidazole", VERIF.lower())
        self.assertIn("snakebite", VERIF.lower())
        self.assertIn("637–647", VERIF)
        self.assertIn("1–5 vials", VERIF)
        self.assertIn("do not ice, cut, suck, or tourniquet", VERIF.lower())
        self.assertIn("antivenom is the specific", VERIF.lower())
        self.assertIn("hepatic encephalopathy", VERIF.lower())
        self.assertIn("ammonia is not the diagnosis", VERIF.lower())
        self.assertIn("do not give benzodiazepines for hepatic encephalopathy", VERIF.lower())
        self.assertIn("book nac 50", VERIF.lower())
        self.assertIn("proptosis", VERIF.lower())
        self.assertIn("lubricate now", VERIF.lower())
        self.assertIn("do not send a dry globe home", VERIF.lower())
        self.assertIn("3-hour", VERIF.lower())
        self.assertIn("fading neonate", VERIF.lower())
        self.assertIn("do not swing", VERIF.lower())
        self.assertIn("warm before you feed", VERIF.lower())
        self.assertIn("atropine is not for neonatal bradycardia", VERIF.lower())
        self.assertIn("0.0002 mg/g", VERIF.lower())
        self.assertIn("mastitis", VERIF.lower())
        self.assertIn("name the gland or the uterus", VERIF.lower())
        self.assertIn("gangrene is surgery tonight", VERIF.lower())
        self.assertIn("sore milk", VERIF.lower())
        self.assertIn("measure iop now", VERIF.lower())
        self.assertIn("do not send home as conjunctivitis", VERIF.lower())
        self.assertIn("check the lens before latanoprost", VERIF.lower())
        self.assertIn("uti does not close calcium", VERIF.lower())
        self.assertIn("do not dexsp for maybe-lymphoma", VERIF.lower())
        self.assertIn("frozen or cold sst can raise ica", VERIF.lower())
        self.assertIn("iop is typically low", VERIF.lower())
        self.assertIn("prostaglandin analogs are contraindicated", VERIF.lower())
        self.assertIn("do not latanoprost an anterior luxation", VERIF.lower())
        self.assertIn("do not dexsp-only a cat", VERIF.lower())
        self.assertIn("hyphema is a sign", VERIF.lower())
        self.assertIn("25 g", VERIF.lower())
        self.assertIn("unit trap", VERIF.lower())
        self.assertIn("do not yank a deep", VERIF.lower())
        self.assertIn("do not send a leaking globe home", VERIF.lower())
        self.assertIn("do not call it sards without an erg", VERIF.lower())
        self.assertIn("no effective treatment has been reported", VERIF.lower())
        self.assertIn("pred 1.0", VERIF.lower())
        self.assertIn("enrofloxacin", VERIF.lower())
        self.assertIn("eyelid laceration", VERIF.lower())
        self.assertIn("figure-of-eight at the eyelid margin", VERIF.lower())
        self.assertIn("do not glue-and-home a margin cut", VERIF.lower())
        self.assertIn("lavage now", VERIF.lower())
        self.assertIn("do not chemically neutralize", VERIF.lower())
        self.assertIn("minimum of 20 minutes", VERIF.lower())
        self.assertIn("2 liters", VERIF.lower())
        self.assertIn("boric acid", VERIF.lower())
        self.assertIn("melting ulcer / descemetocele", VERIF.lower())
        self.assertIn("do not send a melting eye home", VERIF.lower())
        self.assertIn("do not grid a melt", VERIF.lower())
        self.assertIn("cytology and culture", VERIF.lower())
        self.assertIn("recovery is still anesthesia", VERIF.lower())
        self.assertIn("dedicated anesthetist", VERIF.lower())
        self.assertIn("do not oxygen-flush a non-rebreathing", VERIF.lower())
        self.assertIn("2013", VERIF.lower())
        self.assertIn("aaha 2024", VERIF.lower())
        self.assertIn("indolent", VERIF.lower())
        self.assertIn("do not grid a cat", VERIF.lower())
        self.assertIn("loose epithelial lip", VERIF.lower())
        self.assertIn("keratotomies are not recommended in cats", VERIF.lower())
        self.assertIn("feline corneal sequestrum", VERIF.lower())
        self.assertIn("do not pick or peel it", VERIF.lower())
        self.assertIn("unique to the cat", VERIF.lower())
        self.assertIn("dendritic", VERIF.lower())
        self.assertIn("no steroid", VERIF.lower())
        self.assertIn("l-lysine 500", VERIF.lower())
        self.assertIn("just herpes", VERIF.lower())
        self.assertIn("eosinophilic keratitis", VERIF.lower())
        self.assertIn("valacyclovir", VERIF.lower())
        self.assertIn("rodent ulcer", VERIF.lower())
        self.assertIn("cytology confirms", VERIF.lower())
        self.assertIn("stt before any drops", VERIF.lower())
        self.assertIn("dermatologic tacrolimus", VERIF.lower())
        self.assertIn("quantitative kcs", VERIF.lower())
        self.assertIn("do not excise", VERIF.lower())
        self.assertIn("cherry eye", VERIF.lower())
        self.assertIn("major tear gland", VERIF.lower())
        self.assertIn("it will go back", VERIF.lower())
        self.assertIn("pocket", VERIF.lower())
        self.assertIn("dacryocystitis", VERIF.lower())
        self.assertIn("carnassial", VERIF.lower())
        self.assertIn("jones test", VERIF.lower())
        self.assertIn("2–0 nylon", VERIF.lower())
        self.assertIn("orbital cellulitis", VERIF.lower())
        self.assertIn("pain on opening the mouth", VERIF.lower())
        self.assertIn("last molar", VERIF.lower())
        self.assertIn("not proptosis", VERIF.lower())
        self.assertIn("masticatory", VERIF.lower())
        self.assertIn("do not pry the jaw", VERIF.lower())
        self.assertIn("2m antibody", VERIF.lower())
        self.assertIn("2 mg/kg", VERIF.lower())
        self.assertIn("tetanus", VERIF.lower())
        self.assertIn("consciousness is not affected", VERIF.lower())
        self.assertIn("just lockjaw", VERIF.lower())
        self.assertIn("500–1000 iu", VERIF.lower())
        self.assertIn("tick paralysis", VERIF.lower())
        self.assertIn("botulism", VERIF.lower())
        self.assertIn("flaccid", VERIF.lower())
        self.assertIn("not commercially available in the us", VERIF.lower())
        self.assertIn("10 000 units", VERIF.lower())
        self.assertIn("polyradiculoneuritis", VERIF.lower())
        self.assertIn("steroids are not helpful", VERIF.lower())
        self.assertIn("fulminant", VERIF.lower())
        self.assertIn("0.1–0.2 mg/kg", VERIF.lower())
        self.assertIn("trigeminal", VERIF.lower())
        self.assertIn("cannot close", VERIF.lower())
        self.assertIn("3–4 weeks", VERIF.lower())
        self.assertIn("do not harvest a steroid table", VERIF.lower())
        self.assertIn("2m antibody elisa", VERIF.lower())
        self.assertIn("not a rule-out", VERIF.lower())
        self.assertIn("not frontalis", VERIF.lower())
        self.assertIn("1:100 / 1:500", VERIF.lower())
        self.assertIn("cannot blink", VERIF.lower())
        self.assertIn("horner can blink", VERIF.lower())
        self.assertIn("idiopathic facial", VERIF.lower())
        self.assertIn("6–8 week", VERIF.lower())
        self.assertIn("inflammatory polyp", VERIF.lower())
        self.assertIn("retract the soft palate", VERIF.lower())
        self.assertIn("just uri", VERIF.lower())
        self.assertIn("15–50%", VERIF.lower())
        self.assertIn("isolated horner", VERIF.lower())
        self.assertIn("they can still blink", VERIF.lower())
        self.assertIn("first- / second- / third-order", VERIF.lower())
        self.assertIn("2.5% / 10%", VERIF.lower())
        self.assertIn("which pupil is wrong", VERIF.lower())
        self.assertIn("iris atrophy", VERIF.lower())
        self.assertIn("dysautonomia", VERIF.lower())
        self.assertIn("0.05–0.1%", VERIF.lower())
        self.assertIn("dilated, fixed", VERIF.lower())
        self.assertIn("retrobulbar", VERIF.lower())
        self.assertIn("meningoencephalitis", VERIF.lower())
        self.assertIn("pred 1.0", VERIF.lower())
        self.assertIn("blindness with normal pupils", VERIF.lower())
        self.assertIn("postictal", VERIF.lower())
        self.assertIn("circle toward", VERIF.lower())
        self.assertIn("post-ictal hour clock", VERIF.lower())
        self.assertIn("acute systemic hypertension", VERIF.lower())
        self.assertIn("extremely rare", VERIF.lower())
        self.assertIn("amlodipine mg/kg", VERIF.lower())
        self.assertIn("do not lasix systemic hypertension", VERIF.lower())
        self.assertIn("pulmonary hypertension", VERIF.lower())
        self.assertIn("primary pulmonary hypertension is rare", VERIF.lower())
        self.assertIn("sildenafil 1–3", VERIF.lower())
        self.assertIn("tricuspid or pulmonary regurgitant", VERIF.lower())
        self.assertIn("caval syndrome", VERIF.lower())
        self.assertIn("hemoglobinuria", VERIF.lower())
        self.assertIn("melarsomine is not recommended in cats", VERIF.lower())
        self.assertIn("equal signs", VERIF.lower())
        self.assertIn("feline hard", VERIF.lower())
        self.assertIn("not just asthma", VERIF.lower())
        self.assertIn("negative antibody does not rule out", VERIF.lower())
        self.assertIn("pulmonary thromboembolism", VERIF.lower())
        self.assertIn("warfarin is not recommended", VERIF.lower())
        self.assertIn("no small-animal gold standard", VERIF.lower())
        self.assertIn("weeks after adulticide", VERIF.lower())
        self.assertIn("nephrotic syndrome", VERIF.lower())
        self.assertIn("upc > 2 suggests", VERIF.lower())
        self.assertIn("not definitive", VERIF.lower())
        self.assertIn("clopidogrel 1–4", VERIF.lower())
        self.assertIn("protein-losing enteropathy", VERIF.lower())
        self.assertIn("gi signs can be minimal", VERIF.lower())
        self.assertIn("hypocholesterolemia", VERIF.lower())
        self.assertIn("fenbendazole 50", VERIF.lower())
        self.assertIn("gallbladder mucocele", VERIF.lower())
        self.assertIn("do not do transhepatic cholecystocentesis", VERIF.lower())
        self.assertIn("ursodiol 15–25", VERIF.lower())
        self.assertIn("halo", VERIF.lower())
        self.assertIn("feline neutrophilic cholangitis", VERIF.lower())
        self.assertIn("do not starve", VERIF.lower())
        self.assertIn("pred 2–4", VERIF.lower())
        self.assertIn("not a lobby chop", VERIF.lower())
        self.assertIn("feline hepatic lipidosis", VERIF.lower())
        self.assertIn("do not hang dextrose", VERIF.lower())
        self.assertIn("do not give ursodiol in hl", VERIF.lower())
        self.assertIn("idiopathic", VERIF.lower())
        self.assertIn("leptospirosis", VERIF.lower())
        self.assertIn("not an isolation ward", VERIF.lower())
        self.assertIn("doxycycline 5", VERIF.lower())
        self.assertIn("infecting serovar", VERIF.lower())
        self.assertIn("ehrlichiosis", VERIF.lower())
        self.assertIn("4dx / snap antibody is exposure", VERIF.lower())
        self.assertIn("rmsf before the titer", VERIF.lower())
        self.assertIn("chloramphenicol is not the plan", VERIF.lower())
        self.assertIn("lyme borreliosis", VERIF.lower())
        self.assertIn("causal relationship has yet to be established", VERIF.lower())
        self.assertIn("most seropositive dogs have no clinical signs", VERIF.lower())
        self.assertIn("doxycycline 10", VERIF.lower())
        self.assertIn("senior gait / ivdd", VERIF.lower())
        self.assertIn("old age is not a diagnosis", VERIF.lower())
        self.assertIn("prednisone 0.5", VERIF.lower())
        self.assertIn("deep pain is a behavioral response", VERIF.lower())
        self.assertIn("canine babesiosis", VERIF.lower())
        self.assertIn("not readily treated with ordinary babesiacides", VERIF.lower())
        self.assertIn("imidocarb 6.6", VERIF.lower())
        self.assertIn("smear first", VERIF.lower())
        self.assertIn("feline cytauxzoonosis", VERIF.lower())
        self.assertIn("schizonts in macrophages occlude vessels", VERIF.lower())
        self.assertIn("atovaquone 15", VERIF.lower())
        self.assertIn("do not imidocarb this as babesia", VERIF.lower())
        self.assertIn("feline hemoplasma", VERIF.lower())
        self.assertIn("not clearly disease in a healthy cat", VERIF.lower())
        self.assertIn("do not treat a well pcr-positive cat", VERIF.lower())
        self.assertIn("feline bartonella", VERIF.lower())
        self.assertIn("generally subclinically affected", VERIF.lower())
        self.assertIn("do not treat a well bartonella-positive cat", VERIF.lower())
        self.assertIn("aortic-valve infectious endocarditis", VERIF.lower())
        self.assertIn("canine brucellosis", VERIF.lower())
        self.assertIn("considered to be permanent", VERIF.lower())
        self.assertIn("do not treat brucella as a doxy-and-clear", VERIF.lower())
        self.assertIn("tested for brucellosis", VERIF.lower())
        self.assertIn("canine blastomycosis", VERIF.lower())
        self.assertIn("do not acquire infection from animals", VERIF.lower())
        self.assertIn("itraconazole 5", VERIF.lower())
        self.assertIn("midtown is not the river-basin default", VERIF.lower())
        self.assertIn("feline cryptococcosis", VERIF.lower())
        self.assertIn("narrow-based budding", VERIF.lower())
        self.assertIn("fluconazole 10", VERIF.lower())
        self.assertIn("do not use flucytosine in dogs", VERIF.lower())
        self.assertIn("canine histoplasmosis", VERIF.lower())
        self.assertIn("inside macrophages", VERIF.lower())
        self.assertIn("itraconazole 10", VERIF.lower())
        self.assertIn("warn the lab", VERIF.lower())
        self.assertIn("canine coccidioidomycosis", VERIF.lower())
        self.assertIn("spherules", VERIF.lower())
        self.assertIn("fluconazole 5–10", VERIF.lower())
        self.assertIn("bsl-3", VERIF.lower())
        self.assertIn("midtown is not the desert default", VERIF.lower())
        self.assertIn("canine nasal aspergillosis", VERIF.lower())
        self.assertIn("culture alone is not a diagnosis", VERIF.lower())
        self.assertIn("depigmentation of the nares", VERIF.lower())
        self.assertIn("clotrimazole 0.5 g", VERIF.lower())
        self.assertIn("canine nasal neoplasia", VERIF.lower())
        self.assertIn("radiation therapy", VERIF.lower())
        self.assertIn("3–5 months", VERIF.lower())
        self.assertIn("ct is vastly superior", VERIF.lower())
        self.assertIn("canine primary lung tumor", VERIF.lower())
        self.assertIn("one-third", VERIF.lower())
        self.assertIn("lobectomy", VERIF.lower())
        self.assertIn("120 days", VERIF.lower())
        self.assertIn("metastatic pulmonary nodules", VERIF.lower())
        self.assertIn("stage the chest before you cut", VERIF.lower())
        self.assertIn("3 mm", VERIF.lower())
        self.assertIn("40%", VERIF.lower())
        self.assertIn("canine osteosarcoma", VERIF.lower())
        self.assertIn("pathological bone fracture", VERIF.lower())
        self.assertIn("jamshidi", VERIF.lower())
        self.assertIn("1–2 months", VERIF.lower())
        self.assertIn("septic arthritis", VERIF.lower())
        self.assertIn("culture can be negative", VERIF.lower())
        self.assertIn("3,000", VERIF.lower())
        self.assertIn("22 mg/kg", VERIF.lower())
        self.assertIn("immune-mediated polyarthritis", VERIF.lower())
        self.assertIn("at least three joints", VERIF.lower())
        self.assertIn("nondegenerate neutrophils", VERIF.lower())
        self.assertIn("more likely to be infectious", VERIF.lower())
        self.assertIn("infectious endocarditis", VERIF.lower())
        self.assertIn("fever plus a new murmur", VERIF.lower())
        self.assertIn("myxomatous mitral", VERIF.lower())
        self.assertIn("echocardiography is the diagnostic test of choice", VERIF.lower())
        self.assertIn("fever of unknown origin", VERIF.lower())
        self.assertIn("do not pred", VERIF.lower())
        self.assertIn("external cooling not recommended", VERIF.lower())
        self.assertIn("feline infectious peritonitis", VERIF.lower())
        self.assertIn("a titer is not a diagnosis", VERIF.lower())
        self.assertIn("no single antemortem", VERIF.lower())
        self.assertIn("rivalta", VERIF.lower())
        self.assertIn("steroid-responsive meningitis", VERIF.lower())
        self.assertIn("neck pain", VERIF.lower())
        self.assertIn("6–8 months", VERIF.lower())
        self.assertIn("rapid tapering", VERIF.lower())
        self.assertIn("granulomatous meningoencephalomyelitis", VERIF.lower())
        self.assertIn("enhancing masses", VERIF.lower())
        self.assertIn("become refractory", VERIF.lower())
        self.assertIn("necrotizing meningoencephalitis", VERIF.lower())
        self.assertIn("pug encephalitis", VERIF.lower())
        self.assertIn("ultimately fatal", VERIF.lower())
        self.assertIn("csf pleocytosis", VERIF.lower())
        self.assertIn("otogenic", VERIF.lower())
        self.assertIn("ear-to-brain", VERIF.lower())
        self.assertIn("otitis interna does not cause altered mentation", VERIF.lower())
        self.assertIn("hydrocephalus", VERIF.lower())
        self.assertIn("dome-shaped head", VERIF.lower())
        self.assertIn("ultrasound through the fontanelle", VERIF.lower())
        self.assertIn("hydranencephaly", VERIF.lower())
        self.assertIn("incomplete ependymal", VERIF.lower())
        self.assertIn("in utero", VERIF.lower())
        self.assertIn("cerebellar hypoplasia", VERIF.lower())
        self.assertIn("nonprogressive", VERIF.lower())
        self.assertIn("suitable pets", VERIF.lower())
        self.assertIn("chiari", VERIF.lower())
        self.assertIn("phantom scratch", VERIF.lower())
        self.assertIn("entire spinal cord", VERIF.lower())
        self.assertIn("cerebellar abiotrophy", VERIF.lower())
        self.assertIn("born normal", VERIF.lower())
        self.assertIn("postural reactions remain normal", VERIF.lower())
        self.assertIn("hypomyelination", VERIF.lower())
        self.assertIn("2–8 weeks", VERIF.lower())
        self.assertIn("dysmyelination", VERIF.lower())
        self.assertIn("white shaker", VERIF.lower())
        self.assertIn("exclusion first", VERIF.lower())
        self.assertIn("mri is often normal", VERIF.lower())
        self.assertIn("neuraxonal dystrophy", VERIF.lower())
        self.assertIn("vps11", VERIF.lower())
        self.assertIn("preservation of normal conscious proprioception", VERIF.lower())
        self.assertIn("bandera", VERIF.lower())
        self.assertIn("never able to walk", VERIF.lower())
        self.assertIn("anatomically normal", VERIF.lower())
        self.assertIn("leukoencephalomyelopathy", VERIF.lower())
        self.assertIn("no head tremor", VERIF.lower())
        self.assertIn("proprioception is delayed", VERIF.lower())
        self.assertIn("hereditary ataxia", VERIF.lower())
        self.assertIn("kcnj10", VERIF.lower())
        self.assertIn("myokymia", VERIF.lower())
        self.assertIn("afghan hound myelopathy", VERIF.lower())
        self.assertIn("paraplegia within 1 week", VERIF.lower())
        self.assertIn("prognosis is poor", VERIF.lower())
        self.assertIn("degenerative myelopathy", VERIF.lower())
        self.assertIn("painless and slow", VERIF.lower())
        self.assertIn("sod1 is risk, not proof", VERIF.lower())
        self.assertIn("no evidence that glucocorticoids", VERIF.lower())
        self.assertIn("progressive axonopathy", VERIF.lower())
        self.assertIn("1–7 months", VERIF.lower())
        self.assertIn("live relatively comfortably", VERIF.lower())
        self.assertIn("patellar hyporeflexia", VERIF.lower())
        self.assertIn("wobbler", VERIF.lower())
        self.assertIn("two-engine gait", VERIF.lower())
        self.assertIn("survey radiographs cannot confirm", VERIF.lower())
        self.assertIn("not survey films", VERIF.lower())
        self.assertIn("degenerative lumbosacral", VERIF.lower())
        self.assertIn("pain on ls extension", VERIF.lower())
        self.assertIn("image the ls junction", VERIF.lower())
        self.assertIn("most consistent finding", VERIF.lower())
        self.assertIn("atlantoaxial", VERIF.lower())
        self.assertIn("do not flex the neck", VERIF.lower())
        self.assertIn("ventral fix", VERIF.lower())
        self.assertIn("prognosis is guarded", VERIF.lower())
        self.assertIn("arachnoid diverticulum", VERIF.lower())
        self.assertIn("mri or myelo", VERIF.lower())
        self.assertIn("recurrence possible", VERIF.lower())
        self.assertIn("hemivertebra", VERIF.lower())
        self.assertIn("often incidental", VERIF.lower())
        self.assertIn("pug more than frenchie", VERIF.lower())
        self.assertIn("caudal articular hypoplasia", VERIF.lower())
        self.assertIn("spinal instability", VERIF.lower())
        self.assertIn("often multiple vertebrae", VERIF.lower())
        self.assertIn("cartilaginous exostosis", VERIF.lower())
        self.assertIn("recurrence common", VERIF.lower())
        self.assertIn("german shepherd", VERIF.lower())
        self.assertIn("spinal dysraphism", VERIF.lower())
        self.assertIn("bunny-hop by 4–6 weeks", VERIF.lower())
        self.assertIn("usually nonprogressive", VERIF.lower())
        self.assertIn("spina bifida", VERIF.lower())
        self.assertIn("occulta silent", VERIF.lower())
        self.assertIn("manifesta lmn incontinent", VERIF.lower())
        self.assertIn("tethered cord", VERIF.lower())
        self.assertIn("dynamic mri", VERIF.lower())
        self.assertIn("median 13 months", VERIF.lower())
        self.assertIn("dermoid sinus", VERIF.lower())
        self.assertIn("excise to dura", VERIF.lower())
        self.assertIn("can seed meningitis", VERIF.lower())
        self.assertIn("spinal muscular atrophy", VERIF.lower())
        self.assertIn("looks like a neuropathy", VERIF.lower())
        self.assertIn("poodle demyelination", VERIF.lower())
        self.assertIn("rapidly to tetraplegia", VERIF.lower())
        self.assertIn("fibrinoid leukodystrophy", VERIF.lower())
        self.assertIn("personality changes", VERIF.lower())
        self.assertIn("rosenthal fibers", VERIF.lower())
        self.assertIn("globoid cell", VERIF.lower())
        self.assertIn("ascending or cerebellar", VERIF.lower())
        self.assertIn("gangliosidosis", VERIF.lower())
        self.assertIn("corneal clouding", VERIF.lower())
        self.assertIn("alpha-mannosidosis", VERIF.lower())
        self.assertIn("retina and skeleton", VERIF.lower())
        self.assertIn("ceroid lipofuscinosis", VERIF.lower())
        self.assertIn("behavior and central blindness", VERIF.lower())
        self.assertIn("late-onset", VERIF.lower())
        self.assertIn("mucopolysaccharidosis", VERIF.lower())
        self.assertIn("flattening of the face", VERIF.lower())
        self.assertIn("bone dysplasia", VERIF.lower())
        self.assertIn("glycogenosis", VERIF.lower())
        self.assertIn("weakness and exercise intolerance", VERIF.lower())
        self.assertIn("mucolipidosis", VERIF.lower())
        self.assertIn("facial dysmorphia", VERIF.lower())
        self.assertIn("dull from birth", VERIF.lower())
        self.assertIn("lafora", VERIF.lower())
        self.assertIn("myoclonic seizures", VERIF.lower())
        self.assertIn("late in life", VERIF.lower())
        self.assertIn("niemann-pick", VERIF.lower())
        self.assertIn("hepatosplenomegaly", VERIF.lower())
        self.assertIn("glucocerebrosidosis", VERIF.lower())
        self.assertIn("hyperactivity", VERIF.lower())
        self.assertIn("fucosidosis", VERIF.lower())
        self.assertIn("dysphonia", VERIF.lower())
        self.assertIn("beta-mannosidosis", VERIF.lower())
        self.assertIn("central and peripheral neuropathy", VERIF.lower())
        self.assertIn("canine multiple system degeneration", VERIF.lower())
        self.assertIn("cerebellar and brainstem", VERIF.lower())
        self.assertIn("chromatolytic", VERIF.lower())
        self.assertIn("cataplectic collapse", VERIF.lower())
        self.assertIn("multisystemic neuronal degeneration", VERIF.lower())
        self.assertIn("abnormal behavior", VERIF.lower())
        self.assertIn("familial cerebellar ataxia", VERIF.lower())
        self.assertIn("mitochondrial fission", VERIF.lower())
        self.assertIn("dalmatian leukodystrophy", VERIF.lower())
        self.assertIn("white-matter cavitation", VERIF.lower())
        self.assertIn("central axonopathy", VERIF.lower())
        self.assertIn("tremors", VERIF.lower())
        self.assertIn("spongiform degeneration", VERIF.lower())
        self.assertIn("hereditary quadriplegia", VERIF.lower())
        self.assertIn("amblyopia", VERIF.lower())
        self.assertIn("alaskan husky encephalopathy", VERIF.lower())
        self.assertIn("leigh-like", VERIF.lower())
        self.assertIn("degenerative encephalopathy", VERIF.lower())
        self.assertIn("rem sleep", VERIF.lower())
        self.assertIn("l-2-hydroxyglutaric", VERIF.lower())
        self.assertIn("hydroxyglutaric aciduria", VERIF.lower())
        self.assertIn("neonatal encephalopathy", VERIF.lower())
        self.assertIn("stunted", VERIF.lower())
        self.assertIn("lissencephaly", VERIF.lower())
        self.assertIn("smooth gyri", VERIF.lower())
        self.assertIn("pendular nystagmus", VERIF.lower())
        self.assertIn("no clinical importance", VERIF.lower())
        self.assertIn("congenital deafness", VERIF.lower())
        self.assertIn("pigment-associated", VERIF.lower())
        self.assertIn("polymicrogyria", VERIF.lower())
        self.assertIn("extra gyri", VERIF.lower())
        self.assertIn("paroxysmal dyskinesia", VERIF.lower())
        self.assertIn("no autonomic", VERIF.lower())
        self.assertIn("narcolepsy", VERIF.lower())
        self.assertIn("conserved consciousness", VERIF.lower())
        self.assertIn("dandy-walker", VERIF.lower())
        self.assertIn("vermis hypoplasia", VERIF.lower())
        self.assertIn("fourth ventricle", VERIF.lower())
        self.assertIn("congenital laryngeal paralysis", VERIF.lower())
        self.assertIn("young dog, not golpp", VERIF.lower())
        self.assertIn("congenital myasthenia", VERIF.lower())
        self.assertIn("exercise-induced weakness", VERIF.lower())
        self.assertIn("no circulating antibody", VERIF.lower())
        self.assertIn("congenital myoclonus", VERIF.lower())
        self.assertIn("stimulus-induced", VERIF.lower())
        self.assertIn("relaxed at rest", VERIF.lower())
        self.assertIn("congenital megaesophagus", VERIF.lower())
        self.assertIn("regurgitation", VERIF.lower())
        self.assertIn("aspiration pneumonia", VERIF.lower())
        self.assertIn("leonberger polyneuropathy", VERIF.lower())
        self.assertIn("distal neuropathy", VERIF.lower())
        self.assertIn("high-stepping", VERIF.lower())
        self.assertIn("hypertrophic neuropathy", VERIF.lower())
        self.assertIn("hypotonia", VERIF.lower())
        self.assertIn("sensory preserved", VERIF.lower())
        self.assertIn("hyperchylomicronemia", VERIF.lower())
        self.assertIn("cream of tomato soup", VERIF.lower())
        self.assertIn("musladin-lueke", VERIF.lower())
        self.assertIn("tiptoe posture", VERIF.lower())
        self.assertIn("alaskan malamute polyneuropathy", VERIF.lower())
        self.assertIn("axonal necrosis", VERIF.lower())
        self.assertIn("primary hyperoxaluria", VERIF.lower())
        self.assertIn("plantigrade stance", VERIF.lower())
        self.assertIn("longhaired dachshund sensory neuropathy", VERIF.lower())
        self.assertIn("self-mutilation", VERIF.lower())
        self.assertIn("border collie sensory neuropathy", VERIF.lower())
        self.assertIn("lack of proprioception", VERIF.lower())
        self.assertIn("pointer sensory neuropathy", VERIF.lower())
        self.assertIn("digit self-mutilation", VERIF.lower())
        self.assertIn("bengal polyneuropathy", VERIF.lower())
        self.assertIn("relapsing", VERIF.lower())
        self.assertIn("calcium phosphate", VERIF.lower())
        self.assertIn("c7 dorsal displacement", VERIF.lower())
        self.assertIn("laryngeal paralysis polyneuropathy", VERIF.lower())
        self.assertIn("lppn3", VERIF.lower())
        self.assertIn("experimental pilocarpine", VERIF.lower())
        self.assertIn("temporal lobe model", VERIF.lower())
        self.assertIn("cmm1", VERIF.lower())
        self.assertIn("efnb3 frameshift", VERIF.lower())
        self.assertIn("fam8a1", VERIF.lower())
        self.assertIn("rbd with retention", VERIF.lower())
        self.assertIn("rab24", VERIF.lower())
        self.assertIn("not mfe blindness", VERIF.lower())
        self.assertIn("ralgapa1", VERIF.lower())
        self.assertIn("not rab24 missense", VERIF.lower())
        self.assertIn("sdca2", VERIF.lower())
        self.assertIn("atp1b2 sine", VERIF.lower())
        self.assertIn("selenop deletion", VERIF.lower())
        self.assertIn("not sdca2", VERIF.lower())
        self.assertIn("kcnip4 missense", VERIF.lower())
        self.assertIn("not selenop", VERIF.lower())
        self.assertIn("pnpla8 frameshift", VERIF.lower())
        self.assertIn("not kcnip4", VERIF.lower())
        self.assertIn("itpr1 gaa expansion", VERIF.lower())
        self.assertIn("not pnpla8", VERIF.lower())
        self.assertIn("sptbn2 8-bp deletion", VERIF.lower())
        self.assertIn("not itpr1", VERIF.lower())
        self.assertIn("sel1l missense", VERIF.lower())
        self.assertIn("not sptbn2", VERIF.lower())
        self.assertIn("atg4d missense", VERIF.lower())
        self.assertIn("not sel1l", VERIF.lower())
        self.assertIn("snx14 splice donor", VERIF.lower())
        self.assertIn("not atg4d", VERIF.lower())
        self.assertIn("scn8a missense", VERIF.lower())
        self.assertIn("not snx14", VERIF.lower())
        self.assertIn("canine hypothyroidism", VERIF.lower())
        self.assertIn("not t4-alone", VERIF.lower())
        self.assertIn("levothyroxine on tt4-alone", VERIF.lower())
        self.assertIn("not ft4-confirmed", VERIF.lower())
        self.assertIn("canine hyperadrenocorticism", VERIF.lower())
        self.assertIn("not cushing reflex", VERIF.lower())
        self.assertIn("feline hyperthyroidism", VERIF.lower())
        self.assertIn("not a wellness t4", VERIF.lower())
        self.assertIn("felv antigen", VERIF.lower())
        self.assertIn("not snap-alone", VERIF.lower())
        self.assertIn("aaha core vs non-core", VERIF.lower())
        self.assertIn("not a ml table", VERIF.lower())
        self.assertIn("canine itp", VERIF.lower())
        self.assertIn("not cavalier macrothrombocytopenia", VERIF.lower())
        self.assertIn("canine diabetes", VERIF.lower())
        self.assertIn("not a stress glucose", VERIF.lower())
        self.assertIn("canine lymphoma", VERIF.lower())
        self.assertIn("not a chop table", VERIF.lower())
        self.assertIn("canine mct", VERIF.lower())
        self.assertIn("not a grade table", VERIF.lower())
        self.assertIn("canine agasaca", VERIF.lower())
        self.assertIn("not hyperca-alone", VERIF.lower())
        self.assertIn("canine oral melanoma", VERIF.lower())
        self.assertIn("not a dental tartar", VERIF.lower())
        self.assertIn("feline oral scc", VERIF.lower())
        self.assertIn("not a loose-tooth extraction", VERIF.lower())
        self.assertIn("not pulmonary-nodules-alone", VERIF.lower())
        self.assertIn("not a splint-and-home", VERIF.lower())
        self.assertIn("canine hemangiosarcoma", VERIF.lower())
        self.assertIn("not a wait-and-see hemoabdomen", VERIF.lower())
        self.assertIn("canine mammary carcinoma", VERIF.lower())
        self.assertIn("not a cyst-and-home", VERIF.lower())
        self.assertIn("feline ibd vs gi lymphoma", VERIF.lower())
        self.assertIn("not a steroid-responsive diarrhea", VERIF.lower())
        self.assertIn("feline ckd", VERIF.lower())
        self.assertIn("not a fluids-only night", VERIF.lower())
        self.assertIn("canine pancreatitis", VERIF.lower())
        self.assertIn("not a snap-alone", VERIF.lower())
        self.assertIn("canine epi", VERIF.lower())
        self.assertIn("not a bland-diet", VERIF.lower())
        self.assertIn("canine tracheal collapse", VERIF.lower())
        self.assertIn("not a lasix night", VERIF.lower())
        self.assertIn("canine boas", VERIF.lower())
        self.assertIn("not a wait-and-see stertor", VERIF.lower())
        self.assertIn("canine megaesophagus", VERIF.lower())
        self.assertIn("not a pneumonia-alone", VERIF.lower())
        self.assertIn("canine vascular ring", VERIF.lower())
        self.assertIn("not a megaesophagus-alone", VERIF.lower())
        self.assertIn("canine esophageal fb", VERIF.lower())
        self.assertIn("canine esophageal stricture", VERIF.lower())
        self.assertIn("canine esophagitis", VERIF.lower())
        self.assertIn("canine cricopharyngeal achalasia", VERIF.lower())
        self.assertIn("canine hiatal hernia", VERIF.lower())
        self.assertIn("canine ppdh", VERIF.lower())
        self.assertIn("not a hiatal-alone", VERIF.lower())
        self.assertIn("canine traumatic dh", VERIF.lower())
        self.assertIn("not a ppdh-alone", VERIF.lower())
        self.assertIn("canine umbilical hernia", VERIF.lower())
        self.assertIn("not a dh-alone", VERIF.lower())
        self.assertIn("canine inguinal hernia", VERIF.lower())
        self.assertIn("not an umbilical-alone", VERIF.lower())
        self.assertIn("canine linear fb", VERIF.lower())
        self.assertIn("not an esophageal-fb-alone", VERIF.lower())
        self.assertIn("canine intussusception", VERIF.lower())
        self.assertIn("not a linear-fb-alone", VERIF.lower())
        self.assertIn("canine mesenteric volvulus", VERIF.lower())
        self.assertIn("not an intussusception-alone", VERIF.lower())
        self.assertIn("canine pyloric stenosis", VERIF.lower())
        self.assertIn("not a gdv-alone", VERIF.lower())
        self.assertIn("canine gastric ulcer", VERIF.lower())
        self.assertIn("not an addison-alone", VERIF.lower())
        self.assertIn("canine gi perforation", VERIF.lower())
        self.assertIn("not an ulcer-alone", VERIF.lower())
        self.assertIn("canine gastritis", VERIF.lower())
        self.assertIn("canine helicobacter infection", VERIF.lower())
        self.assertIn("not a gastritis-alone", VERIF.lower())
        self.assertIn("canine gastric fb", VERIF.lower())
        self.assertIn("canine intestinal fb", VERIF.lower())
        self.assertIn("not a gastric-fb-alone", VERIF.lower())
        self.assertIn("canine colonic fb", VERIF.lower())
        self.assertIn("not an intestinal-fb-alone", VERIF.lower())
        self.assertIn("feline trichobezoar", VERIF.lower())
        self.assertIn("not a gastric-fb-alone", VERIF.lower())
        self.assertIn("feline megacolon", VERIF.lower())
        self.assertIn("not a colonic-fb-alone", VERIF.lower())
        self.assertIn("feline colitis", VERIF.lower())
        self.assertIn("not a megacolon-alone", VERIF.lower())
        self.assertIn("feline tritrichomonas", VERIF.lower())
        self.assertIn("not a colitis-alone", VERIF.lower())
        self.assertIn("feline giardia", VERIF.lower())
        self.assertIn("not a tritrichomonas-alone", VERIF.lower())
        self.assertIn("feline cryptosporidium", VERIF.lower())
        self.assertIn("not a giardia-alone", VERIF.lower())
        self.assertIn("feline doxycycline esophagitis", VERIF.lower())
        self.assertIn("not a stricture-alone", VERIF.lower())
        self.assertIn("canine metronidazole neurotoxicity", VERIF.lower())
        self.assertIn("not a vestibular-alone", VERIF.lower())
        self.assertIn("canine nsaid-steroid stack", VERIF.lower())
        self.assertIn("not an ulcer-alone", VERIF.lower())
        self.assertIn("canine fluoroquinolone chelation", VERIF.lower())
        self.assertIn("not a sucralfate-alone", VERIF.lower())
        self.assertIn("canine fluoroquinolone-theophylline stack", VERIF.lower())
        self.assertIn("not a chelation-alone", VERIF.lower())
        self.assertIn("canine fluoroquinolone-cyclosporine stack", VERIF.lower())
        self.assertIn("not a theophylline-alone", VERIF.lower())
        self.assertIn("feline enrofloxacin retina", VERIF.lower())
        self.assertIn("not a sards-alone", VERIF.lower())
        self.assertIn("canine fluoroquinolone cartilage", VERIF.lower())
        self.assertIn("not an adult uti-alone", VERIF.lower())
        self.assertIn("canine fluoroquinolone pregnancy", VERIF.lower())
        self.assertIn("not a pyometra-alone", VERIF.lower())
        self.assertIn("canine pradofloxacin", VERIF.lower())
        self.assertIn("not a baytril-alone", VERIF.lower())
        self.assertIn("canine fluoroquinolone gaba", VERIF.lower())
        self.assertIn("not a seizure-alone", VERIF.lower())
        self.assertIn("canine ciprofloxacin colitis", VERIF.lower())
        self.assertIn("not an ahds-alone", VERIF.lower())

    def test_vetspire_macros_are_paste_ready_and_not_a_login(self):
        self.assertIn("do not login to vetspire", MACRO.lower())
        self.assertIn("do not auto-apply throughout", MACRO.lower())
        self.assertIn("{{patient.name}}", MACRO)
        self.assertIn("`ddx-master`", MACRO)
        self.assertIn("`dc-master`", MACRO)
        self.assertIn("`ddx-addison`", MACRO)
        self.assertIn("`dc-uo`", MACRO)
        self.assertIn("household siblings are two patients", MACRO.lower())
        self.assertIn("`ddx-anax`", MACRO)
        self.assertIn("`dc-anax`", MACRO)
        self.assertIn("`ddx-imha`", MACRO)
        self.assertIn("`dc-imha`", MACRO)
        self.assertIn("`ddx-tbi`", MACRO)
        self.assertIn("`dc-tbi`", MACRO)
        self.assertIn("`ddx-sepsis`", MACRO)
        self.assertIn("`dc-sepsis`", MACRO)
        self.assertIn("`dc-resp`", MACRO)
        self.assertIn("name the space before the syringe", MACRO.lower())
        self.assertIn("`ddx-ahds`", MACRO)
        self.assertIn("`dc-parvo`", MACRO)
        self.assertIn("`ddx-eclampsia`", MACRO)
        self.assertIn("`dc-eclampsia`", MACRO)
        self.assertIn("`ddx-dystocia`", MACRO)
        self.assertIn("`dc-dystocia`", MACRO)
        self.assertIn("`ddx-larpar`", MACRO)
        self.assertIn("`dc-larpar`", MACRO)
        self.assertIn("`ddx-hypogly`", MACRO)
        self.assertIn("`dc-hypogly`", MACRO)
        self.assertIn("`ddx-txrxn`", MACRO)
        self.assertIn("`dc-txrxn`", MACRO)
        self.assertIn("`ddx-vest`", MACRO)
        self.assertIn("`dc-vest`", MACRO)
        self.assertIn("`ddx-snake`", MACRO)
        self.assertIn("`dc-snake`", MACRO)
        self.assertIn("`ddx-he`", MACRO)
        self.assertIn("`dc-he`", MACRO)
        self.assertIn("`ddx-propto`", MACRO)
        self.assertIn("`dc-propto`", MACRO)
        self.assertIn("`ddx-neonate`", MACRO)
        self.assertIn("`dc-neonate`", MACRO)
        self.assertIn("`ddx-mastitis`", MACRO)
        self.assertIn("`dc-mastitis`", MACRO)
        self.assertIn("`ddx-glaucoma`", MACRO)
        self.assertIn("`dc-glaucoma`", MACRO)
        self.assertIn("`ddx-hyperca`", MACRO)
        self.assertIn("`dc-hyperca`", MACRO)
        self.assertIn("`dc-uti`", MACRO)
        self.assertIn("uti does not close hypercalcemia", MACRO.lower())
        self.assertIn("`ddx-uveitis`", MACRO)
        self.assertIn("`dc-uveitis`", MACRO)
        self.assertIn("`ddx-lenslux`", MACRO)
        self.assertIn("`dc-lenslux`", MACRO)
        self.assertIn("latanoprost / miotics", MACRO.lower())
        self.assertIn("`ddx-hyphema`", MACRO)
        self.assertIn("`dc-hyphema`", MACRO)
        self.assertIn("`ddx-corneal`", MACRO)
        self.assertIn("`dc-corneal`", MACRO)
        self.assertIn("hyphema is a sign, not a diagnosis", MACRO.lower())
        self.assertIn("`ddx-sards`", MACRO)
        self.assertIn("`dc-sards`", MACRO)
        self.assertIn("do not: call it sards without an erg", MACRO.lower())
        self.assertIn("`ddx-eyelid`", MACRO)
        self.assertIn("`dc-eyelid`", MACRO)
        self.assertIn("glue-and-home a margin cut", MACRO.lower())
        self.assertIn("`ddx-chemeye`", MACRO)
        self.assertIn("`dc-chemeye`", MACRO)
        self.assertIn("do not: neutralize", MACRO.lower())
        self.assertIn("`ddx-melt`", MACRO)
        self.assertIn("`dc-melt`", MACRO)
        self.assertIn("do not: send a melting eye home", MACRO.lower())
        self.assertIn("`ddx-anes`", MACRO)
        self.assertIn("`dc-anes`", MACRO)
        self.assertIn("recovery is still anesthesia", MACRO.lower())
        self.assertIn("`ddx-indolent`", MACRO)
        self.assertIn("`dc-indolent`", MACRO)
        self.assertIn("do not: grid a cat", MACRO.lower())
        self.assertIn("`ddx-seq`", MACRO)
        self.assertIn("`dc-seq`", MACRO)
        self.assertIn("do not: pick or peel it", MACRO.lower())
        self.assertIn("`ddx-fhv`", MACRO)
        self.assertIn("`dc-fhv`", MACRO)
        self.assertIn("do not: steroid a stain-positive / fhv ulcer", MACRO.lower())
        self.assertIn("`ddx-fek`", MACRO)
        self.assertIn("`dc-fek`", MACRO)
        self.assertIn("do not: steroid a stain-positive cornea", MACRO.lower())
        self.assertIn("`ddx-kcs`", MACRO)
        self.assertIn("`dc-kcs`", MACRO)
        self.assertIn("do not: send home as conjunctivitis", MACRO.lower())
        self.assertIn("`ddx-cherry`", MACRO)
        self.assertIn("`dc-cherry`", MACRO)
        self.assertIn("do not: excise it", MACRO.lower())
        self.assertIn("`ddx-dacryo`", MACRO)
        self.assertIn("`dc-dacryo`", MACRO)
        self.assertIn("do not: send home as conjunctivitis", MACRO.lower())
        self.assertIn("`ddx-orbit`", MACRO)
        self.assertIn("`dc-orbit`", MACRO)
        self.assertIn("do not: send home as conjunctivitis", MACRO.lower())
        self.assertIn("`ddx-mmm`", MACRO)
        self.assertIn("`dc-mmm`", MACRO)
        self.assertIn("do not: pry the jaw open", MACRO.lower())
        self.assertIn("`ddx-tetanus`", MACRO)
        self.assertIn("`dc-tetanus`", MACRO)
        self.assertIn("do not: pry the jaw open", MACRO.lower())
        self.assertIn("just lockjaw", MACRO.lower())
        self.assertIn("`ddx-tick`", MACRO)
        self.assertIn("`dc-tick`", MACRO)
        self.assertIn("`ddx-botul`", MACRO)
        self.assertIn("`dc-botul`", MACRO)
        self.assertIn("search the whole coat", MACRO.lower())
        self.assertIn("just tired", MACRO.lower())
        self.assertIn("`ddx-apn`", MACRO)
        self.assertIn("`dc-apn`", MACRO)
        self.assertIn("`ddx-mg`", MACRO)
        self.assertIn("`dc-mg`", MACRO)
        self.assertIn("steroids are not helpful", MACRO.lower())
        self.assertIn("just gi", MACRO.lower())
        self.assertIn("`ddx-trigem`", MACRO)
        self.assertIn("`dc-trigem`", MACRO)
        self.assertIn("cannot close", MACRO.lower())
        self.assertIn("send home as picky", MACRO.lower())
        self.assertIn("`ddx-2m`", MACRO)
        self.assertIn("`dc-2m`", MACRO)
        self.assertIn("harvest 1:100 / 1:500", MACRO.lower())
        self.assertIn("post-steroid negative", MACRO.lower())
        self.assertIn("`ddx-face`", MACRO)
        self.assertIn("`dc-face`", MACRO)
        self.assertIn("horner can blink", MACRO.lower())
        self.assertIn("just a droopy face", MACRO.lower())
        self.assertIn("`ddx-polyp`", MACRO)
        self.assertIn("`dc-polyp`", MACRO)
        self.assertIn("just uri", MACRO.lower())
        self.assertIn("retract the soft palate", MACRO.lower())
        self.assertIn("`ddx-horner`", MACRO)
        self.assertIn("`dc-horner`", MACRO)
        self.assertIn("they can blink", MACRO.lower())
        self.assertIn("just a small pupil", MACRO.lower())
        self.assertIn("`ddx-aniso`", MACRO)
        self.assertIn("`dc-aniso`", MACRO)
        self.assertIn("just a funny pupil", MACRO.lower())
        self.assertIn("which pupil is wrong", MACRO.lower())
        self.assertIn("`ddx-optic`", MACRO)
        self.assertIn("`dc-optic`", MACRO)
        self.assertIn("not cortex", MACRO.lower())
        self.assertIn("normal disc", MACRO.lower())
        self.assertIn("`ddx-cortex`", MACRO)
        self.assertIn("`dc-cortex`", MACRO)
        self.assertIn("post-ictal hour clock", MACRO.lower())
        self.assertIn("just-seized blind dog", MACRO.lower())
        self.assertIn("`ddx-htn`", MACRO)
        self.assertIn("`dc-htn`", MACRO)
        self.assertIn("bouncing cuff", MACRO.lower())
        self.assertIn("not a water-pill", MACRO.lower())
        self.assertIn("`ddx-phtn`", MACRO)
        self.assertIn("`dc-phtn`", MACRO)
        self.assertIn("not a pa catheter", MACRO.lower())
        self.assertIn("not the same as high blood pressure", MACRO.lower())
        self.assertIn("`ddx-caval`", MACRO)
        self.assertIn("`dc-caval`", MACRO)
        self.assertIn("not a simple bladder infection", MACRO.lower())
        self.assertIn("yank and lacerate", MACRO.lower())
        self.assertIn("`ddx-hard`", MACRO)
        self.assertIn("`dc-hard`", MACRO)
        self.assertIn("not a dog arsenic", MACRO.lower())
        self.assertIn("both can lie", MACRO.lower())
        self.assertIn("`ddx-pte`", MACRO)
        self.assertIn("`dc-pte`", MACRO)
        self.assertIn("not the same as a clot in the back legs", MACRO.lower())
        self.assertIn("use warfarin", MACRO.lower())
        self.assertIn("`ddx-pln`", MACRO)
        self.assertIn("`dc-pln`", MACRO)
        self.assertIn("not “just a liver problem”", MACRO.lower())
        self.assertIn("treat upc > 2 as proof", MACRO.lower())
        self.assertIn("`ddx-ple`", MACRO)
        self.assertIn("`dc-ple`", MACRO)
        self.assertIn("losing protein through the gut", MACRO.lower())
        self.assertIn("weeks-long diet trial", MACRO.lower())
        self.assertIn("`ddx-gbm`", MACRO)
        self.assertIn("`dc-gbm`", MACRO)
        self.assertIn("not “just hepatitis”", MACRO.lower())
        self.assertIn("cholecystocentesis if mucocele is suspected", MACRO.lower())
        self.assertIn("`ddx-cchs`", MACRO)
        self.assertIn("`dc-cchs`", MACRO)
        self.assertIn("not a dog gallbladder", MACRO.lower())
        self.assertIn("dexsp / pred as the night plan", MACRO.lower())
        self.assertIn("`ddx-hl`", MACRO)
        self.assertIn("`dc-hl`", MACRO)
        self.assertIn("just picky", MACRO.lower())
        self.assertIn("hang dextrose", MACRO.lower())
        self.assertIn("`ddx-lepto`", MACRO)
        self.assertIn("`dc-lepto`", MACRO)
        self.assertIn("people can catch it from urine", MACRO.lower())
        self.assertIn("skip doxy after penicillin", MACRO.lower())
        self.assertIn("`ddx-ehr`", MACRO)
        self.assertIn("`dc-ehr`", MACRO)
        self.assertIn("do not catch this from the dog", MACRO.lower())
        self.assertIn("well 4dx as active infection", MACRO.lower())
        self.assertIn("`ddx-lyme`", MACRO)
        self.assertIn("`dc-lyme`", MACRO)
        self.assertIn("do not catch lyme from the dog", MACRO.lower())
        self.assertIn("well lyme+ as active infection", MACRO.lower())
        self.assertIn("`ddx-ivdd`", MACRO)
        self.assertIn("`dc-ivdd`", MACRO)
        self.assertIn("send knuckling home as arthritis", MACRO.lower())
        self.assertIn("mistake withdrawal for deep pain", MACRO.lower())
        self.assertIn("`ddx-babe`", MACRO)
        self.assertIn("`dc-babe`", MACRO)
        self.assertIn("pred a piroplasm as primary imha", MACRO.lower())
        self.assertIn("do not catch this from the dog", MACRO.lower())
        self.assertIn("`ddx-cytx`", MACRO)
        self.assertIn("`dc-cytx`", MACRO)
        self.assertIn("imidocarb as the night plan", MACRO.lower())
        self.assertIn("should not donate blood", MACRO.lower())
        self.assertIn("`ddx-fia`", MACRO)
        self.assertIn("`dc-fia`", MACRO)
        self.assertIn("treat a well pcr-positive cat", MACRO.lower())
        self.assertIn("water after the tablet", MACRO.lower())
        self.assertIn("`ddx-bart`", MACRO)
        self.assertIn("`dc-bart`", MACRO)
        self.assertIn("treat a well bartonella-positive cat", MACRO.lower())
        self.assertIn("catch this from a titer", MACRO.lower())
        self.assertIn("`ddx-bru`", MACRO)
        self.assertIn("`dc-bru`", MACRO)
        self.assertIn("treat brucella as a doxy-and-clear", MACRO.lower())
        self.assertIn("test every disco dog for brucella", MACRO.lower())
        self.assertIn("`ddx-blast`", MACRO)
        self.assertIn("`dc-blast`", MACRO)
        self.assertIn("catch this from the dog", MACRO.lower())
        self.assertIn("midtown is not the river-basin default", MACRO.lower())
        self.assertIn("`ddx-crypto`", MACRO)
        self.assertIn("`dc-crypto`", MACRO)
        self.assertIn("no flucytosine in dogs", MACRO.lower())
        self.assertIn("roman-nose cat home as just a cold", MACRO.lower())
        self.assertIn("`ddx-histo`", MACRO)
        self.assertIn("`dc-histo`", MACRO)
        self.assertIn("tiny yeasts inside macrophages", MACRO.lower())
        self.assertIn("warn the lab", MACRO.lower())
        self.assertIn("`ddx-cocci`", MACRO)
        self.assertIn("`dc-cocci`", MACRO)
        self.assertIn("midtown is not the desert default", MACRO.lower())
        self.assertIn("compounded bulk itra", MACRO.lower())
        self.assertIn("`ddx-asp`", MACRO)
        self.assertIn("`dc-asp`", MACRO)
        self.assertIn("`ddx-nmass`", MACRO)
        self.assertIn("`dc-nmass`", MACRO)
        self.assertIn("`ddx-lmass`", MACRO)
        self.assertIn("`dc-lmass`", MACRO)
        self.assertIn("`ddx-pmet`", MACRO)
        self.assertIn("`dc-pmet`", MACRO)
        self.assertIn("`ddx-osa`", MACRO)
        self.assertIn("`dc-osa`", MACRO)
        self.assertIn("`ddx-jtap`", MACRO)
        self.assertIn("`dc-jtap`", MACRO)
        self.assertIn("`ddx-impa`", MACRO)
        self.assertIn("`dc-impa`", MACRO)
        self.assertIn("`ddx-ie`", MACRO)
        self.assertIn("`dc-ie`", MACRO)
        self.assertIn("`ddx-fuo`", MACRO)
        self.assertIn("`dc-fuo`", MACRO)
        self.assertIn("`ddx-fip`", MACRO)
        self.assertIn("`dc-fip`", MACRO)
        self.assertIn("`ddx-srma`", MACRO)
        self.assertIn("`dc-srma`", MACRO)
        self.assertIn("`ddx-gme`", MACRO)
        self.assertIn("`dc-gme`", MACRO)
        self.assertIn("`ddx-nme`", MACRO)
        self.assertIn("`dc-nme`", MACRO)
        self.assertIn("`ddx-oto`", MACRO)
        self.assertIn("`dc-oto`", MACRO)
        self.assertIn("`ddx-hydro`", MACRO)
        self.assertIn("`dc-hydro`", MACRO)
        self.assertIn("`ddx-hydran`", MACRO)
        self.assertIn("`dc-hydran`", MACRO)
        self.assertIn("`ddx-chypo`", MACRO)
        self.assertIn("`dc-chypo`", MACRO)
        self.assertIn("`ddx-coms`", MACRO)
        self.assertIn("`dc-coms`", MACRO)
        self.assertIn("`ddx-abiot`", MACRO)
        self.assertIn("`dc-abiot`", MACRO)
        self.assertIn("`ddx-hypomy`", MACRO)
        self.assertIn("`dc-hypomy`", MACRO)
        self.assertIn("`ddx-shaker`", MACRO)
        self.assertIn("`dc-shaker`", MACRO)
        self.assertIn("`ddx-nad`", MACRO)
        self.assertIn("`dc-nad`", MACRO)
        self.assertIn("`ddx-bandera`", MACRO)
        self.assertIn("`dc-bandera`", MACRO)
        self.assertIn("`ddx-lem`", MACRO)
        self.assertIn("`dc-lem`", MACRO)
        self.assertIn("`ddx-hatax`", MACRO)
        self.assertIn("`dc-hatax`", MACRO)
        self.assertIn("`ddx-afghan`", MACRO)
        self.assertIn("`dc-afghan`", MACRO)
        self.assertIn("`ddx-dm`", MACRO)
        self.assertIn("`dc-dm`", MACRO)
        self.assertIn("`ddx-boxax`", MACRO)
        self.assertIn("`dc-boxax`", MACRO)
        self.assertIn("`ddx-wobbler`", MACRO)
        self.assertIn("`dc-wobbler`", MACRO)
        self.assertIn("`ddx-dlss`", MACRO)
        self.assertIn("`dc-dlss`", MACRO)
        self.assertIn("`ddx-aalux`", MACRO)
        self.assertIn("`dc-aalux`", MACRO)
        self.assertIn("`ddx-arach`", MACRO)
        self.assertIn("`dc-arach`", MACRO)
        self.assertIn("`ddx-hemiv`", MACRO)
        self.assertIn("`dc-hemiv`", MACRO)
        self.assertIn("`ddx-caphyp`", MACRO)
        self.assertIn("`dc-caphyp`", MACRO)
        self.assertIn("`ddx-mce`", MACRO)
        self.assertIn("`dc-mce`", MACRO)
        self.assertIn("`ddx-dysraph`", MACRO)
        self.assertIn("`dc-dysraph`", MACRO)
        self.assertIn("`ddx-spinab`", MACRO)
        self.assertIn("`dc-spinab`", MACRO)
        self.assertIn("`ddx-tether`", MACRO)
        self.assertIn("`dc-tether`", MACRO)
        self.assertIn("`ddx-pilo`", MACRO)
        self.assertIn("`dc-pilo`", MACRO)
        self.assertIn("`ddx-sma`", MACRO)
        self.assertIn("`dc-sma`", MACRO)
        self.assertIn("`ddx-pdemy`", MACRO)
        self.assertIn("`dc-pdemy`", MACRO)
        self.assertIn("`ddx-alex`", MACRO)
        self.assertIn("`dc-alex`", MACRO)
        self.assertIn("`ddx-globoid`", MACRO)
        self.assertIn("`dc-globoid`", MACRO)
        self.assertIn("`ddx-ganglio`", MACRO)
        self.assertIn("`dc-ganglio`", MACRO)
        self.assertIn("`ddx-manno`", MACRO)
        self.assertIn("`dc-manno`", MACRO)
        self.assertIn("`ddx-cln`", MACRO)
        self.assertIn("`dc-cln`", MACRO)
        self.assertIn("`ddx-mps`", MACRO)
        self.assertIn("`dc-mps`", MACRO)
        self.assertIn("`ddx-glyco`", MACRO)
        self.assertIn("`dc-glyco`", MACRO)
        self.assertIn("`ddx-ml2`", MACRO)
        self.assertIn("`dc-ml2`", MACRO)
        self.assertIn("`ddx-lafora`", MACRO)
        self.assertIn("`dc-lafora`", MACRO)
        self.assertIn("`ddx-npc`", MACRO)
        self.assertIn("`dc-npc`", MACRO)
        self.assertIn("`ddx-gaucher`", MACRO)
        self.assertIn("`dc-gaucher`", MACRO)
        self.assertIn("`ddx-fuco`", MACRO)
        self.assertIn("`dc-fuco`", MACRO)
        self.assertIn("`ddx-bman`", MACRO)
        self.assertIn("`dc-bman`", MACRO)
        self.assertIn("`ddx-cmsd`", MACRO)
        self.assertIn("`dc-cmsd`", MACRO)
        self.assertIn("`ddx-chrom`", MACRO)
        self.assertIn("`dc-chrom`", MACRO)
        self.assertIn("`ddx-msnd`", MACRO)
        self.assertIn("`dc-msnd`", MACRO)
        self.assertIn("`ddx-mfe`", MACRO)
        self.assertIn("`dc-mfe`", MACRO)
        self.assertIn("`ddx-dalv`", MACRO)
        self.assertIn("`dc-dalv`", MACRO)
        self.assertIn("`ddx-saxon`", MACRO)
        self.assertIn("`dc-saxon`", MACRO)
        self.assertIn("`ddx-spong`", MACRO)
        self.assertIn("`dc-spong`", MACRO)
        self.assertIn("`ddx-hqam`", MACRO)
        self.assertIn("`dc-hqam`", MACRO)
        self.assertIn("`ddx-ahe`", MACRO)
        self.assertIn("`dc-ahe`", MACRO)
        self.assertIn("`ddx-deen`", MACRO)
        self.assertIn("`dc-deen`", MACRO)
        self.assertIn("`ddx-l2hga`", MACRO)
        self.assertIn("`dc-l2hga`", MACRO)
        self.assertIn("`ddx-nepo`", MACRO)
        self.assertIn("`dc-nepo`", MACRO)
        self.assertIn("`ddx-liss`", MACRO)
        self.assertIn("`dc-liss`", MACRO)
        self.assertIn("`ddx-pend`", MACRO)
        self.assertIn("`dc-pend`", MACRO)
        self.assertIn("`ddx-deaf`", MACRO)
        self.assertIn("`dc-deaf`", MACRO)
        self.assertIn("`ddx-poly`", MACRO)
        self.assertIn("`dc-poly`", MACRO)
        self.assertIn("`ddx-pdys`", MACRO)
        self.assertIn("`dc-pdys`", MACRO)
        self.assertIn("`ddx-narc`", MACRO)
        self.assertIn("`dc-narc`", MACRO)
        self.assertIn("`ddx-dandy`", MACRO)
        self.assertIn("`dc-dandy`", MACRO)
        self.assertIn("`ddx-conglp`", MACRO)
        self.assertIn("`dc-conglp`", MACRO)
        self.assertIn("`ddx-cmg`", MACRO)
        self.assertIn("`dc-cmg`", MACRO)
        self.assertIn("`ddx-cmyo`", MACRO)
        self.assertIn("`dc-cmyo`", MACRO)
        self.assertIn("`ddx-cmega`", MACRO)
        self.assertIn("`dc-cmega`", MACRO)
        self.assertIn("`ddx-leon`", MACRO)
        self.assertIn("`dc-leon`", MACRO)
        self.assertIn("`ddx-tmhn`", MACRO)
        self.assertIn("`dc-tmhn`", MACRO)
        self.assertIn("`ddx-hchylo`", MACRO)
        self.assertIn("`dc-hchylo`", MACRO)
        self.assertIn("`ddx-mls`", MACRO)
        self.assertIn("`dc-mls`", MACRO)
        self.assertIn("`ddx-ampn`", MACRO)
        self.assertIn("`dc-ampn`", MACRO)
        self.assertIn("`ddx-phox`", MACRO)
        self.assertIn("`dc-phox`", MACRO)
        self.assertIn("`ddx-lhsn`", MACRO)
        self.assertIn("`dc-lhsn`", MACRO)
        self.assertIn("`ddx-bcsn`", MACRO)
        self.assertIn("`dc-bcsn`", MACRO)
        self.assertIn("`ddx-psn`", MACRO)
        self.assertIn("`dc-psn`", MACRO)
        self.assertIn("`ddx-bengpn`", MACRO)
        self.assertIn("`dc-bengpn`", MACRO)
        self.assertIn("`ddx-cpd`", MACRO)
        self.assertIn("`dc-cpd`", MACRO)
        self.assertIn("`ddx-lppn`", MACRO)
        self.assertIn("`dc-lppn`", MACRO)
        self.assertIn("`ddx-pilose`", MACRO)
        self.assertIn("`dc-pilose`", MACRO)
        self.assertIn("`ddx-cmm1`", MACRO)
        self.assertIn("`dc-cmm1`", MACRO)
        self.assertIn("`ddx-fam8a1`", MACRO)
        self.assertIn("`dc-fam8a1`", MACRO)
        self.assertIn("`ddx-rab24`", MACRO)
        self.assertIn("`dc-rab24`", MACRO)
        self.assertIn("`ddx-ralgapa1`", MACRO)
        self.assertIn("`dc-ralgapa1`", MACRO)
        self.assertIn("`ddx-sdca2`", MACRO)
        self.assertIn("`dc-sdca2`", MACRO)
        self.assertIn("`ddx-selenop`", MACRO)
        self.assertIn("`dc-selenop`", MACRO)
        self.assertIn("`ddx-kcnip4`", MACRO)
        self.assertIn("`dc-kcnip4`", MACRO)
        self.assertIn("`ddx-pnpla8`", MACRO)
        self.assertIn("`dc-pnpla8`", MACRO)
        self.assertIn("`ddx-itpr1`", MACRO)
        self.assertIn("`dc-itpr1`", MACRO)
        self.assertIn("`ddx-sptbn2`", MACRO)
        self.assertIn("`dc-sptbn2`", MACRO)
        self.assertIn("`ddx-sel1l`", MACRO)
        self.assertIn("`dc-sel1l`", MACRO)
        self.assertIn("`ddx-atg4d`", MACRO)
        self.assertIn("`dc-atg4d`", MACRO)
        self.assertIn("`ddx-snx14`", MACRO)
        self.assertIn("`dc-snx14`", MACRO)
        self.assertIn("`ddx-scn8a`", MACRO)
        self.assertIn("`dc-scn8a`", MACRO)
        self.assertIn("`ddx-hypothyroid`", MACRO)
        self.assertIn("`dc-hypothyroid`", MACRO)
        self.assertIn("`ddx-hac`", MACRO)
        self.assertIn("`dc-hac`", MACRO)
        self.assertIn("`ddx-hyperthyroid`", MACRO)
        self.assertIn("`dc-hyperthyroid`", MACRO)
        self.assertIn("`ddx-felv`", MACRO)
        self.assertIn("`dc-felv`", MACRO)
        self.assertIn("`ddx-vax`", MACRO)
        self.assertIn("`dc-vax`", MACRO)
        self.assertIn("`ddx-itp`", MACRO)
        self.assertIn("`dc-itp`", MACRO)
        self.assertIn("`ddx-diabetes`", MACRO)
        self.assertIn("`dc-diabetes`", MACRO)
        self.assertIn("`ddx-lymphoma`", MACRO)
        self.assertIn("`dc-lymphoma`", MACRO)
        self.assertIn("`ddx-mct`", MACRO)
        self.assertIn("`dc-mct`", MACRO)
        self.assertIn("`ddx-agasaca`", MACRO)
        self.assertIn("`dc-agasaca`", MACRO)
        self.assertIn("`ddx-melanoma`", MACRO)
        self.assertIn("`dc-melanoma`", MACRO)
        self.assertIn("`ddx-oralscc`", MACRO)
        self.assertIn("`dc-oralscc`", MACRO)
        self.assertIn("`ddx-hsa`", MACRO)
        self.assertIn("`dc-hsa`", MACRO)
        self.assertIn("`ddx-mamca`", MACRO)
        self.assertIn("`dc-mamca`", MACRO)
        self.assertIn("`ddx-ibd`", MACRO)
        self.assertIn("`dc-ibd`", MACRO)
        self.assertIn("`ddx-ckd`", MACRO)
        self.assertIn("`dc-ckd`", MACRO)
        self.assertIn("`ddx-panc`", MACRO)
        self.assertIn("`dc-panc`", MACRO)
        self.assertIn("`ddx-exocrine`", MACRO)
        self.assertIn("`dc-exocrine`", MACRO)
        self.assertIn("`ddx-tcoll`", MACRO)
        self.assertIn("`dc-tcoll`", MACRO)
        self.assertIn("`ddx-boas`", MACRO)
        self.assertIn("`dc-boas`", MACRO)
        self.assertIn("`ddx-megaeso`", MACRO)
        self.assertIn("`dc-megaeso`", MACRO)
        self.assertIn("`ddx-praa`", MACRO)
        self.assertIn("`dc-praa`", MACRO)
        self.assertIn("`ddx-esofb`", MACRO)
        self.assertIn("`dc-esofb`", MACRO)
        self.assertIn("`ddx-esostr`", MACRO)
        self.assertIn("`dc-esostr`", MACRO)
        self.assertIn("`ddx-esophagitis`", MACRO)
        self.assertIn("`dc-esophagitis`", MACRO)
        self.assertIn("`ddx-cricoph`", MACRO)
        self.assertIn("`dc-cricoph`", MACRO)
        self.assertIn("`ddx-hiatal`", MACRO)
        self.assertIn("`dc-hiatal`", MACRO)
        self.assertIn("`ddx-ppdh`", MACRO)
        self.assertIn("`dc-ppdh`", MACRO)
        self.assertIn("`ddx-dh`", MACRO)
        self.assertIn("`dc-dh`", MACRO)
        self.assertIn("`ddx-umbilical`", MACRO)
        self.assertIn("`dc-umbilical`", MACRO)
        self.assertIn("`ddx-inguinal`", MACRO)
        self.assertIn("`dc-inguinal`", MACRO)
        self.assertIn("`ddx-linfb`", MACRO)
        self.assertIn("`dc-linfb`", MACRO)
        self.assertIn("`ddx-intuss`", MACRO)
        self.assertIn("`dc-intuss`", MACRO)
        self.assertIn("`ddx-mvolv`", MACRO)
        self.assertIn("`dc-mvolv`", MACRO)
        self.assertIn("`ddx-pyloric`", MACRO)
        self.assertIn("`dc-pyloric`", MACRO)
        self.assertIn("`ddx-gulcer`", MACRO)
        self.assertIn("`dc-gulcer`", MACRO)
        self.assertIn("`ddx-giperf`", MACRO)
        self.assertIn("`dc-giperf`", MACRO)
        self.assertIn("`ddx-gastritis`", MACRO)
        self.assertIn("`dc-gastritis`", MACRO)
        self.assertIn("`ddx-helico`", MACRO)
        self.assertIn("`dc-helico`", MACRO)
        self.assertIn("`ddx-gastfb`", MACRO)
        self.assertIn("`dc-gastfb`", MACRO)
        self.assertIn("`ddx-intfb`", MACRO)
        self.assertIn("`dc-intfb`", MACRO)
        self.assertIn("`ddx-colfb`", MACRO)
        self.assertIn("`dc-colfb`", MACRO)
        self.assertIn("`ddx-tricho`", MACRO)
        self.assertIn("`dc-tricho`", MACRO)
        self.assertIn("`ddx-megacol`", MACRO)
        self.assertIn("`dc-megacol`", MACRO)
        self.assertIn("`ddx-colitis`", MACRO)
        self.assertIn("`dc-colitis`", MACRO)
        self.assertIn("`ddx-tritrich`", MACRO)
        self.assertIn("`dc-tritrich`", MACRO)
        self.assertIn("`ddx-giardia`", MACRO)
        self.assertIn("`dc-giardia`", MACRO)
        self.assertIn("`ddx-cryptosp`", MACRO)
        self.assertIn("`dc-cryptosp`", MACRO)
        self.assertIn("`ddx-doxyeso`", MACRO)
        self.assertIn("`dc-doxyeso`", MACRO)
        self.assertIn("`ddx-metrotox`", MACRO)
        self.assertIn("`dc-metrotox`", MACRO)
        self.assertIn("`ddx-nsaidster`", MACRO)
        self.assertIn("`dc-nsaidster`", MACRO)
        self.assertIn("`ddx-fqsuc`", MACRO)
        self.assertIn("`dc-fqsuc`", MACRO)
        self.assertIn("`ddx-fqtheo`", MACRO)
        self.assertIn("`dc-fqtheo`", MACRO)
        self.assertIn("`ddx-fqcyclo`", MACRO)
        self.assertIn("`dc-fqcyclo`", MACRO)
        self.assertIn("`ddx-enroret`", MACRO)
        self.assertIn("`dc-enroret`", MACRO)
        self.assertIn("`ddx-fqcart`", MACRO)
        self.assertIn("`dc-fqcart`", MACRO)
        self.assertIn("`ddx-fqpreg`", MACRO)
        self.assertIn("`dc-fqpreg`", MACRO)
        self.assertIn("`ddx-prado`", MACRO)
        self.assertIn("`dc-prado`", MACRO)
        self.assertIn("`ddx-fqgaba`", MACRO)
        self.assertIn("`dc-fqgaba`", MACRO)
        self.assertIn("`ddx-ciprocol`", MACRO)
        self.assertIn("`dc-ciprocol`", MACRO)
        self.assertIn("`ddx-fqtend`", MACRO)
        self.assertIn("`dc-fqtend`", MACRO)
        self.assertIn("`ddx-fqphoto`", MACRO)
        self.assertIn("`dc-fqphoto`", MACRO)
        self.assertIn("`ddx-fqhema`", MACRO)
        self.assertIn("`dc-fqhema`", MACRO)
        self.assertIn("`ddx-fqmito`", MACRO)
        self.assertIn("`dc-fqmito`", MACRO)
        self.assertIn("`ddx-fqnitro`", MACRO)
        self.assertIn("`dc-fqnitro`", MACRO)
        self.assertIn("`ddx-fqcryst`", MACRO)
        self.assertIn("`dc-fqcryst`", MACRO)
        self.assertIn("`ddx-fqlab`", MACRO)
        self.assertIn("`dc-fqlab`", MACRO)
        self.assertIn("`ddx-aminoaki`", MACRO)
        self.assertIn("`dc-aminoaki`", MACRO)
        self.assertIn("`ddx-aminooto`", MACRO)
        self.assertIn("`dc-aminooto`", MACRO)
        self.assertIn("`ddx-aminonmb`", MACRO)
        self.assertIn("`dc-aminonmb`", MACRO)
        self.assertIn("`ddx-aminoloop`", MACRO)
        self.assertIn("`dc-aminoloop`", MACRO)
        self.assertIn("`ddx-aminonsaid`", MACRO)
        self.assertIn("`dc-aminonsaid`", MACRO)
        self.assertIn("`ddx-aminobeta`", MACRO)
        self.assertIn("`dc-aminobeta`", MACRO)
        self.assertIn("`ddx-aminoampho`", MACRO)
        self.assertIn("`dc-aminoampho`", MACRO)
        self.assertIn("`ddx-aminocis`", MACRO)
        self.assertIn("`dc-aminocis`", MACRO)
        self.assertIn("`ddx-aminoanaer`", MACRO)
        self.assertIn("`dc-aminoanaer`", MACRO)
        self.assertIn("`ddx-aminocsf`", MACRO)
        self.assertIn("`dc-aminocsf`", MACRO)
        self.assertIn("`ddx-aminopus`", MACRO)
        self.assertIn("`dc-aminopus`", MACRO)
        self.assertIn("`ddx-aminooral`", MACRO)
        self.assertIn("`dc-aminooral`", MACRO)
        self.assertIn("`ddx-aminotm`", MACRO)
        self.assertIn("`dc-aminotm`", MACRO)
        self.assertIn("`ddx-tetrafan`", MACRO)
        self.assertIn("`dc-tetrafan`", MACRO)
        self.assertIn("`ddx-tetrateeth`", MACRO)
        self.assertIn("`dc-tetrateeth`", MACRO)
        self.assertIn("`ddx-tetrachel`", MACRO)
        self.assertIn("`dc-tetrachel`", MACRO)
        self.assertIn("`ddx-tetraphoto`", MACRO)
        self.assertIn("`dc-tetraphoto`", MACRO)
        self.assertIn("`ddx-tetrahep`", MACRO)
        self.assertIn("`dc-tetrahep`", MACRO)
        self.assertIn("`ddx-penhyper`", MACRO)
        self.assertIn("`dc-penhyper`", MACRO)
        self.assertIn("`ddx-procaineiv`", MACRO)
        self.assertIn("`dc-procaineiv`", MACRO)
        self.assertIn("`ddx-kpeniv`", MACRO)
        self.assertIn("`dc-kpeniv`", MACRO)
        self.assertIn("`ddx-benziv`", MACRO)
        self.assertIn("`dc-benziv`", MACRO)
        self.assertIn("`ddx-napeniv`", MACRO)
        self.assertIn("`dc-napeniv`", MACRO)
        self.assertIn("`ddx-pengneg`", MACRO)
        self.assertIn("`dc-pengneg`", MACRO)
        self.assertIn("`ddx-cephcross`", MACRO)
        self.assertIn("`dc-cephcross`", MACRO)
        self.assertIn("`ddx-cehimha`", MACRO)
        self.assertIn("`dc-cehimha`", MACRO)
        self.assertIn("`ddx-cehitp`", MACRO)
        self.assertIn("`dc-cehitp`", MACRO)
        self.assertIn("`ddx-cehneut`", MACRO)
        self.assertIn("`dc-cehneut`", MACRO)
        self.assertIn("`ddx-cehcdiff`", MACRO)
        self.assertIn("`dc-cehcdiff`", MACRO)
        self.assertIn("`ddx-cehneg`", MACRO)
        self.assertIn("`dc-cehneg`", MACRO)
        self.assertIn("`ddx-cehag`", MACRO)
        self.assertIn("`dc-cehag`", MACRO)
        self.assertIn("`ddx-cehstaph`", MACRO)
        self.assertIn("`dc-cehstaph`", MACRO)
        self.assertIn("`ddx-cehentero`", MACRO)
        self.assertIn("`dc-cehentero`", MACRO)
        self.assertIn("`ddx-cehanaer`", MACRO)
        self.assertIn("`dc-cehanaer`", MACRO)
        self.assertIn("`ddx-cehcsf`", MACRO)
        self.assertIn("`dc-cehcsf`", MACRO)
        self.assertIn("`ddx-cehsz`", MACRO)
        self.assertIn("`dc-cehsz`", MACRO)
        self.assertIn("`ddx-cehmtt`", MACRO)
        self.assertIn("`dc-cehmtt`", MACRO)
        self.assertIn("`ddx-cehdis`", MACRO)
        self.assertIn("`dc-cehdis`", MACRO)
        self.assertIn("`ddx-cehctx`", MACRO)
        self.assertIn("`dc-cehctx`", MACRO)
        self.assertIn("`ddx-cehcaiv`", MACRO)
        self.assertIn("`dc-cehcaiv`", MACRO)
        self.assertIn("`ddx-cehnl`", MACRO)
        self.assertIn("`dc-cehnl`", MACRO)
        self.assertIn("`ddx-cehbili`", MACRO)
        self.assertIn("`dc-cehbili`", MACRO)
        self.assertIn("`ddx-cehdat`", MACRO)
        self.assertIn("`dc-cehdat`", MACRO)
        self.assertIn("`ddx-cehfep`", MACRO)
        self.assertIn("`dc-cehfep`", MACRO)
        self.assertIn("`ddx-cehctxha`", MACRO)
        self.assertIn("`dc-cehctxha`", MACRO)
        self.assertIn("`ddx-cehctan`", MACRO)
        self.assertIn("`dc-cehctan`", MACRO)
        self.assertIn("`ddx-cehain`", MACRO)
        self.assertIn("`dc-cehain`", MACRO)
        self.assertIn("`ddx-cehssl`", MACRO)
        self.assertIn("`dc-cehssl`", MACRO)
        self.assertIn("`ddx-cehdress`", MACRO)
        self.assertIn("`dc-cehdress`", MACRO)
        self.assertIn("`ddx-cehsjs`", MACRO)
        self.assertIn("`dc-cehsjs`", MACRO)
        self.assertIn("`ddx-cehagep`", MACRO)
        self.assertIn("`dc-cehagep`", MACRO)
        self.assertIn("`ddx-cehfde`", MACRO)
        self.assertIn("`dc-cehfde`", MACRO)
        self.assertIn("`ddx-cehdfev`", MACRO)
        self.assertIn("`dc-cehdfev`", MACRO)
        self.assertIn("`ddx-cehvasc`", MACRO)
        self.assertIn("`dc-cehvasc`", MACRO)
        self.assertIn("`ddx-cehlabd`", MACRO)
        self.assertIn("`dc-cehlabd`", MACRO)
        self.assertIn("`ddx-cehbpem`", MACRO)
        self.assertIn("`dc-cehbpem`", MACRO)
        self.assertIn("`ddx-cehpemph`", MACRO)
        self.assertIn("`dc-cehpemph`", MACRO)
        self.assertIn("`ddx-ceheba`", MACRO)
        self.assertIn("`dc-ceheba`", MACRO)
        self.assertIn("`ddx-cehlich`", MACRO)
        self.assertIn("`dc-cehlich`", MACRO)
        self.assertIn("`ddx-cehdile`", MACRO)
        self.assertIn("`dc-cehdile`", MACRO)
        self.assertIn("`ddx-cehem`", MACRO)
        self.assertIn("`dc-cehem`", MACRO)
        self.assertIn("`ddx-cehsweet`", MACRO)
        self.assertIn("`dc-cehsweet`", MACRO)
        self.assertIn("`ddx-cehpg`", MACRO)
        self.assertIn("`dc-cehpg`", MACRO)
        self.assertIn("`ddx-cehdili`", MACRO)
        self.assertIn("`dc-cehdili`", MACRO)
        self.assertIn("`ddx-cehpanc`", MACRO)
        self.assertIn("`dc-cehpanc`", MACRO)
        self.assertIn("`ddx-cehpie`", MACRO)
        self.assertIn("`dc-cehpie`", MACRO)
        self.assertIn("`ddx-cehhp`", MACRO)
        self.assertIn("`dc-cehhp`", MACRO)
        self.assertIn("`ddx-cehboop`", MACRO)
        self.assertIn("`dc-cehboop`", MACRO)
        self.assertIn("`ddx-cehmyo`", MACRO)
        self.assertIn("`dc-cehmyo`", MACRO)
        self.assertIn("`ddx-cehperi`", MACRO)
        self.assertIn("`dc-cehperi`", MACRO)
        self.assertIn("`ddx-cehasep`", MACRO)
        self.assertIn("`dc-cehasep`", MACRO)
        self.assertIn("`ddx-cehenc`", MACRO)
        self.assertIn("`dc-cehenc`", MACRO)
        self.assertIn("`ddx-cehmyel`", MACRO)
        self.assertIn("`dc-cehmyel`", MACRO)
        self.assertIn("`ddx-cehadem`", MACRO)
        self.assertIn("`dc-cehadem`", MACRO)
        self.assertIn("`ddx-cehgbs`", MACRO)
        self.assertIn("`dc-cehgbs`", MACRO)
        self.assertIn("`ddx-cehcidp`", MACRO)
        self.assertIn("`dc-cehcidp`", MACRO)
        self.assertIn("`ddx-cehmfs`", MACRO)
        self.assertIn("`dc-cehmfs`", MACRO)
        self.assertIn("`ddx-cehmg`", MACRO)
        self.assertIn("`dc-cehmg`", MACRO)
        self.assertIn("`ddx-cehkounis`", MACRO)
        self.assertIn("`dc-cehkounis`", MACRO)
        self.assertIn("`ddx-cehbbe`", MACRO)
        self.assertIn("`dc-cehbbe`", MACRO)
        self.assertIn("`ddx-cehphren`", MACRO)
        self.assertIn("`dc-cehphren`", MACRO)
        self.assertIn("`ddx-cehon`", MACRO)
        self.assertIn("`dc-cehon`", MACRO)
        self.assertIn("`ddx-cehcn`", MACRO)
        self.assertIn("`dc-cehcn`", MACRO)
        self.assertIn("`ddx-cehfacn`", MACRO)
        self.assertIn("`dc-cehfacn`", MACRO)
        self.assertIn("`ddx-cehtrig`", MACRO)
        self.assertIn("`dc-cehtrig`", MACRO)
        self.assertIn("`ddx-cehvestn`", MACRO)
        self.assertIn("`dc-cehvestn`", MACRO)
        self.assertIn("`ddx-cehocn`", MACRO)
        self.assertIn("`dc-cehocn`", MACRO)
        self.assertIn("`ddx-cehabdn`", MACRO)
        self.assertIn("`dc-cehabdn`", MACRO)
        self.assertIn("`ddx-cehtroch`", MACRO)
        self.assertIn("`dc-cehtroch`", MACRO)
        self.assertIn("`ddx-cehhypo`", MACRO)
        self.assertIn("`dc-cehhypo`", MACRO)
        self.assertIn("`ddx-cehglph`", MACRO)
        self.assertIn("`dc-cehglph`", MACRO)
        self.assertIn("`ddx-cehvag`", MACRO)
        self.assertIn("`dc-cehvag`", MACRO)
        self.assertIn("`ddx-cehacc`", MACRO)
        self.assertIn("`dc-cehacc`", MACRO)
        self.assertIn("`ddx-ceholf`", MACRO)
        self.assertIn("`dc-ceholf`", MACRO)
        self.assertIn("`ddx-tt4levo`", MACRO)
        self.assertIn("`dc-tt4levo`", MACRO)
        self.assertIn("do not flex the neck", MACRO.lower())
        self.assertIn("ventral fix", MACRO.lower())
        self.assertIn("mri or myelo", MACRO.lower())
        self.assertIn("recurrence possible", MACRO.lower())
        self.assertIn("often incidental", MACRO.lower())
        self.assertIn("pug more than frenchie", MACRO.lower())
        self.assertIn("often multiple vertebrae", MACRO.lower())
        self.assertIn("recurrence common", MACRO.lower())
        self.assertIn("bunny-hop by 4–6 weeks", MACRO.lower())
        self.assertIn("occulta silent", MACRO.lower())
        self.assertIn("dynamic mri", MACRO.lower())
        self.assertIn("excise to dura", MACRO.lower())
        self.assertIn("looks like a neuropathy", MACRO.lower())
        self.assertIn("rapidly to tetraplegia", MACRO.lower())
        self.assertIn("personality changes", MACRO.lower())
        self.assertIn("rosenthal fibers", MACRO.lower())
        self.assertIn("ascending or cerebellar", MACRO.lower())
        self.assertIn("corneal clouding", MACRO.lower())
        self.assertIn("retina and skeleton", MACRO.lower())
        self.assertIn("behavior and central blindness", MACRO.lower())
        self.assertIn("late-onset", MACRO.lower())
        self.assertIn("flattening of the face", MACRO.lower())
        self.assertIn("bone dysplasia", MACRO.lower())
        self.assertIn("weakness and exercise intolerance", MACRO.lower())
        self.assertIn("facial dysmorphia", MACRO.lower())
        self.assertIn("dull from birth", MACRO.lower())
        self.assertIn("myoclonic seizures", MACRO.lower())
        self.assertIn("late in life", MACRO.lower())
        self.assertIn("hepatosplenomegaly", MACRO.lower())
        self.assertIn("hyperactivity", MACRO.lower())
        self.assertIn("dysphonia", MACRO.lower())
        self.assertIn("central and peripheral neuropathy", MACRO.lower())
        self.assertIn("cerebellar and brainstem", MACRO.lower())
        self.assertIn("cataplectic collapse", MACRO.lower())
        self.assertIn("abnormal behavior", MACRO.lower())
        self.assertIn("familial cerebellar ataxia", MACRO.lower())
        self.assertIn("mitochondrial fission", MACRO.lower())
        self.assertIn("white-matter cavitation", MACRO.lower())
        self.assertIn("central axonopathy", MACRO.lower())
        self.assertIn("spongiform degeneration", MACRO.lower())
        self.assertIn("hereditary quadriplegia", MACRO.lower())
        self.assertIn("amblyopia", MACRO.lower())
        self.assertIn("alaskan husky encephalopathy", MACRO.lower())
        self.assertIn("leigh-like", MACRO.lower())
        self.assertIn("degenerative encephalopathy", MACRO.lower())
        self.assertIn("rem sleep", MACRO.lower())
        self.assertIn("l-2-hydroxyglutaric", MACRO.lower())
        self.assertIn("hydroxyglutaric aciduria", MACRO.lower())
        self.assertIn("neonatal encephalopathy", MACRO.lower())
        self.assertIn("stunted", MACRO.lower())
        self.assertIn("lissencephaly", MACRO.lower())
        self.assertIn("smooth gyri", MACRO.lower())
        self.assertIn("pendular nystagmus", MACRO.lower())
        self.assertIn("no clinical importance", MACRO.lower())
        self.assertIn("congenital deafness", MACRO.lower())
        self.assertIn("pigment-associated", MACRO.lower())
        self.assertIn("polymicrogyria", MACRO.lower())
        self.assertIn("extra gyri", MACRO.lower())
        self.assertIn("paroxysmal dyskinesia", MACRO.lower())
        self.assertIn("no autonomic", MACRO.lower())
        self.assertIn("narcolepsy", MACRO.lower())
        self.assertIn("conserved consciousness", MACRO.lower())
        self.assertIn("dandy-walker", MACRO.lower())
        self.assertIn("vermis hypoplasia", MACRO.lower())
        self.assertIn("fourth ventricle", MACRO.lower())
        self.assertIn("congenital laryngeal paralysis", MACRO.lower())
        self.assertIn("young dog, not golpp", MACRO.lower())
        self.assertIn("congenital myasthenia", MACRO.lower())
        self.assertIn("exercise-induced weakness", MACRO.lower())
        self.assertIn("no circulating antibody", MACRO.lower())
        self.assertIn("congenital myoclonus", MACRO.lower())
        self.assertIn("stimulus-induced", MACRO.lower())
        self.assertIn("relaxed at rest", MACRO.lower())
        self.assertIn("congenital megaesophagus", MACRO.lower())
        self.assertIn("regurgitation", MACRO.lower())
        self.assertIn("aspiration pneumonia", MACRO.lower())
        self.assertIn("leonberger polyneuropathy", MACRO.lower())
        self.assertIn("distal neuropathy", MACRO.lower())
        self.assertIn("high-stepping", MACRO.lower())
        self.assertIn("hypertrophic neuropathy", MACRO.lower())
        self.assertIn("hypotonia", MACRO.lower())
        self.assertIn("sensory preserved", MACRO.lower())
        self.assertIn("hyperchylomicronemia", MACRO.lower())
        self.assertIn("cream of tomato soup", MACRO.lower())
        self.assertIn("musladin-lueke", MACRO.lower())
        self.assertIn("tiptoe posture", MACRO.lower())
        self.assertIn("alaskan malamute polyneuropathy", MACRO.lower())
        self.assertIn("axonal necrosis", MACRO.lower())
        self.assertIn("primary hyperoxaluria", MACRO.lower())
        self.assertIn("plantigrade stance", MACRO.lower())
        self.assertIn("longhaired dachshund sensory neuropathy", MACRO.lower())
        self.assertIn("self-mutilation", MACRO.lower())
        self.assertIn("border collie sensory neuropathy", MACRO.lower())
        self.assertIn("lack of proprioception", MACRO.lower())
        self.assertIn("pointer sensory neuropathy", MACRO.lower())
        self.assertIn("digit self-mutilation", MACRO.lower())
        self.assertIn("bengal polyneuropathy", MACRO.lower())
        self.assertIn("relapsing", MACRO.lower())
        self.assertIn("calcium phosphate", MACRO.lower())
        self.assertIn("c7 dorsal displacement", MACRO.lower())
        self.assertIn("laryngeal paralysis polyneuropathy", MACRO.lower())
        self.assertIn("lppn3", MACRO.lower())
        self.assertIn("experimental pilocarpine", MACRO.lower())
        self.assertIn("temporal lobe model", MACRO.lower())
        self.assertIn("cmm1", MACRO.lower())
        self.assertIn("efnb3 frameshift", MACRO.lower())
        self.assertIn("fam8a1", MACRO.lower())
        self.assertIn("rbd with retention", MACRO.lower())
        self.assertIn("rab24", MACRO.lower())
        self.assertIn("not mfe blindness", MACRO.lower())
        self.assertIn("ralgapa1", MACRO.lower())
        self.assertIn("not rab24 missense", MACRO.lower())
        self.assertIn("sdca2", MACRO.lower())
        self.assertIn("atp1b2 sine", MACRO.lower())
        self.assertIn("selenop deletion", MACRO.lower())
        self.assertIn("not sdca2", MACRO.lower())
        self.assertIn("kcnip4 missense", MACRO.lower())
        self.assertIn("not selenop", MACRO.lower())
        self.assertIn("pnpla8 frameshift", MACRO.lower())
        self.assertIn("not kcnip4", MACRO.lower())
        self.assertIn("itpr1 gaa expansion", MACRO.lower())
        self.assertIn("not pnpla8", MACRO.lower())
        self.assertIn("sptbn2 8-bp deletion", MACRO.lower())
        self.assertIn("not itpr1", MACRO.lower())
        self.assertIn("sel1l missense", MACRO.lower())
        self.assertIn("not sptbn2", MACRO.lower())
        self.assertIn("atg4d missense", MACRO.lower())
        self.assertIn("not sel1l", MACRO.lower())
        self.assertIn("snx14 splice donor", MACRO.lower())
        self.assertIn("not atg4d", MACRO.lower())
        self.assertIn("scn8a missense", MACRO.lower())
        self.assertIn("not snx14", MACRO.lower())
        self.assertIn("canine hypothyroidism", MACRO.lower())
        self.assertIn("not t4-alone", MACRO.lower())
        self.assertIn("levothyroxine on tt4-alone", MACRO.lower())
        self.assertIn("not ft4-confirmed", MACRO.lower())
        self.assertIn("canine hyperadrenocorticism", MACRO.lower())
        self.assertIn("not cushing reflex", MACRO.lower())
        self.assertIn("feline hyperthyroidism", MACRO.lower())
        self.assertIn("not a wellness t4", MACRO.lower())
        self.assertIn("felv antigen", MACRO.lower())
        self.assertIn("not snap-alone", MACRO.lower())
        self.assertIn("aaha core vs non-core", MACRO.lower())
        self.assertIn("not a ml table", MACRO.lower())
        self.assertIn("canine itp", MACRO.lower())
        self.assertIn("not cavalier macrothrombocytopenia", MACRO.lower())
        self.assertIn("canine diabetes", MACRO.lower())
        self.assertIn("not a stress glucose", MACRO.lower())
        self.assertIn("canine lymphoma", MACRO.lower())
        self.assertIn("not a chop table", MACRO.lower())
        self.assertIn("canine mct", MACRO.lower())
        self.assertIn("not a grade table", MACRO.lower())
        self.assertIn("canine agasaca", MACRO.lower())
        self.assertIn("not hyperca-alone", MACRO.lower())
        self.assertIn("canine oral melanoma", MACRO.lower())
        self.assertIn("not a dental tartar", MACRO.lower())
        self.assertIn("feline oral scc", MACRO.lower())
        self.assertIn("not a loose-tooth extraction", MACRO.lower())
        self.assertIn("not pulmonary-nodules-alone", MACRO.lower())
        self.assertIn("not a splint-and-home", MACRO.lower())
        self.assertIn("canine hemangiosarcoma", MACRO.lower())
        self.assertIn("not a wait-and-see hemoabdomen", MACRO.lower())
        self.assertIn("canine mammary carcinoma", MACRO.lower())
        self.assertIn("not a cyst-and-home", MACRO.lower())
        self.assertIn("feline ibd vs gi lymphoma", MACRO.lower())
        self.assertIn("not a steroid-responsive diarrhea", MACRO.lower())
        self.assertIn("feline ckd", MACRO.lower())
        self.assertIn("not a fluids-only night", MACRO.lower())
        self.assertIn("canine pancreatitis", MACRO.lower())
        self.assertIn("not a snap-alone", MACRO.lower())
        self.assertIn("canine epi", MACRO.lower())
        self.assertIn("not a bland-diet", MACRO.lower())
        self.assertIn("canine tracheal collapse", MACRO.lower())
        self.assertIn("not a lasix night", MACRO.lower())
        self.assertIn("canine boas", MACRO.lower())
        self.assertIn("not a wait-and-see stertor", MACRO.lower())
        self.assertIn("canine megaesophagus", MACRO.lower())
        self.assertIn("not a pneumonia-alone", MACRO.lower())
        self.assertIn("canine vascular ring", MACRO.lower())
        self.assertIn("not a megaesophagus-alone", MACRO.lower())
        self.assertIn("canine esophageal fb", MACRO.lower())
        self.assertIn("canine esophageal stricture", MACRO.lower())
        self.assertIn("canine esophagitis", MACRO.lower())
        self.assertIn("canine cricopharyngeal achalasia", MACRO.lower())
        self.assertIn("canine hiatal hernia", MACRO.lower())
        self.assertIn("canine ppdh", MACRO.lower())
        self.assertIn("not a hiatal-alone", MACRO.lower())
        self.assertIn("canine traumatic dh", MACRO.lower())
        self.assertIn("not a ppdh-alone", MACRO.lower())
        self.assertIn("canine umbilical hernia", MACRO.lower())
        self.assertIn("not a dh-alone", MACRO.lower())
        self.assertIn("canine inguinal hernia", MACRO.lower())
        self.assertIn("not an umbilical-alone", MACRO.lower())
        self.assertIn("canine linear fb", MACRO.lower())
        self.assertIn("not an esophageal-fb-alone", MACRO.lower())
        self.assertIn("canine intussusception", MACRO.lower())
        self.assertIn("not a linear-fb-alone", MACRO.lower())
        self.assertIn("canine mesenteric volvulus", MACRO.lower())
        self.assertIn("not an intussusception-alone", MACRO.lower())
        self.assertIn("canine pyloric stenosis", MACRO.lower())
        self.assertIn("not a gdv-alone", MACRO.lower())
        self.assertIn("canine gastric ulcer", MACRO.lower())
        self.assertIn("not an addison-alone", MACRO.lower())
        self.assertIn("canine gi perforation", MACRO.lower())
        self.assertIn("not an ulcer-alone", MACRO.lower())
        self.assertIn("canine gastritis", MACRO.lower())
        self.assertIn("canine helicobacter infection", MACRO.lower())
        self.assertIn("not a gastritis-alone", MACRO.lower())
        self.assertIn("canine gastric fb", MACRO.lower())
        self.assertIn("canine intestinal fb", MACRO.lower())
        self.assertIn("not a gastric-fb-alone", MACRO.lower())
        self.assertIn("canine colonic fb", MACRO.lower())
        self.assertIn("not an intestinal-fb-alone", MACRO.lower())
        self.assertIn("feline trichobezoar", MACRO.lower())
        self.assertIn("not a gastric-fb-alone", MACRO.lower())
        self.assertIn("feline megacolon", MACRO.lower())
        self.assertIn("not a colonic-fb-alone", MACRO.lower())
        self.assertIn("feline colitis", MACRO.lower())
        self.assertIn("not a megacolon-alone", MACRO.lower())
        self.assertIn("feline tritrichomonas", MACRO.lower())
        self.assertIn("not a colitis-alone", MACRO.lower())
        self.assertIn("feline giardia", MACRO.lower())
        self.assertIn("not a tritrichomonas-alone", MACRO.lower())
        self.assertIn("feline cryptosporidium", MACRO.lower())
        self.assertIn("not a giardia-alone", MACRO.lower())
        self.assertIn("feline doxycycline esophagitis", MACRO.lower())
        self.assertIn("not a stricture-alone", MACRO.lower())
        self.assertIn("canine metronidazole neurotoxicity", MACRO.lower())
        self.assertIn("not a vestibular-alone", MACRO.lower())
        self.assertIn("canine nsaid-steroid stack", MACRO.lower())
        self.assertIn("not an ulcer-alone", MACRO.lower())
        self.assertIn("canine fluoroquinolone chelation", MACRO.lower())
        self.assertIn("not a sucralfate-alone", MACRO.lower())
        self.assertIn("canine fluoroquinolone-theophylline stack", MACRO.lower())
        self.assertIn("not a chelation-alone", MACRO.lower())
        self.assertIn("canine fluoroquinolone-cyclosporine stack", MACRO.lower())
        self.assertIn("not a theophylline-alone", MACRO.lower())
        self.assertIn("feline enrofloxacin retina", MACRO.lower())
        self.assertIn("not a sards-alone", MACRO.lower())
        self.assertIn("canine fluoroquinolone cartilage", MACRO.lower())
        self.assertIn("not an adult uti-alone", MACRO.lower())
        self.assertIn("canine fluoroquinolone pregnancy", MACRO.lower())
        self.assertIn("not a pyometra-alone", MACRO.lower())
        self.assertIn("canine pradofloxacin", MACRO.lower())
        self.assertIn("not a baytril-alone", MACRO.lower())
        self.assertIn("canine fluoroquinolone gaba", MACRO.lower())
        self.assertIn("not a seizure-alone", MACRO.lower())
        self.assertIn("canine ciprofloxacin colitis", MACRO.lower())
        self.assertIn("not an ahds-alone", MACRO.lower())
        self.assertIn("pain on ls extension", MACRO.lower())
        self.assertIn("image the ls junction", MACRO.lower())
        self.assertIn("two-engine gait", MACRO.lower())
        self.assertIn("not survey films", MACRO.lower())
        self.assertIn("1–7 months", MACRO.lower())
        self.assertIn("lost proprioception", MACRO.lower())
        self.assertIn("can live comfortably", MACRO.lower())
        self.assertIn("painless and slow", MACRO.lower())
        self.assertIn("sod1 is risk, not proof", MACRO.lower())
        self.assertIn("paraplegia within a week", MACRO.lower())
        self.assertIn("myokymia is this list", MACRO.lower())
        self.assertIn("delayed proprioception, no head tremor", MACRO.lower())
        self.assertIn("never walks", MACRO.lower())
        self.assertIn("cerebellum looks normal", MACRO.lower())
        self.assertIn("proprioception stays", MACRO.lower())
        self.assertIn("not lem", MACRO.lower())
        self.assertIn("exclusion first, not pred-first", MACRO.lower())
        self.assertIn("mri is often normal", MACRO.lower())
        self.assertIn("shaking puppy at 2–8 weeks", MACRO.lower())
        self.assertIn("some resolve", MACRO.lower())
        self.assertIn("born normal, then progressive", MACRO.lower())
        self.assertIn("not hypoplasia", MACRO.lower())
        self.assertIn("phantom scratch is a syrinx tonight", MACRO.lower())
        self.assertIn("mri the whole cord", MACRO.lower())
        self.assertIn("fpv wobble is nonprogressive", MACRO.lower())
        self.assertIn("not abiotrophy", MACRO.lower())
        self.assertIn("incomplete ependyma, not hydrocephalus", MACRO.lower())
        self.assertIn("fpv kitten, normal skull", MACRO.lower())
        self.assertIn("otitis interna does not cause altered mentation", MACRO.lower())
        self.assertIn("dome-head puppy is not idiopathic epilepsy", MACRO.lower())
        self.assertIn("ultrasound through the fontanelle", MACRO.lower())
        self.assertIn("ear-to-brain", MACRO.lower())
        self.assertIn("dull febrile ear home as just a tilt", MACRO.lower())
        self.assertIn("look in both ears", MACRO.lower())
        self.assertIn("culture alone is not a diagnosis", MACRO.lower())
        self.assertIn("intact cribriform", MACRO.lower())
        self.assertIn("facial deformity plus epistaxis is a mass until proven", MACRO.lower())
        self.assertIn("incidental mass is still a mass", MACRO.lower())
        self.assertIn("stage the chest before you cut", MACRO.lower())
        self.assertIn("not a plate-and-home", MACRO.lower())
        self.assertIn("tap the hot joint tonight", MACRO.lower())
        self.assertIn("tap at least three joints", MACRO.lower())
        self.assertIn("fever plus a new murmur is echo tonight", MACRO.lower())
        self.assertIn("do not pred fuo first", MACRO.lower())
        self.assertIn("external cooling not recommended", MACRO.lower())
        self.assertIn("tap the effusion", MACRO.lower())
        self.assertIn("a titer is not a diagnosis", MACRO.lower())
        self.assertIn("neck pain plus fever is csf tonight", MACRO.lower())
        self.assertIn("rapid tapering", MACRO.lower())
        self.assertIn("mri and csf", MACRO.lower())
        self.assertIn("relapse is on the page", MACRO.lower())
        self.assertIn("pug encephalitis is ultimately fatal", MACRO.lower())
        self.assertIn("csf pleocytosis", MACRO.lower())
        self.assertIn("bloody diarrhea is a syndrome", MACRO.lower())
        self.assertIn("weak/equivocal = abnormal snap", MACRO.lower())
        self.assertIn("replaces a veterinary license", MACRO.lower())
        self.assertNotIn("Wlsdb840", MACRO)
        self.assertIn("mg/dl", VERIF.lower())
        self.assertIn("dexsp", VERIF.lower())
        self.assertNotIn("booksvets", VERIF.lower())
        # Must not harvest the typeset trap as a usable dose.
        self.assertNotRegex(VERIF.lower(), r"heartworm preventative is 6 mg/kg")

    def test_card_covers_syllabus_night_gates(self):
        for needle in (
            "grape",
            "ethylene glycol",
            "permethrin",
            "linear",
            "gdv",
            "pyometra",
            "thromboembolism",
            "acepromazine",
            "peace lily",
            "hops",
            "macadamia",
            "subclinical bacteriuria",
            "3–5 days",
            "high-dose epinephrine",
            "atropine",
            "addisonian",
            "myelinolysis",
            "dka",
            "bicarbonate",
            "small-animal emergency",
            "status epilepticus",
            "oral diazepam",
            "forman",
            "fpl",
            "hepatic lipidosis",
            "radiolucent",
            "vinyl",
            "few-hour nephrotoxin",
            "low-fat",
            "allium hemolysis",
            "digestibility",
            "high fiber is not easy-to-digest",
            "post-obstructive",
            "pair fluid and serum creatinine",
            "tamponade",
            "diuretics are contraindicated",
            "glide sign",
            "decompress now",
            "pyothorax",
            "anaerobic",
            "cardiogenic",
            "never bolus a bag that contains kcl",
            "type-specific",
            "round belly is not required",
            "same snack is not the same disease",
            "below the typical toxic threshold",
            "12 hours",
            "two patients",
            "epinephrine is the crash drug",
            "hives may be absent",
            "gallbladder halo",
            "weak positive snap is abnormal",
            "not a diagnosis and not a negative",
            "buprenorphine is adequate for most cats",
            "sphincter-of-oddi",
            "a cc/ml draw is not a dose",
            "gabapentin does not replace the opioid",
            "anemia is not imha",
            "4 drops saline",
            "spherocytes are not a criterion",
            "steroids are contraindicated",
            "cushing reflex",
            "mannitol only if euvolemic",
            "right lateral",
            "do not invent a lactate cutoff",
            "gastropexy prevents volvulus",
            "infection plus organ dysfunction",
            "not a sirs checkbox",
            "high-dose steroids are not recommended",
            "name the space before the syringe",
            "lasix + albuterol + dexsp",
            "new cough in an older cat is often pneumonia",
            "bloody diarrhea is **not a diagnosis**",
            "antibiotics are **not routine**",
            "~25% of parvo",
            "oral calcium during pregnancy predisposes",
            "calcium chloride is not for sq",
            "slow iv **calcium gluconate**",
            "obstruction vs inertia before oxytocin",
            "placental separation",
            "oxytocin is not for a stuck fetus",
            "inspiratory stridor is the larynx",
            "not ice-water as default",
            "not kennel cough",
            "tie-back is the surgery conversation",
            "glucose now is the syringe",
            "do not pour syrup into a collapsed mouth",
            "not an insulinoma puppy",
            "stop the bag first",
            "no universal donor",
            "do not restart the same unit",
            "peripheral vs central before home",
            "stop metronidazole",
            "steroids are contraindicated in geriatric idiopathic",
            "do not ice, cut, suck, or tourniquet",
            "antivenom is the specific",
            "ammonia is not the diagnosis",
            "do not give benzodiazepines for hepatic encephalopathy",
            "do not pour lactulose into a somnolent",
            "lubricate now",
            "do not send a dry globe home",
            "replacement or enucleation tonight",
            "do not swing the neonate",
            "warm before you feed",
            "atropine is not for neonatal bradycardia",
            "name the gland or the uterus",
            "gangrene is surgery tonight",
            "do not send a septic dam home as sore milk",
            "measure iop now",
            "do not send home as conjunctivitis",
            "check the lens before latanoprost",
            "uti does not close calcium",
            "confirmed uti is infection, not fic",
            "frozen or cold sst can raise ica",
            "red miotic painful eye with flare is not conjunctivitis",
            "iop is typically **low**",
            "look at the lens",
            "no latanoprost / miotics",
            "blood in the ac is a sign, not a diagnosis",
            "aspirin is contraindicated",
            "cat claw → look at the lens",
            "seidel the leak",
            "do not send a leaking globe home",
            "do not call it sards without an erg",
            "no effective treatment reported",
            "enrofloxacin in a cat",
            "harvest book pred 1.0",
            "repair tonight",
            "figure-of-eight at the margin",
            "do not glue-and-home a margin cut",
            "lavage now",
            "do not neutralize",
            "minimum of 20 minutes",
            "do not send a melting eye home",
            "do not grid a melt",
            "cytology and culture",
            "recovery is still anesthesia",
            "dedicated anesthetist",
            "do not oxygen-flush a non-rebreathing",
            "do not grid a cat",
            "loose epithelial lip",
            "do not pick or peel it",
            "it will slough",
            "just lockjaw",
            "quiet / dark",
            "cats can still get tetanus",
            "consciousness is not affected",
            "search the whole coat",
            "just tired",
            "tas is not commercial in the us",
            "carrion / spoiled food",
            "flaccid, not tetanus",
            "steroids are not helpful",
            "fulminant mg",
            "upright feeding",
            "raw chicken",
            "cannot blink",
            "horner can blink",
            "just a droopy face",
            "not just uri",
            "retract the soft palate",
            "benign pink stalk",
            "they can blink",
            "just a small pupil",
            "1st/2nd/3rd-order",
            "which pupil is wrong",
            "just a funny pupil",
            "not horner",
            "not cortex",
            "retrobulbar",
            "dilated and fixed",
            "normal pupils",
            "post-ictal",
            "stroke blindness",
            "not a wellness screen",
            "bouncing cuff",
            "not pulmonary htn",
            "amlodipine / telmisartan",
            "not a lasix pa-pressure drug",
            "syncope after exercise",
            "not a pa catheter",
            "equal signs",
            "right jugular",
            "melarsomine is not recommended",
            "not just asthma",
            "one dead adult",
            "negative ab is",
            "not the legs",
            "normal radiographs do not rule it out",
            "warfarin is not recommended",
            "look at the urine",
            "nephrotic tetrad",
            "upc > 2 suggests",
            "low cholesterol is this list",
            "gi signs can be minimal",
            "skip a long diet trial",
            "fever of unknown origin",
            "do not pred",
            "external cooling not recommended",
            "feline infectious peritonitis",
            "a titer is not a diagnosis",
            "tap the effusion",
            "steroid-responsive meningitis",
            "neck pain plus fever is csf tonight",
            "rapid tapering",
            "granulomatous meningoencephalomyelitis",
            "mri and csf",
            "relapse is on the page",
            "necrotizing meningoencephalitis",
            "pug encephalitis",
            "ultimately fatal",
            "otogenic",
            "ear-to-brain",
            "otitis interna does not cause altered mentation",
            "hydrocephalus",
            "dome-head puppy is not idiopathic epilepsy",
            "ultrasound through the fontanelle",
            "hydranencephaly",
            "fpv kitten, normal skull",
            "incomplete ependyma",
            "cerebellar hypoplasia",
            "fpv wobble is nonprogressive",
            "not abiotrophy",
            "chiari",
            "phantom scratch is a syrinx tonight",
            "entire spinal cord",
            "cerebellar abiotrophy",
            "born normal, then progressive",
            "not hypoplasia",
            "hypomyelination",
            "shaking puppy at 2–8 weeks",
            "some resolve",
            "white shaker",
            "exclusion first, not pred-first",
            "mri is often normal",
            "neuraxonal dystrophy",
            "proprioception stays",
            "not lem",
            "bandera",
            "never walks",
            "cerebellum looks normal",
            "leukoencephalomyelopathy",
            "delayed proprioception, no head tremor",
            "not nad",
            "hereditary ataxia",
            "kcnj10",
            "myokymia is this list",
            "afghan hound myelopathy",
            "paraplegia within a week",
            "poor prognosis",
            "degenerative myelopathy",
            "painless and slow",
            "sod1 is risk",
            "steroids do not change",
            "progressive axonopathy",
            "1–7 months",
            "lost proprioception",
            "can live comfortably",
            "wobbler",
            "two-engine gait",
            "not survey films",
            "degenerative lumbosacral",
            "pain on ls extension",
            "image the ls junction",
            "atlantoaxial",
            "do not flex the neck",
            "ventral fix",
            "arachnoid diverticulum",
            "mri or myelo",
            "recurrence possible",
            "hemivertebra",
            "often incidental",
            "pug more than frenchie",
            "caudal articular hypoplasia",
            "often multiple vertebrae",
            "cartilaginous exostosis",
            "recurrence common",
            "spinal dysraphism",
            "bunny-hop by 4–6 weeks",
            "usually nonprogressive",
            "spina bifida",
            "occulta silent",
            "manifesta lmn incontinent",
            "tethered cord",
            "dynamic mri",
            "median 13 months",
            "dermoid sinus",
            "excise to dura",
            "can seed meningitis",
            "spinal muscular atrophy",
            "looks like a neuropathy",
            "poodle demyelination",
            "rapidly to tetraplegia",
            "fibrinoid leukodystrophy",
            "personality changes",
            "rosenthal fibers",
            "globoid cell",
            "ascending or cerebellar",
            "gangliosidosis",
            "corneal clouding",
            "alpha-mannosidosis",
            "retina and skeleton",
            "ceroid lipofuscinosis",
            "behavior and central blindness",
            "late-onset",
            "mucopolysaccharidosis",
            "flattening of the face",
            "bone dysplasia",
            "glycogenosis",
            "weakness and exercise intolerance",
            "mucolipidosis",
            "facial dysmorphia",
            "dull from birth",
            "lafora",
            "myoclonic seizures",
            "late in life",
            "niemann-pick",
            "hepatosplenomegaly",
            "glucocerebrosidosis",
            "hyperactivity",
            "fucosidosis",
            "dysphonia",
            "beta-mannosidosis",
            "central and peripheral neuropathy",
            "canine multiple system degeneration",
            "cerebellar and brainstem",
            "chromatolytic",
            "cataplectic collapse",
            "multisystemic neuronal degeneration",
            "abnormal behavior",
            "familial cerebellar ataxia",
            "mitochondrial fission",
            "dalmatian leukodystrophy",
            "white-matter cavitation",
            "central axonopathy",
            "tremors",
            "spongiform degeneration",
            "hereditary quadriplegia",
            "amblyopia",
            "alaskan husky encephalopathy",
            "leigh-like",
            "degenerative encephalopathy",
            "rem sleep",
            "l-2-hydroxyglutaric",
            "hydroxyglutaric aciduria",
            "neonatal encephalopathy",
            "stunted",
            "lissencephaly",
            "smooth gyri",
            "pendular nystagmus",
            "no clinical importance",
            "congenital deafness",
            "pigment-associated",
            "polymicrogyria",
            "extra gyri",
            "paroxysmal dyskinesia",
            "no autonomic",
            "narcolepsy",
            "conserved consciousness",
            "dandy-walker",
            "vermis hypoplasia",
            "fourth ventricle",
            "congenital laryngeal paralysis",
            "young dog, not golpp",
            "congenital myasthenia",
            "exercise-induced weakness",
            "no circulating antibody",
            "congenital myoclonus",
            "stimulus-induced",
            "relaxed at rest",
            "congenital megaesophagus",
            "regurgitation",
            "aspiration pneumonia",
            "leonberger polyneuropathy",
            "distal neuropathy",
            "high-stepping",
            "hypertrophic neuropathy",
            "hypotonia",
            "sensory preserved",
            "hyperchylomicronemia",
            "cream of tomato soup",
            "musladin-lueke",
            "tiptoe posture",
            "alaskan malamute polyneuropathy",
            "axonal necrosis",
            "primary hyperoxaluria",
            "plantigrade stance",
            "longhaired dachshund sensory neuropathy",
            "self-mutilation",
            "border collie sensory neuropathy",
            "lack of proprioception",
            "pointer sensory neuropathy",
            "digit self-mutilation",
            "bengal polyneuropathy",
            "relapsing",
            "calcium phosphate",
            "c7 dorsal displacement",
            "laryngeal paralysis polyneuropathy",
            "lppn3",
            "experimental pilocarpine",
            "temporal lobe model",
            "cmm1",
            "efnb3 frameshift",
            "fam8a1",
            "rbd with retention",
            "rab24",
            "not mfe blindness",
            "ralgapa1",
            "not rab24 missense",
            "sdca2",
            "atp1b2 sine",
            "selenop deletion",
            "not sdca2",
            "kcnip4 missense",
            "not selenop",
            "pnpla8 frameshift",
            "not kcnip4",
            "itpr1 gaa expansion",
            "not pnpla8",
            "sptbn2 8-bp deletion",
            "not itpr1",
            "sel1l missense",
            "not sptbn2",
            "atg4d missense",
            "not sel1l",
            "snx14 splice donor",
            "not atg4d",
            "scn8a missense",
            "not snx14",
            "canine hypothyroidism",
            "not t4-alone",
            "canine levothyroxine on tt4-alone",
            "not ft4-confirmed",
            "canine hyperadrenocorticism",
            "not cushing reflex",
            "feline hyperthyroidism",
            "not a wellness t4",
            "felv antigen",
            "not snap-alone",
            "aaha core vs non-core",
            "not a ml table",
            "canine itp",
            "not cavalier macrothrombocytopenia",
            "canine diabetes",
            "not a stress glucose",
            "canine lymphoma",
            "not a chop table",
            "canine mct",
            "not a grade table",
            "canine agasaca",
            "not hyperca-alone",
            "canine oral melanoma",
            "not a dental tartar",
            "feline oral scc",
            "not a loose-tooth extraction",
            "canine osteosarcoma",
            "not a splint-and-home",
            "not pulmonary-nodules-alone",
            "canine hemangiosarcoma",
            "not a wait-and-see hemoabdomen",
            "canine mammary carcinoma",
            "not a cyst-and-home",
            "feline ibd vs gi lymphoma",
            "not a steroid-responsive diarrhea",
            "feline ckd",
            "not a fluids-only night",
            "canine pancreatitis",
            "not a snap-alone",
            "canine epi",
            "not a bland-diet",
            "canine tracheal collapse",
            "not a lasix night",
            "canine boas",
            "not a wait-and-see stertor",
            "canine megaesophagus",
            "not a pneumonia-alone",
            "canine vascular ring",
            "not a megaesophagus-alone",
            "canine esophageal fb",
            "canine esophageal stricture",
            "canine esophagitis",
            "canine cricopharyngeal achalasia",
            "canine hiatal hernia",
            "canine ppdh",
            "not a hiatal-alone",
            "canine traumatic dh",
            "not a ppdh-alone",
            "canine umbilical hernia",
            "not a dh-alone",
            "canine inguinal hernia",
            "not an umbilical-alone",
            "canine linear fb",
            "not an esophageal-fb-alone",
            "canine intussusception",
            "not a linear-fb-alone",
            "canine mesenteric volvulus",
            "not an intussusception-alone",
            "canine pyloric stenosis",
            "not a gdv-alone",
            "canine gastric ulcer",
            "not an addison-alone",
            "canine gi perforation",
            "not an ulcer-alone",
            "canine gastritis",
            "canine helicobacter infection",
            "not a gastritis-alone",
            "canine gastric fb",
            "canine intestinal fb",
            "not a gastric-fb-alone",
            "canine colonic fb",
            "not an intestinal-fb-alone",
            "feline trichobezoar",
            "not a gastric-fb-alone",
            "feline megacolon",
            "not a colonic-fb-alone",
            "feline colitis",
            "not a megacolon-alone",
            "feline tritrichomonas",
            "not a colitis-alone",
            "feline giardia",
            "not a tritrichomonas-alone",
            "feline cryptosporidium",
            "not a giardia-alone",
            "feline doxycycline esophagitis",
            "not a stricture-alone",
            "canine metronidazole neurotoxicity",
            "not a vestibular-alone",
            "canine nsaid-steroid stack",
            "not an ulcer-alone",
            "canine fluoroquinolone chelation",
            "not a sucralfate-alone",
            "canine fluoroquinolone-theophylline stack",
            "not a chelation-alone",
            "canine fluoroquinolone-cyclosporine stack",
            "not a theophylline-alone",
            "feline enrofloxacin retina",
            "not a sards-alone",
            "canine fluoroquinolone cartilage",
            "not an adult uti-alone",
            "canine fluoroquinolone pregnancy",
            "not a pyometra-alone",
            "canine pradofloxacin",
            "not a baytril-alone",
            "canine fluoroquinolone gaba",
            "not a seizure-alone",
            "canine ciprofloxacin colitis",
            "not an ahds-alone",
        ):
            self.assertIn(needle, CARD.lower(), msg=needle)


if __name__ == "__main__":
    unittest.main()
