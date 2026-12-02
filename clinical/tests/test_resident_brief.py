"""Resident brief must gate species and refuse invented doses."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from clinical.resident_brief import analyze, render  # noqa: E402


class ResidentBriefTests(unittest.TestCase):
    def test_no_species_no_dose(self):
        b = analyze("", "vomiting, give cerenon 1 mg/kg")
        self.assertTrue(any("no species" in x.lower() for x in b["hard_stops"]))
        self.assertIsNone(b["mg_per_kg"])
        self.assertIn("license", b["license"].lower())

    def test_cat_lily_is_aki(self):
        b = analyze("cat", "ate easter lily, vomiting")
        self.assertTrue(any("aki" in x.lower() for x in b["hard_stops"]))
        self.assertTrue(any("dog" in x.lower() for x in b["do_not"]))

    def test_dog_xylitol_glucose_not_charcoal(self):
        b = analyze("dog", "ate xylitol gum")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("glucose", joined)
        self.assertIn("charcoal", joined)
        self.assertEqual(b["nac_family"], "xylitol-consider")

    def test_cat_apap_hard_stop_and_apap_nac_family(self):
        b = analyze("cat", "owner gave tylenol")
        self.assertTrue(any("contraindicated" in x.lower() for x in b["hard_stops"]))
        self.assertEqual(b["nac_family"], "acetaminophen")
        self.assertTrue(any("hybrid" in x.lower() for x in b["do_not"]))

    def test_do_not_mix_sago_and_apap_nac(self):
        b = analyze("dog", "acetaminophen and sago palm")
        self.assertTrue(any("blend" in x.lower() or "mix" in x.lower() for x in b["hard_stops"] + b["do_not"]))

    def test_hamster_amoxicillin_hard_stop(self):
        b = analyze("hamster", "URI, start amoxicillin PO")
        self.assertTrue(any("hindgut" in x.lower() for x in b["hard_stops"]))

    def test_azotemic_cat_no_nsaid_no_dex(self):
        b = analyze("cat", "AKI creatinine 4.7, give meloxicam and DexSP")
        joined = " ".join(b["hard_stops"]).lower()
        self.assertIn("nsaid", joined)
        self.assertIn("dexsp", joined)

    def test_cefazolin_cri_rejected(self):
        b = analyze("cat", "sick, start cefazolin CRI overnight")
        self.assertTrue(any("cefazolin cri" in x.lower() for x in b["hard_stops"]))

    def test_drain_abdomen_without_paired_cr(self):
        b = analyze("cat", "tap the belly / drain abdomen tonight")
        self.assertTrue(any("do not drain" in x.lower() for x in b["hard_stops"]))

    def test_blocked_cat_not_constipation(self):
        b = analyze("cat", "straining in the box, blocked, give DexSP")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("urethral obstruction", joined)
        self.assertIn("constipation", joined)
        self.assertIn("dexsp", joined)
        self.assertIn("potassium", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_uroabdomen_not_free_fluid_alone(self):
        b = analyze("cat", "uroabdomen, ruptured bladder, tap the belly")
        loc = b["localization"].lower()
        self.assertIn("leak", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("pair", joined)
        self.assertIn("free fluid alone", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_right_kidney_soft_abdomen_localizes(self):
        b = analyze(
            "cat",
            "creatinine 4.7, right renomegaly, fluid-filled kidney",
            abdomen="soft abdomen, no tension",
            uop_ml_per_kg_hr=1.0,
        )
        self.assertIn("kidney/ureter", b["localization"].lower())
        joined = " ".join(b["do_not"]).lower()
        self.assertIn("not oliguria", joined)
        self.assertIn("uroabdomen", joined)
        self.assertTrue(any("referral" in x.lower() for x in b["do_next"]))

    def test_phosphide_is_phosphine(self):
        b = analyze("dog", "zinc phosphide rodenticide, book said phosgene")
        self.assertTrue(any("phosphine" in x.lower() for x in b["hard_stops"]))

    def test_unknown_rodenticide_not_vitamin_k(self):
        b = analyze("dog", "ate rodenticide, unknown block")
        self.assertTrue(any("vitamin k" in x.lower() for x in b["do_not"]))

    def test_dog_grape_is_aki(self):
        b = analyze("dog", "ate raisins")
        self.assertTrue(any("aki" in x.lower() for x in b["hard_stops"]))

    def test_ethylene_glycol_do_not_wait(self):
        b = analyze("cat", "licked antifreeze")
        self.assertTrue(any("fomepizole" in x.lower() for x in b["hard_stops"]))

    def test_cat_permethrin_not_atropine(self):
        b = analyze("cat", "dog permethrin spot-on, give atropine")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("permethrin", joined)
        self.assertIn("atropine", joined)

    def test_do_not_yank_linear_string(self):
        b = analyze("cat", "string under the tongue, yank the string")
        self.assertTrue(any("do not yank" in x.lower() for x in b["hard_stops"]))

    def test_vinyl_wrapper_is_fb_not_charcoal(self):
        b = analyze("cat", "2 whole beef jerky ingestion with potential vynyl")
        loc = b["localization"].lower()
        self.assertIn("foreign body", loc)
        self.assertIn("radiolucent", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("charcoal", joined)
        self.assertIn("prokinetic", joined)
        self.assertIn("wrapper", joined)
        self.assertIn("allium", joined)
        self.assertIn("digestibility", joined)
        self.assertNotIn("fanconi", " ".join(b["hard_stops"]).lower())
        self.assertIsNone(b["mg_per_kg"])
        both = analyze(
            "cat",
            "vynyl wrapper, fPL",
            abdomen="tense upper abdomen few days",
        )
        bloc = both["localization"].lower()
        self.assertIn("cranial", bloc)
        self.assertIn("foreign body", bloc)

    def test_no_species_still_flags_vinyl(self):
        b = analyze("", "ate vinyl wrapper")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("no species", joined)
        self.assertIn("foreign-body", joined)
        self.assertIn("charcoal", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gdv_no_emesis(self):
        b = analyze("dog", "GDV, induce emesis, trocar and send home, lactate 9 so euthanize")
        self.assertTrue(any("emesis" in x.lower() for x in b["do_not"]))
        loc = b["localization"].lower()
        self.assertIn("obstructive", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("right lateral", joined)
        self.assertIn("lactate cutoff", joined)
        self.assertIn("gastropexy", joined)
        self.assertIn("2013", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_rabbit_hold_prokinetic_until_obstruction_off(self):
        b = analyze("rabbit", "GI stasis, start metoclopramide and syringe-feed")
        self.assertTrue(any("obstruction" in x.lower() for x in b["hard_stops"]))

    def test_horse_ionophore(self):
        b = analyze("horse", "ate cattle feed with monensin")
        self.assertTrue(any("ionophore" in x.lower() or "cardiotoxic" in x.lower() for x in b["hard_stops"]))

    def test_acepromazine_not_for_storm(self):
        b = analyze("dog", "thunderstorm phobia, send home acepromazine")
        self.assertTrue(any("not an anxiolytic" in x.lower() for x in b["hard_stops"]))

    def test_peace_lily_is_not_feline_aki(self):
        b = analyze("cat", "ate peace lily")
        joined = " ".join(b["hard_stops"]).lower()
        self.assertIn("oxalate", joined)
        self.assertNotIn("aki emergency", joined)

    def test_lily_of_the_valley_is_cardiac(self):
        b = analyze("dog", "lily of the valley")
        self.assertTrue(any("cardiac glycoside" in x.lower() for x in b["hard_stops"]))

    def test_cream_of_tartar_is_grape_family(self):
        b = analyze("dog", "ate cream of tartar")
        self.assertTrue(any("tartaric" in x.lower() for x in b["hard_stops"]))

    def test_hops_no_nsaid_for_fever(self):
        b = analyze("dog", "got into hops, hyperthermia, give NSAID")
        self.assertTrue(any("nsaid" in x.lower() for x in b["do_not"]))

    def test_turtle_no_ivermectin(self):
        b = analyze("tortoise", "start ivermectin for mites")
        self.assertTrue(any("ivermectin" in x.lower() for x in b["hard_stops"]))

    def test_cattle_rda_not_overnight_medical(self):
        b = analyze("cattle", "fresh cow, right ping, possible RDA")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("surgical", joined)
        self.assertIn("dka", joined)

    def test_old_horse_no_phenylephrine(self):
        b = analyze("horse", "18 yo gelding, nephrosplenic entrapment, give phenylephrine")
        self.assertTrue(any("phenylephrine" in x.lower() for x in b["hard_stops"] + b["do_not"]))

    def test_large_colon_volvulus_is_surgery(self):
        b = analyze("horse", "broodmare, large colon volvulus")
        self.assertTrue(any("surgery" in x.lower() for x in b["hard_stops"]))

    def test_subclinical_bacteriuria_not_treated(self):
        b = analyze("dog", "subclinical bacteriuria, culture positive, start convenia")
        self.assertTrue(any("subclinical" in x.lower() for x in b["hard_stops"]))

    def test_sporadic_cystitis_not_14_days(self):
        b = analyze("dog", "sporadic cystitis, 14-day enrofloxacin")
        joined = " ".join(b["do_not"]).lower()
        self.assertIn("14-day", joined)
        self.assertIn("fluoroquinolone", joined)

    def test_high_dose_epi_withdrawn(self):
        b = analyze("cat", "CPA, high-dose epinephrine")
        self.assertTrue(any("high-dose" in x.lower() for x in b["hard_stops"] + b["do_not"]))

    def test_horse_cpr_not_sa_recover(self):
        b = analyze("horse", "arrest, start RECOVER epinephrine")
        self.assertTrue(any("large-animal" in x.lower() or "not the large-animal" in x.lower() for x in b["hard_stops"]))

    def test_horse_colitis_isolate_and_ice(self):
        b = analyze("horse", "acute colitis, fever, diarrhea")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertTrue(any("isolate" in x.lower() for x in b["hard_stops"]))
        self.assertIn("ice", joined)
        self.assertIn("volvulus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_colitis_shotgun_abx_without_phf(self):
        b = analyze("horse", "acute diarrhea, start antibiotics penicillin gentamicin metronidazole")
        self.assertTrue(any("shotgun" in x.lower() for x in b["hard_stops"]))

    def test_horse_phf_oxytet_not_shotgun_stop(self):
        b = analyze("horse", "Potomac horse fever, river pasture, start oxytetracycline")
        joined = " ".join(b["hard_stops"]).lower()
        self.assertNotIn("shotgun", joined)
        self.assertTrue(any("oxytetracycline" in x.lower() for x in b["do_next"]))
        self.assertTrue(any("ice" in x.lower() for x in b["do_next"]))

    def test_horse_colitis_polymyxin_off_if_azotemic(self):
        b = analyze("horse", "colitis, azotemic, start polymyxin B")
        self.assertTrue(any("polymyxin" in x.lower() for x in b["hard_stops"]))

    def test_dog_addison_crisis_not_aki_or_gi(self):
        b = analyze("dog", "Addisonian crisis, collapse, hyperkalemia, hyponatremia, bradycardia")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("fluids first", joined)
        self.assertIn("gastroenteritis", joined)
        self.assertIn("mg/dl", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_pred_before_acth_contaminates_assay(self):
        b = analyze("dog", "suspect Addison, give prednisolone then ACTH stim")
        self.assertTrue(any("contaminat" in x.lower() or "assay" in x.lower() for x in b["hard_stops"]))

    def test_addison_insulin_needs_glucose_first(self):
        b = analyze("dog", "Addisonian crisis, hyperkalemia, give insulin")
        self.assertTrue(any("glucose" in x.lower() for x in b["hard_stops"]))

    def test_dka_fluids_before_insulin(self):
        b = analyze("dog", "DKA, start insulin now, give bicarbonate")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("fluids first", joined)
        self.assertIn("bicarbonate", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dka_hypokalemia_hold_insulin(self):
        b = analyze("cat", "DKA, hypokalemia, start insulin")
        self.assertTrue(any("potassium" in x.lower() or "hypokal" in x.lower() for x in b["hard_stops"]))

    def test_hhs_is_not_dka(self):
        b = analyze("cat", "hyperosmolar HHS, no ketones")
        self.assertTrue(any("not dka" in x.lower() for x in b["hard_stops"]))

    def test_status_is_five_minutes_not_thirty(self):
        b = analyze("dog", "status epilepticus for 30 min, still seizing")
        joined = " ".join(b["hard_stops"]).lower()
        self.assertIn("5 min", joined)
        self.assertIn("30", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_no_oral_diazepam_home(self):
        b = analyze("cat", "cluster seizures, send home diazepam PO")
        self.assertTrue(any("oral diazepam" in x.lower() or "hepatic" in x.lower() for x in b["hard_stops"]))

    def test_cat_allium_delayed_heinz(self):
        b = analyze("cat", "ate onion and garlic powder, tired only")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("heinz", joined)
        self.assertIn("do not clear", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_garlic_not_few_hour_nephrotoxin(self):
        b = analyze("cat", "garlic toxicity, does it affect kidney within few hrs")
        loc = b["localization"].lower()
        self.assertIn("rbc", loc)
        self.assertIn("not primary feline aki", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("lily", joined)
        self.assertIn("few-hour nephrotoxin", joined)
        self.assertIn("after hemolysis", joined)
        self.assertIn("localize elsewhere", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_low_fat_not_forman_default(self):
        b = analyze("cat", "low fat diet for 3-5 days, pancreatitis")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("easy-to-digest lever", joined)
        self.assertIn("allium hemolysis clock", joined)
        self.assertIn("obstruction is off the table", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_high_fiber_not_easy_digest(self):
        b = analyze("cat", "high fiber diet after beef jerky, easy to digest")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("high fiber is not the easy-to-digest", joined)
        self.assertIn("residue", joined)
        self.assertIn("low fat is acceptable", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_chf_no_default_shock_bolus(self):
        b = analyze("dog", "CHF pulmonary edema, give a shock bolus")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("cardiogenic", joined)
        self.assertIn("shock bolus", joined)
        self.assertIn("2013", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_hypovolemic_shock_not_tachycardia(self):
        b = analyze("cat", "hypovolemic shock, hemoabdomen")
        joined = " ".join(b["do_not"] + b["do_next"] + b["hard_stops"]).lower()
        self.assertIn("bradycardia", joined)
        self.assertIn("pcv/ts", joined)
        self.assertIn("type-specific", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemoabdomen_not_vitamin_k_or_invented_pcv_cutoff(self):
        b = analyze("dog", "hemoabdomen, give vitamin K, transfuse at PCV 20")
        loc = b["localization"].lower()
        self.assertIn("pcv/ts", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("anticoagulant", joined)
        self.assertIn("cutoff", joined)
        self.assertIn("round belly", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_anaphylaxis_epi_not_benadryl_or_hives_required(self):
        b = analyze(
            "dog",
            "anaphylaxis after vaccine, collapse, no hives, gallbladder halo, give diphenhydramine and DexSP",
        )
        loc = b["localization"].lower()
        self.assertIn("liver", loc)
        self.assertIn("hives may be absent", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("epinephrine is the crash drug", joined)
        self.assertIn("diphenhydramine does not reverse", joined)
        self.assertIn("not pathognomonic", joined)
        self.assertIn("2013", joined)
        self.assertNotIn("90 ml/kg", joined)
        self.assertNotIn("gallbladder mucocele", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_anaphylaxis_respiratory_not_high_dose_epi(self):
        b = analyze("cat", "anaphylaxis, vaccine reaction, dyspnea, high-dose epinephrine")
        loc = b["localization"].lower()
        self.assertIn("respiratory", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("epinephrine is the crash drug", joined)
        self.assertIn("high-dose epinephrine is not the anaphylaxis plan", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_anaphylaxis_epinephrine_is_not_cpr(self):
        b = analyze("dog", "anaphylaxis, give epinephrine")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertNotIn("2-minute cycles", joined)
        self.assertIn("epinephrine is the crash drug", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_sibling_cats_not_same_discharge_or_toxic_threshold_or_12h_npo(self):
        b = analyze(
            "cat",
            "two cats same household sibling garlic beef jerky, copy discharge, "
            "below the typical toxic threshold, withhold food 12 hours if vomiting",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("same household is not the same localization", joined)
        self.assertIn("two patients = two discharges", joined)
        self.assertIn("toxic threshold", joined)
        self.assertIn("12 hours", joined)
        self.assertIn("hepatic lipidosis", joined)
        self.assertIn("dentistry", joined)
        self.assertIn("dc-gi", joined)
        self.assertTrue(any("heinz" in x.lower() or "allium" in x.lower() for x in b["hard_stops"] + [b["localization"]]))
        self.assertIsNone(b["mg_per_kg"])

    def test_never_bolus_kcl_bag(self):
        b = analyze("dog", "shock, bolus the KCl bag")
        self.assertTrue(any("kcl" in x.lower() for x in b["hard_stops"]))
        self.assertIsNone(b["mg_per_kg"])

    def test_tamponade_not_lasix_or_shock_bolus(self):
        b = analyze("dog", "pericardial tamponade, muffled heart, give furosemide and a shock bolus")
        loc = b["localization"].lower()
        self.assertIn("obstructive", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("diuretic", joined)
        self.assertIn("furosemide", joined)
        self.assertIn("2013", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tension_pneumo_not_rads_first_or_lasix(self):
        b = analyze("dog", "tension pneumothorax, barrel-chested, no glide sign, give furosemide, wait for rads")
        loc = b["localization"].lower()
        self.assertIn("pleural", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("decompress now", joined)
        self.assertIn("radiograph", joined)
        self.assertIn("furosemide", joined)
        self.assertIn("2013", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_pyothorax_not_one_tap_home_or_lasix(self):
        b = analyze("cat", "pyothorax pleural effusion, one tap and send home, give furosemide")
        loc = b["localization"].lower()
        self.assertIn("pleural", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("radiographs are not therapy", joined)
        self.assertIn("one tap", joined)
        self.assertIn("anaerobic", joined)
        self.assertIn("lasix", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_fpl_tense_upper_abdomen_is_forman_not_tonight_meal(self):
        b = analyze(
            "cat",
            "sucralfate IVF fPL test",
            abdomen="tense upper abdomen few days",
        )
        loc = b["localization"].lower()
        self.assertIn("cranial", loc)
        self.assertIn("timeline", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("pathognomonic", joined)
        self.assertIn("withhold", joined)
        self.assertIn("hepatic lipidosis", joined)
        self.assertIn("sucralfate", joined)
        self.assertIn("dietary indiscretion", joined)
        self.assertTrue(any("forman" in x.lower() for x in b["sources"]))
        self.assertIsNone(b["mg_per_kg"])

    def test_snap_fpl_weak_positive_is_abnormal_not_diagnosis(self):
        b = analyze("cat", "fpl snap weak positive, tense cranial abdomen")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("abnormal snap", joined)
        self.assertIn("not a diagnosis and not a negative", joined)
        self.assertIn("equivocal", joined)
        self.assertIn("housemate", joined)
        self.assertNotRegex(" ".join(b["hard_stops"] + b["do_not"]), r"\b5\.[34]\b")
        self.assertIsNone(b["mg_per_kg"])

    def test_one_time_opioid_not_oddi_reason_to_skip_analgesia(self):
        b = analyze("cat", "mild pancreatitis, SNAP fPL weak positive, one-time buprenorphine")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("analgesia, not a pancreatitis disease-modifier", joined)
        self.assertIn("buprenorphine is adequate for most cats", joined)
        self.assertIn("sphincter-of-oddi", joined)
        self.assertIn("nsaid", joined)
        self.assertIn("ileus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_opioid_cc_volume_is_not_a_dose_without_vial(self):
        b = analyze("cat", "mild pancreatitis, buprenorphine 0.16 cc IV")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("volume is not a dose", joined)
        self.assertIn("mg/ml", joined)
        self.assertIn("simbadol", joined)
        self.assertNotIn("0.16", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gabapentin_does_not_replace_opioid_in_acute_pancreatitis(self):
        b = analyze("cat", "pancreatitis, colleague said give gabapentin instead of buprenorphine")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("does not replace opioid", joined)
        self.assertIn("primary analgesic", joined)
        self.assertIn("chronic", joined)
        self.assertIn("xylitol", joined)
        self.assertIn("housemate", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_imha_needs_saline_agglutination_not_garlic_pred(self):
        b = analyze("dog", "IMHA, autoagglutination, give prednisolone for garlic hemolytic anemia")
        loc = b["localization"].lower()
        self.assertIn("hemolysis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("4 drops", joined)
        self.assertIn("not imha until", joined)
        self.assertIn("heinz", joined)
        self.assertIn("immunosuppress", joined)
        self.assertIn("thromboprophylaxis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_imha_spherocytes_not_a_criterion(self):
        b = analyze("cat", "IMHA, spherocytes, DexSP, transfuse at PCV 12")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("do not diagnose feline imha on spherocytes", joined)
        self.assertIn("dexsp", joined)
        self.assertIn("pcv transfusion cutoff", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tbi_no_dexsp_or_lasix_or_mannitol_while_dry(self):
        b = analyze(
            "dog",
            "head trauma, Cushing reflex, hypovolemic, give DexSP and furosemide and mannitol",
        )
        loc = b["localization"].lower()
        self.assertIn("cushing", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("steroids are contraindicated", joined)
        self.assertIn("dexsp", joined)
        self.assertIn("furosemide", joined)
        self.assertIn("mannitol", joined)
        self.assertIn("hypovolemic", joined)
        self.assertIn("glucose", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_sepsis_is_not_a_sirs_checkbox(self):
        b = analyze(
            "dog",
            "sepsis, SIRS 2 of 4, lactate 6 so euthanize, DexSP and 90 mL/kg then send home as GI",
        )
        loc = b["localization"].lower()
        self.assertIn("organ dysfunction", loc)
        self.assertIn("distributive", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("not a sirs checkbox", joined)
        self.assertIn("lactate/map", joined)
        self.assertIn("source", joined)
        self.assertIn("dexsp", joined)
        self.assertIn("just gi", joined)
        self.assertIn("2013", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_sepsis_hypothermia_not_waiting_for_fever(self):
        b = analyze("cat", "septic shock, hypothermic, start high-dose DexSP")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("hypothermic", joined)
        self.assertIn("dexsp", joined)
        self.assertIn("source", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_dyspnea_name_the_space_before_cocktail(self):
        b = analyze(
            "cat",
            "open-mouth breathing, wheeze, give Lasix and albuterol and DexSP, then rads",
        )
        loc = b["localization"].lower()
        self.assertIn("name the space", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("lasix + albuterol + dexsp", joined)
        self.assertIn("furosemide", joined)
        self.assertIn("wrestle", joined)
        self.assertIn("anxiety", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_azotemic_asthma_cat_still_no_dexsp(self):
        b = analyze("cat", "asthma, AKI, creatinine high, start DexSP")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("no dexsp", joined)
        self.assertIn("name the space", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_ahds_is_not_a_diagnosis_and_not_routine_antibiotics(self):
        b = analyze(
            "dog",
            "AHDS HGE bloody diarrhea, send home as colitis, shotgun antibiotics, skip parvo SNAP",
        )
        loc = b["localization"].lower()
        self.assertIn("not a diagnosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("parvo", joined)
        self.assertIn("colitis", joined)
        self.assertIn("shotgun", joined)
        self.assertIn("pcv", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_parvo_still_tested_if_stool_not_red(self):
        b = analyze("dog", "puppy parvovirus, diarrhea not bloody, unvaccinated")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("non-bloody", joined)
        self.assertIn("isolate", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_eclampsia_no_cacl_sq_no_prenatal_calcium(self):
        b = analyze(
            "dog",
            "nursing 3 weeks postpartum, tremors and seizure, give calcium chloride SQ, "
            "start oral calcium during next pregnancy",
        )
        loc = b["localization"].lower()
        self.assertIn("hypocalcemia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("calcium gluconate", joined)
        self.assertIn("subcutaneous", joined)
        self.assertIn("pregnancy", joined)
        self.assertIn("glucose", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dystocia_oxytocin_not_for_obstruction(self):
        b = analyze(
            "dog",
            "bulldog dystocia, green discharge before first puppy, give oxytocin at home",
        )
        loc = b["localization"].lower()
        self.assertIn("placental separation", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stuck fetus", joined)
        self.assertIn("c-section", joined)
        self.assertIn("breeder", joined)
        self.assertIn("hour", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_larpar_not_lasix_albuterol_not_ice_water(self):
        b = analyze(
            "dog",
            "Labrador inspiratory stridor, voice change, give Lasix and albuterol, ice-water bath",
        )
        loc = b["localization"].lower()
        self.assertIn("larynx", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("kennel cough", joined)
        self.assertIn("furosemide", joined)
        self.assertIn("bronchodilator", joined)
        self.assertIn("ice-water", joined)
        self.assertIn("aspiration", joined)
        self.assertIn("tie-back", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_larpar_no_throat_exam_without_tube(self):
        b = analyze("dog", "laryngeal paralysis, crashing")
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("tube", joined)
        self.assertIn("tracheostomy", joined)
        self.assertIn("rads are not diagnostic", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_toy_puppy_hypoglycemia_glucose_not_keppra(self):
        b = analyze(
            "dog",
            "Yorkie puppy seizure, give keppra, send home, pour Karo into mouth",
        )
        loc = b["localization"].lower()
        self.assertIn("glucose now is the syringe", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("keppra", joined)
        self.assertIn("pour syrup", joined)
        self.assertIn("insulinoma puppy", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_toy_puppy_hypoglycemia_no_npo(self):
        b = analyze("dog", "8-week Maltese, dull, hypoglycemia, NPO, insulinoma")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("npo", joined)
        self.assertIn("insulinoma", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_type_b_not_type_a_stop_bag_not_diphen_first(self):
        b = analyze(
            "cat",
            "type B cat, transfusion reaction, give type A blood, diphenhydramine first",
        )
        loc = b["localization"].lower()
        self.assertIn("stop and look", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stop the bag first", joined)
        self.assertIn("type a blood to a type b cat", joined)
        self.assertIn("diphenhydramine is not first", joined)
        self.assertIn("no universal donor", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_taco_no_shock_bolus_no_restart_unit(self):
        b = analyze(
            "dog",
            "transfusion reaction TACO, restart the same unit, shock bolus",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("stop the bag first", joined)
        self.assertIn("restart the same unit", joined)
        self.assertIn("shock bolus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_vestibular_not_dexsp_stroke(self):
        b = analyze(
            "dog",
            "old dog head tilt and nystagmus, give DexSP for stroke",
        )
        loc = b["localization"].lower()
        self.assertIn("peripheral vs central before home", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("dexsp", joined)
        self.assertIn("stroke", joined)
        self.assertIn("meclizine", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_vestibular_stop_metronidazole_and_horner_is_ear(self):
        b = analyze(
            "dog",
            "head tilt, nystagmus, Horner and facial paralysis, on metronidazole, vertical nystagmus",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stop metronidazole", joined)
        self.assertIn("inner ear", joined)
        self.assertIn("vertical nystagmus", joined)
        self.assertIn("just old", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_snakebite_not_ice_tourniquet_dexsp_nsaid(self):
        b = analyze(
            "dog",
            "rattlesnake bite, ice the limb, tourniquet, give DexSP and carprofen",
        )
        loc = b["localization"].lower()
        self.assertIn("antivenom is the specific", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not ice, cut, suck, or tourniquet", joined)
        self.assertIn("tourniquet", joined)
        self.assertIn("dexsp is not the antivenom", joined)
        self.assertIn("nsaid", joined)
        self.assertIn("1–5 vials", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_coral_not_dry_bite_home(self):
        b = analyze(
            "dog",
            "coral snake, dry bite, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("ventilate", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a spreading limb home as a dry bite", joined)
        self.assertIn("coral snake", joined)
        self.assertIn("ventilate", joined)
        self.assertIn("not manufactured", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_he_not_benzo_dexsp(self):
        b = analyze(
            "dog",
            "head pressing, hepatic encephalopathy, give diazepam and DexSP",
        )
        loc = b["localization"].lower()
        self.assertIn("ammonia is not the diagnosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not give benzodiazepines for hepatic encephalopathy", joined)
        self.assertIn("dexsp", joined)
        self.assertIn("glucose now", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_he_somnolent_no_oral_lactulose_no_routine_ffp(self):
        b = analyze(
            "cat",
            "acute liver failure, somnolent, pour lactulose, FFP for prolonged PT",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not pour lactulose into a somnolent mouth", joined)
        self.assertIn("routine ffp", joined)
        self.assertIn("long pt", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_proptosis_lubricate_not_dry_home(self):
        b = analyze(
            "dog",
            "pug proptosis, send home dry, no lubricant",
        )
        loc = b["localization"].lower()
        self.assertIn("lubricate now", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a dry globe home", joined)
        self.assertIn("replacement or enucleation tonight", joined)
        self.assertIn("3-hour", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_proptosis_not_lobby_push_or_flunixin(self):
        b = analyze(
            "cat",
            "proptosis, push the globe back without sedation, flunixin and DexSP",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("vision is grave", joined)
        self.assertIn("without anesthesia", joined)
        self.assertIn("flunixin", joined)
        self.assertIn("dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_neonate_not_swing_doxapram_atropine(self):
        b = analyze(
            "dog",
            "newborn puppy, swing to clear airway, doxapram and atropine for bradycardia",
        )
        loc = b["localization"].lower()
        self.assertIn("warm before you feed", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not swing the neonate", joined)
        self.assertIn("doxapram is not routine", joined)
        self.assertIn("atropine is not for neonatal bradycardia", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_fading_kitten_not_tube_feed_cold_or_runt_home(self):
        b = analyze(
            "cat",
            "fading kitten, hypothermic, tube feed formula, send home as small of the litter",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("warm before you feed", joined)
        self.assertIn("tube-feed a cold", joined)
        self.assertIn("small of the litter", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_mastitis_not_sore_milk_home_or_dexsp(self):
        b = analyze(
            "dog",
            "postpartum fever, mastitis, send home as sore milk, give DexSP",
        )
        loc = b["localization"].lower()
        self.assertIn("name the gland or the uterus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a septic dam home as sore milk", joined)
        self.assertIn("dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gangrenous_mastitis_is_surgery_tonight(self):
        b = analyze(
            "dog",
            "gangrenous mastitis, necrotic gland, pups still nursing, flunixin",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("gangrene is surgery tonight", joined)
        self.assertIn("nsaid", joined)
        self.assertIn("1% iodine", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_glaucoma_not_conjunctivitis_home_or_atropine(self):
        b = analyze(
            "dog",
            "acute glaucoma, red painful eye, send home as conjunctivitis, atropine",
        )
        loc = b["localization"].lower()
        self.assertIn("measure iop now", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send home as conjunctivitis", joined)
        self.assertIn("atropine", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_latanoprost_before_lens_or_anterior_luxation(self):
        b = analyze(
            "dog",
            "glaucoma, latanoprost, anterior lens luxation, lens not seen",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("check the lens before latanoprost", joined)
        self.assertIn("anterior luxation", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_glaucoma_no_latanoprost_default_or_ivt_gentamicin(self):
        b = analyze(
            "cat",
            "glaucoma, latanoprost, intravitreal gentamicin, DexSP",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("prostaglandin analogs are uncommon", joined)
        self.assertIn("intravitreal gentamicin is contraindicated in cats", joined)
        self.assertIn("dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_confirmed_uti_does_not_close_hyperca(self):
        b = analyze(
            "cat",
            "UTI confirmed, hypercalcemia, iCa high, tCa high, maybe lymphoma, DexSP",
        )
        loc = b["localization"].lower()
        self.assertIn("not an albumin artifact", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("confirmed uti is infection, not fic", joined)
        self.assertIn("uti does not close the calcium problem list", joined)
        self.assertIn("do not dexsp", joined)
        self.assertIn("image for caox", joined)
        self.assertNotIn("fic until culture", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_uveitis_not_conjunctivitis_home_or_steroid_on_ulcer(self):
        b = analyze(
            "cat",
            "anterior uveitis, aqueous flare, send home as conjunctivitis, atropine, high IOP, DexSP",
        )
        loc = b["localization"].lower()
        self.assertIn("typically low", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send uveitis home as conjunctivitis", joined)
        self.assertIn("do not atropine uveitis if iop is high", joined)
        self.assertIn("dexsp-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_anterior_lens_luxation_no_latanoprost_refer_tonight(self):
        b = analyze(
            "dog",
            "terrier anterior lens luxation latanoprost",
        )
        loc = b["localization"].lower()
        self.assertIn("look at the lens", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("no latanoprost", joined)
        self.assertIn("refer tonight", joined)
        self.assertIn("miosis traps", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hyphema_is_a_sign_not_aspirin_or_red_eye_home(self):
        b = analyze(
            "dog",
            "hyphema, blood in the anterior chamber, send home as red eye, aspirin",
        )
        loc = b["localization"].lower()
        self.assertIn("sign, not a diagnosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("hyphema is a sign, not a diagnosis", joined)
        self.assertIn("aspirin is contraindicated", joined)
        self.assertIn("do not send hyphema home as a red eye", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_claw_corneal_laceration_look_at_lens_no_lobby_yank(self):
        b = analyze(
            "dog",
            "cat claw in the eye, corneal laceration, seidel positive, yank the thorn, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("look at the lens", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a leaking globe home", joined)
        self.assertIn("do not yank a deep", joined)
        self.assertIn("traumatic lens sarcoma", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_sudden_blind_not_sards_without_erg_or_book_pred(self):
        b = analyze(
            "dog",
            "sudden blindness, SARDS, give prednisolone, DexSP",
        )
        loc = b["localization"].lower()
        self.assertIn("name the space", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not call sudden blindness sards without an erg", joined)
        self.assertIn("do not harvest book pred 1.0", joined)
        self.assertIn("do not dexsp or copy book pred", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_enrofloxacin_and_hypertensive_rd(self):
        b = analyze(
            "cat",
            "went blind after enrofloxacin, retinal detachment, ivermectin",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("enrofloxacin", joined)
        self.assertIn("measure bp tonight", joined)
        self.assertIn("ivermectin", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_eyelid_margin_not_glue_and_home(self):
        b = analyze(
            "dog",
            "eyelid laceration, lid margin, glue the lid and send home, chlorhexidine in the eye",
        )
        loc = b["localization"].lower()
        self.assertIn("repair tonight", loc)
        self.assertIn("figure-of-eight", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not glue-and-home", joined)
        self.assertIn("chlorhexidine", joined)
        self.assertIn("stain the", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_alkali_splash_not_neutralize(self):
        b = analyze(
            "dog",
            "alkali splash in the eye, neutralize with boric acid ointment",
        )
        loc = b["localization"].lower()
        self.assertIn("lavage now", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not neutralize", joined)
        self.assertIn("minimum of 20 minutes", joined)
        self.assertIn("boric-acid", joined)
        self.assertNotIn("alkaline phosphatase", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chem_eye_not_send_home_burning_or_steroid(self):
        b = analyze(
            "cat",
            "bleach in the eye, chemical keratitis, steroid drop, send home still burning",
        )
        loc = b["localization"].lower()
        self.assertIn("lavage now", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send home still burning", joined)
        self.assertIn("do not put a topical steroid", joined)
        self.assertIn("fluorescein after", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_alkaline_phosphatase_is_not_chem_eye(self):
        b = analyze("cat", "alkaline phosphatase high, no eye signs")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lavage now", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertNotIn("do not neutralize", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_melting_ulcer_not_steroid_or_home(self):
        b = analyze(
            "dog",
            "melting corneal ulcer, keratomalacia, steroid drop, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("refer tonight", loc)
        self.assertNotIn("cat-claw or corneal laceration", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a melting eye home", joined)
        self.assertIn("do not steroid a melt", joined)
        self.assertIn("cytology and culture", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_descemetocele_not_grid_or_burr(self):
        b = analyze(
            "cat",
            "descemetocele, deep stromal ulcer, grid keratotomy, diamond burr, enrofloxacin, triple antibiotic",
        )
        loc = b["localization"].lower()
        self.assertIn("descemetocele", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not grid a melt", joined)
        self.assertIn("keratotomy is not recommended in cats", joined)
        self.assertIn("enrofloxacin", joined)
        self.assertIn("bnp", joined)
        self.assertNotIn("fic until culture", joined)
        self.assertNotIn("sporadic cystitis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_indolent_ulcer_not_a_melt_and_no_grid_in_cat(self):
        b = analyze(
            "cat",
            "indolent ulcer, SCCED, loose epithelial lip, grid keratotomy",
        )
        loc = b["localization"].lower()
        self.assertIn("loose epithelial lip", loc)
        self.assertIn("not a melt", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not grid a cat", joined)
        self.assertIn("sequestrum", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_boxer_ulcer_not_antibiotic_alone(self):
        b = analyze(
            "dog",
            "Boxer ulcer, recurrent corneal erosion, steroid drop",
        )
        loc = b["localization"].lower()
        self.assertIn("loose epithelial lip", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("antibiotic drops alone", joined)
        self.assertIn("do not put a steroid", joined)
        self.assertIn("diamond burr or grid", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_sequestrum_not_pick_or_grid_or_home(self):
        b = analyze(
            "cat",
            "corneal sequestrum, black corneal plaque, pick the plaque, grid keratotomy, send home it will slough",
        )
        loc = b["localization"].lower()
        self.assertIn("keratectomy conversation", loc)
        self.assertIn("depth may be hidden", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not pick or peel", joined)
        self.assertIn("do not grid a cat", joined)
        self.assertIn("it will slough", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_sequestrum_is_not_this_disease(self):
        b = analyze("dog", "corneal sequestrum, brown corneal plaque")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("cat disease", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_dendritic_fhv_no_steroid_no_grid(self):
        b = analyze(
            "cat",
            "dendritic ulcer, FHV, sneezing, steroid drop, grid keratotomy",
        )
        loc = b["localization"].lower()
        self.assertIn("dendritic", loc)
        self.assertIn("uri supports", loc)
        self.assertIn("pcr is not required", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not put a steroid", joined)
        self.assertIn("do not grid a cat", joined)
        self.assertIn("l-lysine 500", joined)
        self.assertIn("antiviral", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_fhv_melt_not_just_herpes(self):
        b = analyze(
            "cat",
            "geographic ulcer, herpes keratitis, melting ulcer, send home just herpes",
        )
        loc = b["localization"].lower()
        self.assertIn("coalesced dendrites", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("just herpes", joined)
        self.assertIn("melting", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_dendritic_is_cat_conversation(self):
        b = analyze("dog", "dendritic ulcer, feline herpesvirus")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("cat conversation", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_eosinophilic_keratitis_stain_first_no_steroid_on_ulcer(self):
        b = analyze(
            "cat",
            "eosinophilic keratitis, pink corneal plaque, ulcer, steroid drop, valacyclovir, megestrol",
        )
        loc = b["localization"].lower()
        self.assertIn("pink-to-white", loc)
        self.assertIn("cytology", loc)
        self.assertIn("not a brown sequestrum", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stain first", joined)
        self.assertIn("do not put a steroid", joined)
        self.assertIn("valacyclovir is contraindicated", joined)
        self.assertIn("megestrol is not the night default", joined)
        self.assertNotIn("do not pick or peel", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_pink_plaque_is_not_lip_rodent_ulcer(self):
        b = analyze(
            "cat",
            "white corneal plaque, proliferative keratitis, rodent ulcer of the lip, send home as conjunctivitis",
        )
        loc = b["localization"].lower()
        self.assertIn("not a lip rodent ulcer", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("skin complex", joined)
        self.assertIn("conjunctivitis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_eosinophilic_keratitis_is_cat_conversation(self):
        b = analyze("dog", "eosinophilic keratitis, pink corneal plaque")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("cat conversation", joined)
        self.assertIn("pannus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_lip_eosinophilic_ulcer_does_not_open_fek(self):
        b = analyze("cat", "rodent ulcer of the lip, eosinophilic granuloma, no eye signs")
        loc = (b.get("localization") or "").lower()
        self.assertNotIn("eosinophilic keratitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_kcs_stt_before_drops_not_conjunctivitis(self):
        b = analyze(
            "dog",
            "dry eye, KCS, mucopurulent ocular discharge, ulcer, steroid drop, send home as conjunctivitis",
        )
        loc = b["localization"].lower()
        self.assertIn("stt before any drops", loc)
        self.assertIn("not conjunctivitis until the strip", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a sticky red", joined)
        self.assertIn("do not put a steroid combo", joined)
        self.assertIn("csa 0.2", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_kcs_atropine_and_skin_tacrolimus_and_excise_gland(self):
        b = analyze(
            "dog",
            "keratoconjunctivitis sicca, atropine, dermatologic tacrolimus, cherry eye, excise the gland",
        )
        loc = b["localization"].lower()
        self.assertIn("aqueous tear deficiency", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("atropine dries tears", joined)
        self.assertIn("dermatologic tacrolimus", joined)
        self.assertIn("do not excise", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_kcs_is_uncommon_fhv_on_list(self):
        b = analyze("cat", "dry eye, KCS, lusterless cornea")
        loc = b["localization"].lower()
        self.assertIn("cats uncommon", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("fhv scarring", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_kcs_melt_not_home(self):
        b = analyze(
            "dog",
            "KCS, melting ulcer, send home still melting",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("do not send a melting dry eye home", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cherry_eye_replace_do_not_excise(self):
        b = analyze(
            "dog",
            "cherry eye, red mass third eyelid, excise the gland, send home dry it will go back",
        )
        loc = b["localization"].lower()
        self.assertIn("prolapsed nictitans gland", loc)
        self.assertIn("do not excise", loc)
        self.assertIn("other eye", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not excise", joined)
        self.assertIn("it will go back", joined)
        self.assertIn("lubricate", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_cherry_eye_still_do_not_excise(self):
        b = analyze("cat", "cherry eye, nictitans gland prolapse")
        loc = b["localization"].lower()
        self.assertIn("tear gland", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("uncommon", joined)
        self.assertIn("do not excise", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dacryocystitis_not_conjunctivitis_check_tooth(self):
        b = analyze(
            "dog",
            "dacryocystitis, epiphora, medial canthus swell, send home as conjunctivitis, carnassial",
        )
        loc = b["localization"].lower()
        self.assertIn("lacrimal sac", loc)
        self.assertIn("carnassial", loc)
        self.assertIn("not conjunctivitis until the duct is open", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send dacryocystitis home as conjunctivitis", joined)
        self.assertIn("jones", joined)
        self.assertIn("carnassial", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dacryo_no_harvest_nylon_or_flush_melt(self):
        b = analyze(
            "dog",
            "nasolacrimal obstruction, fistula at medial eyelid, 2-0 nylon, flush every 3 days, melting ulcer",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("nylon", joined)
        self.assertIn("do not flush a melting", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_orbital_cellulitis_not_conjunctivitis_lubricate(self):
        b = analyze(
            "dog",
            "orbital cellulitis, pain opening the mouth, exophthalmos, send home as conjunctivitis",
        )
        loc = b["localization"].lower()
        self.assertIn("pain on opening the mouth", loc)
        self.assertIn("not conjunctivitis", loc)
        self.assertIn("not proptosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("lubricate", joined)
        self.assertIn("last molar", joined)
        self.assertIn("do not send orbital cellulitis home as conjunctivitis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_painless_exophthalmos_not_default_cellulitis(self):
        b = analyze(
            "dog",
            "retrobulbar mass, painless exophthalmos, no pain opening the mouth",
        )
        loc = b["localization"].lower()
        self.assertIn("exophthalmos", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("painless exophthalmos is not default cellulitis", joined)
        self.assertIn("neoplasia", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_mmm_do_not_pry_draw_2m_first(self):
        b = analyze(
            "dog",
            "masticatory myositis, cannot open the jaw, pry the jaw open, steroid before titer, send home as picky",
        )
        loc = b["localization"].lower()
        self.assertIn("type 2m", loc)
        self.assertIn("limbs spared", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not pry the jaw", joined)
        self.assertIn("2m antibody before steroids", joined)
        self.assertIn("picky", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_trismus_with_risus_is_tetanus_not_mmm_only(self):
        b = analyze("dog", "trismus, risus sardonicus, sawhorse")
        loc = b["localization"].lower()
        self.assertIn("tetanus", loc)
        self.assertIn("not isolated masticatory", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("tetanus", joined)
        self.assertIn("not mmm", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetanus_risus_sawhorse_quiet_dark_not_just_lockjaw(self):
        b = analyze(
            "dog",
            "puncture wound, risus sardonicus, sawhorse, pry the jaw, send home as just lockjaw",
        )
        loc = b["localization"].lower()
        self.assertIn("tetanus", loc)
        self.assertIn("consciousness", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("quiet", joined)
        self.assertIn("do not pry the jaw", joined)
        self.assertIn("just lockjaw", joined)
        self.assertIn("plumb", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetanus_cat_can_get_it_no_harvest_iu(self):
        b = analyze(
            "cat",
            "tetanus, 500 IU antitoxin, metronidazole table, DexSP, AKI",
        )
        loc = b["localization"].lower()
        self.assertIn("tetanus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("cats can get tetanus", joined)
        self.assertIn("do not harvest antitoxin", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_isolated_mmm_is_not_called_tetanus(self):
        b = analyze(
            "dog",
            "masticatory myositis, cannot open the jaw, temporalis swollen, limbs normal",
        )
        loc = b["localization"].lower()
        self.assertIn("type 2m", loc)
        self.assertNotIn("tetanospasmin", loc)
        joined = " ".join(b["hard_stops"] + b["do_next"]).lower()
        self.assertIn("2m antibody", joined)
        self.assertNotIn("just lockjaw", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cherry_eye_third_eyelid_is_not_tetanus(self):
        b = analyze("dog", "cherry eye, red mass at third eyelid")
        loc = b["localization"].lower()
        self.assertNotIn("tetanospasmin", loc)
        self.assertNotIn("sawhorse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tick_paralysis_search_coat_not_just_tired(self):
        b = analyze(
            "dog",
            "tick paralysis, Dermacentor, ascending flaccid, send home as just tired",
        )
        loc = b["localization"].lower()
        self.assertIn("flaccid", loc)
        self.assertIn("not tetanus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("search the whole coat", joined)
        self.assertIn("just tired", joined)
        self.assertIn("not commercial in the us", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_botulism_carrion_no_harvest_iu(self):
        b = analyze(
            "dog",
            "botulism, spoiled food, flaccid paralysis, type C 10000 units",
        )
        loc = b["localization"].lower()
        self.assertIn("botulism", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("carrion", joined)
        self.assertIn("do not harvest", joined)
        self.assertIn("aminoglycoside", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_flaccid_is_not_called_tetanus(self):
        b = analyze("cat", "ascending flaccid tetraparesis, search the coat")
        loc = b["localization"].lower()
        self.assertIn("flaccid", loc)
        self.assertNotIn("tetanospasmin", loc)
        joined = " ".join(b["hard_stops"]).lower()
        self.assertIn("flaccid, not tetanus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_tick_preventative_is_not_tick_paralysis(self):
        b = analyze("dog", "Lyme vaccine, tick preventative, no weakness")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("flaccid ascending", loc)
        self.assertNotIn("putative nephropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_apn_coonhound_steroids_not_helpful(self):
        b = analyze(
            "dog",
            "coonhound paralysis, raccoon bite last week, DexSP, send home as just tired",
        )
        loc = b["localization"].lower()
        self.assertIn("apn", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("steroids are not helpful", joined)
        self.assertIn("just tired", joined)
        self.assertIn("search the coat", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_fulminant_mg_no_harvest_tensilon(self):
        b = analyze(
            "dog",
            "fulminant myasthenia, megaesophagus, Tensilon 0.2 mg/kg, send home as just GI",
        )
        loc = b["localization"].lower()
        self.assertIn("myasthenia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not harvest tensilon", joined)
        self.assertIn("just gi", joined)
        self.assertIn("upright feeding", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_raw_chicken_flaccid_offers_apn(self):
        b = analyze("dog", "raw chicken, flaccid tetraparesis, Campylobacter")
        loc = b["localization"].lower()
        self.assertIn("apn", loc)
        joined = " ".join(b["do_next"] + b["hard_stops"]).lower()
        self.assertIn("raw chicken", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bunny_hop_is_not_apn(self):
        b = analyze("dog", "polyradiculoneuritis, puppy bunny-hop, pelvic rigidity")
        joined = " ".join(b["hard_stops"]).lower()
        self.assertIn("protozoal", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_trigem_dropped_jaw_cannot_close_not_mmm(self):
        b = analyze(
            "dog",
            "dropped jaw, cannot close the mouth, pry the jaw, send home as picky",
        )
        loc = b["localization"].lower()
        self.assertIn("cannot close", loc)
        self.assertIn("not masticatory", loc)
        self.assertNotIn("type 2m", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not pry the jaw", joined)
        self.assertIn("picky", joined)
        self.assertIn("3–4 weeks", joined)
        self.assertIn("fluids", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cannot_open_is_still_mmm_not_trigem(self):
        b = analyze(
            "dog",
            "masticatory myositis, cannot open the jaw, temporalis swollen, limbs normal",
        )
        loc = b["localization"].lower()
        self.assertIn("type 2m", loc)
        self.assertNotIn("trigeminal neuritis", loc)
        self.assertNotIn("cannot close", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_trigem_cat_uncommon_no_harvest_steroid(self):
        b = analyze(
            "cat",
            "trigeminal neuritis, dropped jaw, steroid table, DexSP, AKI",
        )
        loc = b["localization"].lower()
        self.assertIn("trigeminal", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("uncommon", joined)
        self.assertIn("do not harvest a steroid table", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_2m_elisa_serum_before_steroids_not_ruleout(self):
        b = analyze(
            "dog",
            "2M ELISA, already on steroids 10 days, negative titer, send home as picky",
        )
        loc = b["localization"].lower()
        self.assertIn("type 2m", loc)
        self.assertIn("2m antibody before steroids", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("not a rule-out", joined)
        self.assertIn("serum", joined)
        self.assertIn("freeze", joined)
        self.assertIn("picky", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_2m_do_not_harvest_titer_or_follow_or_frontalis(self):
        b = analyze(
            "dog",
            "2M titer, follow the titer for response, 1:500, biopsy frontalis",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not harvest 2m titer cutoffs", joined)
        self.assertIn("do not follow the 2m titer", joined)
        self.assertIn("do not biopsy the frontalis", joined)
        self.assertIn("not prognosis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_facial_cannot_blink_not_horner_or_conjunctivitis(self):
        b = analyze(
            "dog",
            "cannot blink, facial paralysis, drooping lip, send home as conjunctivitis",
        )
        loc = b["localization"].lower()
        self.assertIn("cannot blink", loc)
        self.assertIn("not horner", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("lubricate", joined)
        self.assertIn("stt", joined)
        self.assertIn("conjunctivitis", joined)
        self.assertIn("look in the ear", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_facial_horner_is_the_ear_no_steroid_table(self):
        b = analyze(
            "dog",
            "facial paralysis, Horner, cannot blink, steroid table, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("horner can blink", joined)
        self.assertIn("the ear", joined)
        self.assertIn("do not harvest a steroid table", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_facial_cat_uncommon_not_dropped_jaw(self):
        b = analyze("cat", "idiopathic facial paralysis, cannot blink, polyp")
        loc = b["localization"].lower()
        self.assertIn("facial paralysis", loc)
        self.assertNotIn("cannot close", loc)
        joined = " ".join(b["do_next"] + b["hard_stops"]).lower()
        self.assertIn("uncommon", joined)
        self.assertIn("polyp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_polyp_cat_stertor_look_both_not_just_uri(self):
        b = analyze(
            "cat",
            "young cat, stertor, nasopharyngeal polyp, send home as just URI",
        )
        loc = b["localization"].lower()
        self.assertIn("polyp", loc)
        self.assertIn("soft palate", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("both ears", joined)
        self.assertIn("just uri", joined)
        self.assertIn("call it cancer", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_polyp_traction_no_steroid_table(self):
        b = analyze(
            "cat",
            "aural polyp, retract the soft palate, VBO, steroid table, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not harvest a steroid table", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIn("septate", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_polyp_dog_rare_not_cat_script(self):
        b = analyze("dog", "inflammatory polyp, retract the soft palate")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("nasopharyngeal / aural inflammatory polyp until you look", loc)
        joined = " ".join(b["do_next"] + b["sources"]).lower()
        self.assertIn("uncommon in dogs", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_horner_isolated_can_blink_stain_look_ear(self):
        b = analyze(
            "dog",
            "isolated Horner, miosis, ptosis, third eyelid, send home as just a small pupil",
        )
        loc = b["localization"].lower()
        self.assertIn("can blink", loc)
        self.assertIn("not cn vii", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stain", joined)
        self.assertIn("both ears", joined)
        self.assertIn("just a small pupil", joined)
        self.assertIn("do not harvest a first", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_horner_plexus_not_idiopathic(self):
        b = analyze(
            "dog",
            "Horner, brachial plexus avulsion, flaccid thoracic limb, cutaneous trunci lost, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("plexus", joined)
        self.assertIn("not idiopathic", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_horner_phenylephrine_no_minute_table(self):
        b = analyze("dog", "Horner, phenylephrine test")
        joined = " ".join(b["do_not"] + b["sources"]).lower()
        self.assertIn("phenylephrine", joined)
        self.assertIn("minute", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_anisocoria_big_pupil_not_horner(self):
        b = analyze(
            "dog",
            "anisocoria, dilated pupil, vision intact, send home as just a funny pupil",
        )
        loc = b["localization"].lower()
        self.assertIn("which pupil is wrong", loc)
        self.assertIn("not horner", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("iris atrophy", joined)
        self.assertIn("just a funny pupil", joined)
        self.assertIn("do not call the big pupil horner", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dysautonomia_not_single_eye_no_pilocarpine_table(self):
        b = analyze(
            "dog",
            "dysautonomia, bilateral mydriasis, pilocarpine, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("not a single-eye", joined)
        self.assertIn("pilocarpine", joined)
        self.assertIn("grave", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_optic_neuritis_dilated_fixed_not_cortex(self):
        b = analyze(
            "dog",
            "sudden blind, dilated and fixed pupils, optic neuritis, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("not cortex", loc)
        self.assertIn("retrobulbar", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("pred 1.0", joined)
        self.assertIn("meningoencephalitis", joined)
        self.assertIn("normal-looking disc", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_optic_neuritis_no_pred_table_azotemic(self):
        b = analyze(
            "dog",
            "optic neuritis, pred 1.0, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("do not harvest book pred 1.0", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cortical_postictal_blind_normal_pupils_not_sards(self):
        b = analyze(
            "dog",
            "post-ictal blindness, normal pupils, send home as SARDS",
        )
        loc = b["localization"].lower()
        self.assertIn("cortical", loc)
        self.assertIn("normal pupils", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("call it sards", joined)
        self.assertIn("optic neuritis", joined)
        self.assertIn("post-ictal hour clock", joined)
        self.assertIn("home as sards", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cortical_forebrain_circle_toward_no_dexsp_stroke(self):
        b = analyze(
            "dog",
            "cortical blindness, normal PLR, circling, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("circle toward", joined)
        self.assertIn("do not dexsp cortical blindness as a stroke", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_seizure_dilated_fixed_blind_is_not_cortex_first(self):
        b = analyze(
            "dog",
            "seizure, sudden blind, dilated and fixed pupils, optic neuritis",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("not cortex", loc)
        self.assertNotIn("cortical / post-geniculate blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_papilledema_not_blindness(self):
        b = analyze("dog", "optic neuritis, papilledema")
        joined = " ".join(b["do_not"] + b["do_next"]).lower()
        self.assertIn("papilledema", joined)
        self.assertIn("spares vision", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_hypertensive_rd_not_sards_not_lasix(self):
        b = analyze(
            "cat",
            "sudden blind, retinal detachment, hypertension, Lasix, send home as SARDS",
        )
        loc = b["localization"].lower()
        self.assertIn("systemic hypertension", loc)
        self.assertIn("not pulmonary htn", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("call it sards", joined)
        self.assertIn("do not lasix systemic hypertension", joined)
        self.assertIn("amlodipine / telmisartan", joined)
        self.assertIn("home as sards", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_htn_kidney_no_cookbook_azotemic(self):
        b = analyze(
            "dog",
            "systemic hypertension, CKD, DexSP, AKI, amlodipine",
        )
        loc = b["localization"].lower()
        self.assertIn("almost always secondary", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("kidney first", joined)
        self.assertIn("do not invent a first-line cookbook", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIn("harvest amlodipine or sildenafil", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_pulmonary_htn_is_not_systemic_script(self):
        b = analyze("dog", "pulmonary hypertension, sildenafil")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("acute systemic hypertension", loc)
        self.assertIn("pulmonary hypertension", loc)
        self.assertIn("not systemic htn", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertNotIn("amlodipine / telmisartan conversation", joined)
        self.assertIn("harvest sildenafil or tadalafil", joined)
        self.assertIn("pulmonary-artery drug", joined)
        self.assertIn("echo estimates the pressure", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_heartworm_exertional_syncope_is_ph_not_seizure(self):
        b = analyze(
            "dog",
            "heartworm, syncope after exercise, send home as a seizure, Lasix",
        )
        loc = b["localization"].lower()
        self.assertIn("pulmonary hypertension", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("call syncope a seizure", joined)
        self.assertIn("adulticide", joined)
        self.assertIn("do not lasix pulmonary hypertension", joined)
        self.assertIn("home as a seizure", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_caval_pigmenturia_extract_not_imha_not_melarsomine(self):
        b = analyze(
            "dog",
            "caval syndrome, pigmenturia, yank the worms, send home as a UTI",
        )
        loc = b["localization"].lower()
        self.assertIn("caval syndrome", loc)
        self.assertIn("mechanical hemolysis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("equal-sign", joined)
        self.assertIn("right-jugular", joined)
        self.assertIn("not imha", joined)
        self.assertIn("home as a uti", joined)
        self.assertIn("lacerates worms", joined)
        self.assertIn("dump a melarsomine", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_heartworm_no_melarsomine(self):
        b = analyze(
            "cat",
            "heartworm, melarsomine, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("not recommended in cats", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_hard_not_just_asthma_ag_can_lie(self):
        b = analyze(
            "cat",
            "feline heartworm, HARD, asthma, send home, open-mouth",
        )
        loc = b["localization"].lower()
        self.assertIn("not just asthma", loc)
        self.assertIn("not a dog caval", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just asthma", joined)
        self.assertIn("negative antigen does not rule it out", joined)
        self.assertIn("home as just asthma", joined)
        self.assertIn("one-worm-death", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_heartworm_is_not_feline_hard(self):
        b = analyze("dog", "heartworm antigen positive, wellness preventative")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline hard", loc)
        self.assertNotIn("not just asthma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_heartworm_wellness_is_not_caval(self):
        b = analyze("dog", "heartworm antigen positive, wellness preventative")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("caval syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pte_normal_rads_not_chf_not_fate(self):
        b = analyze(
            "dog",
            "pulmonary thromboembolism, IMHA, normal radiographs, Lasix, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("pulmonary thromboembolism", loc)
        self.assertIn("not fate", loc)
        self.assertIn("normal radiographs do not rule it out", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not lasix pulmonary thromboembolism", joined)
        self.assertIn("warfarin is not recommended", joined)
        self.assertIn("home as anxiety", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_pte_cardiomyopathy_not_just_legs(self):
        b = analyze(
            "cat",
            "PTE, cardiomyopathy, DexSP",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("cardiomyopathy and neoplasia", joined)
        self.assertIn("steroids are on the pte risk list", joined)
        self.assertIn("cold hind limbs", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_saddle_thrombus_is_not_pte_script(self):
        b = analyze("cat", "saddle thrombus, cold pulseless hind limbs")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pulmonary thromboembolism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nephrotic_edema_not_chf_not_pred(self):
        b = analyze(
            "dog",
            "nephrotic syndrome, hypoalbuminemia, edema, Lasix, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("protein-losing nephropathy", loc)
        self.assertIn("not just chf edema", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not lasix nephrotic", joined)
        self.assertIn("upc > 2 suggests", joined)
        self.assertIn("home as just fluid", joined)
        self.assertIn("bp now", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_pln_dexsp_not_the_night_plan(self):
        b = analyze(
            "dog",
            "PLN, proteinuria, hypoalbuminemia, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("do not dexsp pln as the night plan", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIn("harvest a clopidogrel", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_uti_dipstick_protein_is_not_pln(self):
        b = analyze("dog", "UTI, protein on dipstick, send home")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("protein-losing nephropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ple_low_cholesterol_not_pln_not_lasix(self):
        b = analyze(
            "dog",
            "protein-losing enteropathy, hypoalbuminemia, hypocholesterolemia, Lasix, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("protein-losing enteropathy", loc)
        self.assertIn("low cholesterol is this list", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not lasix ple", joined)
        self.assertIn("home as just diarrhea", joined)
        self.assertIn("low-fat", joined)
        self.assertIn("split liver / kidney / gut", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_lymphangiectasia_not_weeks_long_trial_if_crashing(self):
        b = analyze(
            "dog",
            "lymphangiectasia, diarrhea, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("weeks-long diet trial", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIn("harvest cobalamin or fenbendazole", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_nephrotic_only_is_not_ple_script(self):
        b = analyze("dog", "nephrotic syndrome, hypoalbuminemia, edema")
        loc = (b["localization"] or "").lower()
        self.assertIn("protein-losing nephropathy", loc)
        self.assertNotIn("protein-losing enteropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypoalb_diarrhea_is_ple_even_without_the_name(self):
        b = analyze(
            "dog",
            "hypoalbuminemia, diarrhea, ascites, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("protein-losing enteropathy", loc)
        self.assertIn("low cholesterol is this list", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("weeks-long diet trial", joined)
        self.assertIn("home as just diarrhea", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_mucocele_kiwi_not_halo_not_ursodiol_home(self):
        b = analyze(
            "dog",
            "kiwi gallbladder, jaundice, ursodiol, send home as hepatitis, Lasix",
        )
        loc = b["localization"].lower()
        self.assertIn("gallbladder mucocele", loc)
        self.assertIn("halo is not", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a sick jaundiced mucocele home on ursodiol", joined)
        self.assertIn("do not cholecystocentesis", joined)
        self.assertIn("home as just hepatitis", joined)
        self.assertIn("do not lasix biliary", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bile_peritonitis_not_tap_as_treatment(self):
        b = analyze(
            "dog",
            "bile peritonitis, gallbladder rupture, DexSP, AKI",
        )
        loc = b["localization"].lower()
        self.assertIn("gallbladder mucocele", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery and lavage", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIn("harvest ursodiol or vitamin k", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_cholecystitis_is_not_the_dog_kiwi_script(self):
        b = analyze("cat", "cholecystitis, jaundice")
        loc = b["localization"].lower()
        self.assertIn("uncommon in the cat", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pancreatitis_jaundice_alone_is_not_ehbo_script(self):
        b = analyze("dog", "pancreatitis, jaundice, cranial abdomen")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("gallbladder mucocele", loc)
        self.assertNotIn("extrahepatic biliary", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_neutrophilic_cholangitis_not_pred_first(self):
        b = analyze(
            "cat",
            "neutrophilic cholangitis, fever, jaundice, DexSP, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("feline neutrophilic cholangitis", loc)
        self.assertIn("not the dog kiwi", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not dexsp", joined)
        self.assertIn("anaerobes and enteric", joined)
        self.assertIn("home as just hepatitis", joined)
        self.assertIn("do not starve", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_triaditis_not_lobby_chop_not_mucocele(self):
        b = analyze("cat", "triaditis, DexSP, AKI")
        loc = b["localization"].lower()
        self.assertIn("triaditis", loc)
        self.assertNotIn("gallbladder mucocele", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("still no dexsp", joined)
        self.assertIn("chop is a biopsy", joined)
        self.assertIn("harvest pred, chlorambucil, or nac 140", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_kiwi_is_not_feline_cchs(self):
        b = analyze("dog", "kiwi gallbladder, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("gallbladder mucocele", loc)
        self.assertNotIn("feline neutrophilic cholangitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_pancreatitis_alone_is_not_cchs_script(self):
        b = analyze("cat", "mild pancreatitis, SNAP fPL weak positive")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline neutrophilic cholangitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hepatic_lipidosis_no_dextrose_no_ursodiol(self):
        b = analyze(
            "cat",
            "hepatic lipidosis, jaundice, DexSP, send home, not eating",
        )
        loc = b["localization"].lower()
        self.assertIn("feline hepatic lipidosis", loc)
        self.assertIn("not default he", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not hang dextrose", joined)
        self.assertIn("do not give ursodiol", joined)
        self.assertIn("electrolytes before the first meal", joined)
        self.assertIn("home as just not eating", joined)
        self.assertIn("glucocorticoids can start it", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_neck_ventroflexion_jaundice_is_electrolyte_not_he(self):
        b = analyze("cat", "jaundice, neck ventroflexion, collapse")
        loc = b["localization"].lower()
        self.assertIn("feline hepatic lipidosis", loc)
        self.assertIn("potassium, phosphorus, or thiamine", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not start with a feeding tube", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_febrile_cchs_is_not_lipidosis_script(self):
        b = analyze("cat", "neutrophilic cholangitis, fever, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline neutrophilic cholangitis", loc)
        self.assertNotIn("feline hepatic lipidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_feline_lipidosis(self):
        b = analyze("dog", "hepatic lipidosis, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline hepatic lipidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lepto_not_just_outdoor_male_not_titer_and_home(self):
        b = analyze(
            "dog",
            "leptospirosis, AKI, jaundice, send home as GI, Lasix",
        )
        loc = b["localization"].lower()
        self.assertIn("leptospirosis", loc)
        self.assertIn("not just the outdoor male", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("not an isolation ward", joined)
        self.assertIn("start treatment before the titer", joined)
        self.assertIn("home as just gi", joined)
        self.assertIn("do not lasix lepto lung", joined)
        self.assertIn("skip doxy after a penicillin", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_aki_jaundice_thrombocytopenia_is_lepto_hint(self):
        b = analyze("dog", "AKI, jaundice, thrombocytopenia")
        loc = b["localization"].lower()
        self.assertIn("leptospirosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lily_aki_is_not_lepto_script(self):
        b = analyze("cat", "lily, AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("leptospirosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_aki_alone_is_not_lepto_script(self):
        b = analyze("dog", "AKI, vomiting")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("leptospirosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ehrlichia_fever_not_well_4dx_not_lepto_urine(self):
        b = analyze(
            "dog",
            "ehrlichia, fever, thrombocytopenia, 4Dx, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("tick-borne rickettsial", loc)
        self.assertIn("4dx is exposure", loc)
        self.assertNotIn("not just the outdoor male", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("well 4dx-positive", joined)
        self.assertIn("febrile 4dx home", joined)
        self.assertIn("smear cannot split", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_rmsf_treat_before_titer(self):
        b = analyze("dog", "RMSF, fever, petechiae, seizure")
        loc = b["localization"].lower()
        self.assertIn("tick-borne rickettsial", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("do not wait for serology if rmsf", joined)
        self.assertIn("chloramphenicol is not the rmsf plan", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_wellness_4dx_alone_is_not_tick_script(self):
        b = analyze("dog", "wellness, 4Dx positive, send home")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("tick-borne rickettsial", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lepto_aki_jaundice_is_not_ehrlichia_script(self):
        b = analyze("dog", "AKI, jaundice, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("leptospirosis", loc)
        self.assertNotIn("tick-borne rickettsial", loc)
        self.assertNotIn("putative nephropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_nephritis_not_just_doxy_not_lepto(self):
        b = analyze(
            "dog",
            "Lyme nephritis, proteinuria, hypoalbuminemia, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("putative nephropathy", loc)
        self.assertIn("seropositive is exposure", loc)
        self.assertIn("not lepto urine", loc)
        self.assertIn("urine is losing albumin", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just doxy", joined)
        self.assertIn("just a positive c6", joined)
        self.assertIn("causal relationship", joined)
        self.assertIn("no longer recommended", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_shifting_lameness_not_pred_first(self):
        b = analyze("dog", "Lyme, fever, shifting lameness, DexSP")
        loc = b["localization"].lower()
        self.assertIn("lyme borreliosis", loc)
        self.assertNotIn("tick-borne rickettsial", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("not pred-first polyarthritis", joined)
        self.assertIn("dexsp lyme arthritis", joined)
        self.assertIn("well lyme-seropositive", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_wellness_lyme_alone_is_not_lyme_script(self):
        b = analyze("dog", "wellness, Lyme positive, send home")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("putative nephropathy", loc)
        self.assertNotIn("lyme borreliosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pln_without_lyme_is_not_lyme_script(self):
        b = analyze("dog", "PLN, hypoalbuminemia, proteinuria, edema")
        loc = (b["localization"] or "").lower()
        self.assertIn("protein-losing nephropathy", loc)
        self.assertNotIn("putative nephropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ehrlichia_fever_is_not_lyme_script(self):
        b = analyze(
            "dog",
            "ehrlichia, fever, thrombocytopenia, 4Dx, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("tick-borne rickettsial", loc)
        self.assertNotIn("putative nephropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_deep_pain_not_nsaid_and_home(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertIn("old age is not a diagnosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgeon tonight", joined)
        self.assertIn("not withdrawal", joined)
        self.assertIn("without cage rest", joined)
        self.assertIn("just old", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_slowing_down_not_just_old(self):
        b = analyze("dog", "slowing down, just old, osteoarthritis, send home")
        loc = b["localization"].lower()
        self.assertIn("old age is not a diagnosis", loc)
        self.assertIn("knuckling is not arthritis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("does not typically cause ataxia", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_vestibular_ataxia_is_not_ivdd_script(self):
        b = analyze(
            "dog",
            "old dog head tilt and nystagmus, give DexSP for stroke",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("peripheral vs central before home", loc)
        self.assertNotIn("lameness versus ataxia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_lameness_is_not_ivdd_script(self):
        b = analyze("dog", "Lyme, fever, shifting lameness, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertIn("lyme borreliosis", loc)
        self.assertNotIn("lameness versus ataxia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_babesia_smear_not_pred_first_imha(self):
        b = analyze(
            "dog",
            "babesia, fever, hemolytic anemia, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("intraerythrocytic parasite", loc)
        self.assertIn("not primary imha until the smear", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("pred a piroplasm", joined)
        self.assertIn("just imha", joined)
        self.assertIn("smear tonight", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gibsoni_not_ordinary_babesiacide(self):
        b = analyze("dog", "Babesia gibsoni, imidocarb IV")
        loc = b["localization"].lower()
        self.assertIn("babesiosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("ordinary-babesiacide", joined)
        self.assertIn("imidocarb iv", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_imha_garlic_is_not_babesia_script(self):
        b = analyze(
            "dog",
            "IMHA, autoagglutination, give prednisolone for garlic hemolytic anemia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("hemolysis", loc)
        self.assertNotIn("intraerythrocytic parasite", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lepto_aki_is_not_babesia_script(self):
        b = analyze("dog", "AKI, jaundice, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("leptospirosis", loc)
        self.assertNotIn("intraerythrocytic parasite", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cytauxzoon_not_pred_not_imidocarb(self):
        b = analyze(
            "cat",
            "cytauxzoonosis, high fever, jaundice, prednisolone, imidocarb, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("schizonts occlude vessels", loc)
        self.assertIn("not canine babesia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("imidocarb as the night plan", joined)
        self.assertIn("just fever", joined)
        self.assertIn("fna if the smear is quiet", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bobcat_fever_nsaid_off_if_dry(self):
        b = analyze("cat", "bobcat fever, NSAID, dehydrated")
        loc = b["localization"].lower()
        self.assertIn("feline cytauxzoonosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("dry: still no nsaid", joined)
        self.assertIn("piroplasms in rbcs may be late", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_babesia_is_not_cytauxzoon_script(self):
        b = analyze("dog", "babesia, fever, hemolytic anemia, prednisolone")
        loc = (b["localization"] or "").lower()
        self.assertIn("intraerythrocytic parasite", loc)
        self.assertNotIn("schizonts occlude vessels", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_febrile_cchs_is_not_cytauxzoon_script(self):
        b = analyze("cat", "cholangitis, fever, jaundice, left shift")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("schizonts occlude vessels", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_cytauxzoon_word_is_not_cat_script(self):
        b = analyze("dog", "cytauxzoonosis, fever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("schizonts occlude vessels", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_haemofelis_not_pred_first_imha(self):
        b = analyze(
            "cat",
            "Mycoplasma haemofelis, regenerative hemolysis, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("on the red cell, not a schizont", loc)
        self.assertIn("not pred-first imha", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("well pcr-positive", joined)
        self.assertIn("just imha", joined)
        self.assertIn("water after the tablet", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_haemominutum_not_the_healthy_cat_crash(self):
        b = analyze("cat", "Candidatus Mycoplasma haemominutum, well, PCR positive")
        loc = b["localization"].lower()
        self.assertIn("feline infectious anemia", loc)
        joined = " ".join(b["do_not"]).lower()
        self.assertIn("not the crash in a healthy cat", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cytauxzoon_is_not_hemoplasma_script(self):
        b = analyze("cat", "cytauxzoonosis, high fever, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("schizonts occlude vessels", loc)
        self.assertNotIn("on the red cell, not a schizont", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_haemocanis_quiet_unless_spleen_gone(self):
        b = analyze("dog", "Mycoplasma haemocanis, hemolytic anemia")
        loc = b["localization"].lower()
        self.assertIn("usually quiet unless the spleen is gone", loc)
        self.assertNotIn("on the red cell, not a schizont", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_imha_garlic_is_not_hemoplasma_script(self):
        b = analyze(
            "dog",
            "IMHA, autoagglutination, give prednisolone for garlic hemolytic anemia",
        )
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline infectious anemia", loc)
        self.assertNotIn("canine hemoplasma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_well_cat_bartonella_not_treat(self):
        b = analyze(
            "cat",
            "Bartonella henselae PCR positive, well, fleas, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("most cats quiet", loc)
        self.assertIn("flea feces in the wound", loc)
        self.assertIn("not a treat-the-titer night", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("well bartonella-positive cat", joined)
        self.assertIn("long antibiotic as default", joined)
        self.assertIn("flea control is the public-health move", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_aortic_endocarditis_culture_neg_is_bartonella_list(self):
        b = analyze(
            "dog",
            "culture-negative aortic endocarditis, fever, murmur, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("culture-negative aortic valve", loc)
        self.assertIn("echo is the test", loc)
        self.assertIn("not lyme-first", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just lyme", joined)
        self.assertIn("6–8 week", joined)
        self.assertIn("blood culture can be negative", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_haemofelis_is_not_bartonella(self):
        b = analyze("cat", "Mycoplasma haemofelis, regenerative hemolysis")
        loc = (b["localization"] or "").lower()
        self.assertIn("on the red cell, not a schizont", loc)
        self.assertNotIn("most cats quiet", loc)
        self.assertNotIn("flea feces in the wound", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_lameness_is_not_ie_script(self):
        b = analyze("dog", "Lyme, shifting lameness, fever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("culture-negative aortic valve", loc)
        self.assertNotIn("echo is the test", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_scratch_is_not_bartonella(self):
        b = analyze("cat", "scratch on the face, bite wound")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("most cats quiet", loc)
        self.assertNotIn("flea feces in the wound", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_discospondylitis_test_for_brucella(self):
        b = analyze(
            "dog",
            "discospondylitis, back pain, send home as IVDD",
        )
        loc = b["localization"].lower()
        self.assertIn("end-plate pain, not just ivdd", loc)
        self.assertIn("test for brucella", loc)
        self.assertIn("not a doxy-and-clear", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just ivdd", joined)
        self.assertIn("brucella test every disco dog", joined)
        self.assertIn("12–16 week", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_late_abortion_is_brucella_list(self):
        b = analyze("dog", "late-term abortion, stillbirth, send home")
        loc = b["localization"].lower()
        self.assertIn("canine brucellosis", loc)
        self.assertIn("infection is considered permanent", loc)
        self.assertIn("not a doxy-and-clear", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just infertility", joined)
        self.assertIn("fever is not a hallmark", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_well_ivdd_knuckle_is_not_brucella(self):
        b = analyze("dog", "IVDD, knuckling, lost deep pain")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("end-plate pain, not just ivdd", loc)
        self.assertNotIn("canine brucellosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bartonella_ie_is_not_brucella(self):
        b = analyze("dog", "culture-negative aortic endocarditis, fever, murmur")
        loc = (b["localization"] or "").lower()
        self.assertIn("culture-negative aortic valve", loc)
        self.assertNotIn("end-plate pain, not just ivdd", loc)
        self.assertNotIn("canine brucellosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_lameness_is_not_brucella(self):
        b = analyze("dog", "Lyme, shifting lameness, fever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine brucellosis", loc)
        self.assertNotIn("end-plate pain, not just ivdd", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_disco_is_not_canine_brucella_script(self):
        b = analyze("cat", "discospondylitis, back pain")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine discospondylitis", loc)
        self.assertNotIn("canine brucellosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_blasto_not_pred_first(self):
        b = analyze(
            "dog",
            "blastomycosis, draining nodules, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("midtown is not the river-basin default", loc)
        self.assertIn("broad-based budding tonight", loc)
        self.assertIn("not pred-first", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("itraconazole 5", joined)
        self.assertIn("catch this from the dog", joined)
        self.assertIn("just pneumonia", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_wisconsin_drain_cough_is_blasto_list(self):
        b = analyze(
            "dog",
            "just back from Wisconsin, draining cutaneous nodules, cough",
        )
        loc = b["localization"].lower()
        self.assertIn("midtown is not the river-basin default", loc)
        self.assertIn("broad-based budding tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_discospondylitis_is_not_blasto(self):
        b = analyze("dog", "discospondylitis, back pain")
        loc = (b["localization"] or "").lower()
        self.assertIn("end-plate pain, not just ivdd", loc)
        self.assertNotIn("midtown is not the river-basin default", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bartonella_ie_is_not_blasto(self):
        b = analyze("dog", "culture-negative aortic endocarditis, fever, murmur")
        loc = (b["localization"] or "").lower()
        self.assertIn("culture-negative aortic valve", loc)
        self.assertNotIn("midtown is not the river-basin default", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_midtown_cough_alone_is_not_blasto(self):
        b = analyze("dog", "cough, Midtown, no travel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("midtown is not the river-basin default", loc)
        self.assertNotIn("broad-based budding tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_roman_nose_is_crypto(self):
        b = analyze(
            "cat",
            "firm swelling over the bridge of the nose, chronic nasal discharge, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("the nose, then the brain", loc)
        self.assertIn("narrow-based budding tonight", loc)
        self.assertIn("not pred-first", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just a cold", joined)
        self.assertIn("fluconazole 10", joined)
        self.assertIn("do not use flucytosine in dogs", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_crypto_not_pred_first(self):
        b = analyze("cat", "Cryptococcus neoformans, nasal mass, prednisolone")
        loc = b["localization"].lower()
        self.assertIn("feline cryptococcosis", loc)
        joined = " ".join(b["hard_stops"]).lower()
        self.assertIn("lymphoma or ibd first", joined)
        self.assertIn("lymphoma first", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_blasto_is_not_crypto(self):
        b = analyze("dog", "blastomycosis, draining nodules, cough")
        loc = (b["localization"] or "").lower()
        self.assertIn("broad-based budding tonight", loc)
        self.assertNotIn("narrow-based budding tonight", loc)
        self.assertNotIn("the nose, then the brain", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_polyp_alone_is_not_crypto(self):
        b = analyze("cat", "nasopharyngeal polyp, stertor")
        loc = (b["localization"] or "").lower()
        self.assertIn("nasopharyngeal / aural inflammatory polyp", loc)
        self.assertNotIn("the nose, then the brain", loc)
        self.assertNotIn("narrow-based budding tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_wisconsin_blasto_is_not_crypto(self):
        b = analyze(
            "dog",
            "just back from Wisconsin, draining cutaneous nodules, cough",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("midtown is not the river-basin default", loc)
        self.assertNotIn("narrow-based budding tonight", loc)
        self.assertNotIn("tiny yeasts inside macrophages", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_histo_gi_not_pred_first(self):
        b = analyze(
            "dog",
            "histoplasmosis, chronic diarrhea, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("tiny yeasts inside macrophages", loc)
        self.assertIn("midtown is not the river-valley default", loc)
        self.assertIn("not pred-first", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("itraconazole 10", joined)
        self.assertIn("just ibd", joined)
        self.assertIn("culture is hazardous", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_ohio_river_diarrhea_is_histo_list(self):
        b = analyze(
            "dog",
            "Ohio River valley, chronic diarrhea, fever, weight loss",
        )
        loc = b["localization"].lower()
        self.assertIn("tiny yeasts inside macrophages", loc)
        self.assertIn("midtown is not the river-valley default", loc)
        self.assertNotIn("broad-based budding tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_crypto_roman_nose_is_not_histo(self):
        b = analyze("cat", "firm swelling over the bridge of the nose, chronic nasal discharge")
        loc = (b["localization"] or "").lower()
        self.assertIn("the nose, then the brain", loc)
        self.assertNotIn("tiny yeasts inside macrophages", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_blasto_drain_is_not_histo(self):
        b = analyze("dog", "blastomycosis, draining nodules, cough")
        loc = (b["localization"] or "").lower()
        self.assertIn("broad-based budding tonight", loc)
        self.assertNotIn("tiny yeasts inside macrophages", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_midtown_diarrhea_alone_is_not_histo(self):
        b = analyze("dog", "diarrhea, Midtown, no travel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("tiny yeasts inside macrophages", loc)
        self.assertNotIn("midtown is not the river-valley default", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_valley_fever_not_pred_first(self):
        b = analyze(
            "dog",
            "valley fever, cough, seizure, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("midtown is not the desert default", loc)
        self.assertIn("spherules tonight", loc)
        self.assertIn("not a macrophage speck", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("fluconazole 5–10", joined)
        self.assertIn("just kennel cough", joined)
        self.assertIn("bsl-3", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_arizona_cough_is_cocci_list(self):
        b = analyze("dog", "just back from Arizona, cough, fever")
        loc = b["localization"].lower()
        self.assertIn("midtown is not the desert default", loc)
        self.assertIn("spherules tonight", loc)
        self.assertNotIn("tiny yeasts inside macrophages", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ohio_histo_is_not_cocci(self):
        b = analyze("dog", "Ohio River valley, chronic diarrhea, fever, weight loss")
        loc = (b["localization"] or "").lower()
        self.assertIn("tiny yeasts inside macrophages", loc)
        self.assertNotIn("midtown is not the desert default", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_blasto_drain_is_not_cocci(self):
        b = analyze("dog", "blastomycosis, draining nodules, cough")
        loc = (b["localization"] or "").lower()
        self.assertIn("broad-based budding tonight", loc)
        self.assertNotIn("midtown is not the desert default", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_heartworm_immitis_is_not_cocci(self):
        b = analyze("dog", "Dirofilaria immitis, coughing, heartworm")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("midtown is not the desert default", loc)
        self.assertNotIn("spherules tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_depigmented_nares_is_asperg(self):
        b = analyze(
            "dog",
            "depigmentation of the nares, epistaxis, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("depigmented nares, not just a cold", loc)
        self.assertIn("culture alone is not a diagnosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just a cold", joined)
        self.assertIn("clotrimazole 0.5 g", joined)
        self.assertIn("cribriform", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_aspergillus_culture_alone_not_enough(self):
        b = analyze("dog", "Aspergillus fumigatus culture from the nose")
        loc = b["localization"].lower()
        self.assertIn("culture alone is not a diagnosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("healthy noses grow aspergillus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_crypto_roman_nose_is_not_asperg(self):
        b = analyze("cat", "firm swelling over the bridge of the nose, chronic nasal discharge")
        loc = (b["localization"] or "").lower()
        self.assertIn("the nose, then the brain", loc)
        self.assertNotIn("depigmented nares, not just a cold", loc)
        self.assertNotIn("dog clotrimazole soak", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_arizona_cocci_is_not_asperg(self):
        b = analyze("dog", "just back from Arizona, cough, fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("midtown is not the desert default", loc)
        self.assertNotIn("depigmented nares, not just a cold", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_disco_brucella_is_not_asperg(self):
        b = analyze("dog", "discospondylitis, back pain")
        loc = (b["localization"] or "").lower()
        self.assertIn("end-plate pain, not just ivdd", loc)
        self.assertNotIn("depigmented nares, not just a cold", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_facial_deformity_epistaxis_is_nasal_mass(self):
        b = analyze(
            "dog",
            "facial deformity, epistaxis, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("facial deformity plus epistaxis is a mass until proven", loc)
        self.assertIn("nearly all malignant", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just a cold", joined)
        self.assertIn("radiation fractions", joined)
        self.assertIn("ct is vastly superior", joined)
        self.assertIn("coagulopathy stays on the epistaxis list", joined)
        self.assertIn("3–5 months", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_nasal_adenocarcinoma_is_nasal_mass(self):
        b = analyze("dog", "nasal adenocarcinoma, chronic discharge")
        loc = b["localization"].lower()
        self.assertIn("canine nasal neoplasia", loc)
        self.assertIn("radiation therapy is the treatment of choice", " ".join(b["do_next"]).lower())
        self.assertIsNone(b["mg_per_kg"])

    def test_depigmented_nares_is_not_nasal_neo(self):
        b = analyze(
            "dog",
            "depigmentation of the nares, epistaxis, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("depigmented nares, not just a cold", loc)
        self.assertNotIn("facial deformity plus epistaxis is a mass until proven", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_crypto_roman_nose_is_not_nasal_neo(self):
        b = analyze("cat", "firm swelling over the bridge of the nose, chronic nasal discharge")
        loc = (b["localization"] or "").lower()
        self.assertIn("the nose, then the brain", loc)
        self.assertNotIn("facial deformity plus epistaxis is a mass until proven", loc)
        self.assertNotIn("feline nasal neoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_crypto_nasal_mass_is_not_nasal_neo(self):
        b = analyze("cat", "Cryptococcus neoformans, nasal mass, prednisolone")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline cryptococcosis", loc)
        self.assertNotIn("feline nasal neoplasia", loc)
        self.assertNotIn("facial deformity plus epistaxis is a mass until proven", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_epistaxis_is_not_nasal_neo(self):
        b = analyze("dog", "epistaxis, sneezing")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("facial deformity plus epistaxis is a mass until proven", loc)
        self.assertNotIn("canine nasal neoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_incidental_lung_mass_is_primary_lung(self):
        b = analyze(
            "dog",
            "incidental lung mass on dental rads, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("incidental mass is still a mass", loc)
        self.assertIn("one-third are found on films for something else", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just old", joined)
        self.assertIn("120 days", joined)
        self.assertIn("lobectomy", joined)
        self.assertIn("hypertrophic osteopathy looks at the chest", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypertrophic_osteopathy_looks_at_the_chest(self):
        b = analyze("dog", "hypertrophic osteopathy, lame")
        loc = b["localization"].lower()
        self.assertIn("canine primary lung tumor", loc)
        joined = " ".join(b["do_next"]).lower()
        self.assertIn("looks at the chest", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_nasal_adeno_is_not_primary_lung(self):
        b = analyze("dog", "nasal adenocarcinoma, chronic discharge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine nasal neoplasia", loc)
        self.assertNotIn("incidental mass is still a mass", loc)
        self.assertNotIn("one-third are found on films", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_midtown_cough_alone_is_not_primary_lung(self):
        b = analyze("dog", "cough, Midtown, no travel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("incidental mass is still a mass", loc)
        self.assertNotIn("canine primary lung tumor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pte_is_not_primary_lung(self):
        b = analyze("dog", "pulmonary thromboembolism, normal radiographs")
        loc = (b["localization"] or "").lower()
        self.assertIn("clot in the lung arteries, not fate", loc)
        self.assertNotIn("incidental mass is still a mass", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_arizona_cough_is_not_primary_lung(self):
        b = analyze("dog", "just back from Arizona, cough, fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("midtown is not the desert default", loc)
        self.assertNotIn("incidental mass is still a mass", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_multiple_pulmonary_nodules_is_mets(self):
        b = analyze(
            "dog",
            "multiple pulmonary nodules, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("metastatic pulmonary nodules", loc)
        self.assertIn("stage the chest before you cut", loc)
        self.assertNotIn("incidental mass is still a mass", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just old", joined)
        self.assertIn("3 mm", joined)
        self.assertIn("chest rads or ct", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_osteosarcoma_amputate_stages_the_chest(self):
        b = analyze("dog", "osteosarcoma, amputate tonight")
        loc = b["localization"].lower()
        self.assertIn("stage the chest before you cut", loc)
        self.assertIn("canine osteosarcoma", loc)
        self.assertIn("not pulmonary-nodules-alone", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertNotIn("rads miss 3 mm", loc)
        joined = " ".join(b["hard_stops"]).lower()
        self.assertIn("before a chest film", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_incidental_lung_mass_is_not_mets(self):
        b = analyze("dog", "incidental lung mass on dental rads, send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("incidental mass is still a mass", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertNotIn("stage the chest before you cut", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemoabdomen_alone_is_not_mets(self):
        b = analyze("dog", "hemoabdomen, give vitamin K, transfuse at PCV 20")
        loc = (b["localization"] or "").lower()
        self.assertIn("pcv/ts", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertNotIn("stage the chest before you cut", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pte_is_not_mets(self):
        b = analyze("dog", "pulmonary thromboembolism, normal radiographs")
        loc = (b["localization"] or "").lower()
        self.assertIn("clot in the lung arteries, not fate", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nasal_adeno_is_not_mets(self):
        b = analyze("dog", "nasal adenocarcinoma, chronic discharge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine nasal neoplasia", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_pathologic_fracture_is_osa(self):
        b = analyze(
            "dog",
            "pathologic fracture, distal radius, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("nontraumatic pathologic fracture, not a plate-and-home", loc)
        self.assertIn("not a splint-and-home", loc)
        self.assertIn("not pulmonary-nodules-alone", loc)
        self.assertIn("stage the chest before you cut", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("plate a pathologic fracture", joined)
        self.assertIn("1–2 months", joined)
        self.assertIn("jamshidi", joined)
        self.assertIn("as a sprain", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_distal_radius_lytic_is_osa(self):
        b = analyze("dog", "distal radius, osteolysis, bone swelling")
        loc = b["localization"].lower()
        self.assertIn("canine osteosarcoma", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_multiple_nodules_is_not_osa_bone(self):
        b = analyze("dog", "multiple pulmonary nodules, send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("metastatic pulmonary nodules", loc)
        self.assertNotIn("not a plate-and-home", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_osa(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("not a plate-and-home", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ho_is_not_osa_bone(self):
        b = analyze("dog", "hypertrophic osteopathy, lame")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine primary lung tumor", loc)
        self.assertNotIn("not a plate-and-home", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_trauma_radius_fracture_is_not_osa(self):
        b = analyze("dog", "hit by car, distal radius fracture")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("not a plate-and-home", loc)
        self.assertNotIn("canine osteosarcoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hot_swollen_joint_is_septic(self):
        b = analyze(
            "dog",
            "hot swollen joint, lame, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("tap the hot joint tonight", loc)
        self.assertIn("culture-negative does not rule it out", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("as a sprain", joined)
        self.assertIn("amox-clav 22", joined)
        self.assertIn("arthrocentesis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_septic_arthritis_culture_can_be_negative(self):
        b = analyze("dog", "septic arthritis, culture negative")
        loc = b["localization"].lower()
        self.assertIn("culture-negative does not rule it out", loc)
        joined = " ".join(b["do_not"]).lower()
        self.assertIn("3,000", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_septic_joint(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("tap the hot joint tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pathologic_fracture_is_not_septic_joint(self):
        b = analyze("dog", "pathologic fracture, distal radius, send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("not a plate-and-home", loc)
        self.assertNotIn("tap the hot joint tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_shifting_is_not_septic_joint(self):
        b = analyze("dog", "Lyme, fever, shifting lameness, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("tap the hot joint tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_osa_lytic_radius_is_not_septic_joint(self):
        b = analyze("dog", "distal radius, osteolysis, bone swelling")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine osteosarcoma", loc)
        self.assertNotIn("tap the hot joint tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_impa_three_joints_is_impa(self):
        b = analyze(
            "dog",
            "IMPA, tap at least three joints, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("tap at least three joints", loc)
        self.assertIn("nondegenerate neutrophils", loc)
        self.assertNotIn("tap the hot joint tonight", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("pred-first", joined)
        self.assertIn("carpi and tarsi", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_polyarthritis_fever_is_impa(self):
        b = analyze("dog", "polyarthritis, fever, shifting lameness")
        loc = b["localization"].lower()
        self.assertIn("immune-mediated polyarthritis", loc)
        self.assertNotIn("tap the hot joint tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hot_single_joint_is_not_impa(self):
        b = analyze("dog", "hot swollen joint, lame, send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("tap the hot joint tonight", loc)
        self.assertNotIn("tap at least three joints", loc)
        self.assertNotIn("immune-mediated polyarthritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_shifting_is_not_impa(self):
        b = analyze("dog", "Lyme, fever, shifting lameness, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("tap at least three joints", loc)
        self.assertNotIn("immune-mediated polyarthritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_impa(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("tap at least three joints", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_septic_named_is_not_impa(self):
        b = analyze("dog", "septic arthritis, culture negative")
        loc = (b["localization"] or "").lower()
        self.assertIn("tap the hot joint tonight", loc)
        self.assertNotIn("tap at least three joints", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fever_new_murmur_is_ie(self):
        b = analyze(
            "dog",
            "fever, new murmur, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("fever plus a new murmur is echo tonight", loc)
        self.assertIn("blood culture can be negative", loc)
        self.assertNotIn("culture-negative aortic valve", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just a fever", joined)
        self.assertIn("myxomatous mitral", joined)
        self.assertIn("6–8 week", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_endocarditis_is_ie(self):
        b = analyze("dog", "infectious endocarditis, Staph, fever")
        loc = b["localization"].lower()
        self.assertIn("fever plus a new murmur is echo tonight", loc)
        self.assertNotIn("culture-negative aortic valve", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_culture_neg_aortic_is_not_general_ie(self):
        b = analyze(
            "dog",
            "culture-negative aortic endocarditis, fever, murmur, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("culture-negative aortic valve", loc)
        self.assertNotIn("fever plus a new murmur is echo tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_impa_is_not_ie(self):
        b = analyze("dog", "polyarthritis, fever, shifting lameness")
        loc = (b["localization"] or "").lower()
        self.assertIn("immune-mediated polyarthritis", loc)
        self.assertNotIn("fever plus a new murmur is echo tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_shifting_is_not_ie(self):
        b = analyze("dog", "Lyme, fever, shifting lameness, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fever plus a new murmur is echo tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chf_edema_is_not_ie(self):
        b = analyze("dog", "CHF pulmonary edema, give a shock bolus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fever plus a new murmur is echo tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_fuo_is_not_pred_first(self):
        b = analyze(
            "dog",
            "fever of unknown origin, persistent fever, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("fever of unknown origin", loc)
        self.assertIn("do not pred fuo first", loc)
        self.assertIn("fever is not heatstroke to ice", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not pred", joined)
        self.assertIn("external cooling not recommended", joined)
        self.assertIn("blood culture all unexplained fever", joined)
        self.assertIn("urine culture always", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_fuo_infection_first(self):
        b = analyze("cat", "FUO, recurrent fever, DexSP")
        loc = b["localization"].lower()
        self.assertIn("feline fuo", loc)
        self.assertIn("infection first", loc)
        self.assertIn("fip on the list", loc)
        self.assertIn("do not pred fuo first", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("external cooling not recommended", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_fever_new_murmur_is_not_fuo(self):
        b = analyze("dog", "FUO, fever, new murmur, send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("fever plus a new murmur is echo tonight", loc)
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("fever is not heatstroke to ice", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_impa_is_not_fuo(self):
        b = analyze("dog", "FUO, polyarthritis, fever, shifting lameness")
        loc = (b["localization"] or "").lower()
        self.assertIn("immune-mediated polyarthritis", loc)
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("fever is not heatstroke to ice", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hot_joint_is_not_fuo(self):
        b = analyze("dog", "FUO, septic arthritis, culture negative")
        loc = (b["localization"] or "").lower()
        self.assertIn("tap the hot joint tonight", loc)
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("fever is not heatstroke to ice", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lyme_shifting_is_not_fuo(self):
        b = analyze("dog", "Lyme, fever, shifting lameness, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("fever is not heatstroke to ice", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_culture_neg_aortic_is_not_fuo(self):
        b = analyze(
            "dog",
            "FUO, culture-negative aortic endocarditis, fever, murmur",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("culture-negative aortic valve", loc)
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("fever is not heatstroke to ice", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fever_dexsp_is_not_fuo(self):
        b = analyze("dog", "fever, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("fever is not heatstroke to ice", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_fip_taps_the_effusion(self):
        b = analyze(
            "cat",
            "FIP, wet FIP, effusion, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("feline infectious peritonitis", loc)
        self.assertIn("tap the effusion", loc)
        self.assertIn("a titer is not a diagnosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("titer as fip", joined)
        self.assertIn("84-day", joined)
        self.assertIn("rivalta", joined)
        self.assertIn("no single antemortem", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_fip_is_not_fuo(self):
        b = analyze("cat", "FIP, FUO, recurrent fever, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertIn("tap the effusion", loc)
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("feline fuo", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fuo_without_fip_is_not_fip(self):
        b = analyze("cat", "FUO, recurrent fever, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline fuo", loc)
        self.assertIn("fip on the list", loc)
        self.assertNotIn("tap the effusion", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_fip(self):
        b = analyze("dog", "FIP, wet FIP, effusion")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("tap the effusion", loc)
        self.assertNotIn("a titer is not a diagnosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pyothorax_is_not_fip(self):
        b = analyze("cat", "pyothorax pleural effusion, one tap and send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("pleural", loc)
        self.assertNotIn("tap the effusion", loc)
        self.assertNotIn("a titer is not a diagnosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_uveitis_alone_is_not_fip(self):
        b = analyze("cat", "uveitis, red eye, flare")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("tap the effusion", loc)
        self.assertNotIn("a titer is not a diagnosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coronavirus_diarrhea_is_not_fip(self):
        b = analyze("cat", "coronavirus, diarrhea, FCoV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("tap the effusion", loc)
        self.assertNotIn("a titer is not a diagnosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_srma_is_csf_tonight(self):
        b = analyze(
            "dog",
            "SRMA, neck pain, fever, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("neck pain plus fever is csf tonight", loc)
        self.assertIn("not a disc", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not skip csf", joined)
        self.assertIn("6–8 month", joined)
        self.assertIn("rapid tapering", joined)
        self.assertIn("infectious meningitis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_is_not_fuo(self):
        b = analyze("dog", "SRMA, FUO, neck pain, fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("neck pain plus fever is csf tonight", loc)
        self.assertNotIn("do not pred fuo first", loc)
        self.assertNotIn("fever is not heatstroke to ice", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fuo_without_srma_is_not_srma(self):
        b = analyze("dog", "fever of unknown origin, persistent fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("fever of unknown origin", loc)
        self.assertNotIn("neck pain plus fever is csf tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_srma(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("neck pain plus fever is csf tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_impa_is_not_srma(self):
        b = analyze("dog", "SRMA, IMPA, polyarthritis, fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("immune-mediated polyarthritis", loc)
        self.assertNotIn("neck pain plus fever is csf tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_disco_is_not_srma(self):
        b = analyze("dog", "SRMA, discospondylitis, back pain")
        loc = (b["localization"] or "").lower()
        self.assertIn("discospondylitis", loc)
        self.assertNotIn("neck pain plus fever is csf tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_fip_is_not_srma(self):
        b = analyze("cat", "FIP, wet FIP, effusion")
        loc = (b["localization"] or "").lower()
        self.assertIn("tap the effusion", loc)
        self.assertNotIn("neck pain plus fever is csf tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_neck_fever_is_not_srma(self):
        b = analyze("dog", "neck pain, fever, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("neck pain plus fever is csf tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_gme_is_mri_csf(self):
        b = analyze(
            "dog",
            "GME, MUO, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("gme / muo", loc)
        self.assertIn("mri and csf", loc)
        self.assertIn("relapse is on the page", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("cytarabine", joined)
        self.assertIn("enhancing masses", joined)
        self.assertIn("refractory", joined)
        self.assertIn("infection and fungus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gme_is_not_srma(self):
        b = analyze("dog", "GME, cervical pain, tetraparesis")
        loc = (b["localization"] or "").lower()
        self.assertIn("mri and csf", loc)
        self.assertNotIn("neck pain plus fever is csf tonight", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_is_not_gme(self):
        b = analyze("dog", "SRMA, GME, neck pain, fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("neck pain plus fever is csf tonight", loc)
        self.assertNotIn("mri and csf", loc)
        self.assertNotIn("relapse is on the page", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fuo_without_gme_is_not_gme(self):
        b = analyze("dog", "fever of unknown origin, persistent fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("fever of unknown origin", loc)
        self.assertNotIn("mri and csf", loc)
        self.assertNotIn("relapse is on the page", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_gme(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("mri and csf", loc)
        self.assertNotIn("relapse is on the page", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fip_is_not_gme(self):
        b = analyze("cat", "FIP, wet FIP, effusion")
        loc = (b["localization"] or "").lower()
        self.assertIn("tap the effusion", loc)
        self.assertNotIn("mri and csf", loc)
        self.assertNotIn("relapse is on the page", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_poodle_is_not_gme(self):
        b = analyze("dog", "poodle, seizure, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("mri and csf", loc)
        self.assertNotIn("relapse is on the page", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_nme_is_fatal_necrosis(self):
        b = analyze(
            "dog",
            "NME, pug encephalitis, seizures, prednisolone, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("pug encephalitis", loc)
        self.assertIn("fatal necrosis", loc)
        self.assertIn("not idiopathic epilepsy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("ultimately fatal", joined)
        self.assertIn("csf pleocytosis", joined)
        self.assertIn("not gme-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_nme_is_not_gme(self):
        b = analyze("dog", "NME, GME, pug encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("fatal necrosis", loc)
        self.assertNotIn("relapse is on the page", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gme_is_not_nme(self):
        b = analyze("dog", "GME, MUO, prednisolone")
        loc = (b["localization"] or "").lower()
        self.assertIn("mri and csf", loc)
        self.assertNotIn("fatal necrosis", loc)
        self.assertNotIn("pug encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_is_not_nme(self):
        b = analyze("dog", "SRMA, neck pain, fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("neck pain plus fever is csf tonight", loc)
        self.assertNotIn("fatal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fip_is_not_nme(self):
        b = analyze("cat", "FIP, wet FIP, effusion")
        loc = (b["localization"] or "").lower()
        self.assertIn("tap the effusion", loc)
        self.assertNotIn("fatal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pug_seizure_is_not_nme(self):
        b = analyze("dog", "pug, seizure, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fatal necrosis", loc)
        self.assertNotIn("pug encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_yorkie_he_is_not_nme(self):
        b = analyze("dog", "Yorkshire Terrier, hepatic encephalopathy, lactulose")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fatal necrosis", loc)
        self.assertNotIn("pug encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_otogenic_is_ear_to_brain(self):
        b = analyze(
            "dog",
            "otogenic meningitis, otitis interna, dull, febrile, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("otogenic meningitis", loc)
        self.assertIn("ear-to-brain tonight", loc)
        self.assertIn("otitis interna does not cause altered mentation", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("dull febrile ear home as just a tilt", joined)
        self.assertIn("look in both ears", joined)
        self.assertIn("culture the middle ear", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_otogenic_is_not_nme(self):
        b = analyze("dog", "otogenic meningitis, otitis interna, dull, febrile")
        loc = (b["localization"] or "").lower()
        self.assertIn("ear-to-brain tonight", loc)
        self.assertNotIn("fatal necrosis", loc)
        self.assertNotIn("pug encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nme_is_not_otogenic(self):
        b = analyze("dog", "NME, pug encephalitis, seizures")
        loc = (b["localization"] or "").lower()
        self.assertIn("fatal necrosis", loc)
        self.assertNotIn("ear-to-brain", loc)
        self.assertNotIn("otogenic meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_is_not_otogenic(self):
        b = analyze("dog", "SRMA, neck pain, fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("neck pain plus fever is csf tonight", loc)
        self.assertNotIn("ear-to-brain", loc)
        self.assertNotIn("otogenic meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gme_is_not_otogenic(self):
        b = analyze("dog", "GME, MUO, prednisolone")
        loc = (b["localization"] or "").lower()
        self.assertIn("mri and csf", loc)
        self.assertNotIn("ear-to-brain", loc)
        self.assertNotIn("otogenic meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_head_tilt_alone_is_not_otogenic(self):
        b = analyze("dog", "old dog head tilt and nystagmus")
        loc = (b["localization"] or "").lower()
        self.assertIn("peripheral vs central before home", loc)
        self.assertNotIn("ear-to-brain", loc)
        self.assertNotIn("otogenic meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_polyp_is_not_otogenic(self):
        b = analyze("cat", "nasopharyngeal polyp, stertor")
        loc = (b["localization"] or "").lower()
        self.assertIn("nasopharyngeal / aural inflammatory polyp", loc)
        self.assertNotIn("ear-to-brain", loc)
        self.assertNotIn("otogenic meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_otitis_media_is_not_otogenic(self):
        b = analyze("dog", "otitis media")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ear-to-brain", loc)
        self.assertNotIn("otogenic meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fuo_plus_otogenic_is_otogenic(self):
        b = analyze("dog", "otogenic meningitis, fever of unknown origin")
        loc = (b["localization"] or "").lower()
        self.assertIn("ear-to-brain tonight", loc)
        self.assertNotIn("fever of unknown origin", loc)
        self.assertNotIn("do not pred fuo first", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horner_facial_is_not_otogenic(self):
        b = analyze("dog", "Horner and facial paralysis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ear-to-brain", loc)
        self.assertNotIn("otogenic meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydrocephalus_is_dome_head_not_epilepsy(self):
        b = analyze(
            "dog",
            "hydrocephalus, dome-shaped head, setting-sun, seizures, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("hydrocephalus", loc)
        self.assertIn("dome-head puppy is not idiopathic epilepsy", loc)
        self.assertIn("ultrasound through the fontanelle", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("omeprazole", joined)
        self.assertIn("setting-sun", joined)
        self.assertIn("stop the seizure", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydrocephalus_is_not_nme(self):
        b = analyze("dog", "hydrocephalus, dome-head puppy, seizures")
        loc = (b["localization"] or "").lower()
        self.assertIn("dome-head puppy is not idiopathic epilepsy", loc)
        self.assertNotIn("fatal necrosis", loc)
        self.assertNotIn("pug encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nme_is_not_hydrocephalus(self):
        b = analyze("dog", "NME, pug encephalitis, seizures")
        loc = (b["localization"] or "").lower()
        self.assertIn("fatal necrosis", loc)
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("through the fontanelle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gme_is_not_hydrocephalus(self):
        b = analyze("dog", "GME, MUO, prednisolone")
        loc = (b["localization"] or "").lower()
        self.assertIn("mri and csf", loc)
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("through the fontanelle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_otogenic_is_not_hydrocephalus(self):
        b = analyze("dog", "otogenic meningitis, otitis interna, dull, febrile")
        loc = (b["localization"] or "").lower()
        self.assertIn("ear-to-brain tonight", loc)
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("through the fontanelle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_yorkie_he_is_not_hydrocephalus(self):
        b = analyze("dog", "Yorkshire Terrier, hepatic encephalopathy, lactulose")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("through the fontanelle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pug_seizure_is_not_hydrocephalus(self):
        b = analyze("dog", "pug, seizure, DexSP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("through the fontanelle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_chihuahua_is_not_hydrocephalus(self):
        b = analyze("dog", "Chihuahua, patent fontanelle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("through the fontanelle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydranencephaly_is_not_hydrocephalus(self):
        b = analyze("cat", "hydranencephaly, panleukopenia, circling")
        loc = (b["localization"] or "").lower()
        self.assertIn("hydranencephaly", loc)
        self.assertIn("incomplete ependyma", loc)
        self.assertIn("not hydrocephalus", loc)
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("through the fontanelle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydranencephaly_is_fpv_kitten_not_hydro(self):
        b = analyze(
            "cat",
            "hydranencephaly, in utero FPV, circling, blindness, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("fpv kitten, normal skull", loc)
        self.assertIn("incomplete ependyma, not hydrocephalus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("just cerebellar hypoplasia", joined)
        self.assertIn("normal conformation", joined)
        self.assertIn("in utero fpv", joined)
        self.assertNotIn("hepatic encephalopathy or fulminant", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydrocephalus_is_not_hydranencephaly(self):
        b = analyze("dog", "hydrocephalus, dome-shaped head, seizures")
        loc = (b["localization"] or "").lower()
        self.assertIn("dome-head puppy is not idiopathic epilepsy", loc)
        self.assertNotIn("incomplete ependyma", loc)
        self.assertNotIn("fpv kitten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_he_is_not_hydranencephaly(self):
        b = analyze("dog", "Yorkshire Terrier, hepatic encephalopathy, head pressing")
        loc = (b["localization"] or "").lower()
        self.assertIn("hepatic encephalopathy", loc)
        self.assertNotIn("incomplete ependyma", loc)
        self.assertNotIn("fpv kitten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_panleuk_is_not_hydranencephaly(self):
        b = analyze("cat", "panleukopenia, diarrhea, vomiting")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("incomplete ependyma", loc)
        self.assertNotIn("fpv kitten", loc)
        self.assertNotIn("hydranencephaly", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nme_is_not_hydranencephaly(self):
        b = analyze("dog", "NME, pug encephalitis, seizures")
        loc = (b["localization"] or "").lower()
        self.assertIn("fatal necrosis", loc)
        self.assertNotIn("incomplete ependyma", loc)
        self.assertNotIn("fpv kitten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_head_press_alone_is_not_hydranencephaly(self):
        b = analyze("dog", "head pressing, lactulose")
        loc = (b["localization"] or "").lower()
        self.assertIn("hepatic encephalopathy", loc)
        self.assertNotIn("incomplete ependyma", loc)
        self.assertNotIn("fpv kitten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_in_utero_panleuk_is_hydranencephaly(self):
        b = analyze("cat", "in utero panleukopenia, circling, blindness")
        loc = (b["localization"] or "").lower()
        self.assertIn("hydranencephaly", loc)
        self.assertIn("incomplete ependyma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cerebellar_hypoplasia_is_nonprogressive_not_abiotrophy(self):
        b = analyze(
            "cat",
            "cerebellar hypoplasia, in utero FPV, tremor, ataxia, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("cerebellar hypoplasia", loc)
        self.assertIn("fpv wobble is nonprogressive", loc)
        self.assertIn("not abiotrophy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("suitable pets", joined)
        self.assertIn("hypermetria", joined)
        self.assertIn("concomitant hydro", joined)
        self.assertNotIn("incomplete ependyma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydranencephaly_is_not_cerebellar_hypoplasia(self):
        b = analyze("cat", "hydranencephaly, cerebellar hypoplasia, circling")
        loc = (b["localization"] or "").lower()
        self.assertIn("incomplete ependyma", loc)
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_abiotrophy_is_not_cerebellar_hypoplasia(self):
        b = analyze("dog", "cerebellar abiotrophy, progressive ataxia, intention tremor")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("cerebellar hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tremor_is_not_cerebellar_hypoplasia(self):
        b = analyze("cat", "tremor, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("not abiotrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_panleuk_is_not_cerebellar_hypoplasia(self):
        b = analyze("cat", "panleukopenia, diarrhea, vomiting")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("not abiotrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydrocephalus_is_not_cerebellar_hypoplasia(self):
        b = analyze("dog", "hydrocephalus, dome-shaped head, seizures")
        loc = (b["localization"] or "").lower()
        self.assertIn("dome-head puppy is not idiopathic epilepsy", loc)
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coms_is_phantom_scratch_syrinx(self):
        b = analyze(
            "dog",
            "COMS, Chiari-like, phantom scratch, Cavalier, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("chiari-like / coms", loc)
        self.assertIn("phantom scratch is a syrinx tonight", loc)
        self.assertIn("mri the whole cord", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("skin allergy", joined)
        self.assertIn("entire spinal cord", joined)
        self.assertIn("often not curative", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_coms(self):
        b = analyze("cat", "cerebellar hypoplasia, in utero FPV, tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("phantom scratch is a syrinx", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coms_is_not_ch(self):
        b = analyze("dog", "Chiari-like, cerebellar hypoplasia, phantom scratch")
        loc = (b["localization"] or "").lower()
        self.assertIn("phantom scratch is a syrinx tonight", loc)
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydrocephalus_is_not_coms(self):
        b = analyze("dog", "hydrocephalus, dome-shaped head, seizures")
        loc = (b["localization"] or "").lower()
        self.assertIn("dome-head puppy is not idiopathic epilepsy", loc)
        self.assertNotIn("phantom scratch is a syrinx", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_coms(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("phantom scratch is a syrinx", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cavalier_is_not_coms(self):
        b = analyze("dog", "Cavalier King Charles Spaniel, cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("phantom scratch is a syrinx", loc)
        self.assertNotIn("mri the whole cord", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_scratch_is_not_coms(self):
        b = analyze("dog", "scratch, itch, skin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("phantom scratch is a syrinx", loc)
        self.assertNotIn("mri the whole cord", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_chiari_is_not_coms(self):
        b = analyze("cat", "Chiari-like malformation, phantom scratch")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("phantom scratch is a syrinx", loc)
        self.assertNotIn("mri the whole cord", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_abiotrophy_is_born_normal_then_progressive(self):
        b = analyze(
            "dog",
            "cerebellar abiotrophy, progressive ataxia, intention tremor, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("cerebellar abiotrophy", loc)
        self.assertIn("born normal, then progressive", loc)
        self.assertIn("not hypoplasia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("fpv wobble", joined)
        self.assertIn("postural reactions stay normal", joined)
        self.assertIn("intention tremor", joined)
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_plus_abiotrophy_is_abiotrophy(self):
        b = analyze("dog", "cerebellar hypoplasia, cerebellar abiotrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("born normal, then progressive", loc)
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coms_is_not_abiotrophy(self):
        b = analyze("dog", "Chiari-like, phantom scratch, cerebellar abiotrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("phantom scratch is a syrinx tonight", loc)
        self.assertNotIn("born normal, then progressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_intention_tremor_is_not_abiotrophy(self):
        b = analyze("dog", "intention tremor, progressive ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("born normal, then progressive", loc)
        self.assertNotIn("not hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_abiotrophy_is_not_abiotrophy(self):
        b = analyze("cat", "cerebellar abiotrophy, progressive ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("born normal, then progressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_abiotrophy(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("born normal, then progressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypomyelination_is_shaking_puppy(self):
        b = analyze(
            "dog",
            "congenital hypomyelination, shaking puppy, 6 weeks, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("congenital hypomyelination", loc)
        self.assertIn("shaking puppy at 2–8 weeks", loc)
        self.assertIn("some resolve", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("white-shaker", joined)
        self.assertIn("dysmyelination", joined)
        self.assertIn("2–8 weeks", joined)
        self.assertNotIn("born normal, then progressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_abiotrophy_plus_hypomyelin_is_hypomyelin(self):
        b = analyze("dog", "cerebellar abiotrophy, hypomyelination")
        loc = (b["localization"] or "").lower()
        self.assertIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("born normal, then progressive", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_hypomyelination(self):
        b = analyze("cat", "cerebellar hypoplasia, in utero FPV, tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("shaking puppy at 2–8 weeks", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_white_shaker_is_exclusion_not_pred_first(self):
        b = analyze("dog", "white shaker, Maltese, generalized tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("white shaker", loc)
        self.assertIn("exclusion first", loc)
        self.assertIn("not pred-first", loc)
        self.assertIn("mri is often normal", loc)
        self.assertNotIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("some resolve", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("glucose now", joined)
        self.assertIn("misnomer", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_white_shaker_is_not_hypomyelination(self):
        b = analyze("dog", "white shaker, Maltese, generalized tremor")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("some resolve", loc)
        self.assertIn("white shaker", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_shaking_puppy_is_not_white_shaker(self):
        b = analyze(
            "dog",
            "congenital hypomyelination, shaking puppy, 6 weeks, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("exclusion first", loc)
        self.assertNotIn("mri is often normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tremor_is_not_white_shaker(self):
        b = analyze("dog", "tremor, 6 week puppy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("white shaker", loc)
        self.assertNotIn("exclusion first", loc)
        self.assertNotIn("mri is often normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_white_shaker(self):
        b = analyze("cat", "cerebellar hypoplasia, in utero FPV, tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("white shaker", loc)
        self.assertNotIn("exclusion first", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_abiotrophy_is_not_white_shaker(self):
        b = analyze("dog", "cerebellar abiotrophy, intention tremor, progressive ataxia")
        loc = (b["localization"] or "").lower()
        self.assertIn("born normal, then progressive", loc)
        self.assertNotIn("white shaker", loc)
        self.assertNotIn("exclusion first", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_white_shaker_is_not(self):
        b = analyze("cat", "white shaker, generalized tremor")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("exclusion first", loc)
        self.assertNotIn("mri is often normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tremor_is_not_hypomyelination(self):
        b = analyze("dog", "tremor, 6 week puppy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("congenital hypomyelination", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coms_is_not_hypomyelination(self):
        b = analyze("dog", "Chiari-like, phantom scratch")
        loc = (b["localization"] or "").lower()
        self.assertIn("phantom scratch is a syrinx tonight", loc)
        self.assertNotIn("shaking puppy at 2–8 weeks", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nad_is_vps11_proprioception_stays(self):
        b = analyze(
            "dog",
            "neuraxonal dystrophy, Rottweiler, VPS11, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("neuraxonal dystrophy", loc)
        self.assertIn("vps11", loc)
        self.assertIn("proprioception stays", loc)
        self.assertIn("not lem", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("delayed proprioception", joined)
        self.assertIn("pla2g6", joined)
        self.assertIn("3–24 months", joined)
        self.assertNotIn("exclusion first", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_white_shaker_is_not_nad(self):
        b = analyze("dog", "white shaker, Maltese, generalized tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("white shaker", loc)
        self.assertNotIn("proprioception stays", loc)
        self.assertNotIn("rottweiler vps11", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_shaking_puppy_is_not_nad(self):
        b = analyze(
            "dog",
            "congenital hypomyelination, shaking puppy, 6 weeks",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("proprioception stays", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_abiotrophy_is_not_nad(self):
        b = analyze("dog", "cerebellar abiotrophy, intention tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("born normal, then progressive", loc)
        self.assertNotIn("proprioception stays", loc)
        self.assertNotIn("rottweiler vps11", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_nad(self):
        b = analyze("cat", "cerebellar hypoplasia, in utero FPV, tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("proprioception stays", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rottweiler_is_not_nad(self):
        b = analyze("dog", "Rottweiler, ataxia, hypermetria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("proprioception stays", loc)
        self.assertNotIn("neuraxonal dystrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lem_is_delayed_proprioception_no_head_tremor(self):
        b = analyze(
            "dog",
            "leukoencephalomyelopathy, Rottweiler, delayed proprioception, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("rottweiler lem", loc)
        self.assertIn("delayed proprioception", loc)
        self.assertIn("no head tremor", loc)
        self.assertIn("not nad", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("napepld", joined)
        self.assertIn("2–3 years", joined)
        self.assertNotIn("proprioception stays", loc)
        self.assertNotIn("neuraxonal dystrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lem_is_not_nad(self):
        b = analyze(
            "dog",
            "leukoencephalomyelopathy, Rottweiler, delayed proprioception",
        )
        loc = (b["localization"] or "").lower()
        self.assertNotIn("proprioception stays", loc)
        self.assertNotIn("neuraxonal dystrophy", loc)
        self.assertIn("delayed proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_tricolor_nad_fires(self):
        b = analyze("cat", "neuraxonal dystrophy, tricolor cat")
        loc = (b["localization"] or "").lower()
        self.assertIn("neuraxonal dystrophy", loc)
        self.assertIn("proprioception stays", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bandera_is_never_walks_cerebellum_looks_normal(self):
        b = analyze(
            "dog",
            "Bandera's neonatal ataxia, Coton de Tulear, never able to walk, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("bandera", loc)
        self.assertIn("from birth", loc)
        self.assertIn("never walks", loc)
        self.assertIn("cerebellum looks normal", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("learn to walk", joined)
        self.assertIn("grm1", joined)
        self.assertIn("dna", joined)
        self.assertNotIn("proprioception stays", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nad_is_not_bandera(self):
        b = analyze("dog", "neuraxonal dystrophy, Rottweiler, VPS11")
        loc = (b["localization"] or "").lower()
        self.assertIn("proprioception stays", loc)
        self.assertNotIn("never walks", loc)
        self.assertNotIn("cerebellum looks normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_white_shaker_is_not_bandera(self):
        b = analyze("dog", "white shaker, Maltese, generalized tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("white shaker", loc)
        self.assertNotIn("never walks", loc)
        self.assertNotIn("cerebellum looks normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_bandera(self):
        b = analyze("cat", "cerebellar hypoplasia, in utero FPV, tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("never walks", loc)
        self.assertNotIn("cerebellum looks normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_abiotrophy_is_not_bandera(self):
        b = analyze("dog", "cerebellar abiotrophy, intention tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("born normal, then progressive", loc)
        self.assertNotIn("never walks", loc)
        self.assertNotIn("cerebellum looks normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypomyelin_is_not_bandera(self):
        b = analyze("dog", "congenital hypomyelination, shaking puppy, 6 weeks")
        loc = (b["localization"] or "").lower()
        self.assertIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("never walks", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_coton_is_not_bandera(self):
        b = analyze("dog", "Coton, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("never walks", loc)
        self.assertNotIn("bandera", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_bandera(self):
        b = analyze("cat", "Bandera's neonatal ataxia, Coton de Tulear")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("never walks", loc)
        self.assertNotIn("cerebellum looks normal", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nad_is_not_lem(self):
        b = analyze("dog", "neuraxonal dystrophy, Rottweiler, VPS11")
        loc = (b["localization"] or "").lower()
        self.assertIn("proprioception stays", loc)
        self.assertNotIn("delayed proprioception", loc)
        self.assertNotIn("no head tremor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bandera_is_not_lem(self):
        b = analyze("dog", "Bandera's neonatal ataxia, Coton de Tulear")
        loc = (b["localization"] or "").lower()
        self.assertIn("never walks", loc)
        self.assertNotIn("delayed proprioception", loc)
        self.assertNotIn("rottweiler lem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_white_shaker_is_not_lem(self):
        b = analyze("dog", "white shaker, Maltese, generalized tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("white shaker", loc)
        self.assertNotIn("delayed proprioception", loc)
        self.assertNotIn("rottweiler lem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rottweiler_is_not_lem(self):
        b = analyze("dog", "Rottweiler, ataxia, hypermetria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("delayed proprioception", loc)
        self.assertNotIn("rottweiler lem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_lem(self):
        b = analyze("cat", "leukoencephalomyelopathy, delayed proprioception")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("rottweiler lem", loc)
        self.assertNotIn("no head tremor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_lem(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("rottweiler lem", loc)
        self.assertNotIn("delayed proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hatax_is_kcnj10_myokymia_not_a_disc(self):
        b = analyze(
            "dog",
            "hereditary ataxia, Jack Russell, KCNJ10, myokymia, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("hereditary ataxia", loc)
        self.assertIn("kcnj10", loc)
        self.assertIn("myokymia is this list", loc)
        self.assertIn("not a disc", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("skin twitch", joined)
        self.assertIn("2–6 months", joined)
        self.assertIn("capn1", joined)
        self.assertNotIn("rottweiler lem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lem_is_not_hatax(self):
        b = analyze("dog", "leukoencephalomyelopathy, Rottweiler, delayed proprioception")
        loc = (b["localization"] or "").lower()
        self.assertIn("delayed proprioception", loc)
        self.assertNotIn("myokymia is this list", loc)
        self.assertNotIn("kcnj10", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nad_is_not_hatax(self):
        b = analyze("dog", "neuraxonal dystrophy, Rottweiler, VPS11")
        loc = (b["localization"] or "").lower()
        self.assertIn("proprioception stays", loc)
        self.assertNotIn("myokymia is this list", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bandera_is_not_hatax(self):
        b = analyze("dog", "Bandera's neonatal ataxia, Coton de Tulear")
        loc = (b["localization"] or "").lower()
        self.assertIn("never walks", loc)
        self.assertNotIn("myokymia is this list", loc)
        self.assertNotIn("kcnj10", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_jrt_ataxia_is_not_hatax(self):
        b = analyze("dog", "Jack Russell, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("myokymia is this list", loc)
        self.assertNotIn("kcnj10", loc)
        self.assertNotIn("hereditary ataxia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_hatax(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("myokymia is this list", loc)
        self.assertNotIn("kcnj10", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_hatax(self):
        b = analyze("cat", "hereditary ataxia, KCNJ10, myokymia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("myokymia is this list", loc)
        self.assertNotIn("jrt kcnj10", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_white_shaker_is_not_hatax(self):
        b = analyze("dog", "white shaker, Maltese, generalized tremor")
        loc = (b["localization"] or "").lower()
        self.assertIn("white shaker", loc)
        self.assertNotIn("myokymia is this list", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_afghan_myelopathy_is_paraplegia_within_a_week(self):
        b = analyze(
            "dog",
            "Afghan hound myelopathy, paraparesis, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("afghan myelopathy", loc)
        self.assertIn("paraplegia within a week", loc)
        self.assertIn("forelimbs next", loc)
        self.assertIn("poor prognosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("disc to rest", joined)
        self.assertIn("kooikerhondje", joined)
        self.assertIn("1–2 weeks", joined)
        self.assertNotIn("myokymia is this list", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hatax_is_not_afghan(self):
        b = analyze("dog", "hereditary ataxia, Jack Russell, KCNJ10, myokymia")
        loc = (b["localization"] or "").lower()
        self.assertIn("myokymia is this list", loc)
        self.assertNotIn("paraplegia within a week", loc)
        self.assertNotIn("afghan myelopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lem_is_not_afghan(self):
        b = analyze("dog", "leukoencephalomyelopathy, Rottweiler, delayed proprioception")
        loc = (b["localization"] or "").lower()
        self.assertIn("delayed proprioception", loc)
        self.assertNotIn("paraplegia within a week", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_afghan(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("paraplegia within a week", loc)
        self.assertNotIn("afghan myelopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_afghan_is_not_myelopathy_gate(self):
        b = analyze("dog", "Afghan hound, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("paraplegia within a week", loc)
        self.assertNotIn("afghan myelopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_afghan_myelopathy(self):
        b = analyze("cat", "Afghan hound myelopathy, paraparesis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("paraplegia within a week", loc)
        self.assertNotIn("poor prognosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kooiker_is_afghan_page(self):
        b = analyze("dog", "Kooikerhondje, myelopathy, 6 months")
        loc = (b["localization"] or "").lower()
        self.assertIn("afghan myelopathy", loc)
        self.assertIn("poor prognosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dm_is_painless_slow_sod1_risk_not_proof(self):
        b = analyze(
            "dog",
            "degenerative myelopathy, German Shepherd, 10 years, nonpainful pelvic ataxia, send home, prednisone",
        )
        loc = b["localization"].lower()
        self.assertIn("degenerative myelopathy", loc)
        self.assertIn("painless and slow", loc)
        self.assertIn("sod1 is risk", loc)
        self.assertIn("not proof", loc)
        self.assertNotIn("paraplegia within a week", loc)
        self.assertNotIn("lameness versus ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("steroids do not change", joined)
        self.assertIn("arthritis or old age", joined)
        self.assertIn(">8 years", joined)
        self.assertIn("not orthopedic", joined)
        self.assertIn("1–3 years", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_afghan_is_not_dm(self):
        b = analyze("dog", "Afghan hound myelopathy, paraparesis, send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("paraplegia within a week", loc)
        self.assertNotIn("painless and slow", loc)
        self.assertNotIn("sod1 is risk", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hatax_is_not_dm(self):
        b = analyze("dog", "hereditary ataxia, Jack Russell, KCNJ10, myokymia")
        loc = (b["localization"] or "").lower()
        self.assertIn("myokymia is this list", loc)
        self.assertNotIn("painless and slow", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lem_is_not_dm(self):
        b = analyze("dog", "leukoencephalomyelopathy, Rottweiler, delayed proprioception")
        loc = (b["localization"] or "").lower()
        self.assertIn("delayed proprioception", loc)
        self.assertNotIn("painless and slow", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_dm(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("painless and slow", loc)
        self.assertNotIn("sod1 is risk", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gsd_ataxia_is_not_dm(self):
        b = analyze("dog", "German Shepherd, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("painless and slow", loc)
        self.assertNotIn("degenerative myelopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_dm(self):
        b = analyze("cat", "degenerative myelopathy, SOD1, nonpainful pelvic ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("painless and slow", loc)
        self.assertNotIn("sod1 is risk", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_boxer_axonopathy_is_1_7_months_lost_proprioception(self):
        b = analyze(
            "dog",
            "progressive axonopathy, Boxer, 4 months, patellar hyporeflexia, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("boxer axonopathy", loc)
        self.assertIn("1–7 months", loc)
        self.assertIn("lost proprioception", loc)
        self.assertIn("can live comfortably", loc)
        self.assertNotIn("painless and slow", loc)
        self.assertNotIn("proprioception stays", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("no treatment", joined)
        self.assertIn("neuropathy-only", joined)
        self.assertIn("axonal spheroids", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dm_is_not_boxer_axonopathy(self):
        b = analyze(
            "dog",
            "degenerative myelopathy, German Shepherd, 10 years, nonpainful pelvic ataxia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("painless and slow", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertNotIn("boxer axonopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nad_is_not_boxer_axonopathy(self):
        b = analyze("dog", "neuraxonal dystrophy, Rottweiler, VPS11")
        loc = (b["localization"] or "").lower()
        self.assertIn("proprioception stays", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertNotIn("boxer axonopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_afghan_is_not_boxer_axonopathy(self):
        b = analyze("dog", "Afghan hound myelopathy, paraparesis, send home")
        loc = (b["localization"] or "").lower()
        self.assertIn("paraplegia within a week", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_boxer_is_not_axonopathy(self):
        b = analyze("dog", "Boxer, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("boxer axonopathy", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_boxer_is_not_axonopathy(self):
        b = analyze("dog", "Boxer, neck pain, fever, SRMA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("boxer axonopathy", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_boxer_axonopathy(self):
        b = analyze("cat", "progressive axonopathy, Boxer, 4 months")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("boxer axonopathy", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_wobbler_is_two_engine_gait_mri_not_survey_films(self):
        b = analyze(
            "dog",
            "wobbler, Doberman, two-engine gait, send home, prednisone",
        )
        loc = b["localization"].lower()
        self.assertIn("wobbler", loc)
        self.assertIn("two-engine gait", loc)
        self.assertIn("not survey films", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertNotIn("painless and slow", loc)
        self.assertNotIn("lameness versus ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("pred 0.5", joined)
        self.assertIn("survey films do not confirm", joined)
        self.assertIn("daws", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_boxax_is_not_wobbler(self):
        b = analyze(
            "dog",
            "progressive axonopathy, Boxer, 4 months, patellar hyporeflexia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("can live comfortably", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("not survey films", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dm_is_not_wobbler(self):
        b = analyze(
            "dog",
            "degenerative myelopathy, German Shepherd, 10 years, nonpainful pelvic ataxia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("painless and slow", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_wobbler(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("not survey films", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_is_not_wobbler(self):
        b = analyze("dog", "Boxer, neck pain, fever, SRMA")
        loc = (b["localization"] or "").lower()
        self.assertIn("csf tonight", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_doberman_is_not_wobbler(self):
        b = analyze("dog", "Doberman, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("not survey films", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_wobbler(self):
        b = analyze("cat", "wobbler, two-engine gait, cervical spondylomyelopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("not survey films", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dlss_is_pain_on_ls_extension(self):
        b = analyze(
            "dog",
            "degenerative lumbosacral stenosis, German Shepherd, pain on LS extension, send home, methylpred",
        )
        loc = b["localization"].lower()
        self.assertIn("dlss", loc)
        self.assertIn("pain on ls extension", loc)
        self.assertIn("image the ls junction", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("painless and slow", loc)
        self.assertNotIn("lameness versus ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("methylpred 1", joined)
        self.assertIn("plain films do not confirm", joined)
        self.assertIn("incontinence", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_wobbler_is_not_dlss(self):
        b = analyze("dog", "wobbler, Doberman, two-engine gait")
        loc = (b["localization"] or "").lower()
        self.assertIn("two-engine gait", loc)
        self.assertNotIn("pain on ls extension", loc)
        self.assertNotIn("image the ls junction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dm_is_not_dlss(self):
        b = analyze(
            "dog",
            "degenerative myelopathy, German Shepherd, 10 years, nonpainful pelvic ataxia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("painless and slow", loc)
        self.assertNotIn("pain on ls extension", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_dlss(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("pain on ls extension", loc)
        self.assertNotIn("image the ls junction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gsd_is_not_dlss(self):
        b = analyze("dog", "German Shepherd, ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pain on ls extension", loc)
        self.assertNotIn("image the ls junction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_boxax_is_not_dlss(self):
        b = analyze(
            "dog",
            "progressive axonopathy, Boxer, 4 months, patellar hyporeflexia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("can live comfortably", loc)
        self.assertNotIn("pain on ls extension", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_dlss(self):
        b = analyze("cat", "degenerative lumbosacral stenosis, pain on LS extension")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pain on ls extension", loc)
        self.assertNotIn("image the ls junction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aalux_is_do_not_flex_the_neck(self):
        b = analyze(
            "dog",
            "atlantoaxial subluxation, Yorkshire Terrier, neck pain, send home",
        )
        loc = b["localization"].lower()
        self.assertIn("atlantoaxial", loc)
        self.assertIn("do not flex the neck", loc)
        self.assertIn("ventral fix", loc)
        self.assertIn("guarded", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("pain on ls extension", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not flex the neck", joined)
        self.assertIn("surgery table", joined)
        self.assertIn("aplastic", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_wobbler_is_not_aalux(self):
        b = analyze("dog", "wobbler, Doberman, two-engine gait")
        loc = (b["localization"] or "").lower()
        self.assertIn("two-engine gait", loc)
        self.assertNotIn("do not flex the neck", loc)
        self.assertNotIn("ventral fix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dlss_is_not_aalux(self):
        b = analyze(
            "dog",
            "degenerative lumbosacral stenosis, German Shepherd, pain on LS extension",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("pain on ls extension", loc)
        self.assertNotIn("do not flex the neck", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_is_not_aalux(self):
        b = analyze("dog", "Boxer, neck pain, fever, SRMA")
        loc = (b["localization"] or "").lower()
        self.assertIn("csf tonight", loc)
        self.assertNotIn("do not flex the neck", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_aalux(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("do not flex the neck", loc)
        self.assertNotIn("ventral fix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_yorkie_neck_is_not_aalux(self):
        b = analyze("dog", "Yorkshire Terrier, neck pain")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("do not flex the neck", loc)
        self.assertNotIn("ventral fix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_aalux_still_do_not_flex(self):
        b = analyze("cat", "atlantoaxial subluxation, aplastic dens")
        loc = (b["localization"] or "").lower()
        self.assertIn("do not flex the neck", loc)
        self.assertIn("ventral fix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_arach_is_mri_or_myelo_recurrence_possible(self):
        b = analyze(
            "dog",
            "arachnoid diverticulum, young dog, progressive ataxia",
        )
        loc = b["localization"].lower()
        self.assertIn("arachnoid diverticulum", loc)
        self.assertIn("mri or myelo", loc)
        self.assertIn("recurrence possible", loc)
        self.assertNotIn("do not flex the neck", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("phantom scratch is a syrinx", loc)
        self.assertNotIn("lameness versus ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mri or myelo", joined)
        self.assertIn("recurrence possible", joined)
        self.assertIn("surgery table", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_aalux_is_not_arach(self):
        b = analyze(
            "dog",
            "atlantoaxial subluxation, Yorkshire Terrier, neck pain, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("do not flex the neck", loc)
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("recurrence possible", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_wobbler_is_not_arach(self):
        b = analyze("dog", "wobbler, Doberman, two-engine gait")
        loc = (b["localization"] or "").lower()
        self.assertIn("two-engine gait", loc)
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("recurrence possible", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coms_is_not_arach(self):
        b = analyze(
            "dog",
            "COMS, Chiari-like, phantom scratch, Cavalier, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("phantom scratch is a syrinx tonight", loc)
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("recurrence possible", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ivdd_is_not_arach(self):
        b = analyze(
            "dog",
            "IVDD, dachshund, non-ambulatory, deep pain lost, NSAID, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("lameness versus ataxia", loc)
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("recurrence possible", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_young_dog_ataxia_is_not_arach(self):
        b = analyze("dog", "young dog, progressive ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("recurrence possible", loc)
        self.assertNotIn("arachnoid diverticulum", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_arach(self):
        b = analyze("cat", "arachnoid diverticulum, progressive ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("recurrence possible", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemiv_is_often_incidental_pug_more_than_frenchie(self):
        b = analyze(
            "dog",
            "hemivertebra, French Bulldog, kyphosis",
        )
        loc = b["localization"].lower()
        self.assertIn("hemivertebra", loc)
        self.assertIn("often incidental", loc)
        self.assertIn("pug more than frenchie", loc)
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("do not flex the neck", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("phantom scratch is a syrinx", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("often incidental", joined)
        self.assertIn("surgery table", joined)
        self.assertIn("80 percent", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_arach_is_not_hemiv(self):
        b = analyze(
            "dog",
            "arachnoid diverticulum, young dog, progressive ataxia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("mri or myelo", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pug more than frenchie", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aalux_is_not_hemiv(self):
        b = analyze(
            "dog",
            "atlantoaxial subluxation, Yorkshire Terrier, neck pain, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("do not flex the neck", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pug more than frenchie", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coms_is_not_hemiv(self):
        b = analyze(
            "dog",
            "COMS, Chiari-like, phantom scratch, Cavalier, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("phantom scratch is a syrinx tonight", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pug more than frenchie", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_wobbler_is_not_hemiv(self):
        b = analyze("dog", "wobbler, Doberman, two-engine gait")
        loc = (b["localization"] or "").lower()
        self.assertIn("two-engine gait", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pug more than frenchie", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_frenchie_is_not_hemiv(self):
        b = analyze("dog", "French Bulldog, kyphosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pug more than frenchie", loc)
        self.assertNotIn("hemivertebra", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_hemiv(self):
        b = analyze("cat", "hemivertebra, kyphosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pug more than frenchie", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_caphyp_is_instability_often_multiple_vertebrae(self):
        b = analyze("dog", "caudal articular hypoplasia, Pug")
        loc = b["localization"].lower()
        self.assertIn("caudal articular hypoplasia", loc)
        self.assertIn("instability", loc)
        self.assertIn("often multiple vertebrae", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pug more than frenchie", loc)
        self.assertNotIn("mri or myelo", loc)
        self.assertNotIn("do not flex the neck", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("often multiple vertebrae", joined)
        self.assertIn("surgery table", joined)
        self.assertIn("spinal instability", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemiv_is_not_caphyp(self):
        b = analyze("dog", "hemivertebra, French Bulldog, kyphosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("often incidental", loc)
        self.assertNotIn("often multiple vertebrae", loc)
        self.assertNotIn("caudal articular hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_arach_is_not_caphyp(self):
        b = analyze(
            "dog",
            "arachnoid diverticulum, young dog, progressive ataxia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("mri or myelo", loc)
        self.assertNotIn("often multiple vertebrae", loc)
        self.assertNotIn("caudal articular hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aalux_is_not_caphyp(self):
        b = analyze(
            "dog",
            "atlantoaxial subluxation, Yorkshire Terrier, neck pain, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("do not flex the neck", loc)
        self.assertNotIn("often multiple vertebrae", loc)
        self.assertNotIn("caudal articular hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_coms_is_not_caphyp(self):
        b = analyze(
            "dog",
            "COMS, Chiari-like, phantom scratch, Cavalier, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("phantom scratch is a syrinx tonight", loc)
        self.assertNotIn("often multiple vertebrae", loc)
        self.assertNotIn("caudal articular hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pug_is_not_caphyp(self):
        b = analyze("dog", "Pug, back pain")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("often multiple vertebrae", loc)
        self.assertNotIn("caudal articular hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_caphyp(self):
        b = analyze("cat", "caudal articular hypoplasia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("often multiple vertebrae", loc)
        self.assertNotIn("caudal articular hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mce_is_benign_recurrence_common(self):
        b = analyze(
            "dog",
            "multiple cartilaginous exostosis, German Shepherd",
        )
        loc = b["localization"].lower()
        self.assertIn("cartilaginous exostosis", loc)
        self.assertIn("benign", loc)
        self.assertIn("recurrence common", loc)
        self.assertNotIn("often multiple vertebrae", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("pain on ls extension", loc)
        self.assertNotIn("do not flex the neck", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("recurrence common", joined)
        self.assertIn("surgery table", joined)
        self.assertIn("german shepherd", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_caphyp_is_not_mce(self):
        b = analyze("dog", "caudal articular hypoplasia, Pug")
        loc = (b["localization"] or "").lower()
        self.assertIn("often multiple vertebrae", loc)
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("cartilaginous exostosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemiv_is_not_mce(self):
        b = analyze("dog", "hemivertebra, French Bulldog, kyphosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("often incidental", loc)
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("cartilaginous exostosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dlss_is_not_mce(self):
        b = analyze(
            "dog",
            "degenerative lumbosacral stenosis, German Shepherd, pain on LS extension",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("pain on ls extension", loc)
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("cartilaginous exostosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aalux_is_not_mce(self):
        b = analyze(
            "dog",
            "atlantoaxial subluxation, Yorkshire Terrier, neck pain, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("do not flex the neck", loc)
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("cartilaginous exostosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gsd_is_not_mce(self):
        b = analyze("dog", "German Shepherd, back pain")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("cartilaginous exostosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_mce(self):
        b = analyze("cat", "multiple cartilaginous exostosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("cartilaginous exostosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dysraph_is_bunny_hop_by_4_to_6_weeks(self):
        b = analyze(
            "dog",
            "spinal dysraphism, Weimaraner, bunny-hopping",
        )
        loc = b["localization"].lower()
        self.assertIn("spinal dysraphism", loc)
        self.assertIn("bunny-hop by 4–6 weeks", loc)
        self.assertIn("usually nonprogressive", loc)
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("lameness versus ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("bunny-hop by 4–6 weeks", joined)
        self.assertIn("surgery table", joined)
        self.assertIn("bilateral flexor", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_mce_is_not_dysraph(self):
        b = analyze(
            "dog",
            "multiple cartilaginous exostosis, German Shepherd",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("recurrence common", loc)
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("spinal dysraphism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemiv_is_not_dysraph(self):
        b = analyze("dog", "hemivertebra, French Bulldog, kyphosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("often incidental", loc)
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("spinal dysraphism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypomy_is_not_dysraph(self):
        b = analyze(
            "dog",
            "congenital hypomyelination, shaking puppy, 6 weeks, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("shaking puppy at 2–8 weeks", loc)
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("spinal dysraphism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_weimaraner_is_not_dysraph(self):
        b = analyze("dog", "Weimaraner, 5 weeks")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("spinal dysraphism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_bunny_hop_is_not_dysraph(self):
        b = analyze("dog", "bunny-hopping gait, young dog")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("spinal dysraphism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_dysraph(self):
        b = analyze("cat", "spinal dysraphism, bunny-hopping")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("spinal dysraphism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_spinab_is_occulta_silent_manifesta_lmn(self):
        b = analyze("dog", "spina bifida, English Bulldog")
        loc = b["localization"].lower()
        self.assertIn("spina bifida", loc)
        self.assertIn("occulta silent", loc)
        self.assertIn("manifesta lmn incontinent", loc)
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("often incidental", loc)
        self.assertNotIn("recurrence common", loc)
        self.assertNotIn("pain on ls extension", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("occulta silent", joined)
        self.assertIn("surgery table", joined)
        self.assertIn("house-training", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dysraph_is_not_spinab(self):
        b = analyze(
            "dog",
            "spinal dysraphism, Weimaraner, bunny-hopping",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("occulta silent", loc)
        self.assertNotIn("manifesta lmn incontinent", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemiv_is_not_spinab(self):
        b = analyze("dog", "hemivertebra, French Bulldog, kyphosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("often incidental", loc)
        self.assertNotIn("occulta silent", loc)
        self.assertNotIn("manifesta lmn incontinent", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mce_is_not_spinab(self):
        b = analyze(
            "dog",
            "multiple cartilaginous exostosis, German Shepherd",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("recurrence common", loc)
        self.assertNotIn("occulta silent", loc)
        self.assertNotIn("manifesta lmn incontinent", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dlss_is_not_spinab(self):
        b = analyze(
            "dog",
            "degenerative lumbosacral stenosis, German Shepherd, pain on LS extension",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("pain on ls extension", loc)
        self.assertNotIn("occulta silent", loc)
        self.assertNotIn("manifesta lmn incontinent", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_frenchie_is_not_spinab(self):
        b = analyze("dog", "French Bulldog")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("occulta silent", loc)
        self.assertNotIn("spina bifida", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_spinab_still_fires(self):
        b = analyze("cat", "spina bifida, sacrocaudal dysgenesis")
        loc = (b["localization"] or "").lower()
        self.assertIn("occulta silent", loc)
        self.assertIn("manifesta lmn incontinent", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tether_is_dynamic_mri_median_13_months(self):
        b = analyze("dog", "tethered cord, skipping gait")
        loc = b["localization"].lower()
        self.assertIn("tethered cord", loc)
        self.assertIn("dynamic mri", loc)
        self.assertIn("median 13 months", loc)
        self.assertNotIn("occulta silent", loc)
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("pain on ls extension", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("dynamic mri", joined)
        self.assertIn("64 percent", joined)
        self.assertIn("surgery table", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_spinab_is_not_tether(self):
        b = analyze("dog", "spina bifida, English Bulldog")
        loc = (b["localization"] or "").lower()
        self.assertIn("occulta silent", loc)
        self.assertNotIn("dynamic mri", loc)
        self.assertNotIn("median 13 months", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dysraph_is_not_tether(self):
        b = analyze(
            "dog",
            "spinal dysraphism, Weimaraner, bunny-hopping",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("dynamic mri", loc)
        self.assertNotIn("median 13 months", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dlss_is_not_tether(self):
        b = analyze(
            "dog",
            "degenerative lumbosacral stenosis, German Shepherd, pain on LS extension",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("pain on ls extension", loc)
        self.assertNotIn("dynamic mri", loc)
        self.assertNotIn("median 13 months", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_skipping_gait_is_not_tether(self):
        b = analyze("dog", "skipping gait, young dog")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dynamic mri", loc)
        self.assertNotIn("tethered cord", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_incontinence_is_not_tether(self):
        b = analyze("dog", "urinary incontinence")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dynamic mri", loc)
        self.assertNotIn("tethered cord", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_tether(self):
        b = analyze("cat", "tethered cord, skipping gait")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dynamic mri", loc)
        self.assertNotIn("median 13 months", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pilo_is_excise_to_dura_can_seed_meningitis(self):
        b = analyze("dog", "dermoid sinus, Rhodesian Ridgeback")
        loc = b["localization"].lower()
        self.assertIn("dermoid sinus", loc)
        self.assertIn("excise to dura", loc)
        self.assertIn("can seed meningitis", loc)
        self.assertNotIn("dynamic mri", loc)
        self.assertNotIn("ear-to-brain tonight", loc)
        self.assertNotIn("occulta silent", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("excise to dura", joined)
        self.assertIn("surgery table", joined)
        self.assertIn("antimicrobial", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tether_is_not_pilo(self):
        b = analyze("dog", "tethered cord, skipping gait")
        loc = (b["localization"] or "").lower()
        self.assertIn("dynamic mri", loc)
        self.assertNotIn("excise to dura", loc)
        self.assertNotIn("can seed meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_spinab_is_not_pilo(self):
        b = analyze("dog", "spina bifida, English Bulldog")
        loc = (b["localization"] or "").lower()
        self.assertIn("occulta silent", loc)
        self.assertNotIn("excise to dura", loc)
        self.assertNotIn("can seed meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oto_is_not_pilo(self):
        b = analyze(
            "dog",
            "otogenic meningitis, otitis interna, dull, febrile, send home",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("ear-to-brain tonight", loc)
        self.assertNotIn("excise to dura", loc)
        self.assertNotIn("can seed meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ridgeback_is_not_pilo(self):
        b = analyze("dog", "Rhodesian Ridgeback")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("excise to dura", loc)
        self.assertNotIn("dermoid sinus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sinus_is_not_pilo(self):
        b = analyze("dog", "nasal sinus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("excise to dura", loc)
        self.assertNotIn("dermoid sinus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_pilo_still_fires(self):
        b = analyze("cat", "pilonidal sinus")
        loc = (b["localization"] or "").lower()
        self.assertIn("excise to dura", loc)
        self.assertIn("can seed meningitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sma_is_looks_like_a_neuropathy_no_treatment(self):
        b = analyze("dog", "spinal muscular atrophy, Brittany Spaniel")
        loc = b["localization"].lower()
        self.assertIn("spinal muscular atrophy", loc)
        self.assertIn("looks like a neuropathy", loc)
        self.assertIn("no treatment", loc)
        self.assertNotIn("excise to dura", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertNotIn("remaining flaccid lmn", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("looks like a neuropathy", loc)
        self.assertIn("surgery table", joined)
        self.assertIn("flaccid puppy", joined)
        self.assertIn("apn-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_pilo_is_not_sma(self):
        b = analyze("dog", "dermoid sinus, Rhodesian Ridgeback")
        loc = (b["localization"] or "").lower()
        self.assertIn("excise to dura", loc)
        self.assertNotIn("looks like a neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_boxax_is_not_sma(self):
        b = analyze(
            "dog",
            "progressive axonopathy, Boxer, 4 months, patellar hyporeflexia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("can live comfortably", loc)
        self.assertNotIn("looks like a neuropathy", loc)
        self.assertNotIn("spinal muscular atrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_apn_is_not_sma(self):
        b = analyze("dog", "coonhound paralysis, raccoon bite last week")
        loc = (b["localization"] or "").lower()
        self.assertIn("apn", loc)
        self.assertNotIn("looks like a neuropathy", loc)
        self.assertNotIn("spinal muscular atrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_brittany_is_not_sma(self):
        b = analyze("dog", "Brittany Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("looks like a neuropathy", loc)
        self.assertNotIn("spinal muscular atrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_sma(self):
        b = analyze("cat", "spinal muscular atrophy, Brittany Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("looks like a neuropathy", loc)
        self.assertNotIn("spinal muscular atrophy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nad_is_not_sma(self):
        b = analyze("dog", "neuraxonal dystrophy, Rottweiler, VPS11")
        loc = (b["localization"] or "").lower()
        self.assertIn("proprioception stays", loc)
        self.assertNotIn("looks like a neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pdemy_is_2_to_4_months_rapidly_to_tetraplegia(self):
        b = analyze("dog", "demyelination of Miniature Poodles")
        loc = b["localization"].lower()
        self.assertIn("poodle demyelination", loc)
        self.assertIn("2–4 months", loc)
        self.assertIn("rapidly to tetraplegia", loc)
        self.assertNotIn("looks like a neuropathy", loc)
        self.assertNotIn("can live comfortably", loc)
        self.assertNotIn("paraplegia within a week", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("3-month poodle", joined)
        self.assertIn("sma-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_sma_is_not_pdemy(self):
        b = analyze("dog", "spinal muscular atrophy, Brittany Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertIn("looks like a neuropathy", loc)
        self.assertNotIn("poodle demyelination", loc)
        self.assertNotIn("rapidly to tetraplegia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_boxax_is_not_pdemy(self):
        b = analyze(
            "dog",
            "progressive axonopathy, Boxer, 4 months, patellar hyporeflexia",
        )
        loc = (b["localization"] or "").lower()
        self.assertIn("can live comfortably", loc)
        self.assertNotIn("poodle demyelination", loc)
        self.assertNotIn("rapidly to tetraplegia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_apn_is_not_pdemy(self):
        b = analyze("dog", "coonhound paralysis, raccoon bite last week")
        loc = (b["localization"] or "").lower()
        self.assertIn("apn", loc)
        self.assertNotIn("poodle demyelination", loc)
        self.assertNotIn("rapidly to tetraplegia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_afghan_is_not_pdemy(self):
        b = analyze("dog", "Afghan hound myelopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("paraplegia within a week", loc)
        self.assertNotIn("poodle demyelination", loc)
        self.assertNotIn("rapidly to tetraplegia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_poodle_is_not_pdemy(self):
        b = analyze("dog", "Miniature Poodle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("poodle demyelination", loc)
        self.assertNotIn("rapidly to tetraplegia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_pdemy(self):
        b = analyze("cat", "demyelination of Miniature Poodles")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("poodle demyelination", loc)
        self.assertNotIn("rapidly to tetraplegia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_alex_is_personality_changes_rosenthal_fibers(self):
        b = analyze("dog", "Alexander disease")
        loc = b["localization"].lower()
        self.assertIn("fibrinoid leukodystrophy", loc)
        self.assertIn("personality changes", loc)
        self.assertIn("rosenthal fibers", loc)
        self.assertNotIn("poodle demyelination", loc)
        self.assertNotIn("rapidly to tetraplegia", loc)
        self.assertNotIn("looks like a neuropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("behavior", joined)
        self.assertIn("pdem-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_pdemy_is_not_alex(self):
        b = analyze("dog", "demyelination of Miniature Poodles")
        loc = (b["localization"] or "").lower()
        self.assertIn("poodle demyelination", loc)
        self.assertNotIn("personality changes", loc)
        self.assertNotIn("rosenthal fibers", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sma_is_not_alex(self):
        b = analyze("dog", "spinal muscular atrophy, Brittany Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertIn("looks like a neuropathy", loc)
        self.assertNotIn("personality changes", loc)
        self.assertNotIn("rosenthal fibers", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_poodle_is_not_alex(self):
        b = analyze("dog", "Miniature Poodle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fibrinoid leukodystrophy", loc)
        self.assertNotIn("personality changes", loc)
        self.assertNotIn("rosenthal fibers", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_labrador_is_not_alex(self):
        b = analyze("dog", "Labrador Retriever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fibrinoid leukodystrophy", loc)
        self.assertNotIn("rosenthal fibers", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lem_is_not_alex(self):
        b = analyze("dog", "leukoencephalomyelopathy, Rottweiler")
        loc = (b["localization"] or "").lower()
        self.assertIn("delayed proprioception", loc)
        self.assertNotIn("personality changes", loc)
        self.assertNotIn("rosenthal fibers", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_alex(self):
        b = analyze("cat", "Alexander disease, fibrinoid leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fibrinoid leukodystrophy", loc)
        self.assertNotIn("personality changes", loc)
        self.assertNotIn("rosenthal fibers", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_globoid_is_ascending_or_cerebellar_dogs_and_cats(self):
        b = analyze("dog", "globoid cell leukodystrophy")
        loc = b["localization"].lower()
        self.assertIn("globoid cell", loc)
        self.assertIn("ascending or cerebellar", loc)
        self.assertIn("dogs and cats", loc)
        self.assertNotIn("personality changes", loc)
        self.assertNotIn("rosenthal fibers", loc)
        self.assertNotIn("poodle demyelination", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("cairn puppy", joined)
        self.assertIn("alexander-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_alex_is_not_globoid(self):
        b = analyze("dog", "Alexander disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("personality changes", loc)
        self.assertNotIn("ascending or cerebellar", loc)
        self.assertNotIn("globoid cell.", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pdemy_is_not_globoid(self):
        b = analyze("dog", "demyelination of Miniature Poodles")
        loc = (b["localization"] or "").lower()
        self.assertIn("poodle demyelination", loc)
        self.assertNotIn("ascending or cerebellar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cairn_is_not_globoid(self):
        b = analyze("dog", "Cairn Terrier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("globoid cell", loc)
        self.assertNotIn("ascending or cerebellar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_poodle_is_not_globoid(self):
        b = analyze("dog", "Miniature Poodle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("globoid cell", loc)
        self.assertNotIn("ascending or cerebellar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_globoid_heart_is_not_globoid(self):
        b = analyze("dog", "globoid heart, tamponade")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ascending or cerebellar", loc)
        self.assertNotIn("globoid cell", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_globoid_still_fires(self):
        b = analyze("cat", "globoid cell leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("globoid cell", loc)
        self.assertIn("ascending or cerebellar", loc)
        self.assertIn("dogs and cats", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ganglio_is_cerebellar_corneal_clouding(self):
        b = analyze("cat", "GM1 gangliosidosis")
        loc = b["localization"].lower()
        self.assertIn("gangliosidosis", loc)
        self.assertIn("cerebellar", loc)
        self.assertIn("corneal clouding", loc)
        self.assertNotIn("globoid cell", loc)
        self.assertNotIn("ascending or cerebellar", loc)
        self.assertNotIn("fpv wobble", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("siamese wobble", joined)
        self.assertIn("krabbe-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_globoid_is_not_ganglio(self):
        b = analyze("dog", "globoid cell leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("ascending or cerebellar", loc)
        self.assertNotIn("corneal clouding", loc)
        self.assertNotIn("gangliosidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_alex_is_not_ganglio(self):
        b = analyze("dog", "Alexander disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("personality changes", loc)
        self.assertNotIn("corneal clouding", loc)
        self.assertNotIn("gangliosidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_ganglio(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("corneal clouding", loc)
        self.assertNotIn("gangliosidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_siamese_is_not_ganglio(self):
        b = analyze("cat", "Siamese")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("gangliosidosis", loc)
        self.assertNotIn("corneal clouding", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_beagle_is_not_ganglio(self):
        b = analyze("dog", "Beagle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("gangliosidosis", loc)
        self.assertNotIn("corneal clouding", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_ganglio_still_fires(self):
        b = analyze("dog", "Sandhoff disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("gangliosidosis", loc)
        self.assertIn("corneal clouding", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_manno_is_cerebellar_retina_and_skeleton(self):
        b = analyze("cat", "alpha-mannosidosis")
        loc = b["localization"].lower()
        self.assertIn("alpha-mannosidosis", loc)
        self.assertIn("cerebellar", loc)
        self.assertIn("retina and skeleton", loc)
        self.assertNotIn("corneal clouding", loc)
        self.assertNotIn("gangliosidosis", loc)
        self.assertNotIn("fpv wobble", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("persian wobble", joined)
        self.assertIn("ganglio-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_ganglio_is_not_manno(self):
        b = analyze("cat", "GM1 gangliosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("corneal clouding", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertNotIn("alpha-mannosidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_persian_is_not_manno(self):
        b = analyze("cat", "Persian")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alpha-mannosidosis", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_manno(self):
        b = analyze("dog", "alpha-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alpha-mannosidosis", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_beta_dog_is_not_manno(self):
        b = analyze("dog", "beta-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alpha-mannosidosis", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_manno(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertNotIn("alpha-mannosidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_globoid_is_not_manno(self):
        b = analyze("cat", "globoid cell leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("ascending or cerebellar", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cln_is_behavior_and_central_blindness_late_onset(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = b["localization"].lower()
        self.assertIn("ceroid lipofuscinosis", loc)
        self.assertIn("behavior and central blindness", loc)
        self.assertIn("late-onset", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertNotIn("alpha-mannosidosis", loc)
        self.assertNotIn("gangliosidosis", loc)
        self.assertNotIn("do not call it sards without an erg", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("12–24 month clock", joined)
        self.assertIn("home as sards", joined)
        self.assertIn("manno-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_manno_is_not_cln(self):
        b = analyze("cat", "alpha-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("alpha-mannosidosis", loc)
        self.assertNotIn("ceroid lipofuscinosis", loc)
        self.assertNotIn("behavior and central blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ganglio_is_not_cln(self):
        b = analyze("cat", "GM1 gangliosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("gangliosidosis", loc)
        self.assertNotIn("ceroid lipofuscinosis", loc)
        self.assertNotIn("behavior and central blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sards_is_not_cln(self):
        b = analyze("dog", "SARDS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ceroid lipofuscinosis", loc)
        self.assertNotIn("behavior and central blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_setter_is_not_cln(self):
        b = analyze("dog", "English Setter")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ceroid lipofuscinosis", loc)
        self.assertNotIn("behavior and central blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cocker_is_not_cln(self):
        b = analyze("dog", "Cocker Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ceroid lipofuscinosis", loc)
        self.assertNotIn("behavior and central blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_cln_still_fires(self):
        b = analyze("cat", "Batten disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("ceroid lipofuscinosis", loc)
        self.assertIn("behavior and central blindness", loc)
        self.assertIn("late-onset", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mps_is_flattening_of_the_face_bone_dysplasia(self):
        b = analyze("cat", "mucopolysaccharidosis")
        loc = b["localization"].lower()
        self.assertIn("mucopolysaccharidosis", loc)
        self.assertIn("flattening of the face", loc)
        self.assertIn("bone dysplasia", loc)
        self.assertNotIn("behavior and central blindness", loc)
        self.assertNotIn("ceroid lipofuscinosis", loc)
        self.assertNotIn("gangliosidosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("9-month clock", joined)
        self.assertIn("flattened face home as fpv", joined)
        self.assertIn("ganglio-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cln_is_not_mps(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("ceroid lipofuscinosis", loc)
        self.assertNotIn("flattening of the face", loc)
        self.assertNotIn("bone dysplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ganglio_is_not_mps(self):
        b = analyze("cat", "GM1 gangliosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("gangliosidosis", loc)
        self.assertNotIn("flattening of the face", loc)
        self.assertNotIn("mucopolysaccharidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_manno_is_not_mps(self):
        b = analyze("cat", "alpha-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("alpha-mannosidosis", loc)
        self.assertNotIn("flattening of the face", loc)
        self.assertNotIn("mucopolysaccharidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_plott_is_not_mps(self):
        b = analyze("dog", "Plott Hound")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("mucopolysaccharidosis", loc)
        self.assertNotIn("flattening of the face", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_mps_acronym_is_not_mps(self):
        b = analyze("dog", "mps")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("mucopolysaccharidosis", loc)
        self.assertNotIn("flattening of the face", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_mps_still_fires(self):
        b = analyze("dog", "MPS VI")
        loc = (b["localization"] or "").lower()
        self.assertIn("mucopolysaccharidosis", loc)
        self.assertIn("flattening of the face", loc)
        self.assertIn("bone dysplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_glyco_is_weakness_and_exercise_intolerance(self):
        b = analyze("dog", "glycogenosis")
        loc = b["localization"].lower()
        self.assertIn("glycogenosis", loc)
        self.assertIn("weakness and exercise intolerance", loc)
        self.assertNotIn("flattening of the face", loc)
        self.assertNotIn("mucopolysaccharidosis", loc)
        self.assertNotIn("looks like a neuropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("weak puppy home as tired", joined)
        self.assertIn("mps-only", joined)
        self.assertIn("sma-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_mps_is_not_glyco(self):
        b = analyze("cat", "mucopolysaccharidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("flattening of the face", loc)
        self.assertNotIn("glycogenosis", loc)
        self.assertNotIn("weakness and exercise intolerance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gsd_is_not_glyco(self):
        b = analyze("dog", "German Shepherd")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("glycogenosis", loc)
        self.assertNotIn("weakness and exercise intolerance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_springer_is_not_glyco(self):
        b = analyze("dog", "English Springer Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("glycogenosis", loc)
        self.assertNotIn("weakness and exercise intolerance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_forest_is_not_glyco(self):
        b = analyze("cat", "Norwegian Forest")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("glycogenosis", loc)
        self.assertNotIn("weakness and exercise intolerance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_glycogen_is_not_glyco(self):
        b = analyze("dog", "glycogen")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("glycogenosis", loc)
        self.assertNotIn("weakness and exercise intolerance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_glyco_still_fires(self):
        b = analyze("cat", "glycogen storage disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("glycogenosis", loc)
        self.assertIn("weakness and exercise intolerance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ml2_is_facial_dysmorphia_dull_from_birth(self):
        b = analyze("cat", "mucolipidosis II")
        loc = b["localization"].lower()
        self.assertIn("mucolipidosis ii", loc)
        self.assertIn("facial dysmorphia", loc)
        self.assertIn("dull from birth", loc)
        self.assertNotIn("flattening of the face", loc)
        self.assertNotIn("glycogenosis", loc)
        self.assertNotIn("fpv wobble", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("4-month clock", joined)
        self.assertIn("dull kitten home as fpv", joined)
        self.assertIn("mps-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_mps_is_not_ml2(self):
        b = analyze("cat", "mucopolysaccharidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("flattening of the face", loc)
        self.assertNotIn("facial dysmorphia", loc)
        self.assertNotIn("mucolipidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_glyco_is_not_ml2(self):
        b = analyze("cat", "glycogenosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("glycogenosis", loc)
        self.assertNotIn("facial dysmorphia", loc)
        self.assertNotIn("mucolipidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dsh_is_not_ml2(self):
        b = analyze("cat", "DSH")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("mucolipidosis", loc)
        self.assertNotIn("facial dysmorphia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_ml2(self):
        b = analyze("dog", "mucolipidosis II")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("mucolipidosis", loc)
        self.assertNotIn("facial dysmorphia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_ml2(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("facial dysmorphia", loc)
        self.assertNotIn("mucolipidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_ml2_still_fires(self):
        b = analyze("cat", "mucolipidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("mucolipidosis ii", loc)
        self.assertIn("facial dysmorphia", loc)
        self.assertIn("dull from birth", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lafora_is_myoclonic_seizures_late_in_life(self):
        b = analyze("dog", "Lafora disease")
        loc = b["localization"].lower()
        self.assertIn("lafora", loc)
        self.assertIn("myoclonic seizures", loc)
        self.assertIn("late in life", loc)
        self.assertNotIn("weakness and exercise intolerance", loc)
        self.assertNotIn("glycogenosis", loc)
        self.assertNotIn("facial dysmorphia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("seizure table", joined)
        self.assertIn("late myoclonus home as geriatric", joined)
        self.assertIn("glyco-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_glyco_is_not_lafora(self):
        b = analyze("dog", "glycogenosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("glycogenosis", loc)
        self.assertNotIn("lafora", loc)
        self.assertNotIn("myoclonic seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dachshund_is_not_lafora(self):
        b = analyze("dog", "miniature wirehaired Dachshund")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lafora", loc)
        self.assertNotIn("myoclonic seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_beagle_is_not_lafora(self):
        b = analyze("dog", "Beagle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lafora", loc)
        self.assertNotIn("myoclonic seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_poodle_is_not_lafora(self):
        b = analyze("dog", "Poodle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lafora", loc)
        self.assertNotIn("myoclonic seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_chihuahua_is_not_lafora(self):
        b = analyze("dog", "Chihuahua")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lafora", loc)
        self.assertNotIn("myoclonic seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_lafora(self):
        b = analyze("cat", "Lafora disease")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lafora", loc)
        self.assertNotIn("myoclonic seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_seizure_is_not_lafora(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lafora", loc)
        self.assertNotIn("late in life", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_npc_is_cerebellar_hepatosplenomegaly(self):
        b = analyze("cat", "Niemann-Pick")
        loc = b["localization"].lower()
        self.assertIn("niemann-pick", loc)
        self.assertIn("cerebellar", loc)
        self.assertIn("hepatosplenomegaly", loc)
        self.assertNotIn("corneal clouding", loc)
        self.assertNotIn("gangliosidosis", loc)
        self.assertNotIn("fpv wobble", loc)
        self.assertNotIn("lafora", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("cyclodextrin", joined)
        self.assertIn("cerebellar kitten home as fpv", joined)
        self.assertIn("ganglio-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_ganglio_is_not_npc(self):
        b = analyze("cat", "GM1 gangliosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("gangliosidosis", loc)
        self.assertNotIn("niemann-pick", loc)
        self.assertNotIn("hepatosplenomegaly", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_npc(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("niemann-pick", loc)
        self.assertNotIn("hepatosplenomegaly", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lafora_is_not_npc(self):
        b = analyze("dog", "Lafora disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("lafora", loc)
        self.assertNotIn("niemann-pick", loc)
        self.assertNotIn("hepatosplenomegaly", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cat_is_not_npc(self):
        b = analyze("cat", "lethargy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("niemann-pick", loc)
        self.assertNotIn("hepatosplenomegaly", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_npc(self):
        b = analyze("dog", "Niemann-Pick")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("niemann-pick", loc)
        self.assertNotIn("hepatosplenomegaly", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_npc_still_fires(self):
        b = analyze("cat", "Niemann Pick")
        loc = (b["localization"] or "").lower()
        self.assertIn("niemann-pick", loc)
        self.assertIn("hepatosplenomegaly", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gaucher_is_cerebellar_hyperactivity(self):
        b = analyze("dog", "glucocerebrosidosis")
        loc = b["localization"].lower()
        self.assertIn("glucocerebrosidosis", loc)
        self.assertIn("cerebellar", loc)
        self.assertIn("hyperactivity", loc)
        self.assertNotIn("hepatosplenomegaly", loc)
        self.assertNotIn("niemann-pick", loc)
        self.assertNotIn("gangliosidosis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("4–6 month clock", joined)
        self.assertIn("silky wobble home as a disc", joined)
        self.assertIn("ganglio-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_npc_is_not_gaucher(self):
        b = analyze("cat", "Niemann-Pick")
        loc = (b["localization"] or "").lower()
        self.assertIn("hepatosplenomegaly", loc)
        self.assertNotIn("glucocerebrosidosis", loc)
        self.assertNotIn("hyperactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ganglio_is_not_gaucher(self):
        b = analyze("dog", "GM1 gangliosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("gangliosidosis", loc)
        self.assertNotIn("glucocerebrosidosis", loc)
        self.assertNotIn("hyperactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_silky_is_not_gaucher(self):
        b = analyze("dog", "Australian Silky Terrier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("glucocerebrosidosis", loc)
        self.assertNotIn("hyperactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_terrier_is_not_gaucher(self):
        b = analyze("dog", "terrier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("glucocerebrosidosis", loc)
        self.assertNotIn("hyperactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_gaucher(self):
        b = analyze("cat", "Gaucher disease")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("glucocerebrosidosis", loc)
        self.assertNotIn("hyperactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_gaucher_still_fires(self):
        b = analyze("dog", "Gaucher disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("glucocerebrosidosis", loc)
        self.assertIn("hyperactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fuco_is_personality_change_dysphonia(self):
        b = analyze("dog", "fucosidosis")
        loc = b["localization"].lower()
        self.assertIn("fucosidosis", loc)
        self.assertIn("personality change", loc)
        self.assertIn("dysphonia", loc)
        self.assertNotIn("hyperactivity", loc)
        self.assertNotIn("glucocerebrosidosis", loc)
        self.assertNotIn("rosenthal fibers", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("bmt", joined)
        self.assertIn("6-month or 24-month clock", joined)
        self.assertIn("springer home as behavior", joined)
        self.assertIn("gaucher-only", joined)
        self.assertIn("alexander-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gaucher_is_not_fuco(self):
        b = analyze("dog", "glucocerebrosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("hyperactivity", loc)
        self.assertNotIn("fucosidosis", loc)
        self.assertNotIn("dysphonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_alex_is_not_fuco(self):
        b = analyze("dog", "Alexander disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("personality changes", loc)
        self.assertNotIn("fucosidosis", loc)
        self.assertNotIn("dysphonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_springer_is_not_fuco(self):
        b = analyze("dog", "English Springer Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fucosidosis", loc)
        self.assertNotIn("dysphonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_fuco(self):
        b = analyze("cat", "fucosidosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fucosidosis", loc)
        self.assertNotIn("dysphonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_seizure_is_not_fuco(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fucosidosis", loc)
        self.assertNotIn("dysphonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_fuco_still_fires(self):
        b = analyze("dog", "fucosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("fucosidosis", loc)
        self.assertIn("dysphonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bman_is_central_and_peripheral_neuropathy(self):
        b = analyze("dog", "beta-mannosidosis")
        loc = b["localization"].lower()
        self.assertIn("beta-mannosidosis", loc)
        self.assertIn("central and peripheral neuropathy", loc)
        self.assertNotIn("alpha-mannosidosis", loc)
        self.assertNotIn("retina and skeleton", loc)
        self.assertNotIn("fucosidosis", loc)
        self.assertNotIn("dysphonia", loc)
        self.assertNotIn("spinal muscular", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("manba", joined)
        self.assertIn("neuropathy home as apn", joined)
        self.assertIn("manno-only", joined)
        self.assertIn("sma-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_manno_is_not_bman(self):
        b = analyze("cat", "alpha-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("alpha-mannosidosis", loc)
        self.assertNotIn("beta-mannosidosis", loc)
        self.assertNotIn("central and peripheral neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fuco_is_not_bman(self):
        b = analyze("dog", "fucosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("fucosidosis", loc)
        self.assertNotIn("beta-mannosidosis", loc)
        self.assertNotIn("central and peripheral neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_bare_mannosidosis_is_not_bman(self):
        b = analyze("dog", "mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("beta-mannosidosis", loc)
        self.assertNotIn("central and peripheral neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_bman(self):
        b = analyze("cat", "beta-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("beta-mannosidosis", loc)
        self.assertNotIn("central and peripheral neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_neuropathy_is_not_bman(self):
        b = analyze("dog", "peripheral neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("beta-mannosidosis", loc)
        self.assertNotIn("central and peripheral neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_bman_still_fires(self):
        b = analyze("dog", "beta mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("beta-mannosidosis", loc)
        self.assertIn("central and peripheral neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmsd_is_cerebellar_and_brainstem(self):
        b = analyze("dog", "canine multiple system degeneration")
        loc = b["localization"].lower()
        self.assertIn("canine multiple system degeneration", loc)
        self.assertIn("cerebellar and brainstem", loc)
        self.assertNotIn("central and peripheral neuropathy", loc)
        self.assertNotIn("beta-mannosidosis", loc)
        self.assertNotIn("fpv wobble", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("4-month or 12–18 month clock", joined)
        self.assertIn("kerry wobble home as ch", joined)
        self.assertIn("manno-only", joined)
        self.assertIn("bman-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_kerry_is_not_cmsd(self):
        b = analyze("dog", "Kerry Blue Terrier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine multiple system degeneration", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_crested_is_not_cmsd(self):
        b = analyze("dog", "Chinese Crested")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine multiple system degeneration", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_cmsd(self):
        b = analyze("cat", "canine multiple system degeneration")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine multiple system degeneration", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bman_is_not_cmsd(self):
        b = analyze("dog", "beta-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("central and peripheral neuropathy", loc)
        self.assertNotIn("canine multiple system degeneration", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_manno_is_not_cmsd(self):
        b = analyze("cat", "alpha-mannosidosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("alpha-mannosidosis", loc)
        self.assertNotIn("canine multiple system degeneration", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_cmsd(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("canine multiple system degeneration", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_cmsd_still_fires(self):
        b = analyze("dog", "multiple system degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine multiple system degeneration", loc)
        self.assertIn("cerebellar and brainstem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chrom_is_cerebellar_cataplectic_collapse(self):
        b = analyze("dog", "chromatolytic neuronal degeneration")
        loc = b["localization"].lower()
        self.assertIn("chromatolytic", loc)
        self.assertIn("cataplectic collapse", loc)
        self.assertNotIn("canine multiple system degeneration", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertNotIn("fpv wobble", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("euthanasia", joined)
        self.assertIn("cairn wobble home as ch", joined)
        self.assertIn("cmsd-only", joined)
        self.assertIn("sma-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cairn_is_not_chrom(self):
        b = analyze("dog", "Cairn Terrier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("chromatolytic", loc)
        self.assertNotIn("cataplectic collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_chrom(self):
        b = analyze("cat", "chromatolytic neuronal degeneration")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("chromatolytic", loc)
        self.assertNotIn("cataplectic collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmsd_is_not_chrom(self):
        b = analyze("dog", "canine multiple system degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("cerebellar and brainstem", loc)
        self.assertNotIn("chromatolytic", loc)
        self.assertNotIn("cataplectic collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_chrom(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("chromatolytic", loc)
        self.assertNotIn("cataplectic collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sma_is_not_chrom(self):
        b = analyze("dog", "spinal muscular atrophy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("chromatolytic", loc)
        self.assertNotIn("cataplectic collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_chrom_still_fires(self):
        b = analyze("dog", "multisystemic chromatolytic")
        loc = (b["localization"] or "").lower()
        self.assertIn("chromatolytic", loc)
        self.assertIn("cataplectic collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_msnd_is_abnormal_behavior_cerebellar(self):
        b = analyze("dog", "multisystemic neuronal degeneration")
        loc = b["localization"].lower()
        self.assertIn("multisystemic neuronal degeneration", loc)
        self.assertIn("abnormal behavior", loc)
        self.assertNotIn("chromatolytic", loc)
        self.assertNotIn("cataplectic collapse", loc)
        self.assertNotIn("cerebellar and brainstem", loc)
        self.assertNotIn("central blindness", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("euthanasia", joined)
        self.assertIn("cocker wobble home as ncl", joined)
        self.assertIn("chrom-only", joined)
        self.assertIn("cmsd-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cocker_is_not_msnd(self):
        b = analyze("dog", "Cocker Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("multisystemic neuronal degeneration", loc)
        self.assertNotIn("abnormal behavior", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_msnd(self):
        b = analyze("cat", "multisystemic neuronal degeneration")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("multisystemic neuronal degeneration", loc)
        self.assertNotIn("abnormal behavior", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chrom_is_not_msnd(self):
        b = analyze("dog", "chromatolytic neuronal degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("cataplectic collapse", loc)
        self.assertNotIn("multisystemic neuronal degeneration", loc)
        self.assertNotIn("abnormal behavior", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmsd_is_not_msnd(self):
        b = analyze("dog", "canine multiple system degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("cerebellar and brainstem", loc)
        self.assertNotIn("multisystemic neuronal degeneration", loc)
        self.assertNotIn("abnormal behavior", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ncl_is_not_msnd(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("behavior and central blindness", loc)
        self.assertNotIn("multisystemic neuronal degeneration", loc)
        self.assertNotIn("abnormal behavior", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_msnd_still_fires(self):
        b = analyze("dog", "Multisystemic Neuronal Degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("multisystemic neuronal degeneration", loc)
        self.assertIn("abnormal behavior", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mfe_is_blindness_cerebellar(self):
        b = analyze("dog", "familial cerebellar ataxia")
        loc = b["localization"].lower()
        self.assertIn("familial cerebellar ataxia", loc)
        self.assertIn("blindness", loc)
        self.assertNotIn("abnormal behavior", loc)
        self.assertNotIn("multisystemic neuronal degeneration", loc)
        self.assertNotIn("fpv wobble", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("euthanasia", joined)
        self.assertIn("bullmastiff home as hydro-only", joined)
        self.assertIn("msnd-only", joined)
        self.assertIn("ch-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_bullmastiff_is_not_mfe(self):
        b = analyze("dog", "Bullmastiff")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("familial cerebellar ataxia", loc)
        self.assertNotIn("mitochondrial fission", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hydrocephalus_is_not_mfe(self):
        b = analyze("dog", "hydrocephalus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("familial cerebellar ataxia", loc)
        self.assertNotIn("mitochondrial fission", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_mfe(self):
        b = analyze("cat", "familial cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("familial cerebellar ataxia", loc)
        self.assertNotIn("mitochondrial fission", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_msnd_is_not_mfe(self):
        b = analyze("dog", "multisystemic neuronal degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("abnormal behavior", loc)
        self.assertNotIn("familial cerebellar ataxia", loc)
        self.assertNotIn("mitochondrial fission", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chrom_is_not_mfe(self):
        b = analyze("dog", "chromatolytic neuronal degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("cataplectic collapse", loc)
        self.assertNotIn("familial cerebellar ataxia", loc)
        self.assertNotIn("mitochondrial fission", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_mfe(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("familial cerebellar ataxia", loc)
        self.assertNotIn("mitochondrial fission", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_mfe_still_fires(self):
        b = analyze("dog", "mitochondrial fission encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("familial cerebellar ataxia", loc)
        self.assertIn("blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dalv_is_visual_deficits_white_matter_cavitation(self):
        b = analyze("dog", "Dalmatian leukodystrophy")
        loc = b["localization"].lower()
        self.assertIn("dalmatian leukodystrophy", loc)
        self.assertIn("white-matter cavitation", loc)
        self.assertNotIn("familial cerebellar ataxia", loc)
        self.assertNotIn("abnormal behavior", loc)
        self.assertNotIn("central blindness", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("3–6 month clock", joined)
        self.assertIn("euthanasia", joined)
        self.assertIn("dalmatian home as hydro-only", joined)
        self.assertIn("mfe-only", joined)
        self.assertIn("ncl-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dalmatian_is_not_dalv(self):
        b = analyze("dog", "Dalmatian")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dalmatian leukodystrophy", loc)
        self.assertNotIn("white-matter cavitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_dalv(self):
        b = analyze("cat", "Dalmatian leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dalmatian leukodystrophy", loc)
        self.assertNotIn("white-matter cavitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mfe_is_not_dalv(self):
        b = analyze("dog", "familial cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertIn("blindness", loc)
        self.assertNotIn("dalmatian leukodystrophy", loc)
        self.assertNotIn("white-matter cavitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydro_is_not_dalv(self):
        b = analyze("dog", "hydrocephalus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dalmatian leukodystrophy", loc)
        self.assertNotIn("white-matter cavitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ncl_is_not_dalv(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("behavior and central blindness", loc)
        self.assertNotIn("dalmatian leukodystrophy", loc)
        self.assertNotIn("white-matter cavitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_dalv_still_fires(self):
        b = analyze("dog", "cavitating leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("dalmatian leukodystrophy", loc)
        self.assertIn("white-matter cavitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_saxon_is_tremors_progressive(self):
        b = analyze("dog", "central axonopathy")
        loc = b["localization"].lower()
        self.assertIn("central axonopathy", loc)
        self.assertIn("tremors", loc)
        self.assertNotIn("white-matter cavitation", loc)
        self.assertNotIn("dalmatian leukodystrophy", loc)
        self.assertNotIn("personality changes", loc)
        self.assertNotIn("proprioception stays", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("10–12 week clock", joined)
        self.assertIn("scottish terrier home as nad-only", joined)
        self.assertIn("dalv-only", joined)
        self.assertIn("alexander-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_scottish_terrier_is_not_saxon(self):
        b = analyze("dog", "Scottish Terrier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("central axonopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_saxon(self):
        b = analyze("cat", "central axonopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("central axonopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dalv_is_not_saxon(self):
        b = analyze("dog", "Dalmatian leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("white-matter cavitation", loc)
        self.assertNotIn("central axonopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nad_is_not_saxon(self):
        b = analyze("dog", "neuraxonal dystrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("neuraxonal dystrophy", loc)
        self.assertNotIn("central axonopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_alexander_is_not_saxon(self):
        b = analyze("dog", "Alexander disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("personality changes", loc)
        self.assertNotIn("central axonopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_saxon_still_fires(self):
        b = analyze("dog", "Scottish Terrier axonopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("central axonopathy", loc)
        self.assertIn("tremors", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_spong_is_ataxia_head_tremor(self):
        b = analyze("dog", "spongiform degeneration")
        loc = b["localization"].lower()
        self.assertIn("spongiform degeneration", loc)
        self.assertIn("head tremor", loc)
        self.assertNotIn("central axonopathy", loc)
        self.assertNotIn("white shaker", loc)
        self.assertNotIn("fpv wobble", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("young wobble home as ch", joined)
        self.assertIn("saxon-only", joined)
        self.assertIn("shaker-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_spong_fires(self):
        b = analyze("cat", "spongy degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("spongiform degeneration", loc)
        self.assertIn("head tremor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_labrador_is_not_spong(self):
        b = analyze("dog", "Labrador")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("spongiform degeneration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sheltie_is_not_spong(self):
        b = analyze("dog", "Shetland Sheepdog")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("spongiform degeneration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_saxon_is_not_spong(self):
        b = analyze("dog", "central axonopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("tremors", loc)
        self.assertNotIn("spongiform degeneration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_shaker_is_not_spong(self):
        b = analyze("dog", "white shaker")
        loc = (b["localization"] or "").lower()
        self.assertIn("white shaker", loc)
        self.assertNotIn("spongiform degeneration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_spong(self):
        b = analyze("cat", "cerebellar hypoplasia, FPV wobble")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble", loc)
        self.assertNotIn("spongiform degeneration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hqam_is_amblyopia_swimmers(self):
        b = analyze("dog", "hereditary quadriplegia")
        loc = b["localization"].lower()
        self.assertIn("hereditary quadriplegia", loc)
        self.assertIn("amblyopia", loc)
        self.assertNotIn("spongiform degeneration", loc)
        self.assertNotIn("central blindness", loc)
        self.assertNotIn("familial cerebellar ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("euthanasia", joined)
        self.assertIn("116 table", joined)
        self.assertIn("setter home as ncl", joined)
        self.assertIn("spong-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_setter_is_not_hqam(self):
        b = analyze("dog", "Irish Setter")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hereditary quadriplegia", loc)
        self.assertNotIn("amblyopia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_hqam(self):
        b = analyze("cat", "hereditary quadriplegia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hereditary quadriplegia", loc)
        self.assertNotIn("amblyopia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_spong_is_not_hqam(self):
        b = analyze("dog", "spongiform degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("head tremor", loc)
        self.assertNotIn("hereditary quadriplegia", loc)
        self.assertNotIn("amblyopia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ncl_is_not_hqam(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("behavior and central blindness", loc)
        self.assertNotIn("hereditary quadriplegia", loc)
        self.assertNotIn("amblyopia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mfe_is_not_hqam(self):
        b = analyze("dog", "familial cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertIn("blindness", loc)
        self.assertNotIn("hereditary quadriplegia", loc)
        self.assertNotIn("amblyopia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_hqam_still_fires(self):
        b = analyze("dog", "quadriplegia and amblyopia")
        loc = (b["localization"] or "").lower()
        self.assertIn("hereditary quadriplegia", loc)
        self.assertIn("amblyopia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ahe_is_acute_ataxia_blindness(self):
        b = analyze("dog", "Alaskan Husky encephalopathy")
        loc = b["localization"].lower()
        self.assertIn("alaskan husky encephalopathy", loc)
        self.assertIn("acute ataxia", loc)
        self.assertNotIn("hereditary quadriplegia", loc)
        self.assertNotIn("amblyopia", loc)
        self.assertNotIn("central blindness", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("7-month or 2.5-year clock", joined)
        self.assertIn("thiamine", joined)
        self.assertIn("116 table", joined)
        self.assertIn("husky home as ncl", joined)
        self.assertIn("hqam-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_husky_is_not_ahe(self):
        b = analyze("dog", "Alaskan Husky")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alaskan husky encephalopathy", loc)
        self.assertNotIn("leigh-like", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_ahe(self):
        b = analyze("cat", "Alaskan Husky encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alaskan husky encephalopathy", loc)
        self.assertNotIn("leigh-like", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hqam_is_not_ahe(self):
        b = analyze("dog", "hereditary quadriplegia")
        loc = (b["localization"] or "").lower()
        self.assertIn("amblyopia", loc)
        self.assertNotIn("alaskan husky encephalopathy", loc)
        self.assertNotIn("leigh-like", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ncl_is_not_ahe(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("behavior and central blindness", loc)
        self.assertNotIn("alaskan husky encephalopathy", loc)
        self.assertNotIn("leigh-like", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mfe_is_not_ahe(self):
        b = analyze("dog", "familial cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertIn("familial cerebellar ataxia", loc)
        self.assertNotIn("alaskan husky encephalopathy", loc)
        self.assertNotIn("leigh-like", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_ahe_still_fires(self):
        b = analyze("dog", "Leigh-like syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("alaskan husky encephalopathy", loc)
        self.assertIn("acute ataxia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_deen_is_rem_sleep_anxiety(self):
        b = analyze("dog", "degenerative encephalopathy")
        loc = b["localization"].lower()
        self.assertIn("degenerative encephalopathy", loc)
        self.assertIn("rem sleep", loc)
        self.assertIn("anxiety", loc)
        self.assertNotIn("alaskan husky encephalopathy", loc)
        self.assertNotIn("leigh-like", loc)
        self.assertNotIn("acute ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("2-month or 5-year clock", joined)
        self.assertIn("aed table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("toller home as ahe", joined)
        self.assertIn("ahe-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_toller_is_not_deen(self):
        b = analyze("dog", "Nova Scotia Duck Toller")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("degenerative encephalopathy", loc)
        self.assertNotIn("rem sleep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_deen(self):
        b = analyze("cat", "degenerative encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("degenerative encephalopathy", loc)
        self.assertNotIn("rem sleep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ahe_is_not_deen(self):
        b = analyze("dog", "Alaskan Husky encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("acute ataxia", loc)
        self.assertNotIn("degenerative encephalopathy", loc)
        self.assertNotIn("rem sleep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hqam_is_not_deen(self):
        b = analyze("dog", "hereditary quadriplegia")
        loc = (b["localization"] or "").lower()
        self.assertIn("amblyopia", loc)
        self.assertNotIn("degenerative encephalopathy", loc)
        self.assertNotIn("rem sleep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ncl_is_not_deen(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("behavior and central blindness", loc)
        self.assertNotIn("degenerative encephalopathy", loc)
        self.assertNotIn("rem sleep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_deen_still_fires(self):
        b = analyze("dog", "Toller encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("degenerative encephalopathy", loc)
        self.assertIn("rem sleep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_l2hga_is_aggression_hyperactivity(self):
        b = analyze("dog", "L-2-hydroxyglutaric aciduria")
        loc = b["localization"].lower()
        self.assertIn("l-2-hydroxyglutaric", loc)
        self.assertIn("aggression", loc)
        self.assertIn("hyperactivity", loc)
        self.assertNotIn("degenerative encephalopathy", loc)
        self.assertNotIn("rem sleep", loc)
        self.assertNotIn("alaskan husky encephalopathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("8-month clock", joined)
        self.assertIn("l2hgdh", joined)
        self.assertIn("116 table", joined)
        self.assertIn("yorkie home as ahe", joined)
        self.assertIn("deen-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_yorkie_is_not_l2hga(self):
        b = analyze("dog", "Yorkshire Terrier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("l-2-hydroxyglutaric", loc)
        self.assertNotIn("hydroxyglutaric aciduria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_l2hga(self):
        b = analyze("cat", "L-2-hydroxyglutaric aciduria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("l-2-hydroxyglutaric", loc)
        self.assertNotIn("hydroxyglutaric aciduria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ahe_is_not_l2hga(self):
        b = analyze("dog", "Alaskan Husky encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("acute ataxia", loc)
        self.assertNotIn("l-2-hydroxyglutaric", loc)
        self.assertNotIn("hydroxyglutaric aciduria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_deen_is_not_l2hga(self):
        b = analyze("dog", "degenerative encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("rem sleep", loc)
        self.assertNotIn("l-2-hydroxyglutaric", loc)
        self.assertNotIn("hydroxyglutaric aciduria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ncl_is_not_l2hga(self):
        b = analyze("dog", "neuronal ceroid lipofuscinosis")
        loc = (b["localization"] or "").lower()
        self.assertIn("behavior and central blindness", loc)
        self.assertNotIn("l-2-hydroxyglutaric", loc)
        self.assertNotIn("hydroxyglutaric aciduria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_l2hga_still_fires(self):
        b = analyze("dog", "hydroxyglutaric aciduria")
        loc = (b["localization"] or "").lower()
        self.assertIn("l-2-hydroxyglutaric", loc)
        self.assertIn("aggression", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nepo_is_stunted_weak_from_birth(self):
        b = analyze("dog", "neonatal encephalopathy")
        loc = b["localization"].lower()
        self.assertIn("neonatal encephalopathy", loc)
        self.assertIn("stunted", loc)
        self.assertIn("weak from birth", loc)
        self.assertNotIn("l-2-hydroxyglutaric", loc)
        self.assertNotIn("pug encephalitis", loc)
        self.assertNotIn("dome-head", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("4–5 week clock", joined)
        self.assertIn("atf2", joined)
        self.assertIn("116 table", joined)
        self.assertIn("poodle home as ie", joined)
        self.assertIn("l2hga-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_poodle_is_not_nepo(self):
        b = analyze("dog", "Standard Poodle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("stunted", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_nepo(self):
        b = analyze("cat", "neonatal encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("stunted", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_l2hga_is_not_nepo(self):
        b = analyze("dog", "L-2-hydroxyglutaric aciduria")
        loc = (b["localization"] or "").lower()
        self.assertIn("aggression", loc)
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("stunted", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nme_is_not_nepo(self):
        b = analyze("dog", "necrotizing meningoencephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("pug encephalitis", loc)
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("stunted", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydro_is_not_nepo(self):
        b = analyze("dog", "hydrocephalus")
        loc = (b["localization"] or "").lower()
        self.assertIn("dome-head", loc)
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("stunted", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ie_is_not_nepo(self):
        b = analyze("dog", "idiopathic epilepsy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("stunted", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_nepo_still_fires(self):
        b = analyze("dog", "Standard Poodle encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("neonatal encephalopathy", loc)
        self.assertIn("stunted", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_liss_is_mild_behavior_smooth_gyri(self):
        b = analyze("dog", "lissencephaly")
        loc = b["localization"].lower()
        self.assertIn("lissencephaly", loc)
        self.assertIn("mild behavior", loc)
        self.assertIn("smooth gyri", loc)
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("stunted", loc)
        self.assertNotIn("dome-head", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("hydro table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("lhasa home as ie", joined)
        self.assertIn("nepo-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_lhasa_is_not_liss(self):
        b = analyze("dog", "Lhasa Apso")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lissencephaly", loc)
        self.assertNotIn("smooth gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nepo_is_not_liss(self):
        b = analyze("dog", "neonatal encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("stunted", loc)
        self.assertNotIn("lissencephaly", loc)
        self.assertNotIn("smooth gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydro_is_not_liss(self):
        b = analyze("dog", "hydrocephalus")
        loc = (b["localization"] or "").lower()
        self.assertIn("dome-head", loc)
        self.assertNotIn("lissencephaly", loc)
        self.assertNotIn("smooth gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nme_is_not_liss(self):
        b = analyze("dog", "necrotizing meningoencephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("pug encephalitis", loc)
        self.assertNotIn("lissencephaly", loc)
        self.assertNotIn("smooth gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_liss_still_fires(self):
        b = analyze("dog", "lissencephalic")
        loc = (b["localization"] or "").lower()
        self.assertIn("lissencephaly", loc)
        self.assertIn("smooth gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_liss_still_fires(self):
        b = analyze("cat", "lissencephaly")
        loc = (b["localization"] or "").lower()
        self.assertIn("lissencephaly", loc)
        self.assertIn("mild behavior", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pend_is_visual_pathway_no_clinical_importance(self):
        b = analyze("cat", "pendular nystagmus")
        loc = b["localization"].lower()
        self.assertIn("pendular nystagmus", loc)
        self.assertIn("visual pathway", loc)
        self.assertIn("no clinical importance", loc)
        self.assertNotIn("lissencephaly", loc)
        self.assertNotIn("smooth gyri", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("vestibular table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("siamese home as oto", joined)
        self.assertIn("liss-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_siamese_is_not_pend(self):
        b = analyze("cat", "Siamese")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pendular nystagmus", loc)
        self.assertNotIn("no clinical importance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_pend(self):
        b = analyze("dog", "pendular nystagmus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pendular nystagmus", loc)
        self.assertNotIn("no clinical importance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_liss_is_not_pend(self):
        b = analyze("cat", "lissencephaly")
        loc = (b["localization"] or "").lower()
        self.assertIn("smooth gyri", loc)
        self.assertNotIn("pendular nystagmus", loc)
        self.assertNotIn("no clinical importance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_nystagmus_is_not_pend(self):
        b = analyze("cat", "nystagmus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pendular nystagmus", loc)
        self.assertNotIn("no clinical importance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oto_is_not_pend(self):
        b = analyze("cat", "otogenic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pendular nystagmus", loc)
        self.assertNotIn("no clinical importance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_pend_still_fires(self):
        b = analyze("cat", "pendular nystagmus, Himalayan")
        loc = (b["localization"] or "").lower()
        self.assertIn("pendular nystagmus", loc)
        self.assertIn("visual pathway", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_deaf_is_pigment_associated_baer(self):
        b = analyze("dog", "congenital deafness")
        loc = b["localization"].lower()
        self.assertIn("congenital deafness", loc)
        self.assertIn("pigment-associated", loc)
        self.assertIn("baer", loc)
        self.assertNotIn("pendular nystagmus", loc)
        self.assertNotIn("white-matter cavitation", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("baer table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("dalmatian home as dalv", joined)
        self.assertIn("pend-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dalmatian_is_not_deaf(self):
        b = analyze("dog", "Dalmatian")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital deafness", loc)
        self.assertNotIn("pigment-associated", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_deaf_is_not_deaf(self):
        b = analyze("dog", "deaf")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital deafness", loc)
        self.assertNotIn("pigment-associated", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pend_is_not_deaf(self):
        b = analyze("cat", "pendular nystagmus")
        loc = (b["localization"] or "").lower()
        self.assertIn("visual pathway", loc)
        self.assertNotIn("congenital deafness", loc)
        self.assertNotIn("pigment-associated", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dalv_is_not_deaf(self):
        b = analyze("dog", "Dalmatian leukodystrophy")
        loc = (b["localization"] or "").lower()
        self.assertIn("white-matter cavitation", loc)
        self.assertNotIn("congenital deafness", loc)
        self.assertNotIn("pigment-associated", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_deaf_still_fires(self):
        b = analyze("dog", "pigment-associated deafness")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital deafness", loc)
        self.assertIn("baer", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_deaf_still_fires(self):
        b = analyze("cat", "congenital deafness")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital deafness", loc)
        self.assertIn("pigment-associated", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_poly_is_visual_disturbances_extra_gyri(self):
        b = analyze("dog", "polymicrogyria")
        loc = b["localization"].lower()
        self.assertIn("polymicrogyria", loc)
        self.assertIn("visual disturbances", loc)
        self.assertIn("extra gyri", loc)
        self.assertNotIn("smooth gyri", loc)
        self.assertNotIn("neonatal encephalopathy", loc)
        self.assertNotIn("congenital deafness", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("hydro table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("poodle home as nepo", joined)
        self.assertIn("liss-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_poodle_is_not_poly(self):
        b = analyze("dog", "Standard Poodle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("polymicrogyria", loc)
        self.assertNotIn("extra gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_poly(self):
        b = analyze("cat", "polymicrogyria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("polymicrogyria", loc)
        self.assertNotIn("extra gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_liss_is_not_poly(self):
        b = analyze("dog", "lissencephaly")
        loc = (b["localization"] or "").lower()
        self.assertIn("smooth gyri", loc)
        self.assertNotIn("polymicrogyria", loc)
        self.assertNotIn("extra gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nepo_is_not_poly(self):
        b = analyze("dog", "neonatal encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("stunted", loc)
        self.assertNotIn("polymicrogyria", loc)
        self.assertNotIn("extra gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_deaf_is_not_poly(self):
        b = analyze("dog", "congenital deafness")
        loc = (b["localization"] or "").lower()
        self.assertIn("pigment-associated", loc)
        self.assertNotIn("polymicrogyria", loc)
        self.assertNotIn("extra gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_poly_still_fires(self):
        b = analyze("dog", "polymicrogyria, Standard Poodle")
        loc = (b["localization"] or "").lower()
        self.assertIn("polymicrogyria", loc)
        self.assertIn("extra gyri", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pdys_is_conscious_no_autonomic(self):
        b = analyze("dog", "paroxysmal dyskinesia")
        loc = b["localization"].lower()
        self.assertIn("paroxysmal dyskinesia", loc)
        self.assertIn("conscious", loc)
        self.assertIn("no autonomic", loc)
        self.assertNotIn("polymicrogyria", loc)
        self.assertNotIn("extra gyri", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("cavalier home as ie", joined)
        self.assertIn("poly-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cavalier_is_not_pdys(self):
        b = analyze("dog", "Cavalier King Charles Spaniel")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("paroxysmal dyskinesia", loc)
        self.assertNotIn("no autonomic", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_pdys(self):
        b = analyze("cat", "paroxysmal dyskinesia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("paroxysmal dyskinesia", loc)
        self.assertNotIn("no autonomic", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_poly_is_not_pdys(self):
        b = analyze("dog", "polymicrogyria")
        loc = (b["localization"] or "").lower()
        self.assertIn("extra gyri", loc)
        self.assertNotIn("paroxysmal dyskinesia", loc)
        self.assertNotIn("no autonomic", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_pdys_still_fires(self):
        b = analyze("dog", "episodic falling")
        loc = (b["localization"] or "").lower()
        self.assertIn("paroxysmal dyskinesia", loc)
        self.assertIn("conscious", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_spikes_disease_still_fires(self):
        b = analyze("dog", "Spike's disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("paroxysmal dyskinesia", loc)
        self.assertIn("no autonomic", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_deaf_is_not_pdys(self):
        b = analyze("dog", "congenital deafness")
        loc = (b["localization"] or "").lower()
        self.assertIn("pigment-associated", loc)
        self.assertNotIn("paroxysmal dyskinesia", loc)
        self.assertNotIn("no autonomic", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_narc_is_flaccid_conserved_consciousness(self):
        b = analyze("dog", "narcolepsy")
        loc = b["localization"].lower()
        self.assertIn("narcolepsy", loc)
        self.assertIn("conserved consciousness", loc)
        self.assertIn("excitement", loc)
        self.assertNotIn("paroxysmal dyskinesia", loc)
        self.assertNotIn("no autonomic", loc)
        self.assertNotIn("cataplectic collapse", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("physostigmine table", joined)
        self.assertIn("imipramine table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("doberman home as ie", joined)
        self.assertIn("pdys-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_doberman_is_not_narc(self):
        b = analyze("dog", "Doberman Pinscher")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("narcolepsy", loc)
        self.assertNotIn("conserved consciousness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pdys_is_not_narc(self):
        b = analyze("dog", "paroxysmal dyskinesia")
        loc = (b["localization"] or "").lower()
        self.assertIn("no autonomic", loc)
        self.assertNotIn("narcolepsy", loc)
        self.assertNotIn("conserved consciousness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chrom_is_not_narc(self):
        b = analyze("dog", "chromatolytic neuronal degeneration")
        loc = (b["localization"] or "").lower()
        self.assertIn("cataplectic collapse", loc)
        self.assertNotIn("narcolepsy", loc)
        self.assertNotIn("conserved consciousness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_narc_still_fires(self):
        b = analyze("dog", "cataplexy")
        loc = (b["localization"] or "").lower()
        self.assertIn("narcolepsy", loc)
        self.assertIn("conserved consciousness", loc)
        self.assertNotIn("cataplectic collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_puppy_hypoglycemia_is_not_narc(self):
        b = analyze("dog", "8-week Maltese, dull, hypoglycemia")
        loc = (b["localization"] or "").lower()
        self.assertIn("glucose now is the syringe", loc)
        self.assertNotIn("narcolepsy", loc)
        self.assertNotIn("conserved consciousness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_narc_still_fires(self):
        b = analyze("cat", "narcolepsy")
        loc = (b["localization"] or "").lower()
        self.assertIn("narcolepsy", loc)
        self.assertIn("conserved consciousness", loc)
        self.assertIn("excitement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dandy_is_vermis_fourth_ventricle(self):
        b = analyze("dog", "Dandy-Walker")
        loc = b["localization"].lower()
        self.assertIn("dandy-walker", loc)
        self.assertIn("vermis hypoplasia", loc)
        self.assertIn("fourth ventricle", loc)
        self.assertNotIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("dome-head", loc)
        self.assertNotIn("narcolepsy", loc)
        self.assertNotIn("conserved consciousness", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("hydro table", joined)
        self.assertIn("coms gabapentin table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("eurasier home as ch", joined)
        self.assertIn("ch-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_eurasier_is_not_dandy(self):
        b = analyze("dog", "Eurasier")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dandy-walker", loc)
        self.assertNotIn("vermis hypoplasia", loc)
        self.assertNotIn("fourth ventricle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ch_is_not_dandy(self):
        b = analyze("cat", "cerebellar hypoplasia")
        loc = (b["localization"] or "").lower()
        self.assertIn("fpv wobble is nonprogressive", loc)
        self.assertNotIn("dandy-walker", loc)
        self.assertNotIn("vermis hypoplasia", loc)
        self.assertNotIn("fourth ventricle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_narc_is_not_dandy(self):
        b = analyze("dog", "narcolepsy")
        loc = (b["localization"] or "").lower()
        self.assertIn("conserved consciousness", loc)
        self.assertNotIn("dandy-walker", loc)
        self.assertNotIn("vermis hypoplasia", loc)
        self.assertNotIn("fourth ventricle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_dandy_still_fires(self):
        b = analyze("dog", "dandy walker")
        loc = (b["localization"] or "").lower()
        self.assertIn("dandy-walker", loc)
        self.assertIn("vermis hypoplasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_dandy(self):
        b = analyze("cat", "Dandy-Walker")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("dandy-walker", loc)
        self.assertNotIn("vermis hypoplasia", loc)
        self.assertNotIn("fourth ventricle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hydro_is_not_dandy(self):
        b = analyze("dog", "dome-head puppy")
        loc = (b["localization"] or "").lower()
        self.assertIn("dome-head", loc)
        self.assertNotIn("dandy-walker", loc)
        self.assertNotIn("vermis hypoplasia", loc)
        self.assertNotIn("fourth ventricle", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_conglp_is_young_dog_not_golpp(self):
        b = analyze("dog", "congenital laryngeal paralysis")
        loc = b["localization"].lower()
        self.assertIn("congenital laryngeal paralysis", loc)
        self.assertIn("young dog, not golpp", loc)
        self.assertNotIn("old large-breed", loc)
        self.assertNotIn("dandy-walker", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("tie-back table", joined)
        self.assertIn("134 table", joined)
        self.assertIn("bouvier home as golpp", joined)
        self.assertIn("golpp-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_larpar_is_not_conglp(self):
        b = analyze("dog", "laryngeal paralysis, crashing")
        loc = (b["localization"] or "").lower()
        self.assertIn("old large-breed", loc)
        self.assertNotIn("congenital laryngeal paralysis", loc)
        self.assertNotIn("young dog, not golpp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dandy_is_not_conglp(self):
        b = analyze("dog", "Dandy-Walker")
        loc = (b["localization"] or "").lower()
        self.assertIn("vermis hypoplasia", loc)
        self.assertNotIn("congenital laryngeal paralysis", loc)
        self.assertNotIn("young dog, not golpp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_bouvier_is_not_conglp(self):
        b = analyze("dog", "Bouvier des Flandres")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital laryngeal paralysis", loc)
        self.assertNotIn("young dog, not golpp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_conglp_still_fires(self):
        b = analyze("dog", "congenital lar par")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital laryngeal paralysis", loc)
        self.assertIn("young dog, not golpp", loc)
        self.assertNotIn("old large-breed", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_conglp(self):
        b = analyze("cat", "congenital laryngeal paralysis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital laryngeal paralysis", loc)
        self.assertNotIn("young dog, not golpp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_stridor_is_not_conglp(self):
        b = analyze("dog", "inspiratory stridor")
        loc = (b["localization"] or "").lower()
        self.assertIn("old large-breed", loc)
        self.assertNotIn("congenital laryngeal paralysis", loc)
        self.assertNotIn("young dog, not golpp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmg_is_exercise_weakness_no_antibody(self):
        b = analyze("dog", "congenital myasthenia")
        loc = b["localization"].lower()
        self.assertIn("congenital myasthenia", loc)
        self.assertIn("exercise-induced weakness", loc)
        self.assertIn("no circulating antibody", loc)
        self.assertNotIn("fulminant myasthenia", loc)
        self.assertNotIn("young dog, not golpp", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("pyridostigmine table", joined)
        self.assertIn("tensilon table", joined)
        self.assertIn("163 table", joined)
        self.assertIn("labrador home as acquired mg", joined)
        self.assertIn("fulminant-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_myasthenia_is_not_cmg(self):
        b = analyze("dog", "fulminant myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("fulminant myasthenia", loc)
        self.assertNotIn("congenital myasthenia", loc)
        self.assertNotIn("exercise-induced weakness", loc)
        self.assertNotIn("no circulating antibody", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_conglp_is_not_cmg(self):
        b = analyze("dog", "congenital laryngeal paralysis")
        loc = (b["localization"] or "").lower()
        self.assertIn("young dog, not golpp", loc)
        self.assertNotIn("congenital myasthenia", loc)
        self.assertNotIn("exercise-induced weakness", loc)
        self.assertNotIn("no circulating antibody", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_labrador_is_not_cmg(self):
        b = analyze("dog", "Labrador Retriever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital myasthenia", loc)
        self.assertNotIn("exercise-induced weakness", loc)
        self.assertNotIn("no circulating antibody", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_cmg_still_fires(self):
        b = analyze("dog", "congenital myasthenic syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital myasthenia", loc)
        self.assertIn("no circulating antibody", loc)
        self.assertNotIn("fulminant myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_cmg_still_fires(self):
        b = analyze("cat", "congenital myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital myasthenia", loc)
        self.assertIn("exercise-induced weakness", loc)
        self.assertIn("no circulating antibody", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_megaesophagus_is_not_cmg(self):
        b = analyze("dog", "megaesophagus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital myasthenia", loc)
        self.assertNotIn("exercise-induced weakness", loc)
        self.assertNotIn("no circulating antibody", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmyo_is_stimulus_induced_relaxed_at_rest(self):
        b = analyze("dog", "congenital myoclonus")
        loc = b["localization"].lower()
        self.assertIn("congenital myoclonus", loc)
        self.assertIn("stimulus-induced", loc)
        self.assertIn("relaxed at rest", loc)
        self.assertNotIn("congenital myasthenia", loc)
        self.assertNotIn("no circulating antibody", loc)
        self.assertNotIn("myoclonic seizures", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("diazepam table", joined)
        self.assertIn("clonazepam table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("labrador home as lafora", joined)
        self.assertIn("lafora-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_labrador_is_not_cmyo(self):
        b = analyze("dog", "Labrador Retriever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital myoclonus", loc)
        self.assertNotIn("stimulus-induced", loc)
        self.assertNotIn("relaxed at rest", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmg_is_not_cmyo(self):
        b = analyze("dog", "congenital myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("no circulating antibody", loc)
        self.assertNotIn("congenital myoclonus", loc)
        self.assertNotIn("stimulus-induced", loc)
        self.assertNotIn("relaxed at rest", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lafora_is_not_cmyo(self):
        b = analyze("dog", "Lafora disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("myoclonic seizures", loc)
        self.assertNotIn("congenital myoclonus", loc)
        self.assertNotIn("stimulus-induced", loc)
        self.assertNotIn("relaxed at rest", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_cmyo_still_fires(self):
        b = analyze("dog", "familial reflex myoclonus")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital myoclonus", loc)
        self.assertIn("relaxed at rest", loc)
        self.assertNotIn("myoclonic seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_cmyo(self):
        b = analyze("cat", "congenital myoclonus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital myoclonus", loc)
        self.assertNotIn("stimulus-induced", loc)
        self.assertNotIn("relaxed at rest", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_myoclonus_is_not_cmyo(self):
        b = analyze("dog", "myoclonus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital myoclonus", loc)
        self.assertNotIn("stimulus-induced", loc)
        self.assertNotIn("relaxed at rest", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmega_is_regurg_aspiration(self):
        b = analyze("dog", "congenital megaesophagus")
        loc = b["localization"].lower()
        self.assertIn("congenital megaesophagus", loc)
        self.assertIn("regurgitation", loc)
        self.assertIn("aspiration pneumonia", loc)
        self.assertNotIn("no circulating antibody", loc)
        self.assertNotIn("fulminant myasthenia", loc)
        self.assertNotIn("relaxed at rest", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("sildenafil table", joined)
        self.assertIn("163 table", joined)
        self.assertIn("schnauzer home as acquired mg", joined)
        self.assertIn("163-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_megaesophagus_is_not_cmega(self):
        b = analyze("dog", "megaesophagus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("congenital megaesophagus", loc)
        self.assertNotIn("regurgitation", loc)
        self.assertNotIn("aspiration pneumonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmg_is_not_cmega(self):
        b = analyze("dog", "congenital myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("no circulating antibody", loc)
        self.assertNotIn("congenital megaesophagus", loc)
        self.assertNotIn("regurgitation", loc)
        self.assertNotIn("aspiration pneumonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmyo_is_not_cmega(self):
        b = analyze("dog", "congenital myoclonus")
        loc = (b["localization"] or "").lower()
        self.assertIn("relaxed at rest", loc)
        self.assertNotIn("congenital megaesophagus", loc)
        self.assertNotIn("regurgitation", loc)
        self.assertNotIn("aspiration pneumonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fulminant_mg_is_not_cmega(self):
        b = analyze("dog", "fulminant myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("fulminant myasthenia", loc)
        self.assertNotIn("congenital megaesophagus", loc)
        self.assertNotIn("regurgitation", loc)
        self.assertNotIn("aspiration pneumonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_cmega_still_fires(self):
        b = analyze("dog", "congenital megaoesophagus")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital megaesophagus", loc)
        self.assertIn("aspiration pneumonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_cmega_still_fires(self):
        b = analyze("cat", "congenital megaesophagus")
        loc = (b["localization"] or "").lower()
        self.assertIn("congenital megaesophagus", loc)
        self.assertIn("regurgitation", loc)
        self.assertIn("aspiration pneumonia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_leon_is_distal_high_stepping(self):
        b = analyze("dog", "Leonberger polyneuropathy")
        loc = b["localization"].lower()
        self.assertIn("leonberger polyneuropathy", loc)
        self.assertIn("distal neuropathy", loc)
        self.assertIn("high-stepping", loc)
        self.assertNotIn("congenital megaesophagus", loc)
        self.assertNotIn("young dog, not golpp", loc)
        self.assertNotIn("old large-breed", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("1–9 year clock", joined)
        self.assertIn("268 table", joined)
        self.assertIn("leonberger home as golpp", joined)
        self.assertIn("golpp-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_leonberger_is_not_leon(self):
        b = analyze("dog", "Leonberger")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("leonberger polyneuropathy", loc)
        self.assertNotIn("distal neuropathy", loc)
        self.assertNotIn("high-stepping", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmega_is_not_leon(self):
        b = analyze("dog", "congenital megaesophagus")
        loc = (b["localization"] or "").lower()
        self.assertIn("aspiration pneumonia", loc)
        self.assertNotIn("leonberger polyneuropathy", loc)
        self.assertNotIn("distal neuropathy", loc)
        self.assertNotIn("high-stepping", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_conglp_is_not_leon(self):
        b = analyze("dog", "congenital laryngeal paralysis")
        loc = (b["localization"] or "").lower()
        self.assertIn("young dog, not golpp", loc)
        self.assertNotIn("leonberger polyneuropathy", loc)
        self.assertNotIn("distal neuropathy", loc)
        self.assertNotIn("high-stepping", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_leon_still_fires(self):
        b = analyze("dog", "polyneuropathy of Leonberger")
        loc = (b["localization"] or "").lower()
        self.assertIn("leonberger polyneuropathy", loc)
        self.assertIn("high-stepping", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_leon(self):
        b = analyze("cat", "Leonberger polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("leonberger polyneuropathy", loc)
        self.assertNotIn("distal neuropathy", loc)
        self.assertNotIn("high-stepping", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_polyneuropathy_is_not_leon(self):
        b = analyze("dog", "polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("leonberger polyneuropathy", loc)
        self.assertNotIn("distal neuropathy", loc)
        self.assertNotIn("high-stepping", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tmhn_is_hypotonia_sensory_preserved(self):
        b = analyze("dog", "hypertrophic neuropathy")
        loc = b["localization"].lower()
        self.assertIn("hypertrophic neuropathy", loc)
        self.assertIn("hypotonia", loc)
        self.assertIn("sensory preserved", loc)
        self.assertNotIn("leonberger polyneuropathy", loc)
        self.assertNotIn("high-stepping", loc)
        self.assertNotIn("aspiration pneumonia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("7.5–10 week clock", joined)
        self.assertIn("272 table", joined)
        self.assertIn("mastiff home as leonberger", joined)
        self.assertIn("leon-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tibetan_mastiff_is_not_tmhn(self):
        b = analyze("dog", "Tibetan Mastiff")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hypertrophic neuropathy", loc)
        self.assertNotIn("hypotonia", loc)
        self.assertNotIn("sensory preserved", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_leon_is_not_tmhn(self):
        b = analyze("dog", "Leonberger polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("high-stepping", loc)
        self.assertNotIn("hypertrophic neuropathy", loc)
        self.assertNotIn("hypotonia", loc)
        self.assertNotIn("sensory preserved", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmega_is_not_tmhn(self):
        b = analyze("dog", "congenital megaesophagus")
        loc = (b["localization"] or "").lower()
        self.assertIn("aspiration pneumonia", loc)
        self.assertNotIn("hypertrophic neuropathy", loc)
        self.assertNotIn("hypotonia", loc)
        self.assertNotIn("sensory preserved", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_tmhn_still_fires(self):
        b = analyze("dog", "Tibetan Mastiff neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("hypertrophic neuropathy", loc)
        self.assertIn("sensory preserved", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_tmhn(self):
        b = analyze("cat", "hypertrophic neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hypertrophic neuropathy", loc)
        self.assertNotIn("hypotonia", loc)
        self.assertNotIn("sensory preserved", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hypotonia_is_not_tmhn(self):
        b = analyze("dog", "hypotonia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hypertrophic neuropathy", loc)
        self.assertNotIn("sensory preserved", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hchylo_is_tomato_soup_low_fat(self):
        b = analyze("cat", "hyperchylomicronemia")
        loc = b["localization"].lower()
        self.assertIn("hyperchylomicronemia", loc)
        self.assertIn("cream of tomato soup", loc)
        self.assertIn("low-fat diet", loc)
        self.assertNotIn("hypertrophic neuropathy", loc)
        self.assertNotIn("sensory preserved", loc)
        self.assertNotIn("protein-losing enteropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("8-month clock", joined)
        self.assertIn("low-fat recipe", joined)
        self.assertIn("273 table", joined)
        self.assertIn("cat home as ple", joined)
        self.assertIn("ple-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hyperlipidemia_is_not_hchylo(self):
        b = analyze("cat", "hyperlipidemia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hyperchylomicronemia", loc)
        self.assertNotIn("cream of tomato soup", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tmhn_is_not_hchylo(self):
        b = analyze("dog", "hypertrophic neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("sensory preserved", loc)
        self.assertNotIn("hyperchylomicronemia", loc)
        self.assertNotIn("cream of tomato soup", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_hchylo(self):
        b = analyze("dog", "hyperchylomicronemia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hyperchylomicronemia", loc)
        self.assertNotIn("cream of tomato soup", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_hchylo_still_fires(self):
        b = analyze("cat", "cream of tomato soup")
        loc = (b["localization"] or "").lower()
        self.assertIn("hyperchylomicronemia", loc)
        self.assertIn("cream of tomato soup", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_low_fat_is_not_hchylo(self):
        b = analyze("cat", "low-fat diet")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("hyperchylomicronemia", loc)
        self.assertNotIn("cream of tomato soup", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ple_is_not_hchylo(self):
        b = analyze("dog", "protein-losing enteropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("albumin is leaving through the gut", loc)
        self.assertNotIn("hyperchylomicronemia", loc)
        self.assertNotIn("cream of tomato soup", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mls_is_tiptoe_thickened_ear(self):
        b = analyze("dog", "musladin-lueke")
        loc = b["localization"].lower()
        self.assertIn("musladin-lueke", loc)
        self.assertIn("tiptoe posture", loc)
        self.assertIn("thickened ear cartilage", loc)
        self.assertNotIn("hyperchylomicronemia", loc)
        self.assertNotIn("cream of tomato soup", loc)
        self.assertNotIn("hypertrophic neuropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("adamtsl2", joined)
        self.assertIn("seizure table", joined)
        self.assertIn("274 table", joined)
        self.assertIn("beagle home as hyperchylomicronemia", joined)
        self.assertIn("274-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_beagle_is_not_mls(self):
        b = analyze("dog", "Beagle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("musladin-lueke", loc)
        self.assertNotIn("tiptoe posture", loc)
        self.assertNotIn("thickened ear cartilage", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hchylo_is_not_mls(self):
        b = analyze("cat", "hyperchylomicronemia")
        loc = (b["localization"] or "").lower()
        self.assertIn("cream of tomato soup", loc)
        self.assertNotIn("musladin-lueke", loc)
        self.assertNotIn("tiptoe posture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_mls(self):
        b = analyze("cat", "musladin-lueke")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("musladin-lueke", loc)
        self.assertNotIn("tiptoe posture", loc)
        self.assertNotIn("thickened ear cartilage", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_mls_still_fires(self):
        b = analyze("dog", "musladin")
        loc = (b["localization"] or "").lower()
        self.assertIn("musladin-lueke", loc)
        self.assertIn("tiptoe posture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tiptoe_is_not_mls(self):
        b = analyze("dog", "tiptoe")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("musladin-lueke", loc)
        self.assertNotIn("thickened ear cartilage", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tmhn_is_not_mls(self):
        b = analyze("dog", "hypertrophic neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("sensory preserved", loc)
        self.assertNotIn("musladin-lueke", loc)
        self.assertNotIn("tiptoe posture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ampn_is_axonal_necrosis_atrophy(self):
        b = analyze("dog", "alaskan malamute polyneuropathy")
        loc = b["localization"].lower()
        self.assertIn("alaskan malamute polyneuropathy", loc)
        self.assertIn("axonal necrosis", loc)
        self.assertIn("muscle atrophy", loc)
        self.assertNotIn("musladin-lueke", loc)
        self.assertNotIn("tiptoe posture", loc)
        self.assertNotIn("leonberger polyneuropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("ndrg1", joined)
        self.assertIn("10–18 month clock", joined)
        self.assertIn("275 table", joined)
        self.assertIn("malamute home as musladin-lueke", joined)
        self.assertIn("275-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_malamute_is_not_ampn(self):
        b = analyze("dog", "Alaskan Malamute")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alaskan malamute polyneuropathy", loc)
        self.assertNotIn("axonal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mls_is_not_ampn(self):
        b = analyze("dog", "musladin-lueke")
        loc = (b["localization"] or "").lower()
        self.assertIn("tiptoe posture", loc)
        self.assertNotIn("alaskan malamute polyneuropathy", loc)
        self.assertNotIn("axonal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_ampn(self):
        b = analyze("cat", "alaskan malamute polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alaskan malamute polyneuropathy", loc)
        self.assertNotIn("axonal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_ampn_still_fires(self):
        b = analyze("dog", "malamute polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("alaskan malamute polyneuropathy", loc)
        self.assertIn("axonal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_polyneuropathy_is_not_ampn(self):
        b = analyze("dog", "polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("alaskan malamute polyneuropathy", loc)
        self.assertNotIn("axonal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_leon_is_not_ampn(self):
        b = analyze("dog", "Leonberger polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("high-stepping", loc)
        self.assertNotIn("alaskan malamute polyneuropathy", loc)
        self.assertNotIn("axonal necrosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_phox_is_plantigrade_oxalate(self):
        b = analyze("cat", "primary hyperoxaluria")
        loc = b["localization"].lower()
        self.assertIn("primary hyperoxaluria", loc)
        self.assertIn("plantigrade stance", loc)
        self.assertIn("oxalate in urine", loc)
        self.assertNotIn("alaskan malamute polyneuropathy", loc)
        self.assertNotIn("axonal necrosis", loc)
        self.assertNotIn("musladin-lueke", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("agxt", joined)
        self.assertIn("5–9 month clock", joined)
        self.assertIn("3–4 week clock", joined)
        self.assertIn("276 table", joined)
        self.assertIn("plantigrade patient home as glycogenosis", joined)
        self.assertIn("276-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_plantigrade_is_not_phox(self):
        b = analyze("cat", "plantigrade")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("primary hyperoxaluria", loc)
        self.assertNotIn("oxalate in urine", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ampn_is_not_phox(self):
        b = analyze("dog", "alaskan malamute polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("axonal necrosis", loc)
        self.assertNotIn("primary hyperoxaluria", loc)
        self.assertNotIn("plantigrade stance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_phox_still_fires(self):
        b = analyze("dog", "l-glyceric aciduria")
        loc = (b["localization"] or "").lower()
        self.assertIn("primary hyperoxaluria", loc)
        self.assertIn("plantigrade stance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_oxalate_is_not_phox(self):
        b = analyze("cat", "oxalate")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("primary hyperoxaluria", loc)
        self.assertNotIn("plantigrade stance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mls_is_not_phox(self):
        b = analyze("dog", "musladin-lueke")
        loc = (b["localization"] or "").lower()
        self.assertIn("tiptoe posture", loc)
        self.assertNotIn("primary hyperoxaluria", loc)
        self.assertNotIn("plantigrade stance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_coton_is_not_phox(self):
        b = analyze("dog", "Coton de Tulear")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("primary hyperoxaluria", loc)
        self.assertNotIn("plantigrade stance", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lhsn_is_ataxia_self_mutilation(self):
        b = analyze("dog", "longhaired dachshund sensory neuropathy")
        loc = b["localization"].lower()
        self.assertIn("longhaired dachshund sensory neuropathy", loc)
        self.assertIn("pelvic limb ataxia", loc)
        self.assertIn("self-mutilation", loc)
        self.assertNotIn("primary hyperoxaluria", loc)
        self.assertNotIn("plantigrade stance", loc)
        self.assertNotIn("alaskan malamute polyneuropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("8–12 week clock", joined)
        self.assertIn("277 table", joined)
        self.assertIn("dachshund home as ivdd", joined)
        self.assertIn("277-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dachshund_is_not_lhsn(self):
        b = analyze("dog", "dachshund")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("longhaired dachshund sensory neuropathy", loc)
        self.assertNotIn("self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_phox_is_not_lhsn(self):
        b = analyze("cat", "primary hyperoxaluria")
        loc = (b["localization"] or "").lower()
        self.assertIn("plantigrade stance", loc)
        self.assertNotIn("longhaired dachshund sensory neuropathy", loc)
        self.assertNotIn("self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_lhsn(self):
        b = analyze("cat", "longhaired dachshund sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("longhaired dachshund sensory neuropathy", loc)
        self.assertNotIn("self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_lhsn_still_fires(self):
        b = analyze("dog", "dachshund sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("longhaired dachshund sensory neuropathy", loc)
        self.assertIn("self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_self_mutilation_is_not_lhsn(self):
        b = analyze("dog", "self-mutilation")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("longhaired dachshund sensory neuropathy", loc)
        self.assertNotIn("pelvic limb ataxia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ampn_is_not_lhsn(self):
        b = analyze("dog", "alaskan malamute polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("axonal necrosis", loc)
        self.assertNotIn("longhaired dachshund sensory neuropathy", loc)
        self.assertNotIn("self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bcsn_is_proprioception_relentless(self):
        b = analyze("dog", "border collie sensory neuropathy")
        loc = b["localization"].lower()
        self.assertIn("border collie sensory neuropathy", loc)
        self.assertIn("lack of proprioception", loc)
        self.assertIn("relentless", loc)
        self.assertNotIn("longhaired dachshund sensory neuropathy", loc)
        self.assertNotIn("self-mutilation", loc)
        self.assertNotIn("hereditary ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("fam134b", joined)
        self.assertIn("5–7 month clock", joined)
        self.assertIn("278 table", joined)
        self.assertIn("border collie home as hereditary ataxia", joined)
        self.assertIn("278-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_border_collie_is_not_bcsn(self):
        b = analyze("dog", "Border Collie")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("border collie sensory neuropathy", loc)
        self.assertNotIn("lack of proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lhsn_is_not_bcsn(self):
        b = analyze("dog", "longhaired dachshund sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("self-mutilation", loc)
        self.assertNotIn("border collie sensory neuropathy", loc)
        self.assertNotIn("lack of proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_bcsn(self):
        b = analyze("cat", "border collie sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("border collie sensory neuropathy", loc)
        self.assertNotIn("lack of proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_bcsn_still_fires(self):
        b = analyze("dog", "sensory neuropathy in a Border Collie")
        loc = (b["localization"] or "").lower()
        self.assertIn("border collie sensory neuropathy", loc)
        self.assertIn("lack of proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ataxia_is_not_bcsn(self):
        b = analyze("dog", "ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("border collie sensory neuropathy", loc)
        self.assertNotIn("lack of proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hatax_is_not_bcsn(self):
        b = analyze("dog", "hereditary ataxia")
        loc = (b["localization"] or "").lower()
        self.assertIn("myokymia is this list", loc)
        self.assertNotIn("border collie sensory neuropathy", loc)
        self.assertNotIn("lack of proprioception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_psn_is_digit_self_mutilation(self):
        b = analyze("dog", "pointer sensory neuropathy")
        loc = b["localization"].lower()
        self.assertIn("pointer sensory neuropathy", loc)
        self.assertIn("digit self-mutilation", loc)
        self.assertIn("pelvic pain absent", loc)
        self.assertNotIn("border collie sensory neuropathy", loc)
        self.assertNotIn("lack of proprioception", loc)
        self.assertNotIn("longhaired dachshund sensory neuropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("<6 month clock", joined)
        self.assertIn("279 table", joined)
        self.assertIn("pointer home as longhaired dachshund", joined)
        self.assertIn("279-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pointer_is_not_psn(self):
        b = analyze("dog", "Pointer")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pointer sensory neuropathy", loc)
        self.assertNotIn("digit self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bcsn_is_not_psn(self):
        b = analyze("dog", "border collie sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("lack of proprioception", loc)
        self.assertNotIn("pointer sensory neuropathy", loc)
        self.assertNotIn("digit self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_psn(self):
        b = analyze("cat", "pointer sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pointer sensory neuropathy", loc)
        self.assertNotIn("digit self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_psn_still_fires(self):
        b = analyze("dog", "sensory neuropathy in a Pointer")
        loc = (b["localization"] or "").lower()
        self.assertIn("pointer sensory neuropathy", loc)
        self.assertIn("digit self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_self_mutilation_is_not_psn(self):
        b = analyze("dog", "self-mutilation")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pointer sensory neuropathy", loc)
        self.assertNotIn("pelvic pain absent", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lhsn_is_not_psn(self):
        b = analyze("dog", "longhaired dachshund sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("pelvic limb ataxia", loc)
        self.assertNotIn("pointer sensory neuropathy", loc)
        self.assertNotIn("digit self-mutilation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bengpn_is_relapsing_demyelination(self):
        b = analyze("cat", "bengal polyneuropathy")
        loc = b["localization"].lower()
        self.assertIn("bengal polyneuropathy", loc)
        self.assertIn("relapsing", loc)
        self.assertIn("demyelination", loc)
        self.assertNotIn("pointer sensory neuropathy", loc)
        self.assertNotIn("digit self-mutilation", loc)
        self.assertNotIn("primary hyperoxaluria", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("3–44 month clock", joined)
        self.assertIn("280 table", joined)
        self.assertIn("bengal home as hyperoxaluria", joined)
        self.assertIn("280-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_bengal_is_not_bengpn(self):
        b = analyze("cat", "Bengal")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("bengal polyneuropathy", loc)
        self.assertNotIn("relapsing", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_psn_is_not_bengpn(self):
        b = analyze("dog", "pointer sensory neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("digit self-mutilation", loc)
        self.assertNotIn("bengal polyneuropathy", loc)
        self.assertNotIn("relapsing", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_bengpn(self):
        b = analyze("dog", "bengal polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("bengal polyneuropathy", loc)
        self.assertNotIn("relapsing", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_bengpn_still_fires(self):
        b = analyze("cat", "polyneuropathy of a Bengal")
        loc = (b["localization"] or "").lower()
        self.assertIn("bengal polyneuropathy", loc)
        self.assertIn("relapsing", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_plantigrade_is_not_bengpn(self):
        b = analyze("cat", "plantigrade")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("bengal polyneuropathy", loc)
        self.assertNotIn("relapsing", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_phox_is_not_bengpn(self):
        b = analyze("cat", "primary hyperoxaluria")
        loc = (b["localization"] or "").lower()
        self.assertIn("plantigrade stance", loc)
        self.assertNotIn("bengal polyneuropathy", loc)
        self.assertNotIn("relapsing", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cpd_is_c7_not_wobbler(self):
        b = analyze("dog", "calcium phosphate")
        loc = b["localization"].lower()
        self.assertIn("calcium phosphate", loc)
        self.assertIn("c7 dorsal displacement", loc)
        self.assertIn("not wobbler", loc)
        self.assertNotIn("two-engine gait", loc)
        self.assertNotIn("bengal polyneuropathy", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("1–2 month clock", joined)
        self.assertIn("281 table", joined)
        self.assertIn("great dane home as wobbler", joined)
        self.assertIn("wobbler-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_great_dane_is_not_cpd(self):
        b = analyze("dog", "Great Dane")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("calcium phosphate", loc)
        self.assertNotIn("c7 dorsal displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_wobbler_is_not_cpd(self):
        b = analyze("dog", "wobbler, two-engine gait")
        loc = (b["localization"] or "").lower()
        self.assertIn("two-engine gait", loc)
        self.assertNotIn("calcium phosphate", loc)
        self.assertNotIn("c7 dorsal displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_cpd(self):
        b = analyze("cat", "calcium phosphate")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("calcium phosphate", loc)
        self.assertNotIn("c7 dorsal displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_cpd_still_fires(self):
        b = analyze("dog", "dorsal displacement of C7")
        loc = (b["localization"] or "").lower()
        self.assertIn("calcium phosphate", loc)
        self.assertIn("c7 dorsal displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_c7_is_not_cpd(self):
        b = analyze("dog", "C7")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("calcium phosphate", loc)
        self.assertNotIn("c7 dorsal displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bengpn_is_not_cpd(self):
        b = analyze("cat", "bengal polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("relapsing", loc)
        self.assertNotIn("calcium phosphate", loc)
        self.assertNotIn("c7 dorsal displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lppn_is_cntnap1_not_cpd(self):
        b = analyze("dog", "laryngeal paralysis polyneuropathy")
        loc = b["localization"].lower()
        self.assertIn("lppn3", loc)
        self.assertIn("cntnap1", loc)
        self.assertIn("not calcium phosphate", loc)
        self.assertNotIn("c7 dorsal displacement", loc)
        self.assertNotIn("old large-breed", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("surgery table", joined)
        self.assertIn("1.5–1.8 year clock", joined)
        self.assertIn("282 table", joined)
        self.assertIn("great dane home as calcium phosphate", joined)
        self.assertIn("134-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_great_dane_is_not_lppn(self):
        b = analyze("dog", "Great Dane")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lppn3", loc)
        self.assertNotIn("cntnap1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cpd_is_not_lppn(self):
        b = analyze("dog", "calcium phosphate")
        loc = (b["localization"] or "").lower()
        self.assertIn("c7 dorsal displacement", loc)
        self.assertNotIn("lppn3", loc)
        self.assertNotIn("cntnap1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_lppn(self):
        b = analyze("cat", "laryngeal paralysis polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("lppn3", loc)
        self.assertNotIn("cntnap1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_lppn_still_fires(self):
        b = analyze("dog", "cntnap1")
        loc = (b["localization"] or "").lower()
        self.assertIn("lppn3", loc)
        self.assertIn("cntnap1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_stridor_is_not_lppn(self):
        b = analyze("dog", "inspiratory stridor, voice change")
        loc = (b["localization"] or "").lower()
        self.assertIn("old large-breed", loc)
        self.assertNotIn("lppn3", loc)
        self.assertNotIn("cntnap1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_leon_is_not_lppn(self):
        b = analyze("dog", "leonberger polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("leonberger", loc)
        self.assertNotIn("lppn3", loc)
        self.assertNotIn("not calcium phosphate", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pilose_is_experimental_not_drops(self):
        b = analyze("dog", "experimental pilocarpine")
        loc = b["localization"].lower()
        self.assertIn("experimental pilocarpine", loc)
        self.assertIn("temporal lobe model", loc)
        self.assertIn("not diagnostic drops", loc)
        self.assertNotIn("lppn3", loc)
        self.assertNotIn("stop the seizure", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("convulsing-dose table", joined)
        self.assertIn("sub-convulsing table", joined)
        self.assertIn("116 table", joined)
        self.assertIn("research model home as 169", joined)
        self.assertIn("116-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pilocarpine_is_not_pilose(self):
        b = analyze("dog", "pilocarpine")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("experimental pilocarpine", loc)
        self.assertNotIn("temporal lobe model", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lppn_is_not_pilose(self):
        b = analyze("dog", "laryngeal paralysis polyneuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("lppn3", loc)
        self.assertNotIn("experimental pilocarpine", loc)
        self.assertNotIn("temporal lobe model", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_pilose(self):
        b = analyze("horse", "experimental pilocarpine")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("experimental pilocarpine", loc)
        self.assertNotIn("temporal lobe model", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_pilose_still_fires(self):
        b = analyze("cat", "pilocarpine model")
        loc = (b["localization"] or "").lower()
        self.assertIn("experimental pilocarpine", loc)
        self.assertIn("temporal lobe model", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_status_is_not_pilose(self):
        b = analyze("dog", "status epilepticus")
        loc = (b["localization"] or "").lower()
        self.assertIn("stop the seizure", loc)
        self.assertNotIn("experimental pilocarpine", loc)
        self.assertNotIn("temporal lobe model", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_anisocoria_pilocarpine_is_not_pilose(self):
        b = analyze("dog", "anisocoria, pilocarpine")
        loc = (b["localization"] or "").lower()
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("dilute pilocarpine", joined)
        self.assertNotIn("temporal lobe model", loc)
        self.assertNotIn("experimental pilocarpine", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cmm1_is_efnb3_not_dysraphism(self):
        b = analyze("dog", "congenital mirror movement")
        loc = b["localization"].lower()
        self.assertIn("cmm1", loc)
        self.assertIn("efnb3 frameshift", loc)
        self.assertIn("not nkx2-8 dysraphism", loc)
        self.assertNotIn("bunny-hop by 4–6 weeks", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("3–4 week clock", joined)
        self.assertIn("8-week euthanasia", joined)
        self.assertIn("230 table", joined)
        self.assertIn("weimaraner home as nkx2-8", joined)
        self.assertIn("230-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_weimaraner_is_not_cmm1(self):
        b = analyze("dog", "weimaraner")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("cmm1", loc)
        self.assertNotIn("efnb3 frameshift", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_bunny_hop_is_not_cmm1(self):
        b = analyze("dog", "bunny-hopping gait")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("cmm1", loc)
        self.assertNotIn("efnb3 frameshift", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dysraph_is_not_cmm1(self):
        b = analyze("dog", "spinal dysraphism")
        loc = (b["localization"] or "").lower()
        self.assertIn("bunny-hop by 4–6 weeks", loc)
        self.assertNotIn("cmm1", loc)
        self.assertNotIn("efnb3 frameshift", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cmm1(self):
        b = analyze("horse", "cmm1")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("cmm1", loc)
        self.assertNotIn("efnb3 frameshift", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_cmm1(self):
        b = analyze("cat", "efnb3")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("cmm1", loc)
        self.assertNotIn("efnb3 frameshift", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_efnb3_still_fires(self):
        b = analyze("dog", "efnb3")
        loc = (b["localization"] or "").lower()
        self.assertIn("cmm1", loc)
        self.assertIn("efnb3 frameshift", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fam8a1_is_rbd_with_retention_not_deen(self):
        b = analyze("cat", "rem sleep behavior disorder")
        loc = b["localization"].lower()
        self.assertIn("fam8a1 frameshift", loc)
        self.assertIn("rbd with retention", loc)
        self.assertIn("not toller deen", loc)
        self.assertNotIn("rem sleep disorder. anxiety", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("23-bp table", joined)
        self.assertIn("1.5% allele-frequency", joined)
        self.assertIn("258 table", joined)
        self.assertIn("russian blue home as key-gaskell", joined)
        self.assertIn("258-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_russian_blue_is_not_fam8a1(self):
        b = analyze("cat", "russian blue")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fam8a1 frameshift", loc)
        self.assertNotIn("rbd with retention", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rem_sleep_is_not_fam8a1(self):
        b = analyze("cat", "rem sleep")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fam8a1 frameshift", loc)
        self.assertNotIn("rbd with retention", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_deen_is_not_fam8a1(self):
        b = analyze("dog", "degenerative encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("rem sleep", loc)
        self.assertNotIn("fam8a1 frameshift", loc)
        self.assertNotIn("rbd with retention", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fam8a1(self):
        b = analyze("horse", "fam8a1")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fam8a1 frameshift", loc)
        self.assertNotIn("rbd with retention", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_fam8a1(self):
        b = analyze("dog", "fam8a1")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("fam8a1 frameshift", loc)
        self.assertNotIn("rbd with retention", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_named_fam8a1_still_fires(self):
        b = analyze("cat", "fam8a1")
        loc = (b["localization"] or "").lower()
        self.assertIn("fam8a1 frameshift", loc)
        self.assertIn("rbd with retention", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_rab24_is_missense_not_mfe(self):
        b = analyze("dog", "rab24")
        loc = b["localization"].lower()
        self.assertIn("rab24 missense", loc)
        self.assertIn("not mfe blindness", loc)
        self.assertNotIn("familial cerebellar ataxia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("5-month clock", joined)
        self.assertIn("1576-genome", joined)
        self.assertIn("252 table", joined)
        self.assertIn("bulldog-cross home as mfe", joined)
        self.assertIn("252-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_ataxia_is_not_rab24(self):
        b = analyze("dog", "cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("rab24 missense", loc)
        self.assertNotIn("not mfe blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gordon_setter_is_not_rab24(self):
        b = analyze("dog", "gordon setter")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("rab24 missense", loc)
        self.assertNotIn("not mfe blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mfe_is_not_rab24(self):
        b = analyze("dog", "familial cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertIn("familial cerebellar ataxia", loc)
        self.assertNotIn("rab24 missense", loc)
        self.assertNotIn("not mfe blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_rab24(self):
        b = analyze("horse", "rab24")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("rab24 missense", loc)
        self.assertNotIn("not mfe blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_rab24(self):
        b = analyze("cat", "rab24")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("rab24 missense", loc)
        self.assertNotIn("not mfe blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_gly80val_still_fires(self):
        b = analyze("dog", "gly80val")
        loc = (b["localization"] or "").lower()
        self.assertIn("rab24 missense", loc)
        self.assertIn("not mfe blindness", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ralgapa1_is_deletion_not_rab24(self):
        b = analyze("dog", "ralgapa1")
        loc = b["localization"].lower()
        self.assertIn("ralgapa1 deletion", loc)
        self.assertIn("not rab24 missense", loc)
        self.assertNotIn("rab24 missense. not mfe blindness", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("6-week clock", joined)
        self.assertIn("5-week euthanasia", joined)
        self.assertIn("5% carrier", joined)
        self.assertIn("287 table", joined)
        self.assertIn("belgian home as rab24", joined)
        self.assertIn("287-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_belgian_shepherd_is_not_ralgapa1(self):
        b = analyze("dog", "belgian shepherd")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ralgapa1 deletion", loc)
        self.assertNotIn("not rab24 missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_ataxia_is_not_ralgapa1(self):
        b = analyze("dog", "cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ralgapa1 deletion", loc)
        self.assertNotIn("not rab24 missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_rab24_is_not_ralgapa1(self):
        b = analyze("dog", "rab24")
        loc = (b["localization"] or "").lower()
        self.assertIn("rab24 missense", loc)
        self.assertNotIn("ralgapa1 deletion", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_ralgapa1(self):
        b = analyze("horse", "ralgapa1")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ralgapa1 deletion", loc)
        self.assertNotIn("not rab24 missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_ralgapa1(self):
        b = analyze("cat", "ralgapa1")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("ralgapa1 deletion", loc)
        self.assertNotIn("not rab24 missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_garnl1_still_fires(self):
        b = analyze("dog", "garnl1")
        loc = (b["localization"] or "").lower()
        self.assertIn("ralgapa1 deletion", loc)
        self.assertIn("not rab24 missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sdca2_is_atp1b2_sine_not_ralgapa1(self):
        b = analyze("dog", "sdca2")
        loc = b["localization"].lower()
        self.assertIn("sdca2", loc)
        self.assertIn("atp1b2 sine", loc)
        self.assertIn("not ralgapa1", loc)
        self.assertNotIn("ralgapa1 deletion", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("227-bp table", joined)
        self.assertIn("10.6 mb", joined)
        self.assertIn("288 table", joined)
        self.assertIn("malinois home as ralgapa1", joined)
        self.assertIn("288-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_malinois_is_not_sdca2(self):
        b = analyze("dog", "malinois")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atp1b2 sine", loc)
        self.assertNotIn("not ralgapa1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_spongy_degeneration_is_not_sdca2(self):
        b = analyze("dog", "spongy degeneration")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atp1b2 sine", loc)
        self.assertNotIn("not ralgapa1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ralgapa1_is_not_sdca2(self):
        b = analyze("dog", "ralgapa1")
        loc = (b["localization"] or "").lower()
        self.assertIn("ralgapa1 deletion", loc)
        self.assertNotIn("atp1b2 sine", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_sdca2(self):
        b = analyze("horse", "sdca2")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atp1b2 sine", loc)
        self.assertNotIn("not ralgapa1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_sdca2(self):
        b = analyze("cat", "atp1b2")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atp1b2 sine", loc)
        self.assertNotIn("not ralgapa1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_atp1b2_still_fires(self):
        b = analyze("dog", "atp1b2")
        loc = (b["localization"] or "").lower()
        self.assertIn("sdca2", loc)
        self.assertIn("atp1b2 sine", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_selenop_is_caca_not_sdca2(self):
        b = analyze("dog", "selenop")
        loc = b["localization"].lower()
        self.assertIn("selenop deletion", loc)
        self.assertIn("caca", loc)
        self.assertIn("not sdca2", loc)
        self.assertNotIn("atp1b2 sine", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("2-week clock", joined)
        self.assertIn("30% selenium", joined)
        self.assertIn("289 table", joined)
        self.assertIn("belgian home as sdca2", joined)
        self.assertIn("289-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_belgian_shepherd_is_not_selenop(self):
        b = analyze("dog", "belgian shepherd")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("selenop deletion", loc)
        self.assertNotIn("not sdca2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_ataxia_is_not_selenop(self):
        b = analyze("dog", "cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("selenop deletion", loc)
        self.assertNotIn("not sdca2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sdca2_is_not_selenop(self):
        b = analyze("dog", "sdca2")
        loc = (b["localization"] or "").lower()
        self.assertIn("atp1b2 sine", loc)
        self.assertNotIn("selenop deletion", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_selenop(self):
        b = analyze("horse", "selenop")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("selenop deletion", loc)
        self.assertNotIn("not sdca2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_selenop(self):
        b = analyze("cat", "selenop")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("selenop deletion", loc)
        self.assertNotIn("not sdca2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_selenop_still_fires(self):
        b = analyze("dog", "SELENOP")
        loc = (b["localization"] or "").lower()
        self.assertIn("selenop deletion", loc)
        self.assertIn("caca", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kcnip4_is_missense_not_selenop(self):
        b = analyze("dog", "kcnip4")
        loc = b["localization"].lower()
        self.assertIn("kcnip4 missense", loc)
        self.assertIn("not selenop", loc)
        self.assertNotIn("selenop deletion", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("802-genome", joined)
        self.assertIn("4-affected", joined)
        self.assertIn("290 table", joined)
        self.assertIn("buhund home as selenop", joined)
        self.assertIn("290-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_buhund_is_not_kcnip4(self):
        b = analyze("dog", "norwegian buhund")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("kcnip4 missense", loc)
        self.assertNotIn("not selenop", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_ataxia_is_not_kcnip4(self):
        b = analyze("dog", "cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("kcnip4 missense", loc)
        self.assertNotIn("not selenop", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_selenop_is_not_kcnip4(self):
        b = analyze("dog", "selenop")
        loc = (b["localization"] or "").lower()
        self.assertIn("selenop deletion", loc)
        self.assertNotIn("kcnip4 missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_kcnip4(self):
        b = analyze("horse", "kcnip4")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("kcnip4 missense", loc)
        self.assertNotIn("not selenop", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_kcnip4(self):
        b = analyze("cat", "kcnip4")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("kcnip4 missense", loc)
        self.assertNotIn("not selenop", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_kcnip4_still_fires(self):
        b = analyze("dog", "KCNIP4")
        loc = (b["localization"] or "").lower()
        self.assertIn("kcnip4 missense", loc)
        self.assertIn("not selenop", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pnpla8_is_frameshift_not_kcnip4(self):
        b = analyze("dog", "pnpla8")
        loc = b["localization"].lower()
        self.assertIn("pnpla8 frameshift", loc)
        self.assertIn("not kcnip4", loc)
        self.assertNotIn("kcnip4 missense", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("4.7% carrier", joined)
        self.assertIn("85-aussie", joined)
        self.assertIn("291 table", joined)
        self.assertIn("aussie home as kcnip4", joined)
        self.assertIn("291-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_australian_shepherd_is_not_pnpla8(self):
        b = analyze("dog", "australian shepherd")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pnpla8 frameshift", loc)
        self.assertNotIn("not kcnip4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hereditary_ataxia_is_not_pnpla8(self):
        b = analyze("dog", "hereditary ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pnpla8 frameshift", loc)
        self.assertNotIn("not kcnip4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kcnip4_is_not_pnpla8(self):
        b = analyze("dog", "kcnip4")
        loc = (b["localization"] or "").lower()
        self.assertIn("kcnip4 missense", loc)
        self.assertNotIn("pnpla8 frameshift", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_pnpla8(self):
        b = analyze("horse", "pnpla8")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pnpla8 frameshift", loc)
        self.assertNotIn("not kcnip4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_pnpla8(self):
        b = analyze("cat", "pnpla8")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("pnpla8 frameshift", loc)
        self.assertNotIn("not kcnip4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_pnpla8_still_fires(self):
        b = analyze("dog", "PNPLA8")
        loc = (b["localization"] or "").lower()
        self.assertIn("pnpla8 frameshift", loc)
        self.assertIn("not kcnip4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_itpr1_is_gaa_expansion_not_pnpla8(self):
        b = analyze("dog", "itpr1")
        loc = b["localization"].lower()
        self.assertIn("itpr1 gaa expansion", loc)
        self.assertIn("not pnpla8", loc)
        self.assertNotIn("pnpla8 frameshift", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("4-month clock", joined)
        self.assertIn("1-year euthanasia", joined)
        self.assertIn("292 table", joined)
        self.assertIn("spinone home as pnpla8", joined)
        self.assertIn("292-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_scais_is_itpr1(self):
        b = analyze("dog", "scais")
        loc = (b["localization"] or "").lower()
        self.assertIn("itpr1 gaa expansion", loc)
        self.assertIn("not pnpla8", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_spinone_is_not_itpr1(self):
        b = analyze("dog", "italian spinone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("itpr1 gaa expansion", loc)
        self.assertNotIn("not pnpla8", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_spinocerebellar_ataxia_is_not_itpr1(self):
        b = analyze("dog", "spinocerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("itpr1 gaa expansion", loc)
        self.assertNotIn("not pnpla8", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pnpla8_is_not_itpr1(self):
        b = analyze("dog", "pnpla8")
        loc = (b["localization"] or "").lower()
        self.assertIn("pnpla8 frameshift", loc)
        self.assertNotIn("itpr1 gaa expansion", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_itpr1(self):
        b = analyze("horse", "itpr1")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("itpr1 gaa expansion", loc)
        self.assertNotIn("not pnpla8", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_itpr1(self):
        b = analyze("cat", "itpr1")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("itpr1 gaa expansion", loc)
        self.assertNotIn("not pnpla8", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_itpr1_still_fires(self):
        b = analyze("dog", "ITPR1")
        loc = (b["localization"] or "").lower()
        self.assertIn("itpr1 gaa expansion", loc)
        self.assertIn("not pnpla8", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sptbn2_is_8bp_deletion_not_itpr1(self):
        b = analyze("dog", "sptbn2")
        loc = b["localization"].lower()
        self.assertIn("sptbn2 8-bp deletion", loc)
        self.assertIn("not itpr1", loc)
        self.assertNotIn("itpr1 gaa expansion", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("4-week clock", joined)
        self.assertIn("68-fold", joined)
        self.assertIn("293 table", joined)
        self.assertIn("beagle home as itpr1", joined)
        self.assertIn("293-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_nccd_is_sptbn2(self):
        b = analyze("dog", "nccd")
        loc = (b["localization"] or "").lower()
        self.assertIn("sptbn2 8-bp deletion", loc)
        self.assertIn("not itpr1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_beagle_is_not_sptbn2(self):
        b = analyze("dog", "beagle")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sptbn2 8-bp deletion", loc)
        self.assertNotIn("not itpr1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_abiotrophy_is_not_sptbn2(self):
        b = analyze("dog", "cerebellar abiotrophy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sptbn2 8-bp deletion", loc)
        self.assertNotIn("not itpr1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_itpr1_is_not_sptbn2(self):
        b = analyze("dog", "itpr1")
        loc = (b["localization"] or "").lower()
        self.assertIn("itpr1 gaa expansion", loc)
        self.assertNotIn("sptbn2 8-bp deletion", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_sptbn2(self):
        b = analyze("horse", "sptbn2")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sptbn2 8-bp deletion", loc)
        self.assertNotIn("not itpr1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_sptbn2(self):
        b = analyze("cat", "sptbn2")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sptbn2 8-bp deletion", loc)
        self.assertNotIn("not itpr1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_sptbn2_still_fires(self):
        b = analyze("dog", "SPTBN2")
        loc = (b["localization"] or "").lower()
        self.assertIn("sptbn2 8-bp deletion", loc)
        self.assertIn("not itpr1", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sel1l_is_missense_not_sptbn2(self):
        b = analyze("dog", "sel1l")
        loc = b["localization"].lower()
        self.assertIn("sel1l missense", loc)
        self.assertIn("not sptbn2", loc)
        self.assertNotIn("sptbn2 8-bp deletion", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("3-month clock", joined)
        self.assertIn("10% carrier", joined)
        self.assertIn("294 table", joined)
        self.assertIn("finnish hound home as sptbn2", joined)
        self.assertIn("294-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_finnish_hound_is_not_sel1l(self):
        b = analyze("dog", "finnish hound")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sel1l missense", loc)
        self.assertNotIn("not sptbn2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_ataxia_is_not_sel1l(self):
        b = analyze("dog", "cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sel1l missense", loc)
        self.assertNotIn("not sptbn2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sptbn2_is_not_sel1l(self):
        b = analyze("dog", "sptbn2")
        loc = (b["localization"] or "").lower()
        self.assertIn("sptbn2 8-bp deletion", loc)
        self.assertNotIn("sel1l missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_sel1l(self):
        b = analyze("horse", "sel1l")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sel1l missense", loc)
        self.assertNotIn("not sptbn2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_sel1l(self):
        b = analyze("cat", "sel1l")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("sel1l missense", loc)
        self.assertNotIn("not sptbn2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_sel1l_still_fires(self):
        b = analyze("dog", "SEL1L")
        loc = (b["localization"] or "").lower()
        self.assertIn("sel1l missense", loc)
        self.assertIn("not sptbn2", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_atg4d_is_missense_not_sel1l(self):
        b = analyze("dog", "atg4d")
        loc = b["localization"].lower()
        self.assertIn("atg4d missense", loc)
        self.assertIn("not sel1l", loc)
        self.assertNotIn("sel1l missense", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("23-month clock", joined)
        self.assertIn("2300-lagotto", joined)
        self.assertIn("295 table", joined)
        self.assertIn("lagotto home as sel1l", joined)
        self.assertIn("295-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_lagotto_is_not_atg4d(self):
        b = analyze("dog", "lagotto romagnolo")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atg4d missense", loc)
        self.assertNotIn("not sel1l", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_ataxia_is_not_atg4d(self):
        b = analyze("dog", "cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atg4d missense", loc)
        self.assertNotIn("not sel1l", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sel1l_is_not_atg4d(self):
        b = analyze("dog", "sel1l")
        loc = (b["localization"] or "").lower()
        self.assertIn("sel1l missense", loc)
        self.assertNotIn("atg4d missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_atg4d(self):
        b = analyze("horse", "atg4d")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atg4d missense", loc)
        self.assertNotIn("not sel1l", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_atg4d(self):
        b = analyze("cat", "atg4d")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("atg4d missense", loc)
        self.assertNotIn("not sel1l", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_atg4d_still_fires(self):
        b = analyze("dog", "ATG4D")
        loc = (b["localization"] or "").lower()
        self.assertIn("atg4d missense", loc)
        self.assertIn("not sel1l", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_snx14_is_splice_donor_not_atg4d(self):
        b = analyze("dog", "snx14")
        loc = b["localization"].lower()
        self.assertIn("snx14 splice donor", loc)
        self.assertIn("not atg4d", loc)
        self.assertNotIn("atg4d missense", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("3-month clock", joined)
        self.assertIn("133-vizsla", joined)
        self.assertIn("296 table", joined)
        self.assertIn("vizsla home as atg4d", joined)
        self.assertIn("296-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_vizsla_is_not_snx14(self):
        b = analyze("dog", "hungarian vizsla")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("snx14 splice donor", loc)
        self.assertNotIn("not atg4d", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cerebellar_ataxia_is_not_snx14(self):
        b = analyze("dog", "cerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("snx14 splice donor", loc)
        self.assertNotIn("not atg4d", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_atg4d_is_not_snx14(self):
        b = analyze("dog", "atg4d")
        loc = (b["localization"] or "").lower()
        self.assertIn("atg4d missense", loc)
        self.assertNotIn("snx14 splice donor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_snx14(self):
        b = analyze("horse", "snx14")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("snx14 splice donor", loc)
        self.assertNotIn("not atg4d", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_snx14(self):
        b = analyze("cat", "snx14")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("snx14 splice donor", loc)
        self.assertNotIn("not atg4d", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_snx14_still_fires(self):
        b = analyze("dog", "SNX14")
        loc = (b["localization"] or "").lower()
        self.assertIn("snx14 splice donor", loc)
        self.assertIn("not atg4d", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_scn8a_is_missense_not_snx14(self):
        b = analyze("dog", "scn8a")
        loc = b["localization"].lower()
        self.assertIn("scn8a missense", loc)
        self.assertIn("not snx14", loc)
        self.assertNotIn("snx14 splice donor", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("3-week clock", joined)
        self.assertIn("600-control", joined)
        self.assertIn("297 table", joined)
        self.assertIn("dachsbracke home as snx14", joined)
        self.assertIn("297-only", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dachsbracke_is_not_scn8a(self):
        b = analyze("dog", "alpine dachsbracke")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("scn8a missense", loc)
        self.assertNotIn("not snx14", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_spinocerebellar_ataxia_is_not_scn8a(self):
        b = analyze("dog", "spinocerebellar ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("scn8a missense", loc)
        self.assertNotIn("not snx14", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_snx14_is_not_scn8a(self):
        b = analyze("dog", "snx14")
        loc = (b["localization"] or "").lower()
        self.assertIn("snx14 splice donor", loc)
        self.assertNotIn("scn8a missense", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_scn8a(self):
        b = analyze("horse", "scn8a")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("scn8a missense", loc)
        self.assertNotIn("not snx14", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_scn8a(self):
        b = analyze("cat", "scn8a")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("scn8a missense", loc)
        self.assertNotIn("not snx14", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_named_scn8a_still_fires(self):
        b = analyze("dog", "SCN8A")
        loc = (b["localization"] or "").lower()
        self.assertIn("scn8a missense", loc)
        self.assertIn("not snx14", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypothyroid_is_not_t4_alone(self):
        b = analyze("dog", "hypothyroidism")
        loc = b["localization"].lower()
        self.assertIn("canine hypothyroidism", loc)
        self.assertIn("not t4-alone", loc)
        self.assertNotIn("scn8a missense", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("22-mcg table", joined)
        self.assertIn("80% cholesterol", joined)
        self.assertIn("t4-alone table", joined)
        self.assertIn("fat golden home as hypothyroid", joined)
        self.assertIn("20–40% tsh", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_golden_is_not_hypothyroid(self):
        b = analyze("dog", "golden retriever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hypothyroidism", loc)
        self.assertNotIn("not t4-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_lethargy_is_not_hypothyroid(self):
        b = analyze("dog", "lethargy, weight gain, alopecia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hypothyroidism", loc)
        self.assertNotIn("not t4-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hyperthyroid_is_not_hypothyroid(self):
        b = analyze("cat", "hyperthyroidism")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hypothyroidism", loc)
        self.assertNotIn("iatrogenic feline hypothyroidism", loc)
        self.assertNotIn("not t4-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_hypothyroid(self):
        b = analyze("horse", "hypothyroidism")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hypothyroidism", loc)
        self.assertNotIn("not t4-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_hypothyroid_is_iatrogenic(self):
        b = analyze("cat", "hypothyroidism")
        loc = (b["localization"] or "").lower()
        self.assertIn("iatrogenic feline hypothyroidism", loc)
        self.assertIn("not t4-alone", loc)
        self.assertNotIn("canine hypothyroidism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_scn8a_is_not_hypothyroid(self):
        b = analyze("dog", "scn8a")
        loc = (b["localization"] or "").lower()
        self.assertIn("scn8a missense", loc)
        self.assertNotIn("canine hypothyroidism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_euthyroid_sick_fires_hypothyroid(self):
        b = analyze("dog", "euthyroid sick")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hypothyroidism", loc)
        self.assertIn("not t4-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("sick euthyroid", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hac_is_not_cushing_reflex(self):
        b = analyze("dog", "hyperadrenocorticism")
        loc = b["localization"].lower()
        self.assertIn("canine hyperadrenocorticism", loc)
        self.assertIn("not cushing reflex", loc)
        self.assertNotIn("canine hypothyroidism", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("uccr table", joined)
        self.assertIn("lddst table", joined)
        self.assertIn("trilostane table", joined)
        self.assertIn("panting poodle home as cushing", joined)
        self.assertIn("8-hour cutoff", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_alp_is_not_hac(self):
        b = analyze("dog", "high ALP, PU/PD, potbelly")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hyperadrenocorticism", loc)
        self.assertNotIn("not cushing reflex", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cushing_reflex_is_not_hac(self):
        b = analyze("dog", "TBI, Cushing reflex, hypertension, bradycardia")
        loc = (b["localization"] or "").lower()
        self.assertIn("cushing reflex", loc)
        self.assertNotIn("canine hyperadrenocorticism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_hac(self):
        b = analyze("horse", "hyperadrenocorticism")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hyperadrenocorticism", loc)
        self.assertNotIn("not cushing reflex", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypothyroid_is_not_hac(self):
        b = analyze("dog", "hypothyroidism")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hypothyroidism", loc)
        self.assertNotIn("canine hyperadrenocorticism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_hac_is_uncommon(self):
        b = analyze("cat", "hyperadrenocorticism")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline hac", loc)
        self.assertIn("not cushing reflex", loc)
        self.assertNotIn("canine hyperadrenocorticism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_addison_is_not_hac(self):
        b = analyze("dog", "Addison")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hyperadrenocorticism", loc)
        self.assertNotIn("not cushing reflex", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_cushing_syndrome_still_fires(self):
        b = analyze("dog", "Cushing syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hyperadrenocorticism", loc)
        self.assertIn("not cushing reflex", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hyperthyroid_is_not_a_wellness_t4(self):
        b = analyze("cat", "hyperthyroidism")
        loc = b["localization"].lower()
        self.assertIn("feline hyperthyroidism", loc)
        self.assertIn("not a wellness t4", loc)
        self.assertNotIn("canine hypothyroidism", loc)
        self.assertNotIn("not t4-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("methimazole table", joined)
        self.assertIn("i-131 table", joined)
        self.assertIn("skinny yowling cat home as old", joined)
        self.assertIn("ptu in cats", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_old_cat_is_not_hyperthyroid(self):
        b = analyze("cat", "old cat, weight loss, vocalization")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline hyperthyroidism", loc)
        self.assertNotIn("not a wellness t4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_hyperthyroid(self):
        b = analyze("horse", "hyperthyroidism")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline hyperthyroidism", loc)
        self.assertNotIn("not a wellness t4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_hyperthyroid_is_carcinoma(self):
        b = analyze("dog", "hyperthyroidism")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine thyroid carcinoma", loc)
        self.assertIn("not feline hypert", loc)
        self.assertNotIn("feline hyperthyroidism", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypothyroid_is_not_hyperthyroid_dx(self):
        b = analyze("dog", "hypothyroidism")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hypothyroidism", loc)
        self.assertNotIn("feline hyperthyroidism", loc)
        self.assertNotIn("canine thyroid carcinoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hac_is_not_hyperthyroid(self):
        b = analyze("dog", "hyperadrenocorticism")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hyperadrenocorticism", loc)
        self.assertNotIn("feline hyperthyroidism", loc)
        self.assertNotIn("canine thyroid carcinoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_methimazole_fires_hyperthyroid(self):
        b = analyze("cat", "methimazole")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline hyperthyroidism", loc)
        self.assertIn("not a wellness t4", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_felv_is_antigen_not_snap_alone(self):
        b = analyze("cat", "FeLV")
        loc = b["localization"].lower()
        self.assertIn("felv antigen", loc)
        self.assertIn("fiv antibody", loc)
        self.assertIn("not snap-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("snap cutoff", joined)
        self.assertIn("interferon table", joined)
        self.assertIn("kitten fiv-positive home as infected", joined)
        self.assertIn("felv vaccine a positive antigen", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_fiv_fires_felv_gate(self):
        b = analyze("cat", "FIV")
        loc = (b["localization"] or "").lower()
        self.assertIn("felv antigen", loc)
        self.assertIn("not snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_felv(self):
        b = analyze("dog", "FeLV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("felv antigen", loc)
        self.assertNotIn("not snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_felv(self):
        b = analyze("horse", "FIV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("felv antigen", loc)
        self.assertNotIn("not snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_stomatitis_is_not_felv(self):
        b = analyze("cat", "stomatitis, sick cat")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("felv antigen", loc)
        self.assertNotIn("not snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hyperthyroid_is_not_felv(self):
        b = analyze("cat", "hyperthyroidism")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline hyperthyroidism", loc)
        self.assertNotIn("felv antigen", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fip_is_not_felv(self):
        b = analyze("cat", "FIP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("felv antigen", loc)
        self.assertNotIn("not snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_core_vaccine_is_not_a_ml_table(self):
        b = analyze("dog", "core vaccines")
        loc = b["localization"].lower()
        self.assertIn("aaha core vs non-core", loc)
        self.assertIn("not a ml table", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("ml table", joined)
        self.assertIn("site-sarcoma table", joined)
        self.assertIn("2017 lepto-as-noncore", joined)
        self.assertIn("16-week puppy home without the last core", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_fvrcp_fires_core_vaccine(self):
        b = analyze("cat", "FVRCP")
        loc = (b["localization"] or "").lower()
        self.assertIn("aaha core vs non-core", loc)
        self.assertIn("not a ml table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_da2pp_fires_core_vaccine(self):
        b = analyze("dog", "DA2PP")
        loc = (b["localization"] or "").lower()
        self.assertIn("aaha core vs non-core", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_vaccine_reaction_is_not_core_vax(self):
        b = analyze("dog", "anaphylaxis after vaccine, collapse, no hives")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("aaha core vs non-core", loc)
        self.assertNotIn("not a ml table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_core_vax(self):
        b = analyze("horse", "core vaccines")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("aaha core vs non-core", loc)
        self.assertNotIn("not a ml table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_felv_is_not_core_vax(self):
        b = analyze("cat", "FeLV")
        loc = (b["localization"] or "").lower()
        self.assertIn("felv antigen", loc)
        self.assertNotIn("aaha core vs non-core", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_unvaccinated_puppy_is_not_core_vax(self):
        b = analyze("dog", "unvaccinated puppy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("aaha core vs non-core", loc)
        self.assertNotIn("not a ml table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_itp_is_not_cavalier_macrothrombocytopenia(self):
        b = analyze("dog", "ITP")
        loc = b["localization"].lower()
        self.assertIn("canine itp", loc)
        self.assertIn("not cavalier macrothrombocytopenia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("30k table", joined)
        self.assertIn("vincristine table", joined)
        self.assertIn("mild thrombocytopenia itp", joined)
        self.assertIn("machine-low count without a smear", joined)
        self.assertIn("mdr1 herding dog", joined)
        self.assertIn("cyclosporine the same night", joined)
        self.assertIn("petechiae home as fleas", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_immune_thrombocytopenia_fires_itp(self):
        b = analyze("dog", "immune-mediated thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine itp", loc)
        self.assertIn("not cavalier macrothrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_evans_fires_itp(self):
        b = analyze("dog", "Evans syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine itp", loc)
        self.assertIn("not cavalier macrothrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_itp_is_rare_not_machine_low(self):
        b = analyze("cat", "ITP")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline itp", loc)
        self.assertIn("not a machine-low count", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_petechiae_is_not_itp(self):
        b = analyze("dog", "petechiae, gingival bleeding")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine itp", loc)
        self.assertNotIn("not cavalier macrothrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cavalier_low_platelets_is_not_itp(self):
        b = analyze("dog", "Cavalier, low platelets")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine itp", loc)
        self.assertNotIn("not cavalier macrothrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lepto_thrombocytopenia_is_not_itp(self):
        b = analyze("dog", "lepto, jaundice, AKI, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("leptospirosis", loc)
        self.assertNotIn("canine itp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ehrlichia_is_not_itp(self):
        b = analyze("dog", "ehrlichia, fever, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("tick-borne", loc)
        self.assertNotIn("canine itp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_imha_alone_is_not_itp(self):
        b = analyze("dog", "IMHA, spherocytes")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine itp", loc)
        self.assertNotIn("not cavalier macrothrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_itp(self):
        b = analyze("horse", "ITP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine itp", loc)
        self.assertNotIn("feline itp", loc)
        self.assertNotIn("not cavalier macrothrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_core_vax_is_not_itp(self):
        b = analyze("dog", "core vaccines")
        loc = (b["localization"] or "").lower()
        self.assertIn("aaha core vs non-core", loc)
        self.assertNotIn("canine itp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_diabetes_is_not_a_stress_glucose(self):
        b = analyze("dog", "diabetes mellitus")
        loc = b["localization"].lower()
        self.assertIn("canine diabetes", loc)
        self.assertIn("not a stress glucose", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("u/kg insulin table", joined)
        self.assertIn("fructosamine cutoff", joined)
        self.assertIn("glucosuria alone", joined)
        self.assertIn("dka a stable diabetic", joined)
        self.assertIn("glipizide as the dog default", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_fructosamine_fires_diabetes(self):
        b = analyze("cat", "fructosamine")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline diabetes", loc)
        self.assertIn("not a stress glucose", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_diabetes_is_not_stress_glucose(self):
        b = analyze("cat", "diabetes")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline diabetes", loc)
        self.assertIn("not a stress glucose", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("high in-hospital glucose", joined)
        self.assertIn("fructosamine falls with hyperthyroidism", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dka_is_not_stable_diabetes(self):
        b = analyze("dog", "DKA, start insulin now, give bicarbonate")
        loc = (b["localization"] or "").lower()
        self.assertIn("decompensated diabetes", loc)
        self.assertNotIn("not a stress glucose", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hhs_is_not_stable_diabetes(self):
        b = analyze("cat", "hyperosmolar HHS, no ketones")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("not a stress glucose", loc)
        self.assertNotIn("feline diabetes", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pupd_is_not_diabetes(self):
        b = analyze("dog", "PU/PD, weight loss")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine diabetes", loc)
        self.assertNotIn("not a stress glucose", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hyperglycemia_is_not_diabetes(self):
        b = analyze("cat", "hyperglycemia, glucosuria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline diabetes", loc)
        self.assertNotIn("not a stress glucose", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_diabetes(self):
        b = analyze("horse", "diabetes mellitus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine diabetes", loc)
        self.assertNotIn("feline diabetes", loc)
        self.assertNotIn("not a stress glucose", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_itp_is_not_diabetes(self):
        b = analyze("dog", "ITP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine itp", loc)
        self.assertNotIn("canine diabetes", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_degenerative_myelopathy_is_not_diabetes(self):
        b = analyze("dog", "degenerative myelopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine diabetes", loc)
        self.assertNotIn("not a stress glucose", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lymphoma_is_not_a_chop_table(self):
        b = analyze("dog", "lymphoma")
        loc = b["localization"].lower()
        self.assertIn("canine lymphoma", loc)
        self.assertIn("not a chop table", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("chop table", joined)
        self.assertIn("prednisone table", joined)
        self.assertIn("mixed reactive node", joined)
        self.assertIn("pred before tissue", joined)
        self.assertIn("who stage table", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_lymphosarcoma_fires_lymphoma(self):
        b = analyze("dog", "lymphosarcoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine lymphoma", loc)
        self.assertIn("not a chop table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_lymphoma_is_not_chop(self):
        b = analyze("cat", "lymphoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline lymphoma", loc)
        self.assertIn("not a chop table", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("skip felv/fiv", joined)
        self.assertIn("small-cell gi is not a crash chop", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_lymphadenopathy_is_not_lymphoma(self):
        b = analyze("dog", "lymphadenopathy, Golden")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine lymphoma", loc)
        self.assertNotIn("not a chop table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_diabetes_is_not_lymphoma(self):
        b = analyze("dog", "diabetes mellitus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine diabetes", loc)
        self.assertNotIn("canine lymphoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_felv_is_not_lymphoma(self):
        b = analyze("cat", "FeLV")
        loc = (b["localization"] or "").lower()
        self.assertIn("felv antigen", loc)
        self.assertNotIn("feline lymphoma", loc)
        self.assertNotIn("not a chop table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_crypto_is_not_lymphoma(self):
        b = analyze("cat", "Cryptococcus neoformans, nasal mass, prednisolone")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline cryptococcosis", loc)
        self.assertNotIn("feline lymphoma", loc)
        self.assertNotIn("not a chop table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_lymphoma(self):
        b = analyze("horse", "lymphoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine lymphoma", loc)
        self.assertNotIn("feline lymphoma", loc)
        self.assertNotIn("not a chop table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_itp_is_not_lymphoma(self):
        b = analyze("dog", "ITP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine itp", loc)
        self.assertNotIn("canine lymphoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mct_is_not_a_grade_table(self):
        b = analyze("dog", "mast cell tumor")
        loc = b["localization"].lower()
        self.assertIn("canine mct", loc)
        self.assertIn("not a grade table", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("grade table", joined)
        self.assertIn("3-cm margin table", joined)
        self.assertIn("grade mct on cytology", joined)
        self.assertIn("squeeze the mass", joined)
        self.assertIn("nsaid to a degranulating mct", joined)
        self.assertIn("patnaik table", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_mct_acronym_fires(self):
        b = analyze("dog", "MCT")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine mct", loc)
        self.assertIn("not a grade table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_mct_is_not_a_grade_table(self):
        b = analyze("cat", "mast cell tumor")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline mct", loc)
        self.assertIn("not a grade table", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("patnaik the cat system", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_skin_mass_is_not_mct(self):
        b = analyze("dog", "skin mass, Boxer")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mct", loc)
        self.assertNotIn("not a grade table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mastitis_is_not_mct(self):
        b = analyze("dog", "mastitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mct", loc)
        self.assertNotIn("not a grade table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lymphoma_is_not_mct(self):
        b = analyze("dog", "lymphoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine lymphoma", loc)
        self.assertNotIn("canine mct", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_mct(self):
        b = analyze("horse", "mast cell tumor")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mct", loc)
        self.assertNotIn("feline mct", loc)
        self.assertNotIn("not a grade table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_agasaca_is_not_hyperca_alone(self):
        b = analyze("dog", "AGASACA")
        loc = b["localization"].lower()
        self.assertIn("canine agasaca", loc)
        self.assertIn("not hyperca-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mst table", joined)
        self.assertIn("rectal exam on a hyperca dog", joined)
        self.assertIn("scooting agasaca", joined)
        self.assertIn("hepatoid adenoma agasaca", joined)
        self.assertIn("castrate agasaca as the plan", joined)
        self.assertIn("close calcium because you expressed", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_anal_sac_carcinoma_fires_agasaca(self):
        b = analyze("dog", "anal sac carcinoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine agasaca", loc)
        self.assertIn("not hyperca-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_apocrine_adenocarcinoma_fires_agasaca(self):
        b = analyze("dog", "apocrine gland adenocarcinoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine agasaca", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hypercalcemia_is_not_agasaca(self):
        b = analyze("dog", "hypercalcemia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine agasaca", loc)
        self.assertNotIn("not hyperca-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_scooting_anal_glands_is_not_agasaca(self):
        b = analyze("dog", "scooting, anal glands")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine agasaca", loc)
        self.assertNotIn("not hyperca-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_anal_sac_abscess_is_not_agasaca(self):
        b = analyze("dog", "anal sac abscess")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine agasaca", loc)
        self.assertNotIn("not hyperca-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_agasaca(self):
        b = analyze("cat", "AGASACA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine agasaca", loc)
        self.assertNotIn("not hyperca-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_agasaca(self):
        b = analyze("horse", "anal sac carcinoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine agasaca", loc)
        self.assertNotIn("not hyperca-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lymphoma_is_not_agasaca(self):
        b = analyze("dog", "lymphoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine lymphoma", loc)
        self.assertNotIn("canine agasaca", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oral_melanoma_is_not_a_dental_tartar(self):
        b = analyze("dog", "oral melanoma")
        loc = b["localization"].lower()
        self.assertIn("canine oral melanoma", loc)
        self.assertIn("not a dental tartar", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mst table", joined)
        self.assertIn("nodes because they feel normal", joined)
        self.assertIn("amelanotic melanoma an epulis", joined)
        self.assertIn("oncept table", joined)
        self.assertIn("skip the chest film", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_malignant_melanoma_fires_oral_mm(self):
        b = analyze("dog", "malignant melanoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine oral melanoma", loc)
        self.assertIn("not a dental tartar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amelanotic_melanoma_fires_oral_mm(self):
        b = analyze("dog", "amelanotic melanoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine oral melanoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_oral_melanoma_is_rare(self):
        b = analyze("cat", "oral melanoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline oral melanoma", loc)
        self.assertIn("not a dental tartar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tartar_is_not_oral_melanoma(self):
        b = analyze("dog", "tartar, halitosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine oral melanoma", loc)
        self.assertNotIn("not a dental tartar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_epulis_is_not_oral_melanoma(self):
        b = analyze("dog", "epulis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine oral melanoma", loc)
        self.assertNotIn("not a dental tartar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_oral_melanoma(self):
        b = analyze("horse", "oral melanoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine oral melanoma", loc)
        self.assertNotIn("feline oral melanoma", loc)
        self.assertNotIn("not a dental tartar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_agasaca_is_not_oral_melanoma(self):
        b = analyze("dog", "AGASACA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine agasaca", loc)
        self.assertNotIn("canine oral melanoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_osteosarcoma_still_stages_the_chest(self):
        b = analyze("dog", "osteosarcoma, amputate tonight")
        loc = b["localization"].lower()
        self.assertIn("stage the chest before you cut", loc)
        self.assertIn("not pulmonary-nodules-alone", loc)
        self.assertNotIn("canine oral melanoma", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_osteosarcoma_is_not_pulmonary_nodules_alone(self):
        b = analyze("dog", "osteosarcoma")
        loc = b["localization"].lower()
        self.assertIn("canine osteosarcoma", loc)
        self.assertIn("not a splint-and-home", loc)
        self.assertIn("not pulmonary-nodules-alone", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mst table", joined)
        self.assertIn("splint a pathologic fracture", joined)
        self.assertIn("bone mass pulmonary nodules", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_osteosarcoma_is_not_pulmonary_nodules(self):
        b = analyze("cat", "osteosarcoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline osteosarcoma", loc)
        self.assertIn("not pulmonary-nodules-alone", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mammary_carcinoma_is_not_a_cyst_and_home(self):
        b = analyze("dog", "mammary adenocarcinoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine mammary carcinoma", loc)
        self.assertIn("not a cyst-and-home", loc)
        self.assertIn("not pulmonary-nodules-alone", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mst table", joined)
        self.assertIn("ohe table", joined)
        self.assertIn("fna a benign rule-out", joined)
        self.assertIn("inflammatory mammary carcinoma mastitis", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_mammary_carcinoma_fires(self):
        b = analyze("cat", "mammary carcinoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline mammary carcinoma", loc)
        self.assertIn("not a cyst-and-home", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_inflammatory_mammary_is_not_mastitis_alone(self):
        b = analyze("dog", "inflammatory mammary carcinoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine mammary carcinoma", loc)
        self.assertIn("not a cyst-and-home", loc)
        self.assertNotIn("name the gland or the uterus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mastitis_is_not_mammary_carcinoma(self):
        b = analyze("dog", "mastitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("name the gland or the uterus", loc)
        self.assertNotIn("canine mammary carcinoma", loc)
        self.assertNotIn("not a cyst-and-home", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_mammary_tumor_is_not_carcinoma(self):
        b = analyze("dog", "mammary tumor, mammary swelling")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mammary carcinoma", loc)
        self.assertNotIn("not a cyst-and-home", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_mammary_carcinoma(self):
        b = analyze("horse", "mammary adenocarcinoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mammary carcinoma", loc)
        self.assertNotIn("feline mammary carcinoma", loc)
        self.assertNotIn("not a cyst-and-home", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_multiple_nodules_plus_mammary_concatenates(self):
        b = analyze("dog", "mammary carcinoma, multiple pulmonary nodules")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine mammary carcinoma", loc)
        self.assertIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mastitis_plus_inflammatory_mammary_concatenates(self):
        b = analyze("dog", "inflammatory mammary carcinoma, mastitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine mammary carcinoma", loc)
        self.assertIn("name the gland or the uterus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ibd_is_not_steroid_responsive_diarrhea(self):
        b = analyze("cat", "IBD")
        loc = b["localization"].lower()
        self.assertIn("feline ibd vs gi lymphoma", loc)
        self.assertIn("not a steroid-responsive diarrhea", loc)
        self.assertNotIn("not a chop table", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("pred table", joined)
        self.assertIn("chlorambucil table", joined)
        self.assertIn("pred ibd first", joined)
        self.assertIn("skip the ileum", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_alimentary_lymphoma_concatenates_with_306(self):
        b = analyze("cat", "alimentary lymphoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline ibd vs gi lymphoma", loc)
        self.assertIn("not a steroid-responsive diarrhea", loc)
        self.assertIn("feline lymphoma", loc)
        self.assertIn("not a chop table", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_chronic_enteropathy_fires(self):
        b = analyze("dog", "chronic enteropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine chronic enteropathy", loc)
        self.assertIn("not a steroid-responsive diarrhea", loc)
        self.assertNotIn("feline ibd vs gi lymphoma", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_lymphoma_is_not_ibd_vs_gi(self):
        b = analyze("cat", "lymphoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline lymphoma", loc)
        self.assertIn("not a chop table", loc)
        self.assertNotIn("feline ibd vs gi lymphoma", loc)
        self.assertNotIn("not a steroid-responsive diarrhea", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_vomiting_diarrhea_is_not_ibd(self):
        b = analyze("cat", "vomiting, diarrhea")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline ibd vs gi lymphoma", loc)
        self.assertNotIn("not a steroid-responsive diarrhea", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ple_is_not_ibd_vs_gi(self):
        b = analyze("dog", "protein-losing enteropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("protein-losing enteropathy", loc)
        self.assertNotIn("canine chronic enteropathy", loc)
        self.assertNotIn("not a steroid-responsive diarrhea", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_ibd(self):
        b = analyze("horse", "IBD")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline ibd vs gi lymphoma", loc)
        self.assertNotIn("canine chronic enteropathy", loc)
        self.assertNotIn("not a steroid-responsive diarrhea", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ckd_is_not_a_fluids_only_night(self):
        b = analyze("cat", "CKD")
        loc = b["localization"].lower()
        self.assertIn("feline ckd", loc)
        self.assertIn("not a fluids-only night", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("iris creatinine table", joined)
        self.assertIn("phosphorus binder table", joined)
        self.assertIn("fluids-only night", joined)
        self.assertIn("stage on one dehydrated creatinine", joined)
        self.assertIn("skip bp and upc", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_chronic_kidney_fires(self):
        b = analyze("dog", "chronic kidney disease")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ckd", loc)
        self.assertIn("not a fluids-only night", loc)
        self.assertNotIn("feline ckd", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_iris_ckd_fires(self):
        b = analyze("cat", "IRIS CKD")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline ckd", loc)
        self.assertIn("not a fluids-only night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pupd_is_not_ckd(self):
        b = analyze("cat", "PU/PD, weight loss")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline ckd", loc)
        self.assertNotIn("not a fluids-only night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_creatinine_azotemia_is_not_ckd(self):
        b = analyze("cat", "creatinine, azotemia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline ckd", loc)
        self.assertNotIn("not a fluids-only night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hyperthyroid_plus_ckd_concatenates(self):
        b = analyze("cat", "hyperthyroidism, CKD")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline hyperthyroidism", loc)
        self.assertIn("feline ckd", loc)
        self.assertIn("not a fluids-only night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ckd_plus_nsaid_still_holds(self):
        b = analyze("cat", "CKD, meloxicam")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline ckd", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("still no nsaid", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_ckd(self):
        b = analyze("horse", "CKD")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline ckd", loc)
        self.assertNotIn("canine ckd", loc)
        self.assertNotIn("not a fluids-only night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_pancreatitis_is_not_a_snap_alone(self):
        b = analyze("dog", "pancreatitis")
        loc = b["localization"].lower()
        self.assertIn("canine pancreatitis", loc)
        self.assertIn("not a snap-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("snap cutoff", joined)
        self.assertIn("fluid table", joined)
        self.assertIn("snap-alone", joined)
        self.assertIn("diagnose on snap without signs", joined)
        self.assertIn("antibiotics for uncomplicated", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_pancreatitis_stays_forman_not_canine_snap(self):
        b = analyze("cat", "pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pancreatitis", loc)
        self.assertNotIn("not a snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_vomiting_is_not_pancreatitis(self):
        b = analyze("dog", "vomiting, diarrhea")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pancreatitis", loc)
        self.assertNotIn("not a snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_snap_cpl_without_pancreatitis_is_not_this_loc(self):
        b = analyze("dog", "SNAP cPL")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pancreatitis", loc)
        self.assertNotIn("not a snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_epi_is_not_pancreatitis_snap(self):
        b = analyze("dog", "exocrine pancreatic insufficiency")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine epi", loc)
        self.assertIn("not a bland-diet", loc)
        self.assertNotIn("canine pancreatitis", loc)
        self.assertNotIn("not a snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_epi_is_not_a_bland_diet(self):
        b = analyze("dog", "exocrine pancreatic insufficiency")
        loc = b["localization"].lower()
        self.assertIn("canine epi", loc)
        self.assertIn("not a bland-diet", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("tli cutoff", joined)
        self.assertIn("enzyme table", joined)
        self.assertIn("bland-diet", joined)
        self.assertIn("chicken and rice without enzymes", joined)
        self.assertIn("fecal elastase", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tli_fires_epi(self):
        b = analyze("dog", "TLI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine epi", loc)
        self.assertIn("not a bland-diet", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_pancreatic_insufficiency_fires(self):
        b = analyze("cat", "pancreatic insufficiency")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline epi", loc)
        self.assertIn("not a bland-diet", loc)
        self.assertNotIn("canine epi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_diarrhea_is_not_epi(self):
        b = analyze("dog", "diarrhea, weight loss")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine epi", loc)
        self.assertNotIn("not a bland-diet", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_give_epi_is_not_exocrine(self):
        b = analyze("dog", "anaphylaxis, give epi")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine epi", loc)
        self.assertNotIn("not a bland-diet", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ple_plus_tli_concatenates(self):
        b = analyze("dog", "protein-losing enteropathy, TLI")
        loc = (b["localization"] or "").lower()
        self.assertIn("protein-losing enteropathy", loc)
        self.assertIn("canine epi", loc)
        self.assertIn("not a bland-diet", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_epi(self):
        b = analyze("horse", "pancreatic insufficiency")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine epi", loc)
        self.assertNotIn("feline epi", loc)
        self.assertNotIn("not a bland-diet", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_tracheal_collapse_is_not_a_lasix_night(self):
        b = analyze("dog", "tracheal collapse")
        loc = b["localization"].lower()
        self.assertIn("canine tracheal collapse", loc)
        self.assertIn("not a lasix night", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stent table", joined)
        self.assertIn("cough-suppressant table", joined)
        self.assertIn("lasix night", joined)
        self.assertIn("honking yorkie as chf", joined)
        self.assertIn("stent will stop the cough", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_collapsing_trachea_fires(self):
        b = analyze("dog", "collapsing trachea")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tracheal collapse", loc)
        self.assertIn("not a lasix night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tracheomalacia_fires(self):
        b = analyze("dog", "tracheomalacia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tracheal collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cough_is_not_tracheal_collapse(self):
        b = analyze("dog", "cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tracheal collapse", loc)
        self.assertNotIn("not a lasix night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_collapse_plus_lasix_without_chf_holds(self):
        b = analyze("dog", "tracheal collapse, Lasix")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tracheal collapse", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("furosemide for tracheal collapse", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tracheal_collapse_plus_chf_concatenates(self):
        b = analyze("dog", "tracheal collapse, CHF")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tracheal collapse", loc)
        self.assertIn("not a lasix night", loc)
        self.assertTrue("chf" in loc or "cardiogenic" in loc or "pulmonary edema" in loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_tracheal_collapse(self):
        b = analyze("cat", "tracheal collapse")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tracheal collapse", loc)
        self.assertNotIn("not a lasix night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_tracheal_collapse(self):
        b = analyze("horse", "tracheal collapse")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tracheal collapse", loc)
        self.assertNotIn("not a lasix night", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_boas_is_not_a_wait_and_see_stertor(self):
        b = analyze("dog", "BOAS")
        loc = b["localization"].lower()
        self.assertIn("canine boas", loc)
        self.assertIn("not a wait-and-see stertor", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stenotic-nares grade table", joined)
        self.assertIn("sedative table", joined)
        self.assertIn("wait-and-see stertor", joined)
        self.assertIn("cute snore", joined)
        self.assertIn("anatomy repair", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_elongated_soft_palate_fires(self):
        b = analyze("dog", "elongated soft palate")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine boas", loc)
        self.assertIn("not a wait-and-see stertor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_stenotic_nares_fires(self):
        b = analyze("dog", "stenotic nares")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine boas", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_brachycephalic_airway_fires(self):
        b = analyze("dog", "brachycephalic airway")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine boas", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_stertor_is_not_boas(self):
        b = analyze("dog", "stertor")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine boas", loc)
        self.assertNotIn("not a wait-and-see stertor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pug_is_not_boas(self):
        b = analyze("dog", "pug")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine boas", loc)
        self.assertNotIn("not a wait-and-see stertor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_boas_plus_collapse_concatenates(self):
        b = analyze("dog", "BOAS, tracheal collapse")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine boas", loc)
        self.assertIn("not a wait-and-see stertor", loc)
        self.assertIn("canine tracheal collapse", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_boas(self):
        b = analyze("horse", "BOAS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine boas", loc)
        self.assertNotIn("feline boas", loc)
        self.assertNotIn("not a wait-and-see stertor", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_megaesophagus_is_not_a_pneumonia_alone(self):
        b = analyze("dog", "megaesophagus")
        loc = b["localization"].lower()
        self.assertIn("canine megaesophagus", loc)
        self.assertIn("not a pneumonia-alone", loc)
        self.assertNotIn("congenital megaesophagus", loc)
        self.assertNotIn("regurgitation", loc)
        self.assertNotIn("aspiration pneumonia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("barium table", joined)
        self.assertIn("metoclopramide table", joined)
        self.assertIn("pneumonia-alone", joined)
        self.assertIn("kennel cough", joined)
        self.assertIn("upright feeding", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_megaesophagus_fires(self):
        b = analyze("cat", "megaesophagus")
        loc = b["localization"].lower()
        self.assertIn("feline megaesophagus", loc)
        self.assertIn("not a pneumonia-alone", loc)
        self.assertNotIn("canine megaesophagus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_megaoesophagus_spelling_fires(self):
        b = analyze("dog", "megaoesophagus")
        loc = b["localization"].lower()
        self.assertIn("canine megaesophagus", loc)
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_congenital_megaesophagus_concatenates_320(self):
        b = analyze("dog", "congenital megaesophagus")
        loc = b["localization"].lower()
        self.assertIn("congenital megaesophagus", loc)
        self.assertIn("canine megaesophagus", loc)
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mg_plus_megaesophagus_concatenates(self):
        b = analyze("dog", "myasthenia gravis, megaesophagus")
        loc = b["localization"].lower()
        self.assertIn("myasthenia", loc)
        self.assertIn("canine megaesophagus", loc)
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_regurgitation_is_not_megaeso(self):
        b = analyze("dog", "regurgitation")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine megaesophagus", loc)
        self.assertNotIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_aspiration_pneumonia_is_not_megaeso(self):
        b = analyze("dog", "aspiration pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine megaesophagus", loc)
        self.assertNotIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_megaeso(self):
        b = analyze("horse", "megaesophagus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine megaesophagus", loc)
        self.assertNotIn("feline megaesophagus", loc)
        self.assertNotIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_vascular_ring_is_not_a_megaesophagus_alone(self):
        b = analyze("dog", "PRAA")
        loc = b["localization"].lower()
        self.assertIn("canine vascular ring", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine megaesophagus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("barium table", joined)
        self.assertIn("ligation table", joined)
        self.assertIn("megaesophagus-alone", joined)
        self.assertIn("weaning", joined)
        self.assertIn("ligamentum", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_persistent_right_aortic_arch_fires(self):
        b = analyze("dog", "persistent right aortic arch")
        loc = b["localization"].lower()
        self.assertIn("canine vascular ring", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_double_aortic_arch_fires(self):
        b = analyze("dog", "double aortic arch")
        loc = b["localization"].lower()
        self.assertIn("canine vascular ring", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_vascular_ring_fires(self):
        b = analyze("cat", "vascular ring")
        loc = b["localization"].lower()
        self.assertIn("feline vascular ring", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine vascular ring", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_megaesophagus_plus_praa_concatenates(self):
        b = analyze("dog", "megaesophagus, PRAA")
        loc = b["localization"].lower()
        self.assertIn("canine megaesophagus", loc)
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIn("canine vascular ring", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_regurgitation_is_not_praa(self):
        b = analyze("dog", "regurgitation")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine vascular ring", loc)
        self.assertNotIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_german_shepherd_is_not_praa(self):
        b = analyze("dog", "German Shepherd")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine vascular ring", loc)
        self.assertNotIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_praa(self):
        b = analyze("horse", "PRAA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine vascular ring", loc)
        self.assertNotIn("feline vascular ring", loc)
        self.assertNotIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_esophageal_fb_is_not_a_megaesophagus_alone(self):
        b = analyze("dog", "esophageal foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal fb", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine megaesophagus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("barium table", joined)
        self.assertIn("endoscopic-retrieval table", joined)
        self.assertIn("gagging", joined)
        self.assertIn("tonight", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_esophageal_fb_abbreviation_fires(self):
        b = analyze("dog", "esophageal FB")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal fb", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bone_in_esophagus_fires(self):
        b = analyze("dog", "bone in the esophagus")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal fb", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_esophageal_fb_fires(self):
        b = analyze("cat", "esophageal foreign body")
        loc = b["localization"].lower()
        self.assertIn("feline esophageal fb", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine esophageal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_megaesophagus_plus_esophageal_fb_concatenates(self):
        b = analyze("dog", "megaesophagus, esophageal foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine megaesophagus", loc)
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIn("canine esophageal fb", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_foreign_body_is_not_esofb(self):
        b = analyze("dog", "foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophageal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_linear_foreign_body_is_not_esofb(self):
        b = analyze("dog", "linear foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophageal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_esofb(self):
        b = analyze("horse", "esophageal foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophageal fb", loc)
        self.assertNotIn("feline esophageal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_esophageal_stricture_is_not_a_megaesophagus_alone(self):
        b = analyze("dog", "esophageal stricture")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal stricture", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine megaesophagus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("balloon-dilation table", joined)
        self.assertIn("barium table", joined)
        self.assertIn("gagging", joined)
        self.assertIn("balloon", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_esophageal_stenosis_fires(self):
        b = analyze("dog", "esophageal stenosis")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal stricture", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_esophageal_stricture_fires(self):
        b = analyze("cat", "oesophageal stricture")
        loc = b["localization"].lower()
        self.assertIn("feline esophageal stricture", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine esophageal stricture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_esophageal_fb_plus_stricture_concatenates(self):
        b = analyze("dog", "esophageal foreign body, esophageal stricture")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal fb", loc)
        self.assertIn("canine esophageal stricture", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_stricture_is_not_esostr(self):
        b = analyze("dog", "stricture")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophageal stricture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_urethral_stricture_is_not_esostr(self):
        b = analyze("dog", "urethral stricture")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophageal stricture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_doxycycline_is_not_esostr(self):
        b = analyze("cat", "doxycycline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline esophageal stricture", loc)
        self.assertNotIn("canine esophageal stricture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_esostr(self):
        b = analyze("horse", "esophageal stricture")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophageal stricture", loc)
        self.assertNotIn("feline esophageal stricture", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_esophagitis_is_not_a_megaesophagus_alone(self):
        b = analyze("dog", "esophagitis")
        loc = b["localization"].lower()
        self.assertIn("canine esophagitis", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine megaesophagus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("sucralfate table", joined)
        self.assertIn("omeprazole table", joined)
        self.assertIn("gagging", joined)
        self.assertIn("endoscopy", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_oesophagitis_spelling_fires(self):
        b = analyze("dog", "oesophagitis")
        loc = b["localization"].lower()
        self.assertIn("canine esophagitis", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_esophagitis_fires(self):
        b = analyze("cat", "esophagitis")
        loc = b["localization"].lower()
        self.assertIn("feline esophagitis", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_stricture_plus_esophagitis_concatenates(self):
        b = analyze("dog", "esophageal stricture, esophagitis")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal stricture", loc)
        self.assertIn("canine esophagitis", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_regurgitation_is_not_esophagitis(self):
        b = analyze("dog", "regurgitation")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_reflux_is_not_esophagitis(self):
        b = analyze("dog", "gastroesophageal reflux")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_esophagitis(self):
        b = analyze("horse", "esophagitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine esophagitis", loc)
        self.assertNotIn("feline esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cricopharyngeal_is_not_a_megaesophagus_alone(self):
        b = analyze("dog", "cricopharyngeal achalasia")
        loc = b["localization"].lower()
        self.assertIn("canine cricopharyngeal achalasia", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine megaesophagus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("myectomy table", joined)
        self.assertIn("barium table", joined)
        self.assertIn("weaning", joined)
        self.assertIn("fluoro", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cricopharyngeal_dysphagia_fires(self):
        b = analyze("dog", "cricopharyngeal dysphagia")
        loc = b["localization"].lower()
        self.assertIn("canine cricopharyngeal achalasia", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cricopharyngeal_myectomy_fires(self):
        b = analyze("dog", "cricopharyngeal myectomy")
        loc = b["localization"].lower()
        self.assertIn("canine cricopharyngeal achalasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_esophagitis_plus_cricoph_concatenates(self):
        b = analyze("dog", "esophagitis, cricopharyngeal achalasia")
        loc = b["localization"].lower()
        self.assertIn("canine esophagitis", loc)
        self.assertIn("canine cricopharyngeal achalasia", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dysphagia_is_not_cricoph(self):
        b = analyze("dog", "dysphagia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cricopharyngeal achalasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_achalasia_is_not_cricoph(self):
        b = analyze("dog", "achalasia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cricopharyngeal achalasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_is_not_cricoph(self):
        b = analyze("cat", "cricopharyngeal achalasia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cricopharyngeal achalasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cricoph(self):
        b = analyze("horse", "cricopharyngeal achalasia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cricopharyngeal achalasia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_hiatal_hernia_is_not_a_megaesophagus_alone(self):
        b = analyze("dog", "hiatal hernia")
        loc = b["localization"].lower()
        self.assertIn("canine hiatal hernia", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine megaesophagus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("fundoplication table", joined)
        self.assertIn("barium table", joined)
        self.assertIn("brachycephalic vomit", joined)
        self.assertIn("fluoro", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hiatus_hernia_spelling_fires(self):
        b = analyze("dog", "hiatus hernia")
        loc = b["localization"].lower()
        self.assertIn("canine hiatal hernia", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_hiatal_hernia_fires(self):
        b = analyze("cat", "hiatal hernia")
        loc = b["localization"].lower()
        self.assertIn("feline hiatal hernia", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertNotIn("canine hiatal hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_megaesophagus_plus_hiatal_concatenates(self):
        b = analyze("dog", "megaesophagus, hiatal hernia")
        loc = b["localization"].lower()
        self.assertIn("canine megaesophagus", loc)
        self.assertIn("canine hiatal hernia", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_boas_plus_hiatal_concatenates(self):
        b = analyze("dog", "BOAS, hiatal hernia")
        loc = b["localization"].lower()
        self.assertIn("canine boas", loc)
        self.assertIn("canine hiatal hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hernia_is_not_hiatal(self):
        b = analyze("dog", "hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hiatal hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_umbilical_hernia_is_not_hiatal(self):
        b = analyze("dog", "umbilical hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hiatal hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_hiatal(self):
        b = analyze("horse", "hiatal hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hiatal hernia", loc)
        self.assertNotIn("feline hiatal hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_ppdh_is_not_a_hiatal_alone(self):
        b = analyze("dog", "PPDH")
        loc = b["localization"].lower()
        self.assertIn("canine ppdh", loc)
        self.assertIn("not a hiatal-alone", loc)
        self.assertNotIn("canine hiatal hernia", loc)
        self.assertNotIn("canine traumatic dh", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mesh table", joined)
        self.assertIn("tamponade", joined)
        self.assertIn("globoid heart", joined)
        self.assertIn("herniorrhaphy", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_peritoneopericardial_fires(self):
        b = analyze("dog", "peritoneopericardial hernia")
        loc = b["localization"].lower()
        self.assertIn("canine ppdh", loc)
        self.assertIn("not a hiatal-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pericardiodiaphragmatic_is_not_tamponade_tap(self):
        b = analyze("dog", "pericardiodiaphragmatic hernia")
        loc = b["localization"].lower()
        self.assertIn("canine ppdh", loc)
        self.assertNotIn("obstructive shock", loc)
        self.assertNotIn("canine traumatic dh", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not tap named ppdh as tamponade", joined)
        self.assertNotIn("pericardiocentesis is the treatment", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ppdh_fires(self):
        b = analyze("cat", "PPDH")
        loc = b["localization"].lower()
        self.assertIn("feline ppdh", loc)
        self.assertIn("not a hiatal-alone", loc)
        self.assertNotIn("canine ppdh", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hiatal_plus_ppdh_concatenates(self):
        b = analyze("dog", "hiatal hernia, PPDH")
        loc = b["localization"].lower()
        self.assertIn("canine hiatal hernia", loc)
        self.assertIn("canine ppdh", loc)
        self.assertIn("not a hiatal-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hernia_is_not_ppdh(self):
        b = analyze("dog", "hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ppdh", loc)
        self.assertNotIn("not a hiatal-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_diaphragmatic_hernia_is_not_ppdh(self):
        b = analyze("dog", "diaphragmatic hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ppdh", loc)
        self.assertNotIn("not a hiatal-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_ppdh(self):
        b = analyze("horse", "PPDH")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ppdh", loc)
        self.assertNotIn("feline ppdh", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_traumatic_dh_is_not_a_ppdh_alone(self):
        b = analyze("dog", "diaphragmatic hernia")
        loc = b["localization"].lower()
        self.assertIn("canine traumatic dh", loc)
        self.assertIn("not a ppdh-alone", loc)
        self.assertNotIn("canine ppdh", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("re-expansion", joined)
        self.assertIn("bruise", joined)
        self.assertIn("stabilize", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_traumatic_dh_alias_fires(self):
        b = analyze("dog", "traumatic DH")
        loc = b["localization"].lower()
        self.assertIn("canine traumatic dh", loc)
        self.assertIn("not a ppdh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ruptured_diaphragm_fires(self):
        b = analyze("dog", "ruptured diaphragm")
        loc = b["localization"].lower()
        self.assertIn("canine traumatic dh", loc)
        self.assertIn("not a ppdh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_traumatic_dh_fires(self):
        b = analyze("cat", "diaphragmatic hernia")
        loc = b["localization"].lower()
        self.assertIn("feline traumatic dh", loc)
        self.assertIn("not a ppdh-alone", loc)
        self.assertNotIn("canine traumatic dh", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ppdh_plus_diaphragmatic_hernia_concatenates(self):
        b = analyze("dog", "PPDH, diaphragmatic hernia")
        loc = b["localization"].lower()
        self.assertIn("canine ppdh", loc)
        self.assertIn("canine traumatic dh", loc)
        self.assertIn("not a ppdh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_peritoneopericardial_diaphragmatic_stays_ppdh(self):
        b = analyze("dog", "peritoneopericardial diaphragmatic hernia")
        loc = b["localization"].lower()
        self.assertIn("canine ppdh", loc)
        self.assertNotIn("canine traumatic dh", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hernia_is_not_traumatic_dh(self):
        b = analyze("dog", "hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine traumatic dh", loc)
        self.assertNotIn("not a ppdh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_traumatic_dh(self):
        b = analyze("horse", "diaphragmatic hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine traumatic dh", loc)
        self.assertNotIn("feline traumatic dh", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_umbilical_hernia_is_not_a_dh_alone(self):
        b = analyze("dog", "umbilical hernia")
        loc = b["localization"].lower()
        self.assertIn("canine umbilical hernia", loc)
        self.assertIn("not a dh-alone", loc)
        self.assertNotIn("canine traumatic dh", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mesh table", joined)
        self.assertIn("cosmetic navel", joined)
        self.assertIn("cryptorchid", joined)
        self.assertIn("incarceration", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_umbilical_hernia_fires(self):
        b = analyze("cat", "umbilical hernia")
        loc = b["localization"].lower()
        self.assertIn("feline umbilical hernia", loc)
        self.assertIn("not a dh-alone", loc)
        self.assertNotIn("canine umbilical hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dh_plus_umbilical_concatenates(self):
        b = analyze("dog", "diaphragmatic hernia, umbilical hernia")
        loc = b["localization"].lower()
        self.assertIn("canine traumatic dh", loc)
        self.assertIn("canine umbilical hernia", loc)
        self.assertIn("not a dh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ppdh_plus_umbilical_concatenates(self):
        b = analyze("dog", "PPDH, umbilical hernia")
        loc = b["localization"].lower()
        self.assertIn("canine ppdh", loc)
        self.assertIn("canine umbilical hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hernia_is_not_umbilical(self):
        b = analyze("dog", "hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine umbilical hernia", loc)
        self.assertNotIn("not a dh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_navel_alone_is_not_umbilical(self):
        b = analyze("dog", "navel, umbilicus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine umbilical hernia", loc)
        self.assertNotIn("not a dh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_inguinal_hernia_is_not_umbilical(self):
        b = analyze("dog", "inguinal hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine umbilical hernia", loc)
        self.assertNotIn("not a dh-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_umbilical(self):
        b = analyze("horse", "umbilical hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine umbilical hernia", loc)
        self.assertNotIn("feline umbilical hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_inguinal_hernia_is_not_an_umbilical_alone(self):
        b = analyze("dog", "inguinal hernia")
        loc = b["localization"].lower()
        self.assertIn("canine inguinal hernia", loc)
        self.assertIn("not an umbilical-alone", loc)
        self.assertNotIn("canine umbilical hernia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mesh table", joined)
        self.assertIn("lymph node", joined)
        self.assertIn("uterus", joined)
        self.assertIn("strangulat", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_scrotal_hernia_fires_inguinal(self):
        b = analyze("dog", "scrotal hernia")
        loc = b["localization"].lower()
        self.assertIn("canine inguinal hernia", loc)
        self.assertIn("not an umbilical-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_inguinal_hernia_fires(self):
        b = analyze("cat", "inguinal hernia")
        loc = b["localization"].lower()
        self.assertIn("feline inguinal hernia", loc)
        self.assertIn("not an umbilical-alone", loc)
        self.assertNotIn("canine inguinal hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_umbilical_plus_inguinal_concatenates(self):
        b = analyze("dog", "umbilical hernia, inguinal hernia")
        loc = b["localization"].lower()
        self.assertIn("canine umbilical hernia", loc)
        self.assertIn("canine inguinal hernia", loc)
        self.assertIn("not an umbilical-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hernia_is_not_inguinal(self):
        b = analyze("dog", "hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine inguinal hernia", loc)
        self.assertNotIn("not an umbilical-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_inguinal_word_alone_is_not_hernia(self):
        b = analyze("dog", "inguinal lymph node")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine inguinal hernia", loc)
        self.assertNotIn("not an umbilical-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_inguinal(self):
        b = analyze("horse", "inguinal hernia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine inguinal hernia", loc)
        self.assertNotIn("feline inguinal hernia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_linear_fb_is_not_an_esophageal_fb_alone(self):
        b = analyze("dog", "linear foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine linear fb", loc)
        self.assertIn("not an esophageal-fb-alone", loc)
        self.assertNotIn("canine esophageal fb", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("yank", joined)
        self.assertIn("enterotomy table", joined)
        self.assertIn("hairball", joined)
        self.assertIn("tongue", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_string_under_tongue_fires_linear_fb(self):
        b = analyze("cat", "string under the tongue")
        loc = b["localization"].lower()
        self.assertIn("feline linear fb", loc)
        self.assertIn("not an esophageal-fb-alone", loc)
        self.assertNotIn("canine linear fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_linear_fb_alias_fires(self):
        b = analyze("dog", "linear FB")
        loc = b["localization"].lower()
        self.assertIn("canine linear fb", loc)
        self.assertIn("not an esophageal-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_esofb_plus_linear_concatenates(self):
        b = analyze("dog", "esophageal foreign body, linear foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine esophageal fb", loc)
        self.assertIn("canine linear fb", loc)
        self.assertIn("not an esophageal-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_foreign_body_is_not_linear_fb(self):
        b = analyze("dog", "foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine linear fb", loc)
        self.assertNotIn("not an esophageal-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_string_alone_is_not_linear_fb(self):
        b = analyze("cat", "string")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline linear fb", loc)
        self.assertNotIn("not an esophageal-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_linear_fb(self):
        b = analyze("horse", "linear foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine linear fb", loc)
        self.assertNotIn("feline linear fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_intussusception_is_not_a_linear_fb_alone(self):
        b = analyze("dog", "intussusception")
        loc = b["localization"].lower()
        self.assertIn("canine intussusception", loc)
        self.assertIn("not a linear-fb-alone", loc)
        self.assertNotIn("canine linear fb", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("barium table", joined)
        self.assertIn("ahds", joined)
        self.assertIn("parvo", joined)
        self.assertIn("target us", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_telescoping_bowel_fires_intussusception(self):
        b = analyze("dog", "telescoping bowel")
        loc = b["localization"].lower()
        self.assertIn("canine intussusception", loc)
        self.assertIn("not a linear-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ileocecocolic_intussusception_fires(self):
        b = analyze("dog", "ileocecocolic intussusception")
        loc = b["localization"].lower()
        self.assertIn("canine intussusception", loc)
        self.assertIn("not a linear-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_intussusception_fires(self):
        b = analyze("cat", "intussusception")
        loc = b["localization"].lower()
        self.assertIn("feline intussusception", loc)
        self.assertIn("not a linear-fb-alone", loc)
        self.assertNotIn("canine intussusception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_linear_fb_plus_intussusception_concatenates(self):
        b = analyze("dog", "linear foreign body, intussusception")
        loc = b["localization"].lower()
        self.assertIn("canine linear fb", loc)
        self.assertIn("canine intussusception", loc)
        self.assertIn("not a linear-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_linear_fb_is_not_intussusception(self):
        b = analyze("dog", "linear foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine linear fb", loc)
        self.assertNotIn("canine intussusception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_foreign_body_is_not_intussusception(self):
        b = analyze("dog", "foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine intussusception", loc)
        self.assertNotIn("not a linear-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_intussusception(self):
        b = analyze("horse", "intussusception")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine intussusception", loc)
        self.assertNotIn("feline intussusception", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_mesenteric_volvulus_is_not_an_intussusception_alone(self):
        b = analyze("dog", "mesenteric volvulus")
        loc = b["localization"].lower()
        self.assertIn("canine mesenteric volvulus", loc)
        self.assertIn("not an intussusception-alone", loc)
        self.assertNotIn("canine intussusception", loc)
        self.assertNotIn("gastric volvulus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mortality table", joined)
        self.assertIn("ileus", joined)
        self.assertIn("gdv", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_intestinal_volvulus_fires_mvolv(self):
        b = analyze("dog", "intestinal volvulus")
        loc = b["localization"].lower()
        self.assertIn("canine mesenteric volvulus", loc)
        self.assertIn("not an intussusception-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mesenteric_torsion_fires_mvolv(self):
        b = analyze("dog", "mesenteric torsion")
        loc = b["localization"].lower()
        self.assertIn("canine mesenteric volvulus", loc)
        self.assertIn("not an intussusception-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_mesenteric_volvulus_fires(self):
        b = analyze("cat", "mesenteric volvulus")
        loc = b["localization"].lower()
        self.assertIn("feline mesenteric volvulus", loc)
        self.assertIn("not an intussusception-alone", loc)
        self.assertNotIn("canine mesenteric volvulus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_intussusception_plus_mvolv_concatenates(self):
        b = analyze("dog", "intussusception, mesenteric volvulus")
        loc = b["localization"].lower()
        self.assertIn("canine intussusception", loc)
        self.assertIn("canine mesenteric volvulus", loc)
        self.assertIn("not an intussusception-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gdv_is_not_mesenteric_volvulus(self):
        b = analyze("dog", "GDV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mesenteric volvulus", loc)
        self.assertNotIn("not an intussusception-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_volvulus_is_not_mvolv(self):
        b = analyze("dog", "volvulus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mesenteric volvulus", loc)
        self.assertNotIn("not an intussusception-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_mvolv(self):
        b = analyze("horse", "mesenteric volvulus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine mesenteric volvulus", loc)
        self.assertNotIn("feline mesenteric volvulus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_pyloric_stenosis_is_not_a_gdv_alone(self):
        b = analyze("dog", "pyloric stenosis")
        loc = b["localization"].lower()
        self.assertIn("canine pyloric stenosis", loc)
        self.assertIn("not a gdv-alone", loc)
        self.assertNotIn("gastric volvulus", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("pyloroplasty table", joined)
        self.assertIn("food bloat", joined)
        self.assertIn("neoplasia", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_pyloric_hypertrophy_fires(self):
        b = analyze("dog", "pyloric hypertrophy")
        loc = b["localization"].lower()
        self.assertIn("canine pyloric stenosis", loc)
        self.assertIn("not a gdv-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_outflow_obstruction_fires_pyloric(self):
        b = analyze("dog", "gastric outflow obstruction")
        loc = b["localization"].lower()
        self.assertIn("canine pyloric stenosis", loc)
        self.assertIn("not a gdv-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_pyloric_stenosis_fires(self):
        b = analyze("cat", "pyloric stenosis")
        loc = b["localization"].lower()
        self.assertIn("feline pyloric stenosis", loc)
        self.assertIn("not a gdv-alone", loc)
        self.assertNotIn("canine pyloric stenosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gdv_plus_pyloric_concatenates(self):
        b = analyze("dog", "GDV, pyloric stenosis")
        loc = b["localization"].lower()
        self.assertIn("gastric volvulus", loc)
        self.assertIn("canine pyloric stenosis", loc)
        self.assertIn("not a gdv-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gdv_is_not_pyloric_stenosis(self):
        b = analyze("dog", "GDV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pyloric stenosis", loc)
        self.assertNotIn("not a gdv-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_stenosis_alone_is_not_pyloric(self):
        b = analyze("dog", "stenosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pyloric stenosis", loc)
        self.assertNotIn("not a gdv-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_pyloric(self):
        b = analyze("horse", "pyloric stenosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pyloric stenosis", loc)
        self.assertNotIn("feline pyloric stenosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_gastric_ulcer_is_not_an_addison_alone(self):
        b = analyze("dog", "gastric ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("not an addison-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("sucralfate table", joined)
        self.assertIn("omeprazole table", joined)
        self.assertIn("nsaid", joined)
        self.assertIn("ahds", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastroduodenal_ulcer_fires(self):
        b = analyze("dog", "gastroduodenal ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("not an addison-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gi_ulcer_fires(self):
        b = analyze("dog", "GI ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("not an addison-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_gastric_ulcer_fires(self):
        b = analyze("cat", "gastric ulcer")
        loc = b["localization"].lower()
        self.assertIn("feline gastric ulcer", loc)
        self.assertIn("not an addison-alone", loc)
        self.assertNotIn("canine gastric ulcer", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_addison_plus_gastric_ulcer_concatenates(self):
        b = analyze("dog", "Addison, gastric ulcer")
        loc = b["localization"].lower()
        self.assertIn("mineralocorticoid", loc)
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("not an addison-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_addison_is_not_gastric_ulcer(self):
        b = analyze("dog", "Addison")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gastric ulcer", loc)
        self.assertNotIn("not an addison-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ulcer_is_not_gastric(self):
        b = analyze("dog", "ulcer")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gastric ulcer", loc)
        self.assertNotIn("not an addison-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_gastric_ulcer(self):
        b = analyze("horse", "gastric ulcer")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gastric ulcer", loc)
        self.assertNotIn("feline gastric ulcer", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_gi_perforation_is_not_an_ulcer_alone(self):
        b = analyze("dog", "GI perforation")
        loc = b["localization"].lower()
        self.assertIn("canine gi perforation", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertNotIn("canine gastric ulcer", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("60% mortality table", joined)
        self.assertIn("acid suppression", joined)
        self.assertIn("explore", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_perforated_ulcer_fires_giperf(self):
        b = analyze("dog", "perforated ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gi perforation", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_septic_peritonitis_gut_leak_fires(self):
        b = analyze("dog", "septic peritonitis from a gut leak")
        loc = b["localization"].lower()
        self.assertIn("canine gi perforation", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_gi_perforation_fires(self):
        b = analyze("cat", "GI perforation")
        loc = b["localization"].lower()
        self.assertIn("feline gi perforation", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertNotIn("canine gi perforation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_ulcer_plus_perforation_concatenates(self):
        b = analyze("dog", "gastric ulcer, GI perforation")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("canine gi perforation", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_ulcer_is_not_perforation(self):
        b = analyze("dog", "gastric ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertNotIn("canine gi perforation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_septic_peritonitis_alone_is_not_giperf(self):
        b = analyze("dog", "septic peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gi perforation", loc)
        self.assertNotIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_giperf(self):
        b = analyze("horse", "GI perforation")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gi perforation", loc)
        self.assertNotIn("feline gi perforation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_gastritis_is_not_an_ulcer_alone(self):
        b = analyze("dog", "gastritis")
        loc = b["localization"].lower()
        self.assertIn("canine gastritis", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertNotIn("canine gastric ulcer", loc)
        self.assertNotIn("canine gi perforation", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("sucralfate", joined)
        self.assertIn("helicobacter", joined)
        self.assertIn("biopsy", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_helicobacter_gastritis_fires(self):
        b = analyze("dog", "Helicobacter gastritis")
        loc = b["localization"].lower()
        self.assertIn("canine gastritis", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_inflammation_fires_gastritis(self):
        b = analyze("dog", "gastric inflammation")
        loc = b["localization"].lower()
        self.assertIn("canine gastritis", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_gastritis_fires(self):
        b = analyze("cat", "gastritis")
        loc = b["localization"].lower()
        self.assertIn("feline gastritis", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertNotIn("canine gastritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastritis_plus_ulcer_concatenates(self):
        b = analyze("dog", "gastritis, gastric ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("canine gastritis", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_ulcer_is_not_gastritis(self):
        b = analyze("dog", "gastric ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertNotIn("canine gastritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastroenteritis_is_not_gastritis(self):
        b = analyze("dog", "gastroenteritis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gastritis", loc)
        self.assertNotIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_gastritis(self):
        b = analyze("horse", "gastritis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gastritis", loc)
        self.assertNotIn("feline gastritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_helicobacter_is_not_a_gastritis_alone(self):
        b = analyze("dog", "Helicobacter")
        loc = b["localization"].lower()
        self.assertIn("canine helicobacter infection", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertNotIn("canine gastritis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("triple-therapy", joined)
        self.assertIn("healthy", joined)
        self.assertIn("biopsy", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_h_felis_fires_helico(self):
        b = analyze("dog", "H. felis")
        loc = b["localization"].lower()
        self.assertIn("canine helicobacter infection", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_h_canis_fires_helico(self):
        b = analyze("dog", "H. canis")
        loc = b["localization"].lower()
        self.assertIn("canine helicobacter infection", loc)
        self.assertNotIn("brucell", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_helicobacter_fires(self):
        b = analyze("cat", "Helicobacter")
        loc = b["localization"].lower()
        self.assertIn("feline helicobacter infection", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertNotIn("canine helicobacter", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_helicobacter_gastritis_concatenates(self):
        b = analyze("dog", "Helicobacter gastritis")
        loc = b["localization"].lower()
        self.assertIn("canine gastritis", loc)
        self.assertIn("canine helicobacter infection", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastritis_is_not_helicobacter(self):
        b = analyze("dog", "gastritis")
        loc = b["localization"].lower()
        self.assertIn("canine gastritis", loc)
        self.assertNotIn("canine helicobacter infection", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_helicobacter(self):
        b = analyze("horse", "Helicobacter")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine helicobacter", loc)
        self.assertNotIn("feline helicobacter", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_gastric_fb_is_not_a_gastritis_alone(self):
        b = analyze("dog", "gastric foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine gastric fb", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertNotIn("canine gastritis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("36–48", joined)
        self.assertIn("endoscopy", joined)
        self.assertIn("linear", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_stomach_fb_fires_gastfb(self):
        b = analyze("dog", "stomach FB")
        loc = b["localization"].lower()
        self.assertIn("canine gastric fb", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_gastric_fb_fires(self):
        b = analyze("cat", "gastric FB")
        loc = b["localization"].lower()
        self.assertIn("feline gastric fb", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertNotIn("canine gastric fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastritis_plus_gastric_fb_concatenates(self):
        b = analyze("dog", "gastritis, gastric FB")
        loc = b["localization"].lower()
        self.assertIn("canine gastritis", loc)
        self.assertIn("canine gastric fb", loc)
        self.assertIn("not a gastritis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_linear_fb_is_not_gastric_fb(self):
        b = analyze("dog", "linear FB")
        loc = b["localization"].lower()
        self.assertNotIn("canine gastric fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_esophageal_fb_is_not_gastric_fb(self):
        b = analyze("dog", "esophageal FB")
        loc = b["localization"].lower()
        self.assertNotIn("canine gastric fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastritis_is_not_gastric_fb(self):
        b = analyze("dog", "gastritis")
        loc = b["localization"].lower()
        self.assertIn("canine gastritis", loc)
        self.assertNotIn("canine gastric fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_gastric_fb(self):
        b = analyze("horse", "gastric foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine gastric fb", loc)
        self.assertNotIn("feline gastric fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_intestinal_fb_is_not_a_gastric_fb_alone(self):
        b = analyze("dog", "intestinal foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine intestinal fb", loc)
        self.assertIn("not a gastric-fb-alone", loc)
        self.assertNotIn("canine gastric fb", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("36–48", joined)
        self.assertIn("explore", joined)
        self.assertIn("pylorus", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_jejunal_fb_fires_intfb(self):
        b = analyze("dog", "jejunal FB")
        loc = b["localization"].lower()
        self.assertIn("canine intestinal fb", loc)
        self.assertIn("not a gastric-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_small_bowel_fb_fires_intfb(self):
        b = analyze("dog", "small-bowel FB")
        loc = b["localization"].lower()
        self.assertIn("canine intestinal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_intestinal_fb_fires(self):
        b = analyze("cat", "intestinal FB")
        loc = b["localization"].lower()
        self.assertIn("feline intestinal fb", loc)
        self.assertIn("not a gastric-fb-alone", loc)
        self.assertNotIn("canine intestinal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_fb_plus_intestinal_fb_concatenates(self):
        b = analyze("dog", "gastric FB, intestinal FB")
        loc = b["localization"].lower()
        self.assertIn("canine gastric fb", loc)
        self.assertIn("canine intestinal fb", loc)
        self.assertIn("not a gastric-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_fb_is_not_intestinal_fb(self):
        b = analyze("dog", "gastric FB")
        loc = b["localization"].lower()
        self.assertIn("canine gastric fb", loc)
        self.assertNotIn("canine intestinal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_linear_fb_is_not_intestinal_fb(self):
        b = analyze("dog", "linear FB")
        loc = b["localization"].lower()
        self.assertNotIn("canine intestinal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_intestinal_fb(self):
        b = analyze("horse", "intestinal foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine intestinal fb", loc)
        self.assertNotIn("feline intestinal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_colonic_fb_is_not_an_intestinal_fb_alone(self):
        b = analyze("dog", "colonic foreign body")
        loc = b["localization"].lower()
        self.assertIn("canine colonic fb", loc)
        self.assertIn("not an intestinal-fb-alone", loc)
        self.assertNotIn("canine intestinal fb", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("colotomy", joined)
        self.assertIn("endoscopy", joined)
        self.assertIn("incidental", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_rectal_fb_fires_colfb(self):
        b = analyze("dog", "rectal FB")
        loc = b["localization"].lower()
        self.assertIn("canine colonic fb", loc)
        self.assertIn("not an intestinal-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_colon_fb_fires_colfb(self):
        b = analyze("dog", "colon FB")
        loc = b["localization"].lower()
        self.assertIn("canine colonic fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_colonic_fb_fires(self):
        b = analyze("cat", "colonic FB")
        loc = b["localization"].lower()
        self.assertIn("feline colonic fb", loc)
        self.assertIn("not an intestinal-fb-alone", loc)
        self.assertNotIn("canine colonic fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_intestinal_fb_plus_colonic_fb_concatenates(self):
        b = analyze("dog", "intestinal FB, colonic FB")
        loc = b["localization"].lower()
        self.assertIn("canine intestinal fb", loc)
        self.assertIn("canine colonic fb", loc)
        self.assertIn("not an intestinal-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_intestinal_fb_is_not_colonic_fb(self):
        b = analyze("dog", "intestinal FB")
        loc = b["localization"].lower()
        self.assertIn("canine intestinal fb", loc)
        self.assertNotIn("canine colonic fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_fb_is_not_colonic_fb(self):
        b = analyze("dog", "gastric FB")
        loc = b["localization"].lower()
        self.assertIn("canine gastric fb", loc)
        self.assertNotIn("canine colonic fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_colonic_fb(self):
        b = analyze("horse", "colonic foreign body")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine colonic fb", loc)
        self.assertNotIn("feline colonic fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_trichobezoar_is_not_a_gastric_fb_alone(self):
        b = analyze("cat", "trichobezoar")
        loc = b["localization"].lower()
        self.assertIn("feline trichobezoar", loc)
        self.assertIn("not a gastric-fb-alone", loc)
        self.assertNotIn("feline gastric fb", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("laxative", joined)
        self.assertIn("mineral-oil", joined)
        self.assertIn("obstruct", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_hairball_obstruction_fires_tricho(self):
        b = analyze("cat", "hairball obstruction")
        loc = b["localization"].lower()
        self.assertIn("feline trichobezoar", loc)
        self.assertIn("not a gastric-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hairball_fb_fires_tricho(self):
        b = analyze("cat", "hairball FB")
        loc = b["localization"].lower()
        self.assertIn("feline trichobezoar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_trichobezoar_fires(self):
        b = analyze("dog", "trichobezoar")
        loc = b["localization"].lower()
        self.assertIn("canine trichobezoar", loc)
        self.assertIn("not a gastric-fb-alone", loc)
        self.assertNotIn("feline trichobezoar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_trichobezoar_plus_intestinal_fb_concatenates(self):
        b = analyze("cat", "trichobezoar, intestinal FB")
        loc = b["localization"].lower()
        self.assertIn("feline trichobezoar", loc)
        self.assertIn("feline intestinal fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_fb_is_not_trichobezoar(self):
        b = analyze("cat", "gastric FB")
        loc = b["localization"].lower()
        self.assertIn("feline gastric fb", loc)
        self.assertNotIn("feline trichobezoar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hairball_is_not_trichobezoar(self):
        b = analyze("cat", "hairball")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline trichobezoar", loc)
        self.assertNotIn("not a gastric-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_trichobezoar(self):
        b = analyze("horse", "trichobezoar")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine trichobezoar", loc)
        self.assertNotIn("feline trichobezoar", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_megacolon_is_not_a_colonic_fb_alone(self):
        b = analyze("cat", "megacolon")
        loc = b["localization"].lower()
        self.assertIn("feline megacolon", loc)
        self.assertIn("not a colonic-fb-alone", loc)
        self.assertNotIn("feline colonic fb", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("enema", joined)
        self.assertIn("phosphate", joined)
        self.assertIn("cisapride", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_obstipation_fires_megacol(self):
        b = analyze("cat", "obstipation")
        loc = b["localization"].lower()
        self.assertIn("feline megacolon", loc)
        self.assertIn("not a colonic-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_intractable_constipation_fires_megacol(self):
        b = analyze("cat", "intractable constipation")
        loc = b["localization"].lower()
        self.assertIn("feline megacolon", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_megacolon_fires(self):
        b = analyze("dog", "megacolon")
        loc = b["localization"].lower()
        self.assertIn("canine megacolon", loc)
        self.assertIn("not a colonic-fb-alone", loc)
        self.assertNotIn("feline megacolon", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_megacolon_plus_colonic_fb_concatenates(self):
        b = analyze("cat", "megacolon, colonic FB")
        loc = b["localization"].lower()
        self.assertIn("feline megacolon", loc)
        self.assertIn("feline colonic fb", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_colonic_fb_is_not_megacolon(self):
        b = analyze("cat", "colonic FB")
        loc = b["localization"].lower()
        self.assertIn("feline colonic fb", loc)
        self.assertNotIn("feline megacolon", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_constipation_is_not_megacolon(self):
        b = analyze("cat", "constipation")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline megacolon", loc)
        self.assertNotIn("not a colonic-fb-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_megacolon(self):
        b = analyze("horse", "megacolon")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine megacolon", loc)
        self.assertNotIn("feline megacolon", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_colitis_is_not_a_megacolon_alone(self):
        b = analyze("cat", "colitis")
        loc = b["localization"].lower()
        self.assertIn("feline colitis", loc)
        self.assertIn("not a megacolon-alone", loc)
        self.assertNotIn("feline megacolon", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("sulfasalazine", joined)
        self.assertIn("deworm", joined)
        self.assertIn("tritrichomonas", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_large_bowel_diarrhea_fires_colitis(self):
        b = analyze("dog", "large-bowel diarrhea")
        loc = b["localization"].lower()
        self.assertIn("canine colitis", loc)
        self.assertIn("not a megacolon-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_colitis_fires(self):
        b = analyze("dog", "colitis")
        loc = b["localization"].lower()
        self.assertIn("canine colitis", loc)
        self.assertIn("not a megacolon-alone", loc)
        self.assertNotIn("feline colitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_colitis_plus_megacolon_concatenates(self):
        b = analyze("cat", "colitis, megacolon")
        loc = b["localization"].lower()
        self.assertIn("feline megacolon", loc)
        self.assertIn("feline colitis", loc)
        self.assertIn("not a megacolon-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_megacolon_is_not_colitis(self):
        b = analyze("cat", "megacolon")
        loc = b["localization"].lower()
        self.assertIn("feline megacolon", loc)
        self.assertNotIn("feline colitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ahds_alone_is_not_colitis_loc(self):
        b = analyze("dog", "AHDS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine colitis", loc)
        self.assertNotIn("not a megacolon-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_colitis_is_not_sa_colitis(self):
        b = analyze("horse", "colitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine colitis", loc)
        self.assertNotIn("feline colitis", loc)
        self.assertNotIn("not a megacolon-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tritrichomonas_is_not_a_colitis_alone(self):
        b = analyze("cat", "Tritrichomonas")
        loc = b["localization"].lower()
        self.assertIn("feline tritrichomonas", loc)
        self.assertIn("not a colitis-alone", loc)
        self.assertNotIn("feline colitis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("ronidazole", joined)
        self.assertIn("pcr", joined)
        self.assertIn("giardia", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_t_foetus_fires_tritrich(self):
        b = analyze("cat", "T. foetus")
        loc = b["localization"].lower()
        self.assertIn("feline tritrichomonas", loc)
        self.assertIn("not a colitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_t_blagburni_fires_tritrich(self):
        b = analyze("cat", "T. blagburni")
        loc = b["localization"].lower()
        self.assertIn("feline tritrichomonas", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tritrichomonas_plus_colitis_concatenates(self):
        b = analyze("cat", "Tritrichomonas, colitis")
        loc = b["localization"].lower()
        self.assertIn("feline colitis", loc)
        self.assertIn("feline tritrichomonas", loc)
        self.assertIn("not a colitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_colitis_is_not_tritrichomonas(self):
        b = analyze("cat", "colitis")
        loc = b["localization"].lower()
        self.assertIn("feline colitis", loc)
        self.assertNotIn("feline tritrichomonas", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_is_not_tritrichomonas(self):
        b = analyze("dog", "Tritrichomonas")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline tritrichomonas", loc)
        self.assertNotIn("not a colitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cattle_t_foetus_is_not_feline_tritrich(self):
        b = analyze("cattle", "T. foetus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline tritrichomonas", loc)
        self.assertNotIn("not a colitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_tritrichomonas(self):
        b = analyze("horse", "Tritrichomonas")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline tritrichomonas", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_giardia_is_not_a_tritrichomonas_alone(self):
        b = analyze("cat", "Giardia")
        loc = b["localization"].lower()
        self.assertIn("feline giardia", loc)
        self.assertIn("not a tritrichomonas-alone", loc)
        self.assertNotIn("feline tritrichomonas", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("fenbendazole", joined)
        self.assertIn("intermittent", joined)
        self.assertIn("antigen", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_giardiasis_fires_giardia(self):
        b = analyze("dog", "giardiasis")
        loc = b["localization"].lower()
        self.assertIn("canine giardia", loc)
        self.assertIn("not a tritrichomonas-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_g_duodenalis_fires_giardia(self):
        b = analyze("cat", "G. duodenalis")
        loc = b["localization"].lower()
        self.assertIn("feline giardia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_giardia_plus_tritrichomonas_concatenates(self):
        b = analyze("cat", "Giardia, Tritrichomonas")
        loc = b["localization"].lower()
        self.assertIn("feline tritrichomonas", loc)
        self.assertIn("feline giardia", loc)
        self.assertIn("not a tritrichomonas-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tritrichomonas_is_not_giardia(self):
        b = analyze("cat", "Tritrichomonas")
        loc = b["localization"].lower()
        self.assertIn("feline tritrichomonas", loc)
        self.assertNotIn("feline giardia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_colitis_is_not_giardia(self):
        b = analyze("cat", "colitis")
        loc = b["localization"].lower()
        self.assertIn("feline colitis", loc)
        self.assertNotIn("feline giardia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_giardia(self):
        b = analyze("horse", "Giardia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine giardia", loc)
        self.assertNotIn("feline giardia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cryptosporidium_is_not_a_giardia_alone(self):
        b = analyze("cat", "Cryptosporidium")
        loc = b["localization"].lower()
        self.assertIn("feline cryptosporidium", loc)
        self.assertIn("not a giardia-alone", loc)
        self.assertNotIn("feline giardia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("nitazoxanide", joined)
        self.assertIn("acid-fast", joined)
        self.assertIn("pcr", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cryptosporidiosis_fires_cryptosp(self):
        b = analyze("dog", "cryptosporidiosis")
        loc = b["localization"].lower()
        self.assertIn("canine cryptosporidium", loc)
        self.assertIn("not a giardia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_c_parvum_fires_cryptosp(self):
        b = analyze("cat", "C. parvum")
        loc = b["localization"].lower()
        self.assertIn("feline cryptosporidium", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_c_felis_fires_cryptosp(self):
        b = analyze("cat", "C. felis")
        loc = b["localization"].lower()
        self.assertIn("feline cryptosporidium", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cryptosp_plus_giardia_concatenates(self):
        b = analyze("cat", "Giardia, Cryptosporidium")
        loc = b["localization"].lower()
        self.assertIn("feline giardia", loc)
        self.assertIn("feline cryptosporidium", loc)
        self.assertIn("not a giardia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_giardia_is_not_cryptosp(self):
        b = analyze("cat", "Giardia")
        loc = b["localization"].lower()
        self.assertIn("feline giardia", loc)
        self.assertNotIn("feline cryptosporidium", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cryptococcosis_is_not_cryptosp(self):
        b = analyze("cat", "cryptococcosis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline cryptosporidium", loc)
        self.assertIn("cryptococc", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_crypto_is_not_cryptosp(self):
        b = analyze("cat", "crypto")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline cryptosporidium", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cryptosp(self):
        b = analyze("horse", "Cryptosporidium")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cryptosporidium", loc)
        self.assertNotIn("feline cryptosporidium", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_doxycycline_esophagitis_is_not_a_stricture_alone(self):
        b = analyze("cat", "dry pilling doxycycline")
        loc = b["localization"].lower()
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertIn("not a stricture-alone", loc)
        self.assertNotIn("feline esophageal stricture", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("dry-pill", joined)
        self.assertIn("food or water", joined)
        self.assertIn("doxycycline mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxy_esophageal_stricture_concatenates(self):
        b = analyze("cat", "doxycycline esophageal stricture")
        loc = b["localization"].lower()
        self.assertIn("feline esophageal stricture", loc)
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertIn("not a megaesophagus-alone", loc)
        self.assertIn("not a stricture-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxy_esophagitis_concatenates(self):
        b = analyze("cat", "doxycycline esophagitis")
        loc = b["localization"].lower()
        self.assertIn("feline esophagitis", loc)
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertIn("not a stricture-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_doxycycline_esophagitis_fires(self):
        b = analyze("dog", "doxycycline esophagitis")
        loc = b["localization"].lower()
        self.assertIn("canine doxycycline esophagitis", loc)
        self.assertIn("not a stricture-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_doxycycline_is_not_doxyeso(self):
        b = analyze("cat", "doxycycline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline doxycycline esophagitis", loc)
        self.assertNotIn("canine doxycycline esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_esophageal_stricture_is_not_doxyeso(self):
        b = analyze("cat", "esophageal stricture")
        loc = b["localization"].lower()
        self.assertIn("feline esophageal stricture", loc)
        self.assertNotIn("feline doxycycline esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_esophagitis_is_not_doxyeso(self):
        b = analyze("cat", "esophagitis")
        loc = b["localization"].lower()
        self.assertIn("feline esophagitis", loc)
        self.assertNotIn("feline doxycycline esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_clindamycin_stricture_is_not_doxyeso(self):
        b = analyze("cat", "clindamycin esophageal stricture")
        loc = b["localization"].lower()
        self.assertIn("feline esophageal stricture", loc)
        self.assertNotIn("feline doxycycline esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_doxyeso(self):
        b = analyze("horse", "doxycycline esophageal stricture")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine doxycycline esophagitis", loc)
        self.assertNotIn("feline doxycycline esophagitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_metronidazole_neurotoxicity_is_not_a_vestibular_alone(self):
        b = analyze("dog", "metronidazole ataxia")
        loc = b["localization"].lower()
        self.assertIn("canine metronidazole neurotoxicity", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertNotIn("peripheral vs central before home", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stop metronidazole", joined)
        self.assertIn("diazepam table", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_metro_head_tilt_concatenates_137(self):
        b = analyze("dog", "head tilt on metronidazole")
        loc = b["localization"].lower()
        self.assertIn("peripheral vs central before home", loc)
        self.assertIn("canine metronidazole neurotoxicity", loc)
        self.assertIn("not a vestibular-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("stop metronidazole", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_metro_tox_spelling_fires(self):
        b = analyze("dog", "metro tox")
        loc = b["localization"].lower()
        self.assertIn("canine metronidazole neurotoxicity", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_metronidazole_neurotoxicity_fires(self):
        b = analyze("cat", "metronidazole nystagmus")
        loc = b["localization"].lower()
        self.assertIn("feline metronidazole neurotoxicity", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_metronidazole_is_not_metrotox(self):
        b = analyze("dog", "metronidazole")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine metronidazole neurotoxicity", loc)
        self.assertNotIn("feline metronidazole neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_giardia_metronidazole_is_not_metrotox(self):
        b = analyze("cat", "Giardia, metronidazole")
        loc = b["localization"].lower()
        self.assertIn("feline giardia", loc)
        self.assertNotIn("feline metronidazole neurotoxicity", loc)
        self.assertNotIn("canine metronidazole neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_vestibular_without_metro_is_not_metrotox(self):
        b = analyze("dog", "head tilt and nystagmus")
        loc = b["localization"].lower()
        self.assertIn("peripheral vs central before home", loc)
        self.assertNotIn("canine metronidazole neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetanus_metronidazole_is_not_metrotox(self):
        b = analyze("dog", "tetanus, metronidazole")
        loc = b["localization"].lower()
        self.assertIn("tetanus", loc)
        self.assertNotIn("canine metronidazole neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_metrotox(self):
        b = analyze("horse", "metronidazole ataxia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine metronidazole neurotoxicity", loc)
        self.assertNotIn("feline metronidazole neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_nsaid_steroid_stack_is_not_an_ulcer_alone(self):
        b = analyze("dog", "carprofen and prednisone")
        loc = b["localization"].lower()
        self.assertIn("canine nsaid-steroid stack", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertNotIn("canine gastric ulcer", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not stack", joined)
        self.assertIn("nsaid table", joined)
        self.assertIn("pred table", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_ulcer_plus_stack_concatenates(self):
        b = analyze("dog", "gastric ulcer, carprofen, prednisone")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("canine nsaid-steroid stack", loc)
        self.assertIn("not an addison-alone", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aspirin_prednisone_fires_stack(self):
        b = analyze("dog", "aspirin and prednisone")
        loc = b["localization"].lower()
        self.assertIn("canine nsaid-steroid stack", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_nsaid_steroid_stack_fires(self):
        b = analyze("cat", "meloxicam and dexamethasone")
        loc = b["localization"].lower()
        self.assertIn("feline nsaid-steroid stack", loc)
        self.assertIn("not an ulcer-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_carprofen_is_not_stack(self):
        b = analyze("dog", "carprofen")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine nsaid-steroid stack", loc)
        self.assertNotIn("feline nsaid-steroid stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_prednisone_is_not_stack(self):
        b = analyze("dog", "prednisone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine nsaid-steroid stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gastric_ulcer_without_stack_is_not_nsaidster(self):
        b = analyze("dog", "gastric ulcer")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertNotIn("canine nsaid-steroid stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cox2_selective_plus_pred_is_still_stack(self):
        b = analyze("dog", "robenacoxib and prednisolone")
        loc = b["localization"].lower()
        self.assertIn("canine nsaid-steroid stack", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("cox-2-selective", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_nsaidster(self):
        b = analyze("horse", "flunixin and dexamethasone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine nsaid-steroid stack", loc)
        self.assertNotIn("feline nsaid-steroid stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fluoroquinolone_chelation_is_not_a_sucralfate_alone(self):
        b = analyze("dog", "enrofloxacin and sucralfate")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone chelation", loc)
        self.assertIn("not a sucralfate-alone", loc)
        self.assertNotIn("canine gastric ulcer", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not stack oral fluoroquinolone", joined)
        self.assertIn("sucralfate", joined)
        self.assertIn("2-hour", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_sucralfate_fires_fqsuc(self):
        b = analyze("dog", "Baytril, sucralfate")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone chelation", loc)
        self.assertIn("not a sucralfate-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ulcer_plus_fqsuc_concatenates(self):
        b = analyze("dog", "gastric ulcer, enrofloxacin, sucralfate")
        loc = b["localization"].lower()
        self.assertIn("canine gastric ulcer", loc)
        self.assertIn("canine fluoroquinolone chelation", loc)
        self.assertIn("not an addison-alone", loc)
        self.assertIn("not a sucralfate-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fluoroquinolone_chelation_fires(self):
        b = analyze("cat", "marbofloxacin and sucralfate")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone chelation", loc)
        self.assertIn("not a sucralfate-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_enrofloxacin_is_not_fqsuc(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone chelation", loc)
        self.assertNotIn("feline fluoroquinolone chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sucralfate_is_not_fqsuc(self):
        b = analyze("dog", "sucralfate")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_theophylline_enro_is_not_fqsuc(self):
        b = analyze("dog", "theophylline and enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_enro_sucralfate_names_retina_as_other_loc(self):
        b = analyze("cat", "enrofloxacin and sucralfate")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone chelation", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("retina", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqsuc(self):
        b = analyze("horse", "enrofloxacin and sucralfate")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone chelation", loc)
        self.assertNotIn("feline fluoroquinolone chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_theophylline_is_not_a_chelation_alone(self):
        b = analyze("dog", "theophylline and enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertIn("not a chelation-alone", loc)
        self.assertNotIn("canine fluoroquinolone chelation", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not stack a fluoroquinolone with theophylline", joined)
        self.assertIn("theophylline mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminophylline_marbofloxacin_fires_fqtheo(self):
        b = analyze("dog", "aminophylline and marbofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertIn("not a chelation-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqsuc_plus_theophylline_concatenates(self):
        b = analyze("dog", "sucralfate, theophylline, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone chelation", loc)
        self.assertIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertIn("not a sucralfate-alone", loc)
        self.assertIn("not a chelation-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_theophylline_fires(self):
        b = analyze("cat", "theophylline and enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone-theophylline stack", loc)
        self.assertIn("not a chelation-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("retina", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_theophylline_is_not_fqtheo(self):
        b = analyze("dog", "theophylline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertNotIn("feline fluoroquinolone-theophylline stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_enrofloxacin_is_not_fqtheo(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chocolate_enro_is_not_fqtheo(self):
        b = analyze("dog", "chocolate and enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sucralfate_enro_is_not_fqtheo(self):
        b = analyze("dog", "enrofloxacin and sucralfate")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone chelation", loc)
        self.assertNotIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqtheo(self):
        b = analyze("horse", "theophylline and enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertNotIn("feline fluoroquinolone-theophylline stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_cyclosporine_is_not_a_theophylline_alone(self):
        b = analyze("dog", "cyclosporine and enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertIn("not a theophylline-alone", loc)
        self.assertNotIn("canine fluoroquinolone-theophylline stack", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not stack a fluoroquinolone with cyclosporine", joined)
        self.assertIn("cyclosporine mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_atopica_baytril_fires_fqcyclo(self):
        b = analyze("dog", "Atopica and Baytril")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertIn("not a theophylline-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqtheo_plus_cyclosporine_concatenates(self):
        b = analyze("dog", "theophylline, cyclosporine, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertIn("not a chelation-alone", loc)
        self.assertIn("not a theophylline-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_cyclosporine_fires(self):
        b = analyze("cat", "cyclosporine and enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone-cyclosporine stack", loc)
        self.assertIn("not a theophylline-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("retina", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cyclosporine_is_not_fqcyclo(self):
        b = analyze("dog", "cyclosporine")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertNotIn("feline fluoroquinolone-cyclosporine stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_enrofloxacin_is_not_fqcyclo(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_theophylline_enro_is_not_fqcyclo(self):
        b = analyze("dog", "theophylline and enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-theophylline stack", loc)
        self.assertNotIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cyclophosphamide_enro_is_not_fqcyclo(self):
        b = analyze("dog", "cyclophosphamide and enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqcyclo(self):
        b = analyze("horse", "cyclosporine and enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-cyclosporine stack", loc)
        self.assertNotIn("feline fluoroquinolone-cyclosporine stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_enro_retina_is_not_a_sards_alone(self):
        b = analyze("cat", "enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("feline enrofloxacin retina", loc)
        self.assertIn("not a sards-alone", loc)
        self.assertNotIn("canine fluoroquinolone-cyclosporine stack", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a cat home on enrofloxacin", joined)
        self.assertIn("enrofloxacin mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_fires_enroretina(self):
        b = analyze("cat", "Baytril")
        loc = b["localization"].lower()
        self.assertIn("feline enrofloxacin retina", loc)
        self.assertIn("not a sards-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sudden_blind_plus_cat_enro_concatenates(self):
        b = analyze("cat", "sudden blindness, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("do not call it sards without an erg", loc)
        self.assertIn("feline enrofloxacin retina", loc)
        self.assertIn("not a sards-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqcyclo_plus_cat_enro_concatenates(self):
        b = analyze("cat", "cyclosporine and enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone-cyclosporine stack", loc)
        self.assertIn("feline enrofloxacin retina", loc)
        self.assertIn("not a theophylline-alone", loc)
        self.assertIn("not a sards-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_enro_is_not_enroretina(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline enrofloxacin retina", loc)
        self.assertNotIn("not a sards-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_marbofloxacin_is_not_enroretina(self):
        b = analyze("cat", "marbofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline enrofloxacin retina", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_pradofloxacin_is_not_enroretina(self):
        b = analyze("cat", "pradofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline enrofloxacin retina", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_enroretina(self):
        b = analyze("horse", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline enrofloxacin retina", loc)
        self.assertNotIn("not a sards-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_cartilage_is_not_an_adult_uti_alone(self):
        b = analyze("dog", "puppy, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone cartilage", loc)
        self.assertIn("not an adult uti-alone", loc)
        self.assertNotIn("feline enrofloxacin retina", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a growing dog home on a fluoroquinolone", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_growing_baytril_fires_fqcart(self):
        b = analyze("dog", "growing, Baytril")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone cartilage", loc)
        self.assertIn("not an adult uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_juvenile_marbofloxacin_fires_fqcart(self):
        b = analyze("dog", "juvenile, marbofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone cartilage", loc)
        self.assertIn("not an adult uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_young_dog_fluoroquinolone_fires_fqcart(self):
        b = analyze("dog", "young dog, fluoroquinolone")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone cartilage", loc)
        self.assertIn("not an adult uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqsuc_plus_puppy_concatenates(self):
        b = analyze("dog", "sucralfate, puppy, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone chelation", loc)
        self.assertIn("canine fluoroquinolone cartilage", loc)
        self.assertIn("not a sucralfate-alone", loc)
        self.assertIn("not an adult uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_adult_enro_is_not_fqcart(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone cartilage", loc)
        self.assertNotIn("not an adult uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_puppy_is_not_fqcart(self):
        b = analyze("dog", "puppy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone cartilage", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_enro_is_not_fqcart(self):
        b = analyze("cat", "enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("feline enrofloxacin retina", loc)
        self.assertNotIn("canine fluoroquinolone cartilage", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqcart(self):
        b = analyze("horse", "growing, enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone cartilage", loc)
        self.assertNotIn("not an adult uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_pregnancy_is_not_a_pyometra_alone(self):
        b = analyze("dog", "pregnant, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone pregnancy", loc)
        self.assertIn("not a pyometra-alone", loc)
        self.assertNotIn("canine fluoroquinolone cartilage", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a pregnant patient home on a fluoroquinolone", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_gestation_baytril_fires_fqpreg(self):
        b = analyze("dog", "gestation, Baytril")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone pregnancy", loc)
        self.assertIn("not a pyometra-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_embryonic_marbofloxacin_fires_fqpreg(self):
        b = analyze("dog", "embryonic, marbofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone pregnancy", loc)
        self.assertIn("not a pyometra-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqcart_plus_pregnancy_concatenates(self):
        b = analyze("dog", "puppy, pregnant, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone cartilage", loc)
        self.assertIn("canine fluoroquinolone pregnancy", loc)
        self.assertIn("not an adult uti-alone", loc)
        self.assertIn("not a pyometra-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_pregnancy_concatenates_retina(self):
        b = analyze("cat", "pregnant, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("feline enrofloxacin retina", loc)
        self.assertIn("feline fluoroquinolone pregnancy", loc)
        self.assertIn("not a sards-alone", loc)
        self.assertIn("not a pyometra-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pyometra_without_fq_is_not_fqpreg(self):
        b = analyze("dog", "pyometra")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone pregnancy", loc)
        self.assertNotIn("not a pyometra-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pyometra_plus_enro_is_not_fqpreg(self):
        b = analyze("dog", "pyometra, enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone pregnancy", loc)
        self.assertNotIn("not a pyometra-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pregnancy_is_not_fqpreg(self):
        b = analyze("dog", "pregnancy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone pregnancy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqpreg(self):
        b = analyze("horse", "pregnant, enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone pregnancy", loc)
        self.assertNotIn("feline fluoroquinolone pregnancy", loc)
        self.assertNotIn("not a pyometra-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_pradofloxacin_is_not_a_baytril_alone(self):
        b = analyze("dog", "pradofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine pradofloxacin", loc)
        self.assertIn("not a baytril-alone", loc)
        self.assertNotIn("feline enrofloxacin retina", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a dog home on pradofloxacin", joined)
        self.assertIn("pradofloxacin mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqpreg_plus_prado_concatenates(self):
        b = analyze("dog", "pregnant, pradofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone pregnancy", loc)
        self.assertIn("canine pradofloxacin", loc)
        self.assertIn("not a pyometra-alone", loc)
        self.assertIn("not a baytril-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqcart_plus_prado_concatenates(self):
        b = analyze("dog", "puppy, pradofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone cartilage", loc)
        self.assertIn("canine pradofloxacin", loc)
        self.assertIn("not an adult uti-alone", loc)
        self.assertIn("not a baytril-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_prado_is_not_canine_prado(self):
        b = analyze("cat", "pradofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pradofloxacin", loc)
        self.assertNotIn("not a baytril-alone", loc)
        self.assertNotIn("feline enrofloxacin retina", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_enro_is_not_prado(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pradofloxacin", loc)
        self.assertNotIn("not a baytril-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_baytril_is_not_prado(self):
        b = analyze("dog", "Baytril")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pradofloxacin", loc)
        self.assertNotIn("not a baytril-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_marbofloxacin_is_not_prado(self):
        b = analyze("dog", "marbofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pradofloxacin", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_prado(self):
        b = analyze("horse", "pradofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pradofloxacin", loc)
        self.assertNotIn("not a baytril-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_gaba_is_not_a_seizure_alone(self):
        b = analyze("dog", "seizure, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertNotIn("canine pradofloxacin", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send an fq-seizure home as idiopathic epilepsy", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_convulsion_baytril_fires_fqgaba(self):
        b = analyze("dog", "convulsion, Baytril")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gaba_marbofloxacin_fires_fqgaba(self):
        b = analyze("dog", "GABA, marbofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_prado_plus_seizure_concatenates(self):
        b = analyze("dog", "pradofloxacin, seizure")
        loc = b["localization"].lower()
        self.assertIn("canine pradofloxacin", loc)
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertIn("not a baytril-alone", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_enro_plus_seizure_concatenates(self):
        b = analyze("cat", "seizure, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("feline enrofloxacin retina", loc)
        self.assertIn("feline fluoroquinolone gaba", loc)
        self.assertIn("not a sards-alone", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_metrotox_plus_fq_concatenates(self):
        b = analyze("dog", "metronidazole, seizure, enrofloxacin")
        loc = b["localization"].lower()
        self.assertIn("canine metronidazole neurotoxicity", loc)
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_fqgaba(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone gaba", loc)
        self.assertNotIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gabapentin_enro_is_not_fqgaba(self):
        b = analyze("dog", "gabapentin and enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone gaba", loc)
        self.assertNotIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqgaba(self):
        b = analyze("horse", "seizure, enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone gaba", loc)
        self.assertNotIn("feline fluoroquinolone gaba", loc)
        self.assertNotIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cipro_colitis_is_not_an_ahds_alone(self):
        b = analyze("dog", "ciprofloxacin, colitis")
        loc = b["localization"].lower()
        self.assertIn("canine ciprofloxacin colitis", loc)
        self.assertIn("not an ahds-alone", loc)
        self.assertIn("canine colitis", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send ciprofloxacin colitis home as ahds", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_moxifloxacin_ahds_fires_ciprocol(self):
        b = analyze("dog", "moxifloxacin, AHDS")
        loc = b["localization"].lower()
        self.assertIn("canine ciprofloxacin colitis", loc)
        self.assertIn("not an ahds-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cipro_bloody_diarrhea_fires_ciprocol(self):
        b = analyze("dog", "cipro, bloody diarrhea")
        loc = b["localization"].lower()
        self.assertIn("canine ciprofloxacin colitis", loc)
        self.assertIn("not an ahds-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cipro_colitis_concatenates(self):
        b = analyze("cat", "ciprofloxacin, colitis")
        loc = b["localization"].lower()
        self.assertIn("feline ciprofloxacin colitis", loc)
        self.assertIn("feline colitis", loc)
        self.assertIn("not an ahds-alone", loc)
        self.assertIn("not a megacolon-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqgaba_plus_ciprocol_concatenates(self):
        b = analyze("dog", "seizure, ciprofloxacin, colitis")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertIn("canine ciprofloxacin colitis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIn("not an ahds-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_enro_ahds_is_not_ciprocol(self):
        b = analyze("dog", "enrofloxacin, AHDS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ciprofloxacin colitis", loc)
        self.assertNotIn("not an ahds-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cipro_is_not_ciprocol(self):
        b = analyze("dog", "ciprofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ciprofloxacin colitis", loc)
        self.assertNotIn("not an ahds-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ahds_is_not_ciprocol(self):
        b = analyze("dog", "AHDS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ciprofloxacin colitis", loc)
        self.assertNotIn("not an ahds-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_ciprocol(self):
        b = analyze("horse", "ciprofloxacin, colitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ciprofloxacin colitis", loc)
        self.assertNotIn("feline ciprofloxacin colitis", loc)
        self.assertNotIn("not an ahds-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_tendinopathy_is_not_a_ccl_alone(self):
        b = analyze("dog", "enrofloxacin, tendinopathy")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone tendinopathy", loc)
        self.assertIn("not a ccl-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send fq tendinopathy home as ccl", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertIn("human data", joined)
        self.assertIn("not a proven canine ccl equivalent", joined)
        self.assertNotIn("canine ciprofloxacin colitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_achilles_fires_fqtend(self):
        b = analyze("dog", "baytril, Achilles rupture")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone tendinopathy", loc)
        self.assertIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_tendon_concatenates(self):
        b = analyze("cat", "marbofloxacin, tendon")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone tendinopathy", loc)
        self.assertIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ciprocol_plus_fqtend_concatenates(self):
        b = analyze("dog", "ciprofloxacin, colitis, tendon")
        loc = b["localization"].lower()
        self.assertIn("canine ciprofloxacin colitis", loc)
        self.assertIn("canine fluoroquinolone tendinopathy", loc)
        self.assertIn("not an ahds-alone", loc)
        self.assertIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cipro_colitis_is_not_fqtend(self):
        b = analyze("dog", "ciprofloxacin, colitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ciprofloxacin colitis", loc)
        self.assertNotIn("canine fluoroquinolone tendinopathy", loc)
        self.assertNotIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fq_is_not_fqtend(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone tendinopathy", loc)
        self.assertNotIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ccl_is_not_fqtend(self):
        b = analyze("dog", "CCL")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone tendinopathy", loc)
        self.assertNotIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_plus_ccl_without_tendon_is_not_fqtend(self):
        b = analyze("dog", "enrofloxacin, CCL")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone tendinopathy", loc)
        self.assertNotIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqtend(self):
        b = analyze("horse", "enrofloxacin, tendinopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone tendinopathy", loc)
        self.assertNotIn("feline fluoroquinolone tendinopathy", loc)
        self.assertNotIn("not a ccl-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_photosensitivity_is_not_a_sunburn_alone(self):
        b = analyze("dog", "enrofloxacin, photosensitivity")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone photosensitivity", loc)
        self.assertIn("not a sunburn-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send fq photosensitivity home as sunburn", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertIn("human data", joined)
        self.assertNotIn("canine fluoroquinolone tendinopathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_sunburn_fires_fqphoto(self):
        b = analyze("dog", "baytril, sunburn")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone photosensitivity", loc)
        self.assertIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_phototox_concatenates(self):
        b = analyze("cat", "marbofloxacin, phototoxicity")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone photosensitivity", loc)
        self.assertIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqtend_plus_fqphoto_concatenates(self):
        b = analyze("dog", "enrofloxacin, tendinopathy, photosensitivity")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone tendinopathy", loc)
        self.assertIn("canine fluoroquinolone photosensitivity", loc)
        self.assertIn("not a ccl-alone", loc)
        self.assertIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_tendon_is_not_fqphoto(self):
        b = analyze("dog", "enrofloxacin, tendinopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone tendinopathy", loc)
        self.assertNotIn("canine fluoroquinolone photosensitivity", loc)
        self.assertNotIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fq_is_not_fqphoto(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone photosensitivity", loc)
        self.assertNotIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sunburn_is_not_fqphoto(self):
        b = analyze("dog", "sunburn")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone photosensitivity", loc)
        self.assertNotIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqphoto(self):
        b = analyze("horse", "enrofloxacin, photosensitivity")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone photosensitivity", loc)
        self.assertNotIn("feline fluoroquinolone photosensitivity", loc)
        self.assertNotIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_hemolysis_is_not_an_imha_alone(self):
        b = analyze("dog", "enrofloxacin, hemolytic anemia")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertIn("not an imha-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send fq hemolytic anemia home as imha", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_imha_fires_fqhema(self):
        b = analyze("dog", "baytril, IMHA")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_hemoglobinuria_fires_fqhema(self):
        b = analyze("cat", "marbofloxacin, hemoglobinuria")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone hemolytic anemia", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqphoto_plus_fqhema_concatenates(self):
        b = analyze("dog", "enrofloxacin, photosensitivity, hemolysis")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone photosensitivity", loc)
        self.assertIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertIn("not a sunburn-alone", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_photosensitivity_is_not_fqhema(self):
        b = analyze("dog", "enrofloxacin, photosensitivity")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone photosensitivity", loc)
        self.assertNotIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertNotIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fq_is_not_fqhema(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertNotIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_imha_is_not_fqhema(self):
        b = analyze("dog", "IMHA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertNotIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqhema(self):
        b = analyze("horse", "enrofloxacin, hemolytic anemia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertNotIn("feline fluoroquinolone hemolytic anemia", loc)
        self.assertNotIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_mitotoxicity_is_not_a_neuropathy_alone(self):
        b = analyze("dog", "enrofloxacin, mitotoxicity")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertIn("not a neuropathy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send fq mitotoxicity home as neuropathy", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_mitochondrial_fires_fqmito(self):
        b = analyze("dog", "baytril, mitochondrial")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_mitotox_fires_fqmito(self):
        b = analyze("cat", "marbofloxacin, mitotox")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone mitotoxicity", loc)
        self.assertIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqhema_plus_fqmito_concatenates(self):
        b = analyze("dog", "enrofloxacin, hemolysis, mitotoxicity")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_hemolysis_is_not_fqmito(self):
        b = analyze("dog", "enrofloxacin, hemolytic anemia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertNotIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertNotIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fq_is_not_fqmito(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertNotIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_neuropathy_is_not_fqmito(self):
        b = analyze("dog", "neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertNotIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_plus_neuropathy_without_mito_is_not_fqmito(self):
        b = analyze("dog", "enrofloxacin, neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertNotIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqmito(self):
        b = analyze("horse", "enrofloxacin, mitotoxicity")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertNotIn("feline fluoroquinolone mitotoxicity", loc)
        self.assertNotIn("not a neuropathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_nitrofurantoin_is_not_a_uti_alone(self):
        b = analyze("dog", "enrofloxacin, nitrofurantoin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertIn("not a uti-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send fq plus nitrofurantoin home as a uti", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertIn("nitrofurantoin mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_macrobid_fires_fqnitro(self):
        b = analyze("dog", "baytril, Macrobid")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_macrodantin_fires_fqnitro(self):
        b = analyze("cat", "marbofloxacin, Macrodantin")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone-nitrofurantoin stack", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqmito_plus_fqnitro_concatenates(self):
        b = analyze("dog", "enrofloxacin, mitotoxicity, nitrofurantoin")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertIn("not a neuropathy-alone", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_mitotoxicity_is_not_fqnitro(self):
        b = analyze("dog", "enrofloxacin, mitotoxicity")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone mitotoxicity", loc)
        self.assertNotIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertNotIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fq_is_not_fqnitro(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertNotIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_uti_is_not_fqnitro(self):
        b = analyze("dog", "UTI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertNotIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_plus_uti_without_nitrofuran_is_not_fqnitro(self):
        b = analyze("dog", "enrofloxacin, UTI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertNotIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqnitro(self):
        b = analyze("horse", "enrofloxacin, nitrofurantoin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertNotIn("feline fluoroquinolone-nitrofurantoin stack", loc)
        self.assertNotIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_crystalluria_is_not_a_uti_alone(self):
        b = analyze("dog", "enrofloxacin, crystalluria")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone crystalluria", loc)
        self.assertIn("not a uti-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send fq crystalluria home as a uti", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_needle_crystals_fires_fqcryst(self):
        b = analyze("dog", "baytril, needle-shaped crystals")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone crystalluria", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_needle_crystal_fires_fqcryst(self):
        b = analyze("cat", "marbofloxacin, needle crystal")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone crystalluria", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqnitro_plus_fqcryst_concatenates(self):
        b = analyze("dog", "enrofloxacin, nitrofurantoin, crystalluria")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertIn("canine fluoroquinolone crystalluria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_nitrofurantoin_is_not_fqcryst(self):
        b = analyze("dog", "enrofloxacin, nitrofurantoin")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone-nitrofurantoin stack", loc)
        self.assertNotIn("canine fluoroquinolone crystalluria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fq_is_not_fqcryst(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone crystalluria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_uti_is_not_fqcryst(self):
        b = analyze("dog", "UTI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone crystalluria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_crystalluria_is_not_fqcryst(self):
        b = analyze("dog", "crystalluria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone crystalluria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqcryst(self):
        b = analyze("horse", "enrofloxacin, crystalluria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone crystalluria", loc)
        self.assertNotIn("feline fluoroquinolone crystalluria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_fq_lab_is_not_a_hepatitis_alone(self):
        b = analyze("dog", "enrofloxacin, AST")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone laboratory interference", loc)
        self.assertIn("not a hepatitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send fq laboratory interference home as hepatitis", joined)
        self.assertIn("fluoroquinolone mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone crystalluria", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_baytril_alt_fires_fqlab(self):
        b = analyze("dog", "baytril, ALT")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone laboratory interference", loc)
        self.assertIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_fq_urine_glucose_fires_fqlab(self):
        b = analyze("cat", "marbofloxacin, urine glucose")
        loc = b["localization"].lower()
        self.assertIn("feline fluoroquinolone laboratory interference", loc)
        self.assertIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqcryst_plus_fqlab_concatenates(self):
        b = analyze("dog", "enrofloxacin, crystalluria, AST")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone crystalluria", loc)
        self.assertIn("canine fluoroquinolone laboratory interference", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_crystalluria_is_not_fqlab(self):
        b = analyze("dog", "enrofloxacin, crystalluria")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone crystalluria", loc)
        self.assertNotIn("canine fluoroquinolone laboratory interference", loc)
        self.assertNotIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fq_is_not_fqlab(self):
        b = analyze("dog", "enrofloxacin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone laboratory interference", loc)
        self.assertNotIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hepatitis_is_not_fqlab(self):
        b = analyze("dog", "hepatitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone laboratory interference", loc)
        self.assertNotIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_diabetes_is_not_fqlab(self):
        b = analyze("dog", "diabetes mellitus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone laboratory interference", loc)
        self.assertNotIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_fqlab(self):
        b = analyze("horse", "enrofloxacin, AST")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine fluoroquinolone laboratory interference", loc)
        self.assertNotIn("feline fluoroquinolone laboratory interference", loc)
        self.assertNotIn("not a hepatitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminoglycoside_nephrotoxicity_is_not_an_aki_alone(self):
        b = analyze("dog", "gentamicin, AKI")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("not an aki-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send aminoglycoside nephrotoxicity home as aki", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone laboratory interference", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_creatinine_fires_aminoaki(self):
        b = analyze("dog", "amikacin, creatinine")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_azotemia_fires_aminoaki(self):
        b = analyze("cat", "tobramycin, azotemia")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside nephrotoxicity", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqlab_plus_aminoaki_concatenates(self):
        b = analyze("dog", "enrofloxacin, AST, gentamicin, AKI")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone laboratory interference", loc)
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("not a hepatitis-alone", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fq_lab_is_not_aminoaki(self):
        b = analyze("dog", "enrofloxacin, AST")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone laboratory interference", loc)
        self.assertNotIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertNotIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminoaki(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertNotIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_aki_is_not_aminoaki(self):
        b = analyze("dog", "AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertNotIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminoaki(self):
        b = analyze("horse", "gentamicin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertNotIn("feline aminoglycoside nephrotoxicity", loc)
        self.assertNotIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminoglycoside_ototoxicity_is_not_a_vestibular_alone(self):
        b = analyze("dog", "gentamicin, nystagmus")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside ototoxicity", loc)
        self.assertIn("not a vestibular-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send aminoglycoside ototoxicity home as vestibular", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertNotIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_deafness_fires_aminooto(self):
        b = analyze("dog", "amikacin, deafness")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside ototoxicity", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_neomycin_hearing_fires_aminooto(self):
        b = analyze("cat", "neomycin, hearing")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside ototoxicity", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_plus_aminooto_concatenates(self):
        b = analyze("dog", "gentamicin, AKI, nystagmus")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("canine aminoglycoside ototoxicity", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_is_not_aminooto(self):
        b = analyze("dog", "gentamicin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertNotIn("canine aminoglycoside ototoxicity", loc)
        self.assertNotIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminooto(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside ototoxicity", loc)
        self.assertNotIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_vestibular_is_not_aminooto(self):
        b = analyze("dog", "vestibular")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside ototoxicity", loc)
        self.assertNotIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminooto(self):
        b = analyze("horse", "gentamicin, nystagmus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside ototoxicity", loc)
        self.assertNotIn("feline aminoglycoside ototoxicity", loc)
        self.assertNotIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminoglycoside_nmb_is_not_a_myasthenia_alone(self):
        b = analyze("dog", "gentamicin, neuromuscular blockade")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertIn("not a myasthenia-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send aminoglycoside neuromuscular blockade home as myasthenia",
            joined,
        )
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertIn("calcium gluconate mg/kg", joined)
        self.assertNotIn("canine aminoglycoside ototoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_muscle_weakness_fires_aminonmb(self):
        b = analyze("dog", "amikacin, muscle weakness")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertIn("not a myasthenia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_respiratory_arrest_fires_aminonmb(self):
        b = analyze("cat", "tobramycin, respiratory arrest")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside neuromuscular blockade", loc)
        self.assertIn("not a myasthenia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminooto_plus_aminonmb_concatenates(self):
        b = analyze("dog", "gentamicin, nystagmus, neuromuscular blockade")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside ototoxicity", loc)
        self.assertIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIn("not a myasthenia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminooto_is_not_aminonmb(self):
        b = analyze("dog", "gentamicin, nystagmus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside ototoxicity", loc)
        self.assertNotIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertNotIn("not a myasthenia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminonmb(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertNotIn("not a myasthenia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_myasthenia_is_not_aminonmb(self):
        b = analyze("dog", "myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertNotIn("not a myasthenia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminonmb(self):
        b = analyze("horse", "gentamicin, neuromuscular blockade")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertNotIn("feline aminoglycoside neuromuscular blockade", loc)
        self.assertNotIn("not a myasthenia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminoloop_is_not_a_vestibular_alone(self):
        b = analyze("dog", "gentamicin, furosemide")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIn("not a vestibular-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send aminoglycoside plus loop diuretic home as vestibular",
            joined,
        )
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertIn("furosemide mg/kg", joined)
        self.assertNotIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_lasix_fires_aminoloop(self):
        b = analyze("dog", "amikacin, Lasix")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_neomycin_loop_diuretic_fires_aminoloop(self):
        b = analyze("cat", "neomycin, loop diuretic")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminonmb_plus_aminoloop_concatenates(self):
        b = analyze("dog", "gentamicin, neuromuscular blockade, furosemide")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIn("not a myasthenia-alone", loc)
        self.assertIn("not a vestibular-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminonmb_is_not_aminoloop(self):
        b = analyze("dog", "gentamicin, neuromuscular blockade")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside neuromuscular blockade", loc)
        self.assertNotIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminoloop(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_furosemide_is_not_aminoloop(self):
        b = analyze("dog", "furosemide")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminoloop(self):
        b = analyze("horse", "gentamicin, furosemide")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertNotIn("feline aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminonsaid_is_not_an_aki_alone(self):
        b = analyze("dog", "gentamicin, carprofen")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send aminoglycoside plus nsaid home as aki", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertIn("nsaid mg/kg", joined)
        self.assertNotIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_rimadyl_fires_aminonsaid(self):
        b = analyze("dog", "amikacin, Rimadyl")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_onsior_fires_aminonsaid(self):
        b = analyze("cat", "tobramycin, Onsior")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_plus_aminonsaid_concatenates(self):
        b = analyze("dog", "gentamicin, AKI, carprofen")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoloop_is_not_aminonsaid(self):
        b = analyze("dog", "gentamicin, furosemide")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside-loop diuretic ototoxicity stack", loc)
        self.assertNotIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminonsaid(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_nsaid_is_not_aminonsaid(self):
        b = analyze("dog", "carprofen")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminonsaid(self):
        b = analyze("horse", "gentamicin, carprofen")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertNotIn("feline aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminobeta_is_not_a_sepsis_alone(self):
        b = analyze("dog", "gentamicin, ampicillin, syringe")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIn("not a sepsis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not mix an aminoglycoside with a beta-lactam in the same syringe", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertIn("penicillin mg/kg", joined)
        self.assertNotIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_ticarcillin_mix_fires_aminobeta(self):
        b = analyze("dog", "amikacin, ticarcillin, mix")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_neomycin_amoxicillin_same_line_fires_aminobeta(self):
        b = analyze("cat", "neomycin, amoxicillin, same line")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminonsaid_plus_aminobeta_concatenates(self):
        b = analyze("dog", "gentamicin, carprofen, ampicillin, syringe")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminonsaid_is_not_aminobeta(self):
        b = analyze("dog", "gentamicin, carprofen")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertNotIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gentamicin_ampicillin_without_mix_is_not_aminobeta(self):
        b = analyze("dog", "gentamicin, ampicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertNotIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminobeta(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_penicillin_is_not_aminobeta(self):
        b = analyze("dog", "ampicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminobeta(self):
        b = analyze("horse", "gentamicin, ampicillin, syringe")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertNotIn("feline aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminoampho_is_not_an_aki_alone(self):
        b = analyze("dog", "gentamicin, amphotericin")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send aminoglycoside plus amphotericin home as aki",
            joined,
        )
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertIn("amphotericin mg/kg", joined)
        self.assertNotIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_ambisome_fires_aminoampho(self):
        b = analyze("dog", "amikacin, AmBisome")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_fungizone_fires_aminoampho(self):
        b = analyze("cat", "tobramycin, Fungizone")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_plus_aminoampho_concatenates(self):
        b = analyze("dog", "gentamicin, AKI, amphotericin")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminobeta_is_not_aminoampho(self):
        b = analyze("dog", "gentamicin, ampicillin, syringe")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertNotIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminoampho(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_amphotericin_is_not_aminoampho(self):
        b = analyze("dog", "amphotericin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminoampho(self):
        b = analyze("horse", "gentamicin, amphotericin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertNotIn("feline aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminocis_is_not_an_aki_alone(self):
        b = analyze("dog", "gentamicin, cisplatin")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send aminoglycoside plus cisplatin home as aki", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertIn("cisplatin mg/kg", joined)
        self.assertNotIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_platinol_fires_aminocis(self):
        b = analyze("dog", "amikacin, Platinol")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_cisplatinum_fires_aminocis(self):
        b = analyze("cat", "tobramycin, cis-platinum")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_plus_aminocis_concatenates(self):
        b = analyze("dog", "gentamicin, AKI, cisplatin")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoampho_is_not_aminocis(self):
        b = analyze("dog", "gentamicin, amphotericin")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside-amphotericin nephrotoxicity stack", loc)
        self.assertNotIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminocis(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cisplatin_is_not_aminocis(self):
        b = analyze("dog", "cisplatin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_carboplatin_is_not_aminocis(self):
        b = analyze("dog", "gentamicin, carboplatin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminocis(self):
        b = analyze("horse", "gentamicin, cisplatin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertNotIn("feline aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminoanaer_is_not_a_peritonitis_alone(self):
        b = analyze("dog", "gentamicin, peritonitis")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIn("not a peritonitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("not active against anaerobes", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertNotIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_bacteroides_fires_aminoanaer(self):
        b = analyze("dog", "amikacin, Bacteroides")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIn("not a peritonitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_anaerobes_fires_aminoanaer(self):
        b = analyze("cat", "tobramycin, anaerobes")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside anaerobic coverage gap", loc)
        self.assertIn("not a peritonitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_giperf_plus_aminoanaer_concatenates(self):
        b = analyze("dog", "septic peritonitis from a gut leak, gentamicin")
        loc = b["localization"].lower()
        self.assertIn("canine gi perforation", loc)
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIn("not a peritonitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminocis_is_not_aminoanaer(self):
        b = analyze("dog", "gentamicin, cisplatin")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside-cisplatin nephrotoxicity stack", loc)
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminoanaer(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_peritonitis_is_not_aminoanaer(self):
        b = analyze("dog", "peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fip_plus_gentamicin_is_not_aminoanaer(self):
        b = analyze("cat", "feline infectious peritonitis, gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline aminoglycoside anaerobic coverage gap", loc)
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ica_anaerobic_is_not_aminoanaer(self):
        b = analyze("dog", "gentamicin, iCa anaerobic")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_clostridium_tetani_is_not_aminoanaer(self):
        b = analyze("dog", "gentamicin, Clostridium tetani")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminoanaer(self):
        b = analyze("horse", "gentamicin, peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertNotIn("feline aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminocsf_is_not_a_meningitis_alone(self):
        b = analyze("dog", "gentamicin, meningitis")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("limited", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_csf_fires_aminocsf(self):
        b = analyze("dog", "amikacin, CSF")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_encephalitis_fires_aminocsf(self):
        b = analyze("cat", "tobramycin, encephalitis")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_otogenic_plus_aminocsf_concatenates(self):
        b = analyze("dog", "otogenic meningitis, gentamicin")
        loc = b["localization"].lower()
        self.assertIn("otogenic meningitis", loc)
        self.assertIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoanaer_is_not_aminocsf(self):
        b = analyze("dog", "gentamicin, peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_without_meningitis_word_is_not_aminocsf(self):
        b = analyze("dog", "SRMA, gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminocsf(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_meningitis_is_not_aminocsf(self):
        b = analyze("dog", "meningitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gcsf_is_not_aminocsf(self):
        b = analyze("dog", "gentamicin, G-CSF")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminocsf(self):
        b = analyze("horse", "gentamicin, meningitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertNotIn("feline aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminopus_is_not_an_abscess_alone(self):
        b = analyze("dog", "gentamicin, abscess")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIn("not an abscess-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("purulent", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_pus_fires_aminopus(self):
        b = analyze("dog", "amikacin, pus")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIn("not an abscess-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_low_ph_fires_aminopus(self):
        b = analyze("cat", "tobramycin, low pH")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside reduced activity in abscess", loc)
        self.assertIn("not an abscess-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_orbital_plus_aminopus_concatenates(self):
        b = analyze("dog", "orbital abscess, gentamicin")
        loc = b["localization"].lower()
        self.assertIn("orbital cellulitis", loc)
        self.assertIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIn("not an abscess-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminocsf_is_not_aminopus(self):
        b = analyze("dog", "gentamicin, meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside poor csf penetration", loc)
        self.assertNotIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoanaer_is_not_aminopus(self):
        b = analyze("dog", "gentamicin, peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertNotIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mucopurulent_eye_is_not_aminopus(self):
        b = analyze("dog", "gentamicin, mucopurulent ocular discharge")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminopus(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_abscess_is_not_aminopus(self):
        b = analyze("dog", "abscess")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminopus(self):
        b = analyze("horse", "gentamicin, abscess")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertNotIn("feline aminoglycoside reduced activity in abscess", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminooral_is_not_a_diarrhea_alone(self):
        b = analyze("dog", "neomycin, oral")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIn("not a diarrhea-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("poorly absorbed", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertNotIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_neomycin_diarrhea_fires_aminooral(self):
        b = analyze("dog", "neomycin, diarrhea")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIn("not a diarrhea-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gentamicin_oral_diarrhea_fires_aminooral(self):
        b = analyze("dog", "gentamicin, oral, diarrhea")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIn("not a diarrhea-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_tobramycin_po_enteritis_fires_aminooral(self):
        b = analyze("cat", "tobramycin, PO, enteritis")
        loc = b["localization"].lower()
        self.assertIn("feline aminoglycoside poor oral absorption", loc)
        self.assertIn("not a diarrhea-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ahds_plus_neomycin_concatenates(self):
        b = analyze("dog", "bloody diarrhea, neomycin")
        loc = b["localization"].lower()
        self.assertIn("ahds", loc)
        self.assertIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gentamicin_diarrhea_without_oral_is_not_aminooral(self):
        b = analyze("dog", "gentamicin, diarrhea")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminopus_is_not_aminooral(self):
        b = analyze("dog", "gentamicin, abscess")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside reduced activity in abscess", loc)
        self.assertNotIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oral_melanoma_is_not_aminooral(self):
        b = analyze("dog", "oral melanoma, gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_neomycin_is_not_aminooral(self):
        b = analyze("dog", "neomycin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_diarrhea_is_not_aminooral(self):
        b = analyze("dog", "diarrhea")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminooral(self):
        b = analyze("horse", "neomycin, oral")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine aminoglycoside poor oral absorption", loc)
        self.assertNotIn("feline aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_aminotm_is_not_an_otitis_alone(self):
        b = analyze("dog", "gentamicin, topical ear")
        loc = b["localization"].lower()
        self.assertIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertIn("not an otitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("tympanic membrane is intact", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertNotIn("canine aminoglycoside poor oral absorption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_amikacin_ruptured_tm_fires_aminotm(self):
        b = analyze("dog", "amikacin, ruptured TM")
        loc = b["localization"].lower()
        self.assertIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertIn("not an otitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_neomycin_eardrum_fires_aminotm(self):
        b = analyze("cat", "neomycin, eardrum")
        loc = b["localization"].lower()
        self.assertIn("feline topical aminoglycoside with ruptured tm", loc)
        self.assertIn("not an otitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminooto_plus_aminotm_concatenates(self):
        b = analyze("dog", "gentamicin, nystagmus, ruptured TM")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside ototoxicity", loc)
        self.assertIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminooto_without_tm_is_not_aminotm(self):
        b = analyze("dog", "gentamicin, nystagmus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside ototoxicity", loc)
        self.assertNotIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminooral_is_not_aminotm(self):
        b = analyze("dog", "neomycin, oral")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside poor oral absorption", loc)
        self.assertNotIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_gentamicin_is_not_aminotm(self):
        b = analyze("dog", "gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_otitis_is_not_aminotm(self):
        b = analyze("dog", "otitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_aminotm(self):
        b = analyze("horse", "gentamicin, topical ear")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertNotIn("feline topical aminoglycoside with ruptured tm", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_tetrafan_is_not_an_aki_alone(self):
        b = analyze("dog", "tetracycline, Fanconi")
        loc = b["localization"].lower()
        self.assertIn("canine expired tetracycline fanconi", loc)
        self.assertIn("not an aki-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("outdated", joined)
        self.assertIn("tetracycline mg/kg", joined)
        self.assertNotIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertNotIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oxytetracycline_glucosuria_fires_tetrafan(self):
        b = analyze("dog", "oxytetracycline, glucosuria")
        loc = b["localization"].lower()
        self.assertIn("canine expired tetracycline fanconi", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_chlortetracycline_outdated_fires_tetrafan(self):
        b = analyze("cat", "chlortetracycline, outdated")
        loc = b["localization"].lower()
        self.assertIn("feline expired tetracycline fanconi", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_plus_tetrafan_concatenates(self):
        b = analyze("dog", "gentamicin, AKI, expired tetracycline")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxyeso_is_not_tetrafan(self):
        b = analyze("cat", "doxycycline esophagitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertNotIn("feline expired tetracycline fanconi", loc)
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxycycline_fanconi_is_not_tetrafan(self):
        b = analyze("dog", "doxycycline, Fanconi")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminotm_is_not_tetrafan(self):
        b = analyze("dog", "gentamicin, topical ear")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine topical aminoglycoside with ruptured tm", loc)
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_chicken_jerky_fanconi_is_not_tetrafan(self):
        b = analyze("dog", "chicken jerky, Fanconi")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tetracycline_is_not_tetrafan(self):
        b = analyze("dog", "tetracycline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_aki_is_not_tetrafan(self):
        b = analyze("dog", "AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_tetrafan(self):
        b = analyze("horse", "tetracycline, Fanconi")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertNotIn("feline expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_tetrateeth_is_not_a_dental_alone(self):
        b = analyze("dog", "tetracycline, teeth")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline tooth discoloration", loc)
        self.assertIn("not a dental-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("bind calcium", joined)
        self.assertIn("tetracycline mg/kg", joined)
        self.assertNotIn("canine expired tetracycline fanconi", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxycycline_puppy_fires_tetrateeth(self):
        b = analyze("dog", "doxycycline, puppy")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline tooth discoloration", loc)
        self.assertIn("not a dental-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_doxy_kitten_fires_tetrateeth(self):
        b = analyze("cat", "doxy, kitten")
        loc = b["localization"].lower()
        self.assertIn("feline tetracycline tooth discoloration", loc)
        self.assertIn("not a dental-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oxytetracycline_pregnancy_fires_tetrateeth(self):
        b = analyze("dog", "oxytetracycline, pregnancy")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline tooth discoloration", loc)
        self.assertIn("not a dental-alone", loc)
        self.assertNotIn("canine fluoroquinolone pregnancy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrafan_plus_tetrateeth_concatenates(self):
        b = analyze("dog", "tetracycline, Fanconi, puppy")
        loc = b["localization"].lower()
        self.assertIn("canine expired tetracycline fanconi", loc)
        self.assertIn("canine tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxyeso_plus_tetrateeth_concatenates(self):
        b = analyze("cat", "doxycycline esophagitis, kitten")
        loc = b["localization"].lower()
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertIn("feline tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxyeso_without_young_is_not_tetrateeth(self):
        b = analyze("cat", "doxycycline esophagitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertNotIn("feline tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrafan_without_teeth_is_not_tetrateeth(self):
        b = analyze("dog", "tetracycline, Fanconi")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine expired tetracycline fanconi", loc)
        self.assertNotIn("canine tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqpreg_is_not_tetrateeth(self):
        b = analyze("dog", "enrofloxacin, pregnancy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone pregnancy", loc)
        self.assertNotIn("canine tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tetracycline_is_not_tetrateeth(self):
        b = analyze("dog", "tetracycline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_teeth_is_not_tetrateeth(self):
        b = analyze("dog", "teeth")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_tetrateeth(self):
        b = analyze("horse", "tetracycline, teeth")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline tooth discoloration", loc)
        self.assertNotIn("feline tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_tetrachel_is_not_a_dairy_alone(self):
        b = analyze("dog", "doxycycline, dairy")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline cation chelation", loc)
        self.assertIn("not a dairy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("chelate", joined)
        self.assertIn("tetracycline mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone chelation", loc)
        self.assertNotIn("canine tetracycline tooth discoloration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxycycline_sucralfate_fires_tetrachel(self):
        b = analyze("dog", "doxycycline, sucralfate")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline cation chelation", loc)
        self.assertIn("not a dairy-alone", loc)
        self.assertNotIn("canine fluoroquinolone chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_doxy_iron_fires_tetrachel(self):
        b = analyze("cat", "doxy, iron")
        loc = b["localization"].lower()
        self.assertIn("feline tetracycline cation chelation", loc)
        self.assertIn("not a dairy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oxytetracycline_milk_fires_tetrachel(self):
        b = analyze("dog", "oxytetracycline, milk")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline cation chelation", loc)
        self.assertIn("not a dairy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrateeth_plus_tetrachel_concatenates(self):
        b = analyze("dog", "doxycycline, puppy, milk")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline tooth discoloration", loc)
        self.assertIn("canine tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxyeso_plus_tetrachel_concatenates(self):
        b = analyze("cat", "doxycycline esophagitis, sucralfate")
        loc = b["localization"].lower()
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertIn("feline tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqsuc_is_not_tetrachel(self):
        b = analyze("dog", "enrofloxacin, sucralfate")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone chelation", loc)
        self.assertNotIn("canine tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrateeth_without_dairy_is_not_tetrachel(self):
        b = analyze("dog", "tetracycline, teeth")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tetracycline tooth discoloration", loc)
        self.assertNotIn("canine tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tetracycline_is_not_tetrachel(self):
        b = analyze("dog", "tetracycline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_dairy_is_not_tetrachel(self):
        b = analyze("dog", "dairy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_tetrachel(self):
        b = analyze("horse", "doxycycline, dairy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline cation chelation", loc)
        self.assertNotIn("feline tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_tetraphoto_is_not_a_sunburn_alone(self):
        b = analyze("dog", "doxycycline, photosensitivity")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline photosensitivity", loc)
        self.assertIn("not a sunburn-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("photosensitivity", joined)
        self.assertIn("tetracycline mg/kg", joined)
        self.assertNotIn("canine fluoroquinolone photosensitivity", loc)
        self.assertNotIn("canine tetracycline cation chelation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oxytetracycline_sunburn_fires_tetraphoto(self):
        b = analyze("dog", "oxytetracycline, sunburn")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline photosensitivity", loc)
        self.assertIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_doxy_sunlight_fires_tetraphoto(self):
        b = analyze("cat", "doxy, sunlight")
        loc = b["localization"].lower()
        self.assertIn("feline tetracycline photosensitivity", loc)
        self.assertIn("not a sunburn-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrachel_plus_tetraphoto_concatenates(self):
        b = analyze("dog", "doxycycline, dairy, sunlight")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline cation chelation", loc)
        self.assertIn("canine tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxyeso_plus_tetraphoto_concatenates(self):
        b = analyze("cat", "doxycycline esophagitis, sunburn")
        loc = b["localization"].lower()
        self.assertIn("feline doxycycline esophagitis", loc)
        self.assertIn("feline tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqphoto_is_not_tetraphoto(self):
        b = analyze("dog", "enrofloxacin, photosensitivity")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone photosensitivity", loc)
        self.assertNotIn("canine tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrachel_without_sun_is_not_tetraphoto(self):
        b = analyze("dog", "doxycycline, dairy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tetracycline cation chelation", loc)
        self.assertNotIn("canine tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tetracycline_is_not_tetraphoto(self):
        b = analyze("dog", "tetracycline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sunburn_is_not_tetraphoto(self):
        b = analyze("dog", "sunburn")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_tetraphoto(self):
        b = analyze("horse", "doxycycline, photosensitivity")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline photosensitivity", loc)
        self.assertNotIn("feline tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_tetrahep_is_not_an_icterus_alone(self):
        b = analyze("dog", "tetracycline, jaundice")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline hepatotoxicity", loc)
        self.assertIn("not an icterus-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("hepatotoxic", joined)
        self.assertIn("tetracycline mg/kg", joined)
        self.assertNotIn("canine tetracycline photosensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_doxycycline_liver_injury_fires_tetrahep(self):
        b = analyze("dog", "doxycycline, liver injury")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline hepatotoxicity", loc)
        self.assertIn("not an icterus-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_doxy_icterus_fires_tetrahep(self):
        b = analyze("cat", "doxy, icterus")
        loc = b["localization"].lower()
        self.assertIn("feline tetracycline hepatotoxicity", loc)
        self.assertIn("not an icterus-alone", loc)
        self.assertNotIn("feline hepatic lipidosis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetraphoto_plus_tetrahep_concatenates(self):
        b = analyze("dog", "doxycycline, photosensitivity, jaundice")
        loc = b["localization"].lower()
        self.assertIn("canine tetracycline photosensitivity", loc)
        self.assertIn("canine tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lipidosis_plus_tetrahep_concatenates(self):
        b = analyze("cat", "hepatic lipidosis, doxycycline, jaundice")
        loc = b["localization"].lower()
        self.assertIn("feline hepatic lipidosis", loc)
        self.assertIn("feline tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetraphoto_without_jaundice_is_not_tetrahep(self):
        b = analyze("dog", "doxycycline, photosensitivity")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tetracycline photosensitivity", loc)
        self.assertNotIn("canine tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lipidosis_without_tetra_is_not_tetrahep(self):
        b = analyze("cat", "hepatic lipidosis, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline hepatic lipidosis", loc)
        self.assertNotIn("feline tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pancreatitis_jaundice_is_not_tetrahep(self):
        b = analyze("dog", "pancreatitis, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine pancreatitis", loc)
        self.assertNotIn("canine tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tetracycline_is_not_tetrahep(self):
        b = analyze("dog", "tetracycline")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_jaundice_is_not_tetrahep(self):
        b = analyze("dog", "jaundice")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_tetrahep(self):
        b = analyze("horse", "tetracycline, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine tetracycline hepatotoxicity", loc)
        self.assertNotIn("feline tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_penhyper_is_not_an_allergy_alone(self):
        b = analyze("dog", "amoxicillin, anaphylaxis")
        loc = b["localization"].lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("epinephrine is the crash drug", joined)
        self.assertIn("penicillin mg/kg", joined)
        self.assertNotIn("canine tetracycline hepatotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ampicillin_hives_fires_penhyper(self):
        b = analyze("dog", "ampicillin, hives")
        loc = b["localization"].lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cloxacillin_urticaria_fires_penhyper(self):
        b = analyze("cat", "cloxacillin, urticaria")
        loc = b["localization"].lower()
        self.assertIn("feline penicillin hypersensitivity", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_vaccine_anaphylaxis_concatenates_with_penhyper(self):
        b = analyze("dog", "amoxicillin, vaccine reaction, anaphylaxis")
        loc = b["localization"].lower()
        self.assertIn("distributive shock", loc)
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_vaccine_anaphylaxis_without_penicillin_is_not_penhyper(self):
        b = analyze("dog", "anaphylaxis after vaccine, collapse, no hives")
        loc = (b["localization"] or "").lower()
        self.assertIn("distributive shock", loc)
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminobeta_is_not_penhyper(self):
        b = analyze("dog", "gentamicin, ampicillin, same syringe")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside-beta-lactam syringe mix", loc)
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrahep_is_not_penhyper(self):
        b = analyze("dog", "tetracycline, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tetracycline hepatotoxicity", loc)
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_penicillin_is_not_penhyper(self):
        b = analyze("dog", "penicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_allergy_is_not_penhyper(self):
        b = analyze("dog", "allergy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penicillin_plus_allergy_is_not_penhyper(self):
        b = analyze("dog", "penicillin, allergy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hymenoptera_without_penicillin_is_not_penhyper(self):
        b = analyze("dog", "hymenoptera, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("distributive shock", loc)
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_penhyper(self):
        b = analyze("horse", "penicillin, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("feline penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_procaineiv_is_not_a_seizure_alone(self):
        b = analyze("dog", "procaine penicillin, IV")
        loc = b["localization"].lower()
        self.assertIn("canine procaine penicillin iv cns", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not give procaine penicillin iv", joined)
        self.assertIn("penicillin mg/kg", joined)
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_procaine_penicillin_seizure_concatenates(self):
        b = analyze("dog", "procaine penicillin, seizure")
        loc = b["localization"].lower()
        self.assertIn("canine procaine penicillin iv cns", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("status is >5 min", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_procaine_ataxia_fires_procaineiv(self):
        b = analyze("cat", "procaine penicillin, ataxia")
        loc = b["localization"].lower()
        self.assertIn("feline procaine penicillin iv cns", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_concatenates_with_procaineiv(self):
        b = analyze("dog", "procaine penicillin, IV, anaphylaxis")
        loc = b["localization"].lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_procaineiv(self):
        b = analyze("dog", "amoxicillin, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_seizure_without_procaine_is_not_procaineiv(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_metro_neuro_is_not_procaineiv(self):
        b = analyze("dog", "metronidazole, seizure")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine metronidazole neurotoxicity", loc)
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_procaine_penicillin_is_not_procaineiv(self):
        b = analyze("dog", "procaine penicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_procaineiv(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penicillin_iv_without_procaine_is_not_procaineiv(self):
        b = analyze("dog", "penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_procaineiv(self):
        b = analyze("horse", "procaine penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertNotIn("feline procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_kpeniv_is_not_an_arrest_alone(self):
        b = analyze("dog", "potassium penicillin, too-fast IV")
        loc = b["localization"].lower()
        self.assertIn("canine potassium penicillin too-fast iv", loc)
        self.assertIn("not an arrest-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not bolus potassium penicillin", joined)
        self.assertIn("penicillin mg/kg", joined)
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kpen_arrest_concatenates_recover(self):
        b = analyze("dog", "potassium penicillin, arrest")
        loc = b["localization"].lower()
        self.assertIn("canine potassium penicillin too-fast iv", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("2-minute cycles", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_penicillin_k_hyperkalemia_fires_kpeniv(self):
        b = analyze("cat", "penicillin K, hyperkalemia")
        loc = b["localization"].lower()
        self.assertIn("feline potassium penicillin too-fast iv", loc)
        self.assertIn("not an arrest-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_procaineiv_is_not_kpeniv(self):
        b = analyze("dog", "procaine penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine procaine penicillin iv cns", loc)
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_kpeniv(self):
        b = analyze("dog", "amoxicillin, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cpr_without_kpen_is_not_kpeniv(self):
        b = analyze("dog", "arrest, cpr")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kpen_iv_without_too_fast_is_not_kpeniv(self):
        b = analyze("dog", "potassium penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_potassium_penicillin_is_not_kpeniv(self):
        b = analyze("dog", "potassium penicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_arrest_is_not_kpeniv(self):
        b = analyze("dog", "arrest")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penicillin_arrest_without_potassium_is_not_kpeniv(self):
        b = analyze("dog", "penicillin, arrest")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_kpeniv(self):
        b = analyze("horse", "potassium penicillin, too-fast IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertNotIn("feline potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_benziv_is_not_an_im_alone(self):
        b = analyze("dog", "benzathine penicillin, IV")
        loc = b["localization"].lower()
        self.assertIn("canine benzathine penicillin never iv", loc)
        self.assertIn("not an im-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not give benzathine penicillin iv", joined)
        self.assertIn("penicillin mg/kg", joined)
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_benzathine_vein_fires_benziv(self):
        b = analyze("dog", "benzathine penicillin, vein")
        loc = b["localization"].lower()
        self.assertIn("canine benzathine penicillin never iv", loc)
        self.assertIn("not an im-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_benzathine_intravenous_fires_benziv(self):
        b = analyze("cat", "benzathine penicillin, intravenous")
        loc = b["localization"].lower()
        self.assertIn("feline benzathine penicillin never iv", loc)
        self.assertIn("not an im-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_procaine_benzathine_iv_concatenates(self):
        b = analyze("dog", "procaine penicillin G benzathine, IV")
        loc = b["localization"].lower()
        self.assertIn("canine procaine penicillin iv cns", loc)
        self.assertIn("canine benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kpeniv_is_not_benziv(self):
        b = analyze("dog", "potassium penicillin, too-fast IV")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine potassium penicillin too-fast iv", loc)
        self.assertNotIn("canine benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_procaineiv_without_benzathine_is_not_benziv(self):
        b = analyze("dog", "procaine penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine procaine penicillin iv cns", loc)
        self.assertNotIn("canine benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_benziv(self):
        b = analyze("dog", "amoxicillin, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_benzathine_penicillin_is_not_benziv(self):
        b = analyze("dog", "benzathine penicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_benzathine_im_is_not_benziv(self):
        b = analyze("dog", "benzathine penicillin, IM")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_im_is_not_benziv(self):
        b = analyze("dog", "IM")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_benziv(self):
        b = analyze("horse", "benzathine penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine benzathine penicillin never iv", loc)
        self.assertNotIn("feline benzathine penicillin never iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_napeniv_is_not_a_hypernatremia_alone(self):
        b = analyze("dog", "sodium penicillin, too-fast IV")
        loc = b["localization"].lower()
        self.assertIn("canine sodium penicillin too-fast iv", loc)
        self.assertIn("not a hypernatremia-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not bolus sodium penicillin", joined)
        self.assertIn("penicillin mg/kg", joined)
        self.assertNotIn("canine potassium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_napen_hypernatremia_fires_napeniv(self):
        b = analyze("dog", "sodium penicillin, hypernatremia")
        loc = b["localization"].lower()
        self.assertIn("canine sodium penicillin too-fast iv", loc)
        self.assertIn("not a hypernatremia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_penicillin_na_hypernatremia_fires_napeniv(self):
        b = analyze("cat", "penicillin Na, hypernatremia")
        loc = b["localization"].lower()
        self.assertIn("feline sodium penicillin too-fast iv", loc)
        self.assertIn("not a hypernatremia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hhs_concatenates_with_napeniv(self):
        b = analyze("dog", "sodium penicillin, hypernatremia, HHS")
        loc = b["localization"].lower()
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("canine sodium penicillin too-fast iv", loc)
        self.assertIn("hhs is not dka", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_kpeniv_is_not_napeniv(self):
        b = analyze("dog", "potassium penicillin, too-fast IV")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine potassium penicillin too-fast iv", loc)
        self.assertNotIn("canine sodium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_benziv_is_not_napeniv(self):
        b = analyze("dog", "benzathine penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine benzathine penicillin never iv", loc)
        self.assertNotIn("canine sodium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_procaineiv_is_not_napeniv(self):
        b = analyze("dog", "procaine penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine procaine penicillin iv cns", loc)
        self.assertNotIn("canine sodium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_napen_iv_without_too_fast_is_not_napeniv(self):
        b = analyze("dog", "sodium penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine sodium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sodium_penicillin_is_not_napeniv(self):
        b = analyze("dog", "sodium penicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine sodium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hypernatremia_is_not_napeniv(self):
        b = analyze("dog", "hypernatremia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine sodium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_napeniv(self):
        b = analyze("horse", "sodium penicillin, too-fast IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine sodium penicillin too-fast iv", loc)
        self.assertNotIn("feline sodium penicillin too-fast iv", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_pengneg_is_not_a_sepsis_alone(self):
        b = analyze("dog", "amoxicillin, Pseudomonas")
        loc = b["localization"].lower()
        self.assertIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIn("not a sepsis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send penicillin as the pseudomonas plan", joined)
        self.assertIn("penicillin mg/kg", joined)
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ampicillin_gram_neg_fires_pengneg(self):
        b = analyze("dog", "ampicillin, gram-negative")
        loc = b["localization"].lower()
        self.assertIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_penicillin_gram_neg_fires_pengneg(self):
        b = analyze("cat", "penicillin, gram neg")
        loc = b["localization"].lower()
        self.assertIn("feline penicillin gram-negative coverage gap", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoanaer_concatenates_with_pengneg(self):
        b = analyze("dog", "gentamicin, Bacteroides, ampicillin, Pseudomonas")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoanaer_is_not_pengneg(self):
        b = analyze("dog", "gentamicin, Bacteroides")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_pengneg(self):
        b = analyze("dog", "amoxicillin, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_napeniv_is_not_pengneg(self):
        b = analyze("dog", "sodium penicillin, too-fast IV")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine sodium penicillin too-fast iv", loc)
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_penicillin_is_not_pengneg(self):
        b = analyze("dog", "penicillin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sepsis_is_not_pengneg(self):
        b = analyze("dog", "sepsis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penicillin_plus_sepsis_is_not_pengneg(self):
        b = analyze("dog", "penicillin, sepsis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_pengneg(self):
        b = analyze("horse", "penicillin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertNotIn("feline penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cephcross_is_not_an_allergy_alone(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalexin after a named penicillin allergy", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_cross_react_fires_cephcross(self):
        b = analyze("dog", "cefazolin, cross-reactivity")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_hypersensitivity_fires_cephcross(self):
        b = analyze("cat", "cefovecin, hypersensitivity")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin penicillin cross-reactivity", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_concatenates_with_cephcross(self):
        b = analyze("dog", "cephalexin, amoxicillin, hypersensitivity")
        loc = b["localization"].lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_cephcross(self):
        b = analyze("dog", "amoxicillin, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pengneg_is_not_cephcross(self):
        b = analyze("dog", "amoxicillin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin gram-negative coverage gap", loc)
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_vaccine_anaphylaxis_without_cephalosporin_is_not_cephcross(self):
        b = analyze("dog", "anaphylaxis after vaccine, collapse, no hives")
        loc = (b["localization"] or "").lower()
        self.assertIn("distributive shock", loc)
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cephcross(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_allergy_is_not_cephcross(self):
        b = analyze("dog", "allergy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_plus_allergy_is_not_cephcross(self):
        b = analyze("dog", "cephalexin, allergy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hymenoptera_without_cephalosporin_is_not_cephcross(self):
        b = analyze("dog", "hymenoptera, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("distributive shock", loc)
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cephcross(self):
        b = analyze("horse", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("feline cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehimha_is_not_an_imha_alone(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalexin-associated imha home as primary imha", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_hemolysis_fires_cehimha(self):
        b = analyze("dog", "cefazolin, hemolysis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_spherocyte_fires_cehimha(self):
        b = analyze("cat", "cefovecin, spherocyte")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_imha_concatenates_with_cehimha(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = b["localization"].lower()
        self.assertIn("intravascular or extravascular hemolysis", loc)
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_concatenates_with_cehimha(self):
        b = analyze("dog", "cephalexin, penicillin allergy, IMHA")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehimha(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqhema_is_not_cehimha(self):
        b = analyze("dog", "enrofloxacin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone hemolytic anemia", loc)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_cehimha(self):
        b = analyze("dog", "amoxicillin, anaphylaxis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehimha(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_imha_is_not_cehimha(self):
        b = analyze("dog", "IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("intravascular or extravascular hemolysis", loc)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehimha(self):
        b = analyze("horse", "cephalexin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("feline cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehitp_is_not_an_itp_alone(self):
        b = analyze("dog", "cephalexin, thrombocytopenia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIn("not an itp-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalexin-associated thrombocytopenia home as primary itp",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertIn("30k", joined)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_itp_fires_cehitp(self):
        b = analyze("dog", "cefazolin, ITP")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIn("not an itp-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_platelet_fires_cehitp(self):
        b = analyze("cat", "cefovecin, platelet")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated thrombocytopenia", loc)
        self.assertIn("not an itp-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_itp_concatenates_with_cehitp(self):
        b = analyze("dog", "cephalexin, ITP")
        loc = b["localization"].lower()
        self.assertIn("canine itp", loc)
        self.assertIn("not cavalier macrothrombocytopenia", loc)
        self.assertIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_concatenates_with_cehitp(self):
        b = analyze("dog", "cephalexin, IMHA, thrombocytopenia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_is_not_cehitp(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehitp(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehitp(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_itp_is_not_cehitp(self):
        b = analyze("dog", "ITP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine itp", loc)
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_lepto_thrombocytopenia_is_not_cehitp(self):
        b = analyze("dog", "lepto, jaundice, AKI, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehitp(self):
        b = analyze("horse", "cephalexin, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertNotIn("feline cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehneut_is_not_a_sepsis_alone(self):
        b = analyze("dog", "cephalexin, neutropenia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIn("not a sepsis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalexin-associated neutropenia home as sepsis",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertIn("g-csf", joined)
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_agranulocytosis_fires_cehneut(self):
        b = analyze("dog", "cefazolin, agranulocytosis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_neutrophil_fires_cehneut(self):
        b = analyze("cat", "cefovecin, neutrophil")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated neutropenia", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehitp_concatenates_with_cehneut(self):
        b = analyze("dog", "cephalexin, thrombocytopenia, neutropenia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehitp_is_not_cehneut(self):
        b = analyze("dog", "cephalexin, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_is_not_cehneut(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pengneg_is_not_cehneut(self):
        b = analyze("dog", "amoxicillin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin gram-negative coverage gap", loc)
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehneut(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sepsis_is_not_cehneut(self):
        b = analyze("dog", "sepsis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_plus_sepsis_is_not_cehneut(self):
        b = analyze("dog", "cephalexin, sepsis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehneut(self):
        b = analyze("horse", "cephalexin, neutropenia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertNotIn("feline cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehcdiff_is_not_a_diarrhea_alone(self):
        b = analyze("dog", "cephalexin, C. difficile")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIn("not a diarrhea-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalexin-associated c. difficile home as diarrhea",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertIn("metronidazole", joined)
        self.assertNotIn("canine cephalosporin-associated neutropenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_clostridioides_fires_cehcdiff(self):
        b = analyze("dog", "cefazolin, Clostridioides")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIn("not a diarrhea-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_superinfection_fires_cehcdiff(self):
        b = analyze("cat", "cefovecin, superinfection")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated c. difficile", loc)
        self.assertIn("not a diarrhea-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_colitis_concatenates_with_cehcdiff(self):
        b = analyze("dog", "cephalexin, C. difficile, colitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIn("canine colitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehneut_is_not_cehcdiff(self):
        b = analyze("dog", "cephalexin, neutropenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated neutropenia", loc)
        self.assertNotIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ciprocol_is_not_cehcdiff(self):
        b = analyze("dog", "ciprofloxacin, colitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ciprofloxacin colitis", loc)
        self.assertNotIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_colitis_is_not_cehcdiff(self):
        b = analyze("cat", "colitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline colitis", loc)
        self.assertNotIn("feline cephalosporin-associated c. difficile", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehcdiff(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_diarrhea_is_not_cehcdiff(self):
        b = analyze("dog", "diarrhea")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_plus_diarrhea_is_not_cehcdiff(self):
        b = analyze("dog", "cephalexin, diarrhea")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehcdiff(self):
        b = analyze("horse", "cephalexin, C. difficile")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated c. difficile", loc)
        self.assertNotIn("feline cephalosporin-associated c. difficile", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehneg_is_not_a_sepsis_alone(self):
        b = analyze("dog", "cephalexin, Pseudomonas")
        loc = b["localization"].lower()
        self.assertIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIn("not a sepsis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalexin as the pseudomonas plan", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_gram_neg_fires_cehneg(self):
        b = analyze("dog", "cefazolin, gram-negative")
        loc = b["localization"].lower()
        self.assertIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cephalexin_gram_neg_fires_cehneg(self):
        b = analyze("cat", "cephalexin, gram neg")
        loc = b["localization"].lower()
        self.assertIn("feline first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pengneg_concatenates_with_cehneg(self):
        b = analyze("dog", "amoxicillin, Pseudomonas, cephalexin")
        loc = b["localization"].lower()
        self.assertIn("canine penicillin gram-negative coverage gap", loc)
        self.assertIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pengneg_is_not_cehneg(self):
        b = analyze("dog", "amoxicillin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin gram-negative coverage gap", loc)
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcdiff_is_not_cehneg(self):
        b = analyze("dog", "cephalexin, C. difficile")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehneut_is_not_cehneg(self):
        b = analyze("dog", "cephalexin, neutropenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated neutropenia", loc)
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefpodoxime_pseudomonas_is_not_cehneg(self):
        b = analyze("dog", "cefpodoxime, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehneg(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sepsis_is_not_cehneg(self):
        b = analyze("dog", "sepsis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_plus_sepsis_is_not_cehneg(self):
        b = analyze("dog", "cephalexin, sepsis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehneg(self):
        b = analyze("horse", "cephalexin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertNotIn("feline first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehag_is_not_an_aki_alone(self):
        b = analyze("dog", "cephalexin, gentamicin, AKI")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalosporin plus aminoglycoside home as aki", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertIn("aminoglycoside mg/kg", joined)
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_amikacin_azotemia_fires_cehag(self):
        b = analyze("dog", "cefazolin, amikacin, azotemia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_tobramycin_nephrotox_fires_cehag(self):
        b = analyze("cat", "cefovecin, tobramycin, nephrotox")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_concatenates_with_cehag(self):
        b = analyze("dog", "cefpodoxime, gentamicin, AKI")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoaki_is_not_cehag(self):
        b = analyze("dog", "gentamicin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside nephrotoxicity", loc)
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminonsaid_is_not_cehag(self):
        b = analyze("dog", "gentamicin, carprofen")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside-nsaid nephrotoxicity stack", loc)
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehneg_is_not_cehag(self):
        b = analyze("dog", "cephalexin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcdiff_is_not_cehag(self):
        b = analyze("dog", "cephalexin, C. difficile")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_gentamicin_without_aki_is_not_cehag(self):
        b = analyze("dog", "cephalexin, gentamicin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_aki_without_aminoglycoside_is_not_cehag(self):
        b = analyze("dog", "cephalexin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehag(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_aki_is_not_cehag(self):
        b = analyze("dog", "AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehag(self):
        b = analyze("horse", "cephalexin, gentamicin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertNotIn("feline cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehstaph_is_not_a_pyoderma_alone(self):
        b = analyze("dog", "cefpodoxime, pyoderma")
        loc = b["localization"].lower()
        self.assertIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIn("not a pyoderma-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cefpodoxime as the staphylococcal pyoderma plan", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefovecin_staphylococcus_fires_cehstaph(self):
        b = analyze("dog", "cefovecin, Staphylococcus")
        loc = b["localization"].lower()
        self.assertIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIn("not a pyoderma-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefpodoxime_skin_infection_fires_cehstaph(self):
        b = analyze("cat", "cefpodoxime, skin infection")
        loc = b["localization"].lower()
        self.assertIn("feline third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIn("not a pyoderma-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcdiff_concatenates_with_cehstaph(self):
        b = analyze("dog", "cefpodoxime, C. difficile, pyoderma")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehag_is_not_cehstaph(self):
        b = analyze("dog", "cefpodoxime, gentamicin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehneg_is_not_cehstaph(self):
        b = analyze("dog", "cephalexin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcdiff_is_not_cehstaph(self):
        b = analyze("dog", "cefpodoxime, C. difficile")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pyoderma_is_not_cehstaph(self):
        b = analyze("dog", "cephalexin, pyoderma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_staphylococcus_is_not_cehstaph(self):
        b = analyze("dog", "cefazolin, Staphylococcus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cefpodoxime_is_not_cehstaph(self):
        b = analyze("dog", "cefpodoxime")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pyoderma_is_not_cehstaph(self):
        b = analyze("dog", "pyoderma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehstaph(self):
        b = analyze("horse", "cefpodoxime, pyoderma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertNotIn("feline third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehentero_is_not_a_uti_alone(self):
        b = analyze("dog", "cephalexin, Enterococcus")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIn("not a uti-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalexin as the enterococcus plan", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_enterococcal_fires_cehentero(self):
        b = analyze("dog", "cefazolin, enterococcal")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_enterococci_fires_cehentero(self):
        b = analyze("cat", "cefovecin, enterococci")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin enterococcal coverage gap", loc)
        self.assertIn("not a uti-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehstaph_concatenates_with_cehentero(self):
        b = analyze("dog", "cefpodoxime, Staphylococcus, Enterococcus")
        loc = b["localization"].lower()
        self.assertIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehstaph_is_not_cehentero(self):
        b = analyze("dog", "cefpodoxime, pyoderma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertNotIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehneg_is_not_cehentero(self):
        b = analyze("dog", "cephalexin, Pseudomonas")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine first-generation cephalosporin gram-negative coverage gap", loc)
        self.assertNotIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehag_is_not_cehentero(self):
        b = analyze("dog", "cefpodoxime, gentamicin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertNotIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehentero(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_uti_is_not_cehentero(self):
        b = analyze("dog", "UTI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_plus_uti_is_not_cehentero(self):
        b = analyze("dog", "cephalexin, UTI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehentero(self):
        b = analyze("horse", "cephalexin, Enterococcus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertNotIn("feline cephalosporin enterococcal coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehanaer_is_not_a_peritonitis_alone(self):
        b = analyze("dog", "cephalexin, peritonitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIn("not a peritonitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalexin as the anaerobic peritonitis plan", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_bacteroides_fires_cehanaer(self):
        b = analyze("dog", "cefazolin, Bacteroides")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIn("not a peritonitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_anaerobes_fires_cehanaer(self):
        b = analyze("cat", "cefovecin, anaerobes")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin anaerobic coverage gap", loc)
        self.assertIn("not a peritonitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoanaer_concatenates_with_cehanaer(self):
        b = analyze("dog", "cephalexin, gentamicin, peritonitis")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminoanaer_is_not_cehanaer(self):
        b = analyze("dog", "gentamicin, peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside anaerobic coverage gap", loc)
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehentero_is_not_cehanaer(self):
        b = analyze("dog", "cephalexin, Enterococcus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehstaph_is_not_cehanaer(self):
        b = analyze("dog", "cefpodoxime, pyoderma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine third-generation cephalosporin staphylococcal coverage gap", loc)
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcdiff_is_not_cehanaer(self):
        b = analyze("dog", "cephalexin, C. difficile")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated c. difficile", loc)
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefoxitin_peritonitis_is_not_cehanaer(self):
        b = analyze("dog", "cefoxitin, peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fip_plus_cephalexin_is_not_cehanaer(self):
        b = analyze("cat", "feline infectious peritonitis, cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline cephalosporin anaerobic coverage gap", loc)
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ica_anaerobic_is_not_cehanaer(self):
        b = analyze("dog", "cephalexin, iCa anaerobic")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehanaer(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_peritonitis_is_not_cehanaer(self):
        b = analyze("dog", "peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehanaer(self):
        b = analyze("horse", "cephalexin, peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertNotIn("feline cephalosporin anaerobic coverage gap", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehcsf_is_not_a_meningitis_alone(self):
        b = analyze("dog", "cephalexin, meningitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalexin or cefazolin as the meningitis plan", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_csf_fires_cehcsf(self):
        b = analyze("dog", "cefazolin, CSF")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_encephalitis_fires_cehcsf(self):
        b = analyze("cat", "cefovecin, encephalitis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminocsf_concatenates_with_cehcsf(self):
        b = analyze("dog", "cephalexin, gentamicin, meningitis")
        loc = b["localization"].lower()
        self.assertIn("canine aminoglycoside poor csf penetration", loc)
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_aminocsf_is_not_cehcsf(self):
        b = analyze("dog", "gentamicin, meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine aminoglycoside poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehanaer_is_not_cehcsf(self):
        b = analyze("dog", "cephalexin, peritonitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin anaerobic coverage gap", loc)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehentero_is_not_cehcsf(self):
        b = analyze("dog", "cephalexin, Enterococcus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin enterococcal coverage gap", loc)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_gcsf_is_not_cehcsf(self):
        b = analyze("dog", "cephalexin, G-CSF")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_srma_without_meningitis_word_is_not_cehcsf(self):
        b = analyze("dog", "SRMA, cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehcsf(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_meningitis_is_not_cehcsf(self):
        b = analyze("dog", "meningitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehcsf(self):
        b = analyze("horse", "cephalexin, meningitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("feline cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_otogenic_plus_cehcsf_concatenates(self):
        b = analyze("dog", "otogenic meningitis, cephalexin")
        loc = b["localization"].lower()
        self.assertIn("otogenic meningitis", loc)
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefpodoxime_blood_brain_fires_cehcsf(self):
        b = analyze("dog", "cefpodoxime, blood-brain")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehsz_is_not_a_seizure_alone(self):
        b = analyze("dog", "cefazolin, seizure")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated seizures", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send a cephalosporin-seizure home as idiopathic epilepsy", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine procaine penicillin iv cns", loc)
        self.assertNotIn("canine fluoroquinolone gaba", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_status_fires_cehsz(self):
        b = analyze("dog", "cephalexin, status epilepticus")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated seizures", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_neurotox_fires_cehsz(self):
        b = analyze("cat", "cefovecin, neurotoxicity")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated seizures", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcsf_concatenates_with_cehsz(self):
        b = analyze("dog", "cefazolin, CSF, seizure")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcsf_is_not_cehsz(self):
        b = analyze("dog", "cefazolin, CSF")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_procaineiv_is_not_cehsz(self):
        b = analyze("dog", "procaine penicillin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine procaine penicillin iv cns", loc)
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqgaba_is_not_cehsz(self):
        b = analyze("dog", "enrofloxacin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_fqgaba_concatenates_with_cehsz(self):
        b = analyze("dog", "cefazolin, enrofloxacin, seizure")
        loc = b["localization"].lower()
        self.assertIn("canine fluoroquinolone gaba", loc)
        self.assertIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_metrotox_is_not_cehsz(self):
        b = analyze("dog", "metronidazole, seizure")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine metronidazole neurotoxicity", loc)
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cefazolin_is_not_cehsz(self):
        b = analyze("dog", "cefazolin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehsz(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehsz(self):
        b = analyze("horse", "cefazolin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertNotIn("feline cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehmtt_is_not_a_coagulopathy_alone(self):
        b = analyze("dog", "cefotetan, bleeding")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIn("not a coagulopathy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send mtt-cephalosporin bleeding home as a simple coagulopathy", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertIn("vitamin k mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefoperazone_hypoprothrombinemia_fires_cehmtt(self):
        b = analyze("dog", "cefoperazone, hypoprothrombinemia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIn("not a coagulopathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefamandole_vitamin_k_fires_cehmtt(self):
        b = analyze("cat", "cefamandole, vitamin K")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIn("not a coagulopathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nmtt_coagulopathy_fires_cehmtt(self):
        b = analyze("dog", "NMTT, coagulopathy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIn("not a coagulopathy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_bleeding_is_not_cehmtt(self):
        b = analyze("dog", "cephalexin, bleeding")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_vitamin_k_is_not_cehmtt(self):
        b = analyze("dog", "cefazolin, vitamin K")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_is_not_cehmtt(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehitp_is_not_cehmtt(self):
        b = analyze("dog", "cephalexin, thrombocytopenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated thrombocytopenia", loc)
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsz_is_not_cehmtt(self):
        b = analyze("dog", "cefazolin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated seizures", loc)
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cefotetan_is_not_cehmtt(self):
        b = analyze("dog", "cefotetan")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_bleeding_is_not_cehmtt(self):
        b = analyze("dog", "bleeding")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehmtt(self):
        b = analyze("horse", "cefotetan, bleeding")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertNotIn("feline cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehdis_is_not_an_intoxication_alone(self):
        b = analyze("dog", "cefotetan, alcohol")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIn("not an intoxication-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send mtt-cephalosporin plus alcohol home as a simple intoxication", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefoperazone_ethanol_fires_cehdis(self):
        b = analyze("dog", "cefoperazone, ethanol")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIn("not an intoxication-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefamandole_disulfiram_fires_cehdis(self):
        b = analyze("cat", "cefamandole, disulfiram")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIn("not an intoxication-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_nmtt_acetaldehyde_fires_cehdis(self):
        b = analyze("dog", "NMTT, acetaldehyde")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIn("not an intoxication-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmtt_concatenates_with_cehdis(self):
        b = analyze("dog", "cefotetan, bleeding, alcohol")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmtt_is_not_cehdis(self):
        b = analyze("dog", "cefotetan, bleeding")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertNotIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_alcohol_is_not_cehdis(self):
        b = analyze("dog", "cephalexin, alcohol")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsz_is_not_cehdis(self):
        b = analyze("dog", "cefazolin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated seizures", loc)
        self.assertNotIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cefotetan_is_not_cehdis(self):
        b = analyze("dog", "cefotetan")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_alcohol_is_not_cehdis(self):
        b = analyze("dog", "alcohol")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehdis(self):
        b = analyze("horse", "cefotetan, alcohol")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertNotIn("feline cephalosporin mtt disulfiram-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehctx_is_not_a_cholecystitis_alone(self):
        b = analyze("dog", "ceftriaxone, biliary sludge")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertIn("not a cholecystitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send ceftriaxone sludge home as surgical cholecystitis-first", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("gallbladder mucocele", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_pseudolithiasis_fires_cehctx(self):
        b = analyze("dog", "ceftriaxone, pseudolithiasis")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertIn("not a cholecystitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ceftriaxone_calcium_salt_fires_cehctx(self):
        b = analyze("cat", "ceftriaxone, calcium-ceftriaxone")
        loc = b["localization"].lower()
        self.assertIn("feline ceftriaxone biliary sludge", loc)
        self.assertIn("not a cholecystitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_mucocele_concatenates_with_cehctx(self):
        b = analyze("dog", "ceftriaxone, immobile sludge")
        loc = b["localization"].lower()
        self.assertIn("gallbladder mucocele", loc)
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kiwi_without_ceftriaxone_is_not_cehctx(self):
        b = analyze("dog", "kiwi gallbladder")
        loc = (b["localization"] or "").lower()
        self.assertIn("gallbladder mucocele", loc)
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_cholecystitis_is_not_cehctx(self):
        b = analyze("dog", "ceftriaxone, cholecystitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("gallbladder mucocele", loc)
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_sludge_is_not_cehctx(self):
        b = analyze("dog", "cephalexin, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefotetan_sludge_is_not_cehctx(self):
        b = analyze("dog", "cefotetan, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdis_is_not_cehctx(self):
        b = analyze("dog", "cefotetan, alcohol")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ceftriaxone_is_not_cehctx(self):
        b = analyze("dog", "ceftriaxone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_sludge_is_not_cehctx(self):
        b = analyze("dog", "sludge")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehctx(self):
        b = analyze("horse", "ceftriaxone, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("feline ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehcaiv_is_not_a_line_clog_alone(self):
        b = analyze("dog", "ceftriaxone, LRS")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIn("not a line-clog-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not mix ceftriaxone with calcium-containing iv fluids", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_ysite_fires_cehcaiv(self):
        b = analyze("dog", "ceftriaxone, Y-site")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIn("not a line-clog-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ceftriaxone_calcium_gluconate_fires_cehcaiv(self):
        b = analyze("cat", "ceftriaxone, calcium gluconate")
        loc = b["localization"].lower()
        self.assertIn("feline ceftriaxone-calcium iv precipitation", loc)
        self.assertIn("not a line-clog-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_neonate_iv_fires_cehcaiv(self):
        b = analyze("dog", "ceftriaxone, neonate, IV")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIn("not a line-clog-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctx_concatenates_with_cehcaiv(self):
        b = analyze("dog", "ceftriaxone, biliary sludge, LRS")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctx_is_not_cehcaiv(self):
        b = analyze("dog", "ceftriaxone, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_calcium_ceftriaxone_salt_is_not_cehcaiv(self):
        b = analyze("dog", "ceftriaxone, calcium-ceftriaxone")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_lrs_is_not_cehcaiv(self):
        b = analyze("dog", "cephalexin, LRS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdis_is_not_cehcaiv(self):
        b = analyze("dog", "cefotetan, alcohol")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ceftriaxone_is_not_cehcaiv(self):
        b = analyze("dog", "ceftriaxone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_calcium_is_not_cehcaiv(self):
        b = analyze("dog", "calcium")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehcaiv(self):
        b = analyze("horse", "ceftriaxone, LRS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertNotIn("feline ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehnl_is_not_a_urolith_alone(self):
        b = analyze("dog", "ceftriaxone, nephrolith")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIn("not a urolith-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send ceftriaxone urinary sludge home as a stone-first", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_urinary_sludge_fires_cehnl(self):
        b = analyze("dog", "ceftriaxone, urinary sludge")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIn("not a urolith-alone", loc)
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ceftriaxone_crystalluria_fires_cehnl(self):
        b = analyze("cat", "ceftriaxone, crystalluria")
        loc = b["localization"].lower()
        self.assertIn("feline ceftriaxone nephrolithiasis", loc)
        self.assertIn("not a urolith-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_kidney_stone_fires_cehnl(self):
        b = analyze("dog", "ceftriaxone, kidney stone")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIn("not a urolith-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctx_concatenates_with_cehnl(self):
        b = analyze("dog", "ceftriaxone, biliary sludge, urinary sludge")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctx_is_not_cehnl(self):
        b = analyze("dog", "ceftriaxone, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcaiv_is_not_cehnl(self):
        b = analyze("dog", "ceftriaxone, LRS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_nephrolith_is_not_cehnl(self):
        b = analyze("dog", "cephalexin, nephrolith")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmtt_is_not_cehnl(self):
        b = analyze("dog", "cefotetan, bleeding")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ceftriaxone_is_not_cehnl(self):
        b = analyze("dog", "ceftriaxone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_urolith_is_not_cehnl(self):
        b = analyze("dog", "urolith")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehnl(self):
        b = analyze("horse", "ceftriaxone, nephrolith")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertNotIn("feline ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehbili_is_not_a_jaundice_alone(self):
        b = analyze("dog", "ceftriaxone, bilirubin")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIn("not a jaundice-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send ceftriaxone home as a jaundice-first", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_neonate_jaundice_fires_cehbili(self):
        b = analyze("dog", "ceftriaxone, neonate, jaundice")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIn("not a jaundice-alone", loc)
        self.assertNotIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ceftriaxone_kernicterus_fires_cehbili(self):
        b = analyze("cat", "ceftriaxone, kernicterus")
        loc = b["localization"].lower()
        self.assertIn("feline ceftriaxone bilirubin displacement", loc)
        self.assertIn("not a jaundice-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_albumin_displacement_fires_cehbili(self):
        b = analyze("dog", "ceftriaxone, albumin displacement")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIn("not a jaundice-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcaiv_concatenates_with_cehbili(self):
        b = analyze("dog", "ceftriaxone, neonate, jaundice, LRS")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone-calcium iv precipitation", loc)
        self.assertIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctx_is_not_cehbili(self):
        b = analyze("dog", "ceftriaxone, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehnl_is_not_cehbili(self):
        b = analyze("dog", "ceftriaxone, nephrolith")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone nephrolithiasis", loc)
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetrahep_is_not_cehbili(self):
        b = analyze("dog", "tetracycline, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine tetracycline hepatotoxicity", loc)
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_bilirubin_is_not_cehbili(self):
        b = analyze("dog", "cephalexin, bilirubin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_jaundice_without_neonate_is_not_cehbili(self):
        b = analyze("dog", "ceftriaxone, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ceftriaxone_is_not_cehbili(self):
        b = analyze("dog", "ceftriaxone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_jaundice_is_not_cehbili(self):
        b = analyze("dog", "jaundice")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehbili(self):
        b = analyze("horse", "ceftriaxone, bilirubin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertNotIn("feline ceftriaxone bilirubin displacement", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehdat_is_not_an_imha_alone(self):
        b = analyze("dog", "cephalexin, Coombs")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIn("not an imha-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not pred a cephalosporin-positive dat as primary imha", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_dat_fires_cehdat(self):
        b = analyze("dog", "ceftriaxone, DAT")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefazolin_protein_adsorption_fires_cehdat(self):
        b = analyze("cat", "cefazolin, protein adsorption")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin false-positive direct coombs", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_concatenates_with_cehdat(self):
        b = analyze("dog", "cephalexin, IMHA, Coombs")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_is_not_cehdat(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbili_is_not_cehdat(self):
        b = analyze("dog", "ceftriaxone, bilirubin")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertNotIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctx_is_not_cehdat(self):
        b = analyze("dog", "ceftriaxone, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehdat(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_coombs_is_not_cehdat(self):
        b = analyze("dog", "Coombs")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehdat(self):
        b = analyze("horse", "cephalexin, Coombs")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertNotIn("feline cephalosporin false-positive direct coombs", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehfep_is_not_a_seizure_alone(self):
        b = analyze("dog", "cefepime, encephalopathy")
        loc = b["localization"].lower()
        self.assertIn("canine cefepime neurotoxicity", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cefepime encephalopathy home as idiopathic epilepsy", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated seizures", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefepime_nonconvulsive_status_fires_cehfep(self):
        b = analyze("dog", "cefepime, nonconvulsive status")
        loc = b["localization"].lower()
        self.assertIn("canine cefepime neurotoxicity", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefepime_myoclonus_fires_cehfep(self):
        b = analyze("cat", "cefepime, myoclonus")
        loc = b["localization"].lower()
        self.assertIn("feline cefepime neurotoxicity", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefepime_confusion_fires_cehfep(self):
        b = analyze("dog", "cefepime, confusion")
        loc = b["localization"].lower()
        self.assertIn("canine cefepime neurotoxicity", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsz_is_not_cehfep(self):
        b = analyze("dog", "cefazolin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated seizures", loc)
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcsf_is_not_cehfep(self):
        b = analyze("dog", "cephalexin, meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_procaineiv_is_not_cehfep(self):
        b = analyze("dog", "procaine penicillin, IV")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdat_is_not_cehfep(self):
        b = analyze("dog", "cephalexin, Coombs")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_encephalopathy_is_not_cehfep(self):
        b = analyze("dog", "ceftriaxone, encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefepime_seizure_without_encephalopathy_is_not_cehfep(self):
        b = analyze("dog", "cefepime, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cefepime_is_not_cehfep(self):
        b = analyze("dog", "cefepime")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehfep(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehfep(self):
        b = analyze("horse", "cefepime, encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefepime neurotoxicity", loc)
        self.assertNotIn("feline cefepime neurotoxicity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehctxha_is_not_an_imha_alone(self):
        b = analyze("dog", "ceftriaxone, IMHA")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send ceftriaxone hemolysis home as primary imha", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_hemolysis_fires_cehctxha(self):
        b = analyze("dog", "ceftriaxone, hemolysis")
        loc = b["localization"].lower()
        self.assertIn("canine ceftriaxone-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_ceftriaxone_spherocyte_fires_cehctxha(self):
        b = analyze("cat", "ceftriaxone, spherocyte")
        loc = b["localization"].lower()
        self.assertIn("feline ceftriaxone-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdat_concatenates_with_cehctxha(self):
        b = analyze("dog", "ceftriaxone, IMHA, Coombs")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_is_not_cehctxha(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdat_is_not_cehctxha(self):
        b = analyze("dog", "ceftriaxone, Coombs")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbili_is_not_cehctxha(self):
        b = analyze("dog", "ceftriaxone, bilirubin")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone bilirubin displacement", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfep_is_not_cehctxha(self):
        b = analyze("dog", "cefepime, encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cefepime neurotoxicity", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ceftriaxone_is_not_cehctxha(self):
        b = analyze("dog", "ceftriaxone")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_imha_is_not_cehctxha(self):
        b = analyze("dog", "IMHA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehctxha(self):
        b = analyze("horse", "ceftriaxone, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertNotIn("feline ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehctan_is_not_an_imha_alone(self):
        b = analyze("dog", "cefotetan, IMHA")
        loc = b["localization"].lower()
        self.assertIn("canine cefotetan-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cefotetan hemolysis home as primary imha", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefotetan_hemolysis_fires_cehctan(self):
        b = analyze("dog", "cefotetan, hemolysis")
        loc = b["localization"].lower()
        self.assertIn("canine cefotetan-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefotetan_spherocyte_fires_cehctan(self):
        b = analyze("cat", "cefotetan, spherocyte")
        loc = b["localization"].lower()
        self.assertIn("feline cefotetan-associated imha", loc)
        self.assertIn("not an imha-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmtt_concatenates_with_cehctan(self):
        b = analyze("dog", "cefotetan, bleeding, IMHA")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertIn("canine cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctxha_is_not_cehctan(self):
        b = analyze("dog", "ceftriaxone, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone-associated imha", loc)
        self.assertNotIn("canine cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_is_not_cehctan(self):
        b = analyze("dog", "cephalexin, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmtt_is_not_cehctan(self):
        b = analyze("dog", "cefotetan, bleeding")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertNotIn("canine cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdis_is_not_cehctan(self):
        b = analyze("dog", "cefotetan, alcohol")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin mtt disulfiram-like reaction", loc)
        self.assertNotIn("canine cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cefotetan_is_not_cehctan(self):
        b = analyze("dog", "cefotetan")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_imha_is_not_cehctan(self):
        b = analyze("dog", "IMHA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehctan(self):
        b = analyze("horse", "cefotetan, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cefotetan-associated imha", loc)
        self.assertNotIn("feline cefotetan-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehain_is_not_an_aki_alone(self):
        b = analyze("dog", "cephalexin, AIN")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIn("not an aki-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalosporin ain home as aki", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated imha", loc)
        self.assertNotIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_interstitial_nephritis_fires_cehain(self):
        b = analyze("dog", "cefazolin, interstitial nephritis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_eosinophiluria_fires_cehain(self):
        b = analyze("cat", "cefovecin, eosinophiluria")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIn("not an aki-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_allergic_nephritis_fires_cehain(self):
        b = analyze("dog", "ceftriaxone, allergic nephritis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehimha_concatenates_with_cehain(self):
        b = analyze("dog", "cephalexin, IMHA, AIN")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated imha", loc)
        self.assertIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctan_is_not_cehain(self):
        b = analyze("dog", "cefotetan, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cefotetan-associated imha", loc)
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehctxha_is_not_cehain(self):
        b = analyze("dog", "ceftriaxone, IMHA")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone-associated imha", loc)
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmtt_is_not_cehain(self):
        b = analyze("dog", "cefotetan, bleeding")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin mtt-side-chain hypoprothrombinemia", loc)
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdat_is_not_cehain(self):
        b = analyze("dog", "cephalexin, Coombs")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin false-positive direct coombs", loc)
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehag_is_not_cehain(self):
        b = analyze("dog", "cephalexin, gentamicin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-aminoglycoside nephrotoxicity stack", loc)
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_aki_is_not_cehain(self):
        b = analyze("dog", "cephalexin, AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehain(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_aki_is_not_cehain(self):
        b = analyze("dog", "AKI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehain(self):
        b = analyze("horse", "cephalexin, AIN")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertNotIn("feline cephalosporin-associated acute interstitial nephritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehssl_is_not_an_allergy_alone(self):
        b = analyze("dog", "cefaclor, serum sickness")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalosporin serum sickness home as a simple allergy", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine penicillin hypersensitivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_serum_sickness_fires_cehssl(self):
        b = analyze("dog", "cephalexin, serum sickness")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_erythema_multiforme_fires_cehssl(self):
        b = analyze("dog", "cefazolin, erythema multiforme")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_arthralgia_fires_cehssl(self):
        b = analyze("cat", "cefovecin, arthralgia")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin serum sickness-like reaction", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_delayed_urticaria_fires_cehssl(self):
        b = analyze("dog", "cephalexin, delayed urticaria")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_concatenates_with_cehssl(self):
        b = analyze("dog", "cephalexin, penicillin allergy, serum sickness")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehain_is_not_cehssl(self):
        b = analyze("dog", "cephalexin, AIN")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehssl(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_cehssl(self):
        b = analyze("dog", "penicillin, urticaria")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehssl(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_urticaria_is_not_cehssl(self):
        b = analyze("dog", "urticaria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_urticaria_is_not_cehssl(self):
        b = analyze("dog", "cephalexin, urticaria")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehssl(self):
        b = analyze("horse", "cefaclor, serum sickness")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertNotIn("feline cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehdress_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalosporin dress home as a simple allergy", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_dress_syndrome_fires_cehdress(self):
        b = analyze("dog", "cephalexin, DRESS syndrome")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_drug_reaction_with_eosinophilia_fires_cehdress(self):
        b = analyze("dog", "cefazolin, drug reaction with eosinophilia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_dihs_fires_cehdress(self):
        b = analyze("cat", "cefovecin, DIHS")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated dress", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehssl_concatenates_with_cehdress(self):
        b = analyze("dog", "cephalexin, serum sickness, DRESS")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehssl_is_not_cehdress(self):
        b = analyze("dog", "cefaclor, serum sickness")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehain_is_not_cehdress(self):
        b = analyze("dog", "cephalexin, AIN")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated acute interstitial nephritis", loc)
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehdress(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_cehdress(self):
        b = analyze("dog", "penicillin, hypersensitivity")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehdress(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_eosinophilia_is_not_cehdress(self):
        b = analyze("dog", "eosinophilia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_eosinophilia_is_not_cehdress(self):
        b = analyze("dog", "cephalexin, eosinophilia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehdress(self):
        b = analyze("horse", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("feline cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehsjs_is_not_an_allergy_alone(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalosporin sjs/ten home as a simple rash", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_stevens_johnson_fires_cehsjs(self):
        b = analyze("dog", "cefazolin, Stevens-Johnson")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_ten_fires_cehsjs(self):
        b = analyze("dog", "ceftriaxone, TEN")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_toxic_epidermal_necrolysis_fires_cehsjs(self):
        b = analyze("cat", "cefovecin, toxic epidermal necrolysis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated sjs/ten", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_concatenates_with_cehsjs(self):
        b = analyze("dog", "cephalexin, DRESS, SJS")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehsjs(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehssl_is_not_cehsjs(self):
        b = analyze("dog", "cefazolin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehsjs(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_cehsjs(self):
        b = analyze("dog", "penicillin, hypersensitivity")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehsjs(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rash_is_not_cehsjs(self):
        b = analyze("dog", "rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_rash_is_not_cehsjs(self):
        b = analyze("dog", "cephalexin, rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_ten_days_is_not_cehsjs(self):
        b = analyze("dog", "cephalexin, ten days")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehsjs(self):
        b = analyze("horse", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("feline cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehagep_is_not_an_allergy_alone(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalosporin agep home as a simple pustular rash", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_acute_generalized_exanthematous_pustulosis_fires_cehagep(self):
        b = analyze("dog", "cefazolin, acute generalized exanthematous pustulosis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_generalized_pustulosis_fires_cehagep(self):
        b = analyze("dog", "ceftriaxone, generalized pustulosis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("canine ceftriaxone-associated imha", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_agep_fires_cehagep(self):
        b = analyze("cat", "cefovecin, AGEP")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated agep", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_concatenates_with_cehagep(self):
        b = analyze("dog", "cephalexin, SJS, AGEP")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehagep(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehagep(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehssl_is_not_cehagep(self):
        b = analyze("dog", "cefazolin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehagep(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_penhyper_is_not_cehagep(self):
        b = analyze("dog", "penicillin, hypersensitivity")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine penicillin hypersensitivity", loc)
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehagep(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_pustule_is_not_cehagep(self):
        b = analyze("dog", "pustule")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pustule_is_not_cehagep(self):
        b = analyze("dog", "cephalexin, pustule")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehagep(self):
        b = analyze("horse", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("feline cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehfde_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, FDE")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not send cephalosporin fde home as a simple rash", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_fixed_drug_eruption_fires_cehfde(self):
        b = analyze("dog", "cephalexin, fixed drug eruption")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefaclor_fixed_eruption_fires_cehfde(self):
        b = analyze("dog", "cefaclor, fixed eruption")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_fde_fires_cehfde(self):
        b = analyze("cat", "cefovecin, FDE")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated fixed drug eruption", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_concatenates_with_cehfde(self):
        b = analyze("dog", "cephalexin, AGEP, FDE")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_is_not_cehfde(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehfde(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehfde(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehssl_is_not_cehfde(self):
        b = analyze("dog", "cefazolin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin serum sickness-like reaction", loc)
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehfde(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehfde(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rash_is_not_cehfde(self):
        b = analyze("dog", "rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_rash_is_not_cehfde(self):
        b = analyze("dog", "cephalexin, rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehfde(self):
        b = analyze("horse", "ceftriaxone, FDE")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn("feline cephalosporin-associated fixed drug eruption", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehdfev_is_not_an_fuo_alone(self):
        b = analyze("dog", "ceftriaxone, drug fever")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertIn("not an fuo-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin drug fever home as an fuo-alone", joined
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn("fever of unknown origin", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_antibiotic_fever_fires_cehdfev(self):
        b = analyze("dog", "cephalexin, antibiotic fever")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertIn("not an fuo-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_fever_of_the_drug_fires_cehdfev(self):
        b = analyze("dog", "cefazolin, fever of the drug")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertNotIn("fever of unknown origin", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_drug_fever_fires_cehdfev(self):
        b = analyze("cat", "cefovecin, drug fever")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated drug fever", loc)
        self.assertIn("not an fuo-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_concatenates_with_cehdfev(self):
        b = analyze("dog", "cephalexin, FDE, drug fever")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_is_not_cehdfev(self):
        b = analyze("dog", "cephalexin, FDE")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_is_not_cehdfev(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehdfev(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehdfev(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehdfev(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_fuo_is_not_cehdfev(self):
        b = analyze("dog", "cephalexin, FUO")
        loc = (b["localization"] or "").lower()
        self.assertIn("fever of unknown origin", loc)
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdfev_steals_fuo(self):
        b = analyze("dog", "cephalexin, drug fever, FUO")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertNotIn("fever of unknown origin", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehdfev(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_fever_is_not_cehdfev(self):
        b = analyze("dog", "fever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_fever_is_not_cehdfev(self):
        b = analyze("dog", "cephalexin, fever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehdfev(self):
        b = analyze("horse", "ceftriaxone, drug fever")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertNotIn("feline cephalosporin-associated drug fever", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehvasc_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, vasculitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin vasculitis home as an allergy-alone",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated drug fever", loc)
        self.assertNotIn("canine cephalosporin-associated dress", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_leukocytoclastic_fires_cehvasc(self):
        b = analyze("dog", "cephalexin, leukocytoclastic")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefaclor_hypersensitivity_vasculitis_fires_cehvasc(self):
        b = analyze("dog", "cefaclor, hypersensitivity vasculitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertNotIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_vasculitis_fires_cehvasc(self):
        b = analyze("cat", "cefovecin, vasculitis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated vasculitis", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdfev_concatenates_with_cehvasc(self):
        b = analyze("dog", "cephalexin, drug fever, vasculitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdfev_is_not_cehvasc(self):
        b = analyze("dog", "cephalexin, drug fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_is_not_cehvasc(self):
        b = analyze("dog", "cephalexin, FDE")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_is_not_cehvasc(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehvasc(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehvasc(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehvasc(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehvasc(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_vasculitis_is_not_cehvasc(self):
        b = analyze("dog", "vasculitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_rash_is_not_cehvasc(self):
        b = analyze("dog", "cephalexin, rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehvasc(self):
        b = analyze("horse", "ceftriaxone, vasculitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertNotIn("feline cephalosporin-associated vasculitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehlabd_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, linear IgA")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin linear iga home as a simple blister",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated vasculitis", loc)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_labd_fires_cehlabd(self):
        b = analyze("dog", "cephalexin, LABD")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_linear_iga_disease_fires_cehlabd(self):
        b = analyze("dog", "cefazolin, linear IgA disease")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_labd_fires_cehlabd(self):
        b = analyze("cat", "cefovecin, LABD")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehvasc_concatenates_with_cehlabd(self):
        b = analyze("dog", "cephalexin, vasculitis, LABD")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehvasc_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin, vasculitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdfev_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin, drug fever")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated drug fever", loc)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin, FDE")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehlabd(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_blister_is_not_cehlabd(self):
        b = analyze("dog", "blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_blister_is_not_cehlabd(self):
        b = analyze("dog", "cephalexin, blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehlabd(self):
        b = analyze("horse", "ceftriaxone, linear IgA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehbpem_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, bullous pemphigoid")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin bullous pemphigoid home as a simple blister",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pemphigoid_fires_cehbpem(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_bullous_pemphigoid_fires_cehbpem(self):
        b = analyze("dog", "cefazolin, bullous pemphigoid")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_pemphigoid_fires_cehbpem(self):
        b = analyze("cat", "cefovecin, pemphigoid")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlabd_concatenates_with_cehbpem(self):
        b = analyze("dog", "cephalexin, LABD, pemphigoid")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlabd_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, LABD")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehvasc_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, vasculitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, FDE")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehbpem(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_blister_is_not_cehbpem(self):
        b = analyze("dog", "blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_blister_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_bp_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, BP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pemphigus_is_not_cehbpem(self):
        b = analyze("dog", "cephalexin, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehbpem(self):
        b = analyze("horse", "ceftriaxone, bullous pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehpemph_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, pemphigus")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin pemphigus home as a simple blister",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pemphigus_vulgaris_fires_cehpemph(self):
        b = analyze("dog", "cephalexin, pemphigus vulgaris")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_pemphigus_foliaceus_fires_cehpemph(self):
        b = analyze("dog", "cefazolin, pemphigus foliaceus")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_pemphigus_fires_cehpemph(self):
        b = analyze("cat", "cefovecin, pemphigus")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated pemphigus", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_concatenates_with_cehpemph(self):
        b = analyze("dog", "cephalexin, pemphigoid, pemphigus")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlabd_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, LABD")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehvasc_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, vasculitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated vasculitis", loc)
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, FDE")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehpemph(self):
        b = analyze("dog", "ceftriaxone, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_blister_is_not_cehpemph(self):
        b = analyze("dog", "blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_blister_is_not_cehpemph(self):
        b = analyze("dog", "cephalexin, blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehpemph(self):
        b = analyze("horse", "ceftriaxone, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn("feline cephalosporin-associated pemphigus", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_ceheba_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, EBA")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin eba home as a simple blister",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_epidermolysis_bullosa_acquisita_fires_ceheba(self):
        b = analyze("dog", "cephalexin, epidermolysis bullosa acquisita")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_acquired_epidermolysis_bullosa_fires_ceheba(self):
        b = analyze("dog", "cefazolin, acquired epidermolysis bullosa")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_eba_fires_ceheba(self):
        b = analyze("cat", "cefovecin, EBA")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpemph_concatenates_with_ceheba(self):
        b = analyze("dog", "cephalexin, pemphigus, EBA")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpemph_is_not_ceheba(self):
        b = analyze("dog", "cephalexin, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_is_not_ceheba(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlabd_is_not_ceheba(self):
        b = analyze("dog", "cephalexin, LABD")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated linear iga bullous dermatosis", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_ceheba(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_ceheba(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_ceheba(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_blister_is_not_ceheba(self):
        b = analyze("dog", "blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_blister_is_not_ceheba(self):
        b = analyze("dog", "cephalexin, blister")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_epidermolysis_bullosa_is_not_ceheba(self):
        b = analyze("dog", "cephalexin, epidermolysis bullosa")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_ceheba(self):
        b = analyze("horse", "ceftriaxone, EBA")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehlich_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, lichenoid")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin lichenoid home as a simple rash",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_lichenoid_drug_fires_cehlich(self):
        b = analyze("dog", "cephalexin, lichenoid drug")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_lichen_planus_like_fires_cehlich(self):
        b = analyze("dog", "cefazolin, lichen planus-like")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_lichenoid_fires_cehlich(self):
        b = analyze("cat", "cefovecin, lichenoid")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceheba_concatenates_with_cehlich(self):
        b = analyze("dog", "cephalexin, EBA, lichenoid")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_ceheba_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, EBA")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpemph_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, FDE")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehlich(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rash_is_not_cehlich(self):
        b = analyze("dog", "rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_rash_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_lichen_planus_is_not_cehlich(self):
        b = analyze("dog", "cephalexin, lichen planus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehlich(self):
        b = analyze("horse", "ceftriaxone, lichenoid")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehdile_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, DILE")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin dile home as a simple rash",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_drug_induced_lupus_fires_cehdile(self):
        b = analyze("dog", "cephalexin, drug-induced lupus")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_lupus_like_fires_cehdile(self):
        b = analyze("dog", "cefazolin, lupus-like")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_dile_fires_cehdile(self):
        b = analyze("cat", "cefovecin, DILE")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlich_concatenates_with_cehdile(self):
        b = analyze("dog", "cephalexin, lichenoid, DILE")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlich_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, lichenoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_ceheba_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, EBA")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpemph_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfde_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, FDE")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated fixed drug eruption", loc)
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehdile(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_lupus_is_not_cehdile(self):
        b = analyze("dog", "lupus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_lupus_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, lupus")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_sle_is_not_cehdile(self):
        b = analyze("dog", "cephalexin, SLE")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehdile(self):
        b = analyze("horse", "ceftriaxone, DILE")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehem_is_not_an_sjs_ten_alone(self):
        b = analyze("dog", "ceftriaxone, erythema multiforme")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIn("not an sjs/ten-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not dump cephalosporin em into sjs/ten",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_em_fires_cehem(self):
        b = analyze("dog", "cephalexin, EM")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIn("not an sjs/ten-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_erythema_multiforme_fires_cehem(self):
        b = analyze("dog", "cefazolin, erythema multiforme")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_em_fires_cehem(self):
        b = analyze("cat", "cefovecin, EM")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated erythema multiforme", loc
        )
        self.assertIn("not an sjs/ten-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_concatenates_with_cehem(self):
        b = analyze("dog", "cephalexin, SJS, erythema multiforme")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsjs_is_not_cehem(self):
        b = analyze("dog", "cephalexin, SJS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sjs/ten", loc)
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdile_is_not_cehem(self):
        b = analyze("dog", "cephalexin, DILE")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlich_is_not_cehem(self):
        b = analyze("dog", "cephalexin, lichenoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_ceheba_is_not_cehem(self):
        b = analyze("dog", "cephalexin, EBA")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpemph_is_not_cehem(self):
        b = analyze("dog", "cephalexin, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_is_not_cehem(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehem(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehem(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rash_is_not_cehem(self):
        b = analyze("dog", "rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_rash_is_not_cehem(self):
        b = analyze("dog", "cephalexin, rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_emergency_is_not_cehem(self):
        b = analyze("dog", "cephalexin, emergency")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehem(self):
        b = analyze("horse", "ceftriaxone, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehsweet_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, Sweet syndrome")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin sweet home as a simple rash",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_sweets_syndrome_fires_cehsweet(self):
        b = analyze("dog", "cephalexin, Sweet's syndrome")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_acute_febrile_neutrophilic_dermatosis_fires_cehsweet(self):
        b = analyze("dog", "cefazolin, acute febrile neutrophilic dermatosis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertNotIn("canine cephalosporin-associated agep", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_sweet_syndrome_fires_cehsweet(self):
        b = analyze("cat", "cefovecin, Sweet syndrome")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated sweet syndrome", loc)
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehem_concatenates_with_cehsweet(self):
        b = analyze("dog", "cephalexin, erythema multiforme, Sweet syndrome")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehem_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehagep_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, AGEP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated agep", loc)
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdile_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, DILE")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehlich_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, lichenoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated lichenoid drug eruption", loc
        )
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceheba_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, EBA")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpemph_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_rash_is_not_cehsweet(self):
        b = analyze("dog", "rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_rash_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, rash")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_sweet_is_not_cehsweet(self):
        b = analyze("dog", "cephalexin, sweet")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehsweet(self):
        b = analyze("horse", "ceftriaxone, Sweet syndrome")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertNotIn("feline cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehpg_is_not_an_allergy_alone(self):
        b = analyze("dog", "ceftriaxone, pyoderma gangrenosum")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIn("not an allergy-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin pg home as a simple ulcer",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertNotIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pg_fires_cehpg(self):
        b = analyze("dog", "cephalexin, PG")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_pyoderma_gangrenosum_fires_cehpg(self):
        b = analyze("dog", "cefazolin, pyoderma gangrenosum")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertNotIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_pg_fires_cehpg(self):
        b = analyze("cat", "cefovecin, PG")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIn("not an allergy-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsweet_concatenates_with_cehpg(self):
        b = analyze("dog", "cephalexin, Sweet syndrome, pyoderma gangrenosum")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsweet_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, Sweet syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehem_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdile_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, DILE")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_ceheba_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, EBA")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpemph_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, pemphigus")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pemphigus", loc)
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbpem_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, pemphigoid")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated bullous pemphigoid", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehpg(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_ulcer_is_not_cehpg(self):
        b = analyze("dog", "ulcer")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pyoderma_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, pyoderma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_prostaglandin_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, prostaglandin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pregnant_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, pregnant")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pg_f2a_is_not_cehpg(self):
        b = analyze("dog", "cephalexin, PG F2a")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehpg(self):
        b = analyze("horse", "ceftriaxone, pyoderma gangrenosum")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehdili_is_not_a_sepsis_alone(self):
        b = analyze("dog", "ceftriaxone, DILI")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertIn("not a sepsis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin dili home as a leftover alt",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertNotIn("canine ceftriaxone biliary sludge", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_hepatotoxicity_fires_cehdili(self):
        b = analyze("dog", "cephalexin, hepatotoxicity")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_drug_induced_liver_fires_cehdili(self):
        b = analyze("dog", "cefazolin, drug-induced liver")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertNotIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_dili_fires_cehdili(self):
        b = analyze("cat", "cefovecin, DILI")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated dili", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpg_concatenates_with_cehdili(self):
        b = analyze("dog", "cephalexin, pyoderma gangrenosum, DILI")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpg_is_not_cehdili(self):
        b = analyze("dog", "cephalexin, pyoderma gangrenosum")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsweet_is_not_cehdili(self):
        b = analyze("dog", "cephalexin, Sweet syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehem_is_not_cehdili(self):
        b = analyze("dog", "cephalexin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdile_is_not_cehdili(self):
        b = analyze("dog", "cephalexin, DILE")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated drug-induced lupus", loc
        )
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_sludge_is_not_cehdili(self):
        b = analyze("dog", "ceftriaxone, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tetracycline_hepatotoxicity_is_not_cehdili(self):
        b = analyze("dog", "doxycycline, hepatotoxicity")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehdili(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehdili(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_alt_is_not_cehdili(self):
        b = analyze("dog", "ALT")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_alt_is_not_cehdili(self):
        b = analyze("dog", "cephalexin, ALT")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceheba_is_not_cehdili(self):
        b = analyze("dog", "cephalexin, EBA")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated epidermolysis bullosa acquisita", loc
        )
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehdili(self):
        b = analyze("horse", "ceftriaxone, DILI")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertNotIn("feline cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehpanc_is_not_a_gi_alone(self):
        b = analyze("dog", "ceftriaxone, pancreatitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIn("not a gi-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin pancreatitis home as leftover vomiting",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pancreatic_fires_cehpanc(self):
        b = analyze("dog", "cephalexin, pancreatic")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIn("not a gi-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_pancreatitis_fires_cehpanc(self):
        b = analyze("dog", "cefazolin, pancreatitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertNotIn("canine cephalosporin-associated dili", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_pancreatitis_fires_cehpanc(self):
        b = analyze("cat", "cefovecin, pancreatitis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated pancreatitis", loc)
        self.assertIn("not a gi-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdili_concatenates_with_cehpanc(self):
        b = analyze("dog", "cephalexin, DILI, pancreatitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_pancreatitis_concatenates_with_cehpanc(self):
        b = analyze("dog", "cephalexin, pancreatitis")
        loc = b["localization"].lower()
        self.assertIn("canine pancreatitis", loc)
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdili_is_not_cehpanc(self):
        b = analyze("dog", "cephalexin, DILI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpg_is_not_cehpanc(self):
        b = analyze("dog", "cephalexin, pyoderma gangrenosum")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsweet_is_not_cehpanc(self):
        b = analyze("dog", "cephalexin, Sweet syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehem_is_not_cehpanc(self):
        b = analyze("dog", "cephalexin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_sludge_is_not_cehpanc(self):
        b = analyze("dog", "ceftriaxone, biliary sludge")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine ceftriaxone biliary sludge", loc)
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_named_pancreatitis_without_ceph_is_not_cehpanc(self):
        b = analyze("dog", "pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine pancreatitis", loc)
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehpanc(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehpanc(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_vomiting_is_not_cehpanc(self):
        b = analyze("dog", "vomiting")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_vomiting_is_not_cehpanc(self):
        b = analyze("dog", "cephalexin, vomiting")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehpanc(self):
        b = analyze("horse", "ceftriaxone, pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertNotIn("feline cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehpie_is_not_a_pneumonia_alone(self):
        b = analyze("dog", "ceftriaxone, eosinophilic pneumonia")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin pie home as leftover cough",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pie_fires_cehpie(self):
        b = analyze("dog", "cephalexin, PIE")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_pulmonary_infiltrates_eosinophilia_fires_cehpie(self):
        b = analyze(
            "dog", "cefazolin, pulmonary infiltrates with eosinophilia"
        )
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertNotIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_pie_fires_cehpie(self):
        b = analyze("cat", "cefovecin, PIE")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpanc_concatenates_with_cehpie(self):
        b = analyze("dog", "cephalexin, pancreatitis, eosinophilic pneumonia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpanc_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdili_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, DILI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpg_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, pyoderma gangrenosum")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsweet_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, Sweet syndrome")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated sweet syndrome", loc)
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehem_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, erythema multiforme")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated erythema multiforme", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehpie(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cough_is_not_cehpie(self):
        b = analyze("dog", "cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_cough_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_leftover_pie_is_not_cehpie(self):
        b = analyze("dog", "cephalexin, leftover pie")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehpie(self):
        b = analyze("horse", "ceftriaxone, eosinophilic pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehhp_is_not_a_pneumonia_alone(self):
        b = analyze("dog", "ceftriaxone, hypersensitivity pneumonitis")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin hp home as leftover cough",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_hp_fires_cehhp(self):
        b = analyze("dog", "cephalexin, HP")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_extrinsic_allergic_alveolitis_fires_cehhp(self):
        b = analyze("dog", "cefazolin, extrinsic allergic alveolitis")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_hp_fires_cehhp(self):
        b = analyze("cat", "cefovecin, HP")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpie_concatenates_with_cehhp(self):
        b = analyze(
            "dog",
            "cephalexin, eosinophilic pneumonia, hypersensitivity pneumonitis",
        )
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpie_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, eosinophilic pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpanc_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdili_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, DILI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpg_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, pyoderma gangrenosum")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated pyoderma gangrenosum", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehhp(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cough_is_not_cehhp(self):
        b = analyze("dog", "cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_cough_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_helicobacter_pylori_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, Helicobacter pylori")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_hp_field_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, HP field")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_high_power_is_not_cehhp(self):
        b = analyze("dog", "cephalexin, high-power")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehhp(self):
        b = analyze("horse", "ceftriaxone, hypersensitivity pneumonitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehboop_is_not_a_pneumonia_alone(self):
        b = analyze("dog", "ceftriaxone, organizing pneumonia")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin boop home as leftover cough",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_boop_fires_cehboop(self):
        b = analyze("dog", "cephalexin, BOOP")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_cop_fires_cehboop(self):
        b = analyze("dog", "cephalexin, COP")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_cryptogenic_organizing_fires_cehboop(self):
        b = analyze("dog", "cefazolin, cryptogenic organizing pneumonia")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_boop_fires_cehboop(self):
        b = analyze("cat", "cefovecin, BOOP")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIn("not a pneumonia-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehhp_concatenates_with_cehboop(self):
        b = analyze(
            "dog",
            "cephalexin, hypersensitivity pneumonitis, organizing pneumonia",
        )
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehhp_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, hypersensitivity pneumonitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpie_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, eosinophilic pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpanc_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdili_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, DILI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehboop(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cough_is_not_cehboop(self):
        b = analyze("dog", "cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_cough_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, cough")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_coprophagia_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, coprophagia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_cop_eating_is_not_cehboop(self):
        b = analyze("dog", "cephalexin, COP eating")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehboop(self):
        b = analyze("horse", "ceftriaxone, organizing pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehmyo_is_not_a_sepsis_alone(self):
        b = analyze("dog", "ceftriaxone, myocarditis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIn("not a sepsis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin myocarditis home as leftover tachycardia",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_myocardial_inflammation_fires_cehmyo(self):
        b = analyze("dog", "cephalexin, myocardial inflammation")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_myocarditis_fires_cehmyo(self):
        b = analyze("dog", "cefazolin, myocarditis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_myocarditis_fires_cehmyo(self):
        b = analyze("cat", "cefovecin, myocarditis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated myocarditis", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehboop_concatenates_with_cehmyo(self):
        b = analyze("dog", "cephalexin, organizing pneumonia, myocarditis")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehboop_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, organizing pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehhp_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, hypersensitivity pneumonitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated hypersensitivity pneumonitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpie_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, eosinophilic pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated eosinophilic pneumonia", loc
        )
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehpanc_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pancreatitis", loc)
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdili_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, DILI")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dili", loc)
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tachycardia_is_not_cehmyo(self):
        b = analyze("dog", "tachycardia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_tachycardia_is_not_cehmyo(self):
        b = analyze("dog", "cephalexin, tachycardia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kounis_is_not_cehmyo(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehmyo(self):
        b = analyze("horse", "ceftriaxone, myocarditis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertNotIn("feline cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehperi_is_not_a_sepsis_alone(self):
        b = analyze("dog", "ceftriaxone, pericarditis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIn("not a sepsis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin pericarditis home as leftover tachycardia",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn(
            "canine cephalosporin-associated myocarditis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pericardial_inflammation_fires_cehperi(self):
        b = analyze("dog", "cephalexin, pericardial inflammation")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_pericarditis_fires_cehperi(self):
        b = analyze("dog", "cefazolin, pericarditis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated myocarditis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_pericarditis_fires_cehperi(self):
        b = analyze("cat", "cefovecin, pericarditis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated pericarditis", loc)
        self.assertIn("not a sepsis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyo_concatenates_with_cehperi(self):
        b = analyze("dog", "cephalexin, myocarditis, pericarditis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyo_is_not_cehperi(self):
        b = analyze("dog", "cephalexin, myocarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehboop_is_not_cehperi(self):
        b = analyze("dog", "cephalexin, organizing pneumonia")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated organizing pneumonia", loc
        )
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehperi(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehperi(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehperi(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_tachycardia_is_not_cehperi(self):
        b = analyze("dog", "tachycardia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_tachycardia_is_not_cehperi(self):
        b = analyze("dog", "cephalexin, tachycardia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_pericardial_effusion_is_not_cehperi(self):
        b = analyze("dog", "cephalexin, pericardial effusion")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_tamponade_is_not_cehperi(self):
        b = analyze("dog", "cephalexin, tamponade")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_kounis_is_not_cehperi(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehperi(self):
        b = analyze("horse", "ceftriaxone, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("feline cephalosporin-associated pericarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehasep_is_not_a_meningitis_alone(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIn("not a meningitis-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin aseptic meningitis home as leftover infectious meningitis",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_chemical_meningitis_fires_cehasep(self):
        b = analyze("dog", "cephalexin, chemical meningitis")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_sterile_meningitis_fires_cehasep(self):
        b = analyze("dog", "cefazolin, sterile meningitis")
        loc = b["localization"].lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_aseptic_meningitis_fires_cehasep(self):
        b = analyze("cat", "cefovecin, aseptic meningitis")
        loc = b["localization"].lower()
        self.assertIn(
            "feline cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIn("not a meningitis-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcsf_concatenates_with_cehasep(self):
        b = analyze("dog", "cephalexin, aseptic meningitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcsf_is_not_cehasep(self):
        b = analyze("dog", "cephalexin, meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehasep(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyo_is_not_cehasep(self):
        b = analyze("dog", "cephalexin, myocarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehasep(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehasep(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehasep(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_neck_pain_is_not_cehasep(self):
        b = analyze("dog", "neck pain")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_neck_pain_is_not_cehasep(self):
        b = analyze("dog", "cephalexin, neck pain")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_cehsz_is_not_cehasep(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehasep(self):
        b = analyze("horse", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn(
            "feline cephalosporin-associated aseptic meningitis", loc
        )
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehenc_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin encephalitis home as leftover encephalopathy",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_encephalitic_fires_cehenc(self):
        b = analyze("dog", "cephalexin, encephalitic")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_meningoencephalitis_fires_cehenc(self):
        b = analyze("dog", "cefazolin, meningoencephalitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_encephalitis_fires_cehenc(self):
        b = analyze("cat", "cefovecin, encephalitis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated encephalitis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcsf_concatenates_with_cehenc(self):
        b = analyze("dog", "cephalexin, encephalitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcsf_is_not_cehenc(self):
        b = analyze("dog", "cephalexin, CSF")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehasep_is_not_cehenc(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehenc(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehenc(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehenc(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehenc(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehenc(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehenc(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ceftriaxone_encephalopathy_is_not_cehenc(self):
        b = analyze("dog", "ceftriaxone, encephalopathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehenc(self):
        b = analyze("horse", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("feline cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehmyel_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, myelitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin myelitis home as leftover lyme-ceftriaxone",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_transverse_myelitis_fires_cehmyel(self):
        b = analyze("dog", "cephalexin, transverse myelitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_spinal_cord_inflammation_fires_cehmyel(self):
        b = analyze("dog", "cefazolin, spinal cord inflammation")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_myelitis_fires_cehmyel(self):
        b = analyze("cat", "cefovecin, myelitis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated myelitis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehmyel(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehasep_is_not_cehmyel(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehmyel(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehmyel(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehmyel(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehmyel(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehmyel(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehmyel(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_encephalitis_is_not_cehmyel(self):
        b = analyze("dog", "cephalexin, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehmyel(self):
        b = analyze("horse", "ceftriaxone, transverse myelitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertNotIn("feline cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehadem_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin adem home as leftover encephalitis or leftover myelitis",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_acute_disseminated_encephalomyelitis_fires_cehadem(self):
        b = analyze("dog", "cephalexin, acute disseminated encephalomyelitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_postinfectious_encephalomyelitis_fires_cehadem(self):
        b = analyze("dog", "cefazolin, postinfectious encephalomyelitis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_adem_fires_cehadem(self):
        b = analyze("cat", "cefovecin, ADEM")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated adem", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehadem(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyel_is_not_cehadem(self):
        b = analyze("dog", "ceftriaxone, myelitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehasep_is_not_cehadem(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehadem(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehadem(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehadem(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehadem(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehadem(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehadem(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_encephalitis_is_not_cehadem(self):
        b = analyze("dog", "cephalexin, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehadem(self):
        b = analyze("horse", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("feline cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehgbs_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin guillain-barr",
            joined,
        )
        self.assertIn("leftover myelitis", joined)
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated myelitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_gbs_fires_cehgbs(self):
        b = analyze("dog", "cephalexin, GBS")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_acute_polyradiculoneuritis_fires_cehgbs(self):
        b = analyze("dog", "cefazolin, acute polyradiculoneuritis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_gbs_fires_cehgbs(self):
        b = analyze("cat", "cefovecin, GBS")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated guillain-barr", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehgbs(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyel_is_not_cehgbs(self):
        b = analyze("dog", "ceftriaxone, myelitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehgbs(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehasep_is_not_cehgbs(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehgbs(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehgbs(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehgbs(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehgbs(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehgbs(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehgbs(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehgbs(self):
        b = analyze("horse", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("feline cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehcidp_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, CIDP")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin cidp home as leftover guillain-barr",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated adem", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_chronic_inflammatory_demyelinating_polyneuropathy_fires_cehcidp(self):
        b = analyze(
            "dog",
            "cephalexin, chronic inflammatory demyelinating polyneuropathy",
        )
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_chronic_inflammatory_demyelinating_polyradiculoneuropathy_fires_cehcidp(self):
        b = analyze(
            "dog",
            "cefazolin, chronic inflammatory demyelinating polyradiculoneuropathy",
        )
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_cidp_fires_cehcidp(self):
        b = analyze("cat", "cefovecin, CIDP")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated cidp", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehcidp(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehcidp(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyel_is_not_cehcidp(self):
        b = analyze("dog", "ceftriaxone, myelitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehcidp(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehasep_is_not_cehcidp(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehcidp(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehcidp(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehcidp(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehcidp(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehcidp(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehcidp(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehcidp(self):
        b = analyze("horse", "ceftriaxone, CIDP")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertNotIn("feline cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehmfs_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, Miller Fisher")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin miller fisher home as leftover guillain-barr",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_miller_fisher_hyphen_fires_cehmfs(self):
        b = analyze("dog", "cephalexin, Miller-Fisher")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_anti_gq1b_fires_cehmfs(self):
        b = analyze("dog", "cefazolin, anti-GQ1b")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_miller_fisher_fires_cehmfs(self):
        b = analyze("cat", "cefovecin, Miller Fisher")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated miller fisher", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcidp_is_not_cehmfs(self):
        b = analyze("dog", "ceftriaxone, CIDP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehmfs(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehmfs(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyel_is_not_cehmfs(self):
        b = analyze("dog", "ceftriaxone, myelitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehmfs(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehasep_is_not_cehmfs(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehmfs(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehmfs(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehmfs(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehmfs(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehmfs(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehmfs(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehmfs(self):
        b = analyze("horse", "ceftriaxone, Miller Fisher")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("feline cephalosporin-associated miller fisher", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehmg_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, myasthenia")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin myasthenia home as leftover miller fisher",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("canine cephalosporin-associated cidp", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_myasthenic_fires_cehmg(self):
        b = analyze("dog", "cephalexin, myasthenic")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_myasthenic_crisis_fires_cehmg(self):
        b = analyze("dog", "cefazolin, myasthenic crisis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_myasthenia_fires_cehmg(self):
        b = analyze("cat", "cefovecin, myasthenia")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated myasthenia", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmfs_is_not_cehmg(self):
        b = analyze("dog", "ceftriaxone, Miller Fisher")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcidp_is_not_cehmg(self):
        b = analyze("dog", "ceftriaxone, CIDP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehmg(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehmg(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyel_is_not_cehmg(self):
        b = analyze("dog", "ceftriaxone, myelitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myelitis", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehmg(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehasep_is_not_cehmg(self):
        b = analyze("dog", "ceftriaxone, aseptic meningitis")
        loc = (b["localization"] or "").lower()
        self.assertIn(
            "canine cephalosporin-associated aseptic meningitis", loc
        )
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehmg(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehmg(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehmg(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehmg(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehmg(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehmg(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehmg(self):
        b = analyze("horse", "ceftriaxone, myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("feline cephalosporin-associated myasthenia", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehkounis_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin kounis home as leftover myocarditis",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("canine cephalosporin-associated myocarditis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_allergic_myocardial_infarction_fires_cehkounis(self):
        b = analyze("dog", "cephalexin, allergic myocardial infarction")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_allergic_acute_coronary_fires_cehkounis(self):
        b = analyze("dog", "cefazolin, allergic acute coronary")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_kounis_fires_cehkounis(self):
        b = analyze("cat", "cefovecin, Kounis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated kounis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmg_is_not_cehkounis(self):
        b = analyze("dog", "ceftriaxone, myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmfs_is_not_cehkounis(self):
        b = analyze("dog", "ceftriaxone, Miller Fisher")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmyo_is_not_cehkounis(self):
        b = analyze("dog", "ceftriaxone, myocarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myocarditis", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehperi_is_not_cehkounis(self):
        b = analyze("dog", "cephalexin, pericarditis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated pericarditis", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcidp_is_not_cehkounis(self):
        b = analyze("dog", "ceftriaxone, CIDP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehkounis(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehkounis(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehkounis(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehkounis(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehkounis(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehkounis(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehkounis(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehkounis(self):
        b = analyze("horse", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertNotIn("feline cephalosporin-associated kounis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehbbe_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, Bickerstaff")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin bickerstaff home as leftover encephalitis",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated kounis", loc)
        self.assertNotIn("canine cephalosporin-associated encephalitis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_bickerstaff_fires_cehbbe(self):
        b = analyze("dog", "cephalexin, Bickerstaff")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_bickerstaff_fires_cehbbe(self):
        b = analyze("dog", "cefazolin, Bickerstaff")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_bickerstaff_fires_cehbbe(self):
        b = analyze("cat", "cefovecin, Bickerstaff")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated bickerstaff", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehkounis_is_not_cehbbe(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmg_is_not_cehbbe(self):
        b = analyze("dog", "ceftriaxone, myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmfs_is_not_cehbbe(self):
        b = analyze("dog", "ceftriaxone, Miller Fisher")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehbbe(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcidp_is_not_cehbbe(self):
        b = analyze("dog", "ceftriaxone, CIDP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehbbe(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehbbe(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehbbe(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehbbe(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehbbe(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehbbe(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehbbe(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehbbe(self):
        b = analyze("horse", "ceftriaxone, Bickerstaff")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertNotIn("feline cephalosporin-associated bickerstaff", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehphren_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, phrenic")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin phrenic neuropathy home as leftover guillain-barr",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertNotIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_phrenic_fires_cehphren(self):
        b = analyze("dog", "cephalexin, phrenic")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_phrenic_fires_cehphren(self):
        b = analyze("dog", "cefazolin, phrenic")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_phrenic_fires_cehphren(self):
        b = analyze("cat", "cefovecin, phrenic")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated phrenic neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbbe_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, Bickerstaff")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehkounis_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmg_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmfs_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, Miller Fisher")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_neuropathy_without_phrenic_is_not_cehphren(self):
        b = analyze("dog", "cephalexin, neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_diaphragmatic_paralysis_without_phrenic_is_not_cehphren(self):
        b = analyze("dog", "cephalexin, diaphragmatic paralysis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcidp_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, CIDP")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated cidp", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehphren(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehphren(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehphren(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehphren(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehphren(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehphren(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehphren(self):
        b = analyze("horse", "ceftriaxone, phrenic")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertNotIn("feline cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehon_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, optic neuritis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin optic neuritis home as leftover infectious ceftriaxone",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_optic_neuritis_fires_cehon(self):
        b = analyze("dog", "cephalexin, optic neuritis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_optic_neuritis_fires_cehon(self):
        b = analyze("dog", "cefazolin, optic-neuritis")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_optic_neuritis_fires_cehon(self):
        b = analyze("cat", "cefovecin, optic neuritis")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated optic neuritis", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehphren_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, phrenic")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbbe_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, Bickerstaff")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehkounis_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmg_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmfs_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, Miller Fisher")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehadem_is_not_cehon(self):
        b = analyze("dog", "ceftriaxone, ADEM")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated adem", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehon(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehon(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_neuritis_without_optic_is_not_cehon(self):
        b = analyze("dog", "cephalexin, neuritis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_optic_without_neuritis_is_not_cehon(self):
        b = analyze("dog", "cephalexin, optic")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_optic_neuritis_is_not_cehon(self):
        b = analyze("dog", "optic neuritis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehon(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehon(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehon(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehon(self):
        b = analyze("horse", "ceftriaxone, optic neuritis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertNotIn("feline cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehcn_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, cranial neuropathy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin cranial neuropathy home as leftover optic neuritis",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_cranial_neuropathies_fires_cehcn(self):
        b = analyze("dog", "cephalexin, cranial neuropathies")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_cranial_neuropathy_hyphen_fires_cehcn(self):
        b = analyze("dog", "cefazolin, cranial-neuropathy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_cranial_neuropathy_fires_cehcn(self):
        b = analyze("cat", "cefovecin, cranial neuropathy")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated cranial neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehon_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, optic neuritis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehphren_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, phrenic")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbbe_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, Bickerstaff")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehkounis_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmg_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmfs_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, Miller Fisher")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated miller fisher", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehcn(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehcn(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehcn(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_neuropathy_without_cranial_is_not_cehcn(self):
        b = analyze("dog", "cephalexin, neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cranial_without_neuropathy_is_not_cehcn(self):
        b = analyze("dog", "cephalexin, cranial")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehcn(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehcn(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehcn(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehcn(self):
        b = analyze("horse", "ceftriaxone, cranial neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertNotIn("feline cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehfacn_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, facial neuropathy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin facial neuropathy home as leftover cranial neuropathy",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_facial_neuropathies_fires_cehfacn(self):
        b = analyze("dog", "cephalexin, facial neuropathies")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_facial_neuropathy_hyphen_fires_cehfacn(self):
        b = analyze("dog", "cefazolin, facial-neuropathy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_facial_neuropathy_fires_cehfacn(self):
        b = analyze("cat", "cefovecin, facial neuropathy")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated facial neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcn_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, cranial neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehon_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, optic neuritis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehphren_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, phrenic")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbbe_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, Bickerstaff")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehkounis_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, Kounis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated kounis", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehmg_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, myasthenia")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated myasthenia", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehfacn(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehfacn(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehfacn(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_facial_paralysis_without_neuropathy_is_not_cehfacn(self):
        b = analyze("dog", "cephalexin, facial paralysis")
        loc = (b["localization"] or "").lower()
        self.assertIn("facial paralysis (cn vii)", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_facial_without_neuropathy_is_not_cehfacn(self):
        b = analyze("dog", "cephalexin, facial")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehfacn(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehfacn(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehfacn(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehfacn(self):
        b = analyze("horse", "ceftriaxone, facial neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertNotIn("feline cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_canine_cehtrig_is_not_a_seizure_alone(self):
        b = analyze("dog", "ceftriaxone, trigeminal neuropathy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn(
            "do not send cephalosporin trigeminal neuropathy home as leftover facial neuropathy",
            joined,
        )
        self.assertIn("cephalosporin mg/kg", joined)
        self.assertNotIn("canine cephalosporin poor csf penetration", loc)
        self.assertNotIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_trigeminal_neuropathies_fires_cehtrig(self):
        b = analyze("dog", "cephalexin, trigeminal neuropathies")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cefazolin_trigeminal_neuropathy_hyphen_fires_cehtrig(self):
        b = analyze("dog", "cefazolin, trigeminal-neuropathy")
        loc = b["localization"].lower()
        self.assertIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_feline_cefovecin_trigeminal_neuropathy_fires_cehtrig(self):
        b = analyze("cat", "cefovecin, trigeminal neuropathy")
        loc = b["localization"].lower()
        self.assertIn("feline cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIn("not a seizure-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehfacn_is_not_cehtrig(self):
        b = analyze("dog", "ceftriaxone, facial neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated facial neuropathy", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehcn_is_not_cehtrig(self):
        b = analyze("dog", "ceftriaxone, cranial neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated cranial neuropathy", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehon_is_not_cehtrig(self):
        b = analyze("dog", "ceftriaxone, optic neuritis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated optic neuritis", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehphren_is_not_cehtrig(self):
        b = analyze("dog", "ceftriaxone, phrenic")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated phrenic neuropathy", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehbbe_is_not_cehtrig(self):
        b = analyze("dog", "ceftriaxone, Bickerstaff")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated bickerstaff", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehgbs_is_not_cehtrig(self):
        b = analyze("dog", "ceftriaxone, Guillain-Barre")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated guillain-barr", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehenc_is_not_cehtrig(self):
        b = analyze("dog", "ceftriaxone, encephalitis")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated encephalitis", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cehdress_is_not_cehtrig(self):
        b = analyze("dog", "cephalexin, DRESS")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin-associated dress", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephcross_is_not_cehtrig(self):
        b = analyze("dog", "cephalexin, penicillin allergy")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine cephalosporin penicillin cross-reactivity", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_trigeminal_neuritis_without_neuropath_is_not_cehtrig(self):
        b = analyze("dog", "cephalexin, trigeminal neuritis")
        loc = (b["localization"] or "").lower()
        self.assertIn("trigeminal neuritis: flaccid jaw", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_dropped_jaw_without_neuropath_is_not_cehtrig(self):
        b = analyze("dog", "cephalexin, dropped jaw")
        loc = (b["localization"] or "").lower()
        self.assertIn("trigeminal neuritis: flaccid jaw", loc)
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_cephalexin_is_not_cehtrig(self):
        b = analyze("dog", "cephalexin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_seizure_is_not_cehtrig(self):
        b = analyze("dog", "seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_cephalexin_seizure_is_not_cehtrig(self):
        b = analyze("dog", "cephalexin, seizure")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_cehtrig(self):
        b = analyze("horse", "ceftriaxone, trigeminal neuropathy")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine cephalosporin-associated trigeminal neuropathy", loc)
        self.assertNotIn("feline cephalosporin-associated trigeminal neuropathy", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_pancreatitis_jaundice_concatenates_not_mucocele(self):
        b = analyze("dog", "pancreatitis, jaundice")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine pancreatitis", loc)
        self.assertIn("not a snap-alone", loc)
        self.assertNotIn("gallbladder mucocele", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_pancreatitis(self):
        b = analyze("horse", "pancreatitis")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine pancreatitis", loc)
        self.assertNotIn("not a snap-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hsa_is_not_pulmonary_nodules_alone(self):
        b = analyze("dog", "hemangiosarcoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hemangiosarcoma", loc)
        self.assertIn("not a wait-and-see hemoabdomen", loc)
        self.assertIn("not pulmonary-nodules-alone", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mst table", joined)
        self.assertIn("doxorubicin table", joined)
        self.assertIn("send named hemangiosarcoma home to wait", joined)
        self.assertIn("dermal solar", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_cat_hemangiosarcoma_fires(self):
        b = analyze("cat", "hemangiosarcoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline hemangiosarcoma", loc)
        self.assertIn("not a wait-and-see hemoabdomen", loc)
        self.assertNotIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemoabdomen_alone_is_not_named_hsa(self):
        b = analyze("dog", "hemoabdomen, give vitamin K, transfuse at PCV 20")
        loc = (b["localization"] or "").lower()
        self.assertIn("pcv/ts", loc)
        self.assertNotIn("canine hemangiosarcoma", loc)
        self.assertNotIn("not a wait-and-see hemoabdomen", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_hsa_abbreviation_is_not_hemangiosarcoma(self):
        b = analyze("dog", "HSA, human serum albumin")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hemangiosarcoma", loc)
        self.assertNotIn("not a wait-and-see hemoabdomen", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_collapse_pale_gums_is_not_hsa(self):
        b = analyze("dog", "collapse, pale gums")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hemangiosarcoma", loc)
        self.assertNotIn("not a wait-and-see hemoabdomen", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_hsa(self):
        b = analyze("horse", "hemangiosarcoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine hemangiosarcoma", loc)
        self.assertNotIn("feline hemangiosarcoma", loc)
        self.assertNotIn("not a wait-and-see hemoabdomen", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hemoabdomen_plus_hsa_concatenates(self):
        b = analyze("dog", "hemangiosarcoma, hemoabdomen")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hemangiosarcoma", loc)
        self.assertIn("pcv/ts", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_multiple_nodules_plus_hsa_concatenates(self):
        b = analyze("dog", "hemangiosarcoma, multiple pulmonary nodules")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine hemangiosarcoma", loc)
        self.assertIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_multiple_nodules_plus_osa_concatenates(self):
        b = analyze("dog", "osteosarcoma, multiple pulmonary nodules")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine osteosarcoma", loc)
        self.assertIn("metastatic pulmonary nodules", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_bare_lameness_is_not_osa(self):
        b = analyze("dog", "lameness")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine osteosarcoma", loc)
        self.assertNotIn("not pulmonary-nodules-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_osa(self):
        b = analyze("horse", "osteosarcoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("canine osteosarcoma", loc)
        self.assertNotIn("feline osteosarcoma", loc)
        self.assertNotIn("not pulmonary-nodules-alone", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oral_scc_is_not_a_loose_tooth_extraction(self):
        b = analyze("cat", "oral squamous cell carcinoma")
        loc = b["localization"].lower()
        self.assertIn("feline oral scc", loc)
        self.assertIn("not a loose-tooth extraction", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("mst table", joined)
        self.assertIn("extract the tooth and send the jaw home", joined)
        self.assertIn("loose tooth dental-only", joined)
        self.assertIn("piroxicam table", joined)
        self.assertIn("call this oral melanoma", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_dog_oral_scc_fires(self):
        b = analyze("dog", "oral SCC")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine oral scc", loc)
        self.assertIn("not a loose-tooth extraction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_sublingual_scc_fires(self):
        b = analyze("cat", "sublingual squamous cell carcinoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("feline oral scc", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_oral_melanoma_is_not_oral_scc(self):
        b = analyze("dog", "oral melanoma")
        loc = (b["localization"] or "").lower()
        self.assertIn("canine oral melanoma", loc)
        self.assertNotIn("canine oral scc", loc)
        self.assertNotIn("not a loose-tooth extraction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_tartar_is_not_oral_scc(self):
        b = analyze("cat", "tartar, loose tooth")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline oral scc", loc)
        self.assertNotIn("not a loose-tooth extraction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_hyperca_scc_is_not_oral_scc(self):
        b = analyze("cat", "hypercalcemia, squamous cell carcinoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline oral scc", loc)
        self.assertNotIn("not a loose-tooth extraction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_horse_is_not_oral_scc(self):
        b = analyze("horse", "oral squamous cell carcinoma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("feline oral scc", loc)
        self.assertNotIn("canine oral scc", loc)
        self.assertNotIn("not a loose-tooth extraction", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ph_amlodipine_is_the_other_list(self):
        b = analyze(
            "dog",
            "cor pulmonale, amlodipine, DexSP, AKI",
        )
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("amlodipine is systemic hypertension", joined)
        self.assertIn("still no dexsp", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_tbi_cushing_reflex_is_not_amlodipine(self):
        b = analyze("dog", "TBI, Cushing reflex, hypertension, bradycardia")
        loc = (b["localization"] or "").lower()
        self.assertIn("cushing reflex", loc)
        self.assertNotIn("acute systemic hypertension", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_wellness_bp_not_a_screen(self):
        b = analyze("cat", "wellness, high blood pressure, no TOD")
        joined = " ".join(b["hard_stops"] + b["do_not"]).lower()
        self.assertIn("not a wellness screen", joined)
        self.assertIn("bouncing cuff", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_iris_atrophy_not_cn_iii_crash(self):
        b = analyze("dog", "old dog, iris atrophy, scalloped pupil, anisocoria")
        joined = " ".join(b["do_not"] + b["do_next"]).lower()
        self.assertIn("cn iii emergency", joined)
        self.assertIn("vision stays", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_miosis_ulcer_alone_is_not_horner(self):
        b = analyze("dog", "miosis, corneal ulcer, painful eye")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("horner (sympathetic)", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_polyp_wheeze_alone_is_not_stertor(self):
        b = analyze("cat", "expiratory wheeze, coughing, asthma")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("nasopharyngeal / aural inflammatory polyp until you look", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_facial_swelling_is_not_cn_vii(self):
        b = analyze("dog", "facial swelling, hives, vaccine")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("cannot blink", loc)
        self.assertNotIn("cn vii", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_ophthalmic_trigeminal_nerve_is_not_dropped_jaw(self):
        b = analyze("dog", "ophthalmic branch of the trigeminal nerve, corneal ulcer")
        loc = (b["localization"] or "").lower()
        self.assertNotIn("trigeminal neuritis", loc)
        self.assertNotIn("cannot close", loc)
        self.assertIsNone(b["mg_per_kg"])

    def test_anesthesia_recovery_is_still_anesthesia(self):
        b = analyze(
            "dog",
            "brachycephalic under anesthesia, closed pop-off, oxygen flush non-rebreathing, send home still recovering",
        )
        loc = b["localization"].lower()
        self.assertIn("recovery is still anesthesia", loc)
        self.assertIn("dedicated anesthetist", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("do not oxygen-flush a non-rebreathing", joined)
        self.assertIn("closed pop-off is barotrauma", joined)
        self.assertIn("confirm the tube with etco2", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_anesthesia_acei_and_full_insulin_fasted(self):
        b = analyze(
            "cat",
            "ASA 3 induction, enalapril this morning, full insulin while fasted, no ETCO2",
        )
        loc = b["localization"].lower()
        self.assertIn("recovery is still anesthesia", loc)
        joined = " ".join(b["hard_stops"] + b["do_not"] + b["do_next"]).lower()
        self.assertIn("hold ace inhibitors", joined)
        self.assertIn("full insulin", joined)
        self.assertIn("confirm the tube with etco2", joined)
        self.assertIsNone(b["mg_per_kg"])

    def test_render_and_cli_never_emit_mg_per_kg_number(self):
        b = analyze("cat", "lily, AKI, UOP 1", uop_ml_per_kg_hr=1.0)
        text = render(b)
        self.assertNotRegex(text, r"\b\d+(?:\.\d+)?\s*mg/kg\b")
        self.assertIn("license", text.lower())
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "clinical" / "resident_brief.py"),
                "--species",
                "cat",
                "--problem",
                "right renomegaly, creatinine 4.7",
                "--abdomen",
                "soft abdomen",
                "--uop",
                "1",
                "--json",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(proc.stdout)
        self.assertIsNone(payload["mg_per_kg"])
        self.assertIn("kidney/ureter", payload["localization"])


if __name__ == "__main__":
    unittest.main()
