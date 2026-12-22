# Vetspire macros — Midtown SA ER (DDX + discharge)

Neither these macros nor Instinct nor Plumb's replaces a veterinary license. △ every mg/kg in Plumb or the hospital protocol. Do not login to Vetspire from an agent. Paste these yourself: **More → Macros**. In an encounter box type `\` then the name.

Variables used are public Vetspire merge fields (`{{patient.name}}`, `{{patient.Pronoun}}`, `{{client.givenName}}`, `{{location.name}}`, `{{location.phonenumber}}`, `{{provider.name}}`, `{{date}}`, `{{usern.name}}`). Square brackets `[like this]` are for you to fill. Do not invent a dose in the brackets.

Owner-facing discharge has no chart IDs and no “typical” mg/kg. Clinician DDX lives in Assessment. Discharge lives in Discharge Instructions.

---

## Scope (they do not auto-apply throughout)

These are **shortcuts**, not a hospital-wide template that fills every box.

- **One box at a time.** Type `\` in Assessment for `ddx-*`. Type `\` again in Discharge Instructions for `dc-*`. Nothing else on the encounter fills itself.
- **Almost any text box**, including notes and emails. Not pop-out windows. Not the product-label discharge field in Inventory.
- **This patient only, when you insert.** `{{patient.name}}` and friends fill at insert time. They do not rewrite old charts.
- **Not every case type.** These are Midtown SA ER phrases. Wellness, dentistry, equine — different macros.
- **Location.** Saving under More → Macros lets people with access use them. **Make Universal** (admin permission) is what shares them to every UR VetCare location. Without that, they may stay Midtown-only.
- Encounter **templates** are separate. A template can sit under the macros; the macros still have to be inserted (or spoken to AI Scribe: “insert ddx-uo into Assessment”).
- **Household siblings are two patients.** Same snack ≠ same discharge. Insert `dc-gi` only if THIS cat has a GI / cranial-abdomen localization. Insert `dc-toxin` only if THIS cat has a toxin clock. Do not paste leftover dentistry or heart paragraphs. Do not write “below the toxic threshold.” Do not NPO a cat 12 hours.

---

## How to load

1. Vetspire → **More → Macros** → New.
2. **Name** = the `code` below (example `ddx-uo`).
3. Paste the body. Save.
4. In the encounter: `\` + name.

Suggested names are short so they show up after three letters.

| Code | Where | Use |
| --- | --- | --- |
| `ddx-master` | Assessment | Blank SA ER differential |
| `ddx-uo` | Assessment | Male cat straining |
| `ddx-aki` | Assessment | Azotemia / renomegaly |
| `ddx-addison` | Assessment | Addisonian crisis |
| `ddx-dka` | Assessment | DKA |
| `ddx-hhs` | Assessment | Hyperosmolar diabetic |
| `ddx-gdv` | Assessment | GDV |
| `ddx-sepsis` | Assessment | Sepsis / SIRS / septic shock |
| `ddx-pyo` | Assessment | Pyometra |
| `ddx-fate` | Assessment | Feline ATE |
| `ddx-lily` | Assessment | True lily |
| `ddx-peace` | Assessment | Peace/calla (not AKI lily) |
| `ddx-grape` | Assessment | Grape / tartaric |
| `ddx-apap` | Assessment | Acetaminophen |
| `ddx-xylitol` | Assessment | Xylitol |
| `ddx-eg` | Assessment | Ethylene glycol |
| `ddx-perm` | Assessment | Cat permethrin |
| `ddx-choc` | Assessment | Chocolate |
| `ddx-linear` | Assessment | Linear FB |
| `ddx-heat` | Assessment | Heatstroke |
| `ddx-sz` | Assessment | Seizure |
| `ddx-abd` | Assessment | Acute abdomen |
| `ddx-gi` | Assessment | Vomit/diarrhea |
| `ddx-ahds` | Assessment | AHDS / HGE / parvo |
| `ddx-eclampsia` | Assessment | Eclampsia / puerperal tetany |
| `ddx-dystocia` | Assessment | Dystocia / stuck labor |
| `ddx-larpar` | Assessment | Dog stridor / laryngeal paralysis |
| `ddx-hypogly` | Assessment | Toy puppy / neonatal hypoglycemia |
| `ddx-txrxn` | Assessment | Transfusion reaction |
| `ddx-vest` | Assessment | Vestibular / head tilt |
| `ddx-snake` | Assessment | Snakebite / pit viper / coral |
| `ddx-he` | Assessment | HE / ALF / head press |
| `ddx-propto` | Assessment | Traumatic proptosis |
| `ddx-neonate` | Assessment | Fading / newborn resuscitation |
| `ddx-mastitis` | Assessment | Mastitis / metritis / septic dam |
| `ddx-glaucoma` | Assessment | Acute glaucoma / hard eye |
| `ddx-uveitis` | Assessment | Anterior uveitis / flare |
| `ddx-lenslux` | Assessment | Anterior lens luxation |
| `ddx-hyphema` | Assessment | Hyphema / AC blood |
| `ddx-corneal` | Assessment | Corneal laceration / cat claw |
| `ddx-sards` | Assessment | Sudden blind / SARDS / RD |
| `ddx-eyelid` | Assessment | Eyelid / lid-margin laceration |
| `ddx-chemeye` | Assessment | Chemical / alkali ocular burn |
| `ddx-melt` | Assessment | Melting ulcer / descemetocele |
| `ddx-anes` | Assessment | SA anesthesia / sedation |
| `ddx-indolent` | Assessment | Indolent / Boxer / SCCED |
| `ddx-seq` | Assessment | Feline corneal sequestrum |
| `ddx-fhv` | Assessment | Feline herpes / dendritic ulcer |
| `ddx-fek` | Assessment | Feline eosinophilic keratitis |
| `ddx-kcs` | Assessment | KCS / dry eye / STT |
| `ddx-cherry` | Assessment | Cherry eye / nictitans gland |
| `ddx-dacryo` | Assessment | Dacryocystitis / NLD obstruction |
| `ddx-orbit` | Assessment | Orbital cellulitis / retrobulbar |
| `ddx-mmm` | Assessment | Masticatory myositis / trismus |
| `ddx-tetanus` | Assessment | Tetanus / risus / sawhorse |
| `ddx-tick` | Assessment | Tick paralysis / flaccid LMN |
| `ddx-botul` | Assessment | Botulism / carrion / spoiled food |
| `ddx-apn` | Assessment | APN / coonhound / raw chicken |
| `ddx-mg` | Assessment | Myasthenia / fulminant / megaesophagus |
| `ddx-trigem` | Assessment | Trigeminal neuritis / dropped jaw |
| `ddx-2m` | Assessment | 2M antibody ELISA / MMM confirm |
| `ddx-face` | Assessment | Facial paralysis / cannot blink |
| `ddx-polyp` | Assessment | Cat NP / aural inflammatory polyp |
| `ddx-horner` | Assessment | Isolated Horner / small pupil + ptosis |
| `ddx-aniso` | Assessment | Anisocoria / the big pupil |
| `ddx-optic` | Assessment | Dilated fixed pupil / optic neuritis |
| `ddx-cortex` | Assessment | Cortical / post-ictal blindness |
| `ddx-htn` | Assessment | Acute systemic hypertension / TOD |
| `ddx-phtn` | Assessment | Pulmonary hypertension / syncope / RHF |
| `ddx-caval` | Assessment | Caval syndrome / heartworm extract |
| `ddx-hard` | Assessment | Feline HARD / cat heartworm |
| `ddx-pte` | Assessment | Pulmonary thromboembolism |
| `ddx-pln` | Assessment | PLN / nephrotic crisis |
| `ddx-ple` | Assessment | PLE / gut hypoalbuminemia |
| `ddx-gbm` | Assessment | Gallbladder mucocele / EHBO |
| `ddx-cchs` | Assessment | Feline cholangitis / triaditis |
| `ddx-hl` | Assessment | Feline hepatic lipidosis |
| `ddx-lepto` | Assessment | Canine leptospirosis / liver-kidney |
| `ddx-ehr` | Assessment | Ehrlichia / Anaplasma / RMSF |
| `ddx-lyme` | Assessment | Lyme nephritis / borreliosis |
| `ddx-ivdd` | Assessment | Senior gait / IVDD / not just old |
| `ddx-babe` | Assessment | Babesia / piroplasm / not pred-first IMHA |
| `ddx-cytx` | Assessment | Feline cytauxzoon / bobcat fever |
| `ddx-fia` | Assessment | Hemoplasma / feline infectious anemia |
| `ddx-bart` | Assessment | Bartonella / cat-scratch / culture-neg IE |
| `ddx-bru` | Assessment | Brucella / discospondylitis / not doxy-and-clear |
| `ddx-blast` | Assessment | Blastomycosis / Midtown travel fungus |
| `ddx-crypto` | Assessment | Cryptococcosis / nasal-CNS fungus |
| `ddx-histo` | Assessment | Histoplasmosis / GI-respiratory fungus |
| `ddx-cocci` | Assessment | Coccidioidomycosis / valley fever |
| `ddx-asp` | Assessment | Nasal aspergillosis / destructive rhinitis |
| `ddx-nmass` | Assessment | Nasal neoplasia / epistaxis mass |
| `ddx-lmass` | Assessment | Primary lung tumor / incidental lung mass |
| `ddx-pmet` | Assessment | Metastatic pulmonary nodules / staging chest |
| `ddx-osa` | Assessment | Osteosarcoma / not pulmonary-nodules-alone |
| `ddx-jtap` | Assessment | Septic arthritis / hot joint tap |
| `ddx-impa` | Assessment | IMPA / multi-joint tap |
| `ddx-ie` | Assessment | Infectious endocarditis / fever + new murmur |
| `ddx-fuo` | Assessment | FUO / do not pred first |
| `ddx-fip` | Assessment | FIP / tap the effusion |
| `ddx-srma` | Assessment | SRMA / neck-pain fever |
| `ddx-gme` | Assessment | GME / MUO |
| `ddx-nme` | Assessment | NME / pug encephalitis |
| `ddx-oto` | Assessment | Otogenic meningitis / ear-to-brain |
| `ddx-hydro` | Assessment | Hydrocephalus / dome-head puppy |
| `ddx-hydran` | Assessment | Hydranencephaly / FPV kitten |
| `ddx-chypo` | Assessment | Cerebellar hypoplasia / FPV wobble |
| `ddx-coms` | Assessment | Chiari-like / COMS / phantom scratch |
| `ddx-abiot` | Assessment | Cerebellar abiotrophy / progressive after birth |
| `ddx-hypomy` | Assessment | Congenital hypomyelination / shaking puppy |
| `ddx-shaker` | Assessment | White shaker / IGTS / idiopathic generalized tremor |
| `ddx-nad` | Assessment | Neuraxonal dystrophy / Rottweiler VPS11 |
| `ddx-bandera` | Assessment | Bandera's neonatal ataxia / Coton de Tulear |
| `ddx-lem` | Assessment | Rottweiler leukoencephalomyelopathy |
| `ddx-hatax` | Assessment | Hereditary ataxia / Jack Russell KCNJ10 |
| `ddx-afghan` | Assessment | Afghan hound myelopathy |
| `ddx-dm` | Assessment | Degenerative myelopathy / SOD1 |
| `ddx-boxax` | Assessment | Progressive axonopathy of Boxer dogs |
| `ddx-wobbler` | Assessment | Wobbler / caudal cervical spondylomyelopathy |
| `ddx-dlss` | Assessment | DLSS / degenerative lumbosacral stenosis |
| `ddx-aalux` | Assessment | Atlantoaxial subluxation |
| `ddx-arach` | Assessment | Arachnoid diverticulum |
| `ddx-hemiv` | Assessment | Hemivertebra / congenital vertebral malformation |
| `ddx-caphyp` | Assessment | Caudal articular hypoplasia |
| `ddx-mce` | Assessment | Multiple cartilaginous exostosis |
| `ddx-dysraph` | Assessment | Spinal dysraphism / myelodysplasia |
| `ddx-spinab` | Assessment | Spina bifida |
| `ddx-tether` | Assessment | Tethered cord syndrome |
| `ddx-pilo` | Assessment | Pilonidal / dermoid sinus |
| `ddx-sma` | Assessment | Spinal muscular atrophy |
| `ddx-pdemy` | Assessment | Mini Poodle demyelination |
| `ddx-alex` | Assessment | Fibrinoid leukodystrophy / Alexander |
| `ddx-globoid` | Assessment | Globoid cell / Krabbe |
| `ddx-ganglio` | Assessment | Gangliosidosis GM1 / GM2 |
| `ddx-manno` | Assessment | Alpha-mannosidosis |
| `ddx-cln` | Assessment | Ceroid lipofuscinosis / NCL / Batten |
| `ddx-mps` | Assessment | Mucopolysaccharidosis |
| `ddx-glyco` | Assessment | Glycogenosis |
| `ddx-ml2` | Assessment | Mucolipidosis II |
| `ddx-lafora` | Assessment | Lafora disease |
| `ddx-npc` | Assessment | Niemann-Pick |
| `ddx-gaucher` | Assessment | Glucocerebrosidosis / Gaucher |
| `ddx-fuco` | Assessment | Fucosidosis |
| `ddx-bman` | Assessment | Beta-mannosidosis |
| `ddx-cmsd` | Assessment | Canine multiple system degeneration |
| `ddx-chrom` | Assessment | Chromatolytic neuronal degeneration |
| `ddx-msnd` | Assessment | Multisystemic neuronal degeneration |
| `ddx-mfe` | Assessment | Familial cerebellar ataxia / mitochondrial fission |
| `ddx-dalv` | Assessment | Dalmatian leukodystrophy |
| `ddx-saxon` | Assessment | Central axonopathy |
| `ddx-spong` | Assessment | Spongiform degeneration |
| `ddx-hqam` | Assessment | Hereditary quadriplegia and amblyopia |
| `ddx-ahe` | Assessment | Alaskan Husky encephalopathy / Leigh-like |
| `ddx-deen` | Assessment | Toller degenerative encephalopathy / REM sleep |
| `ddx-l2hga` | Assessment | L-2-hydroxyglutaric aciduria |
| `ddx-nepo` | Assessment | Standard Poodle neonatal encephalopathy |
| `ddx-liss` | Assessment | Lissencephaly / smooth gyri |
| `ddx-pend` | Assessment | Pendular nystagmus / visual pathway |
| `ddx-deaf` | Assessment | Congenital deafness / pigment-associated |
| `ddx-poly` | Assessment | Polymicrogyria / extra gyri |
| `ddx-pdys` | Assessment | Paroxysmal dyskinesia / episodic falling |
| `ddx-narc` | Assessment | Narcolepsy / cataplexy |
| `ddx-dandy` | Assessment | Dandy-Walker / vermis |
| `ddx-conglp` | Assessment | Congenital laryngeal paralysis |
| `ddx-cmg` | Assessment | Congenital myasthenia gravis |
| `ddx-cmyo` | Assessment | Congenital myoclonus / Labrador |
| `ddx-cmega` | Assessment | Congenital megaesophagus |
| `ddx-leon` | Assessment | Leonberger polyneuropathy |
| `ddx-tmhn` | Assessment | Tibetan Mastiff hypertrophic neuropathy |
| `ddx-hchylo` | Assessment | Feline hyperchylomicronemia neuropathy |
| `ddx-mls` | Assessment | Musladin-Lueke / Beagle |
| `ddx-ampn` | Assessment | Alaskan Malamute polyneuropathy |
| `ddx-phox` | Assessment | Primary hyperoxaluria / l-glyceric |
| `ddx-lhsn` | Assessment | Longhaired Dachshund sensory neuropathy |
| `ddx-bcsn` | Assessment | Border Collie sensory neuropathy |
| `ddx-psn` | Assessment | Pointer sensory neuropathy |
| `ddx-bengpn` | Assessment | Bengal cat polyneuropathy |
| `ddx-cpd` | Assessment | Great Dane calcium phosphate / C7 |
| `ddx-lppn` | Assessment | LPPN3 / CNTNAP1 young Great Dane |
| `ddx-pilose` | Assessment | Experimental pilocarpine / temporal lobe model |
| `ddx-cmm1` | Assessment | Weimaraner CMM1 / EFNB3 |
| `ddx-fam8a1` | Assessment | Russian Blue FAM8A1 / RBD |
| `ddx-rab24` | Assessment | RAB24 cerebellar ataxia |
| `ddx-ralgapa1` | Assessment | Belgian Shepherd RALGAPA1 ataxia |
| `ddx-sdca2` | Assessment | Malinois SDCA2 / ATP1B2 |
| `ddx-selenop` | Assessment | Belgian Shepherd SELENOP / CACA |
| `ddx-kcnip4` | Assessment | Norwegian Buhund KCNIP4 ataxia |
| `ddx-pnpla8` | Assessment | Australian Shepherd PNPLA8 ataxia |
| `ddx-itpr1` | Assessment | Italian Spinone ITPR1 SCAIS |
| `ddx-sptbn2` | Assessment | Beagle SPTBN2 NCCD |
| `ddx-sel1l` | Assessment | Finnish Hound SEL1L ataxia |
| `ddx-atg4d` | Assessment | Lagotto ATG4D vacuolar ataxia |
| `ddx-snx14` | Assessment | Hungarian Vizsla SNX14 CCD |
| `ddx-scn8a` | Assessment | Alpine Dachsbracke SCN8A ataxia |
| `ddx-hypothyroid` | Assessment | Canine hypothyroidism / not T4-alone |
| `ddx-tt4levo` | Assessment | Canine levothyroxine on TT4-alone / not fT4-confirmed |
| `ddx-hac` | Assessment | Canine HAC / not Cushing reflex |
| `ddx-hyperthyroid` | Assessment | Feline hyperthyroidism / not a wellness T4 |
| `ddx-felv` | Assessment | FeLV antigen / FIV antibody / not SNAP-alone |
| `ddx-vax` | Assessment | AAHA core vs non-core vaccines |
| `ddx-itp` | Assessment | Canine ITP / not Cavalier macrothrombocytopenia |
| `ddx-diabetes` | Assessment | Canine diabetes / not a stress glucose |
| `ddx-lymphoma` | Assessment | Canine lymphoma / not a CHOP table |
| `ddx-mct` | Assessment | Canine MCT / not a grade table |
| `ddx-agasaca` | Assessment | Canine AGASACA / not hyperCa-alone |
| `ddx-melanoma` | Assessment | Canine oral melanoma / not a dental tartar |
| `ddx-oralscc` | Assessment | Feline oral SCC / not a loose-tooth extraction |
| `ddx-osa` | Assessment | Canine osteosarcoma / not a splint-and-home |
| `ddx-hsa` | Assessment | Canine hemangiosarcoma / not a wait-and-see hemoabdomen |
| `ddx-mamca` | Assessment | Canine mammary carcinoma / not a cyst-and-home |
| `ddx-ibd` | Assessment | Feline IBD vs GI lymphoma / not a steroid-responsive diarrhea |
| `ddx-ckd` | Assessment | Feline CKD / not a fluids-only night |
| `ddx-hyperca` | Assessment | Feline hyperCa ± UTI |
| `ddx-resp` | Assessment | Dyspnea / cat open-mouth |
| `ddx-chf` | Assessment | CHF vs other shock |
| `ddx-anax` | Assessment | Anaphylaxis / vaccine / sting |
| `ddx-hemo` | Assessment | Hemoabdomen |
| `ddx-imha` | Assessment | IMHA |
| `ddx-tbi` | Assessment | Head trauma / TBI |
| `ddx-uroabd` | Assessment | Uroabdomen |
| `ddx-panc` | Assessment | Canine pancreatitis / not a SNAP-alone |
| `ddx-exocrine` | Assessment | Canine EPI / not a bland-diet |
| `ddx-tcoll` | Assessment | Canine tracheal collapse / not a Lasix night |
| `ddx-boas` | Assessment | Canine BOAS / not a wait-and-see stertor |
| `ddx-megaeso` | Assessment | Canine megaesophagus / not a pneumonia-alone |
| `ddx-praa` | Assessment | Canine vascular ring / not a megaesophagus-alone |
| `ddx-esofb` | Assessment | Canine esophageal FB / not a megaesophagus-alone |
| `ddx-esostr` | Assessment | Canine esophageal stricture / not a megaesophagus-alone |
| `ddx-esophagitis` | Assessment | Canine esophagitis / not a megaesophagus-alone |
| `ddx-cricoph` | Assessment | Canine cricopharyngeal achalasia / not a megaesophagus-alone |
| `ddx-hiatal` | Assessment | Canine hiatal hernia / not a megaesophagus-alone |
| `ddx-ppdh` | Assessment | Canine PPDH / not a hiatal-alone |
| `ddx-dh` | Assessment | Canine traumatic DH / not a PPDH-alone |
| `ddx-umbilical` | Assessment | Canine umbilical hernia / not a DH-alone |
| `ddx-inguinal` | Assessment | Canine inguinal hernia / not an umbilical-alone |
| `ddx-linfb` | Assessment | Canine linear FB / not an esophageal-FB-alone |
| `ddx-intuss` | Assessment | Canine intussusception / not a linear-FB-alone |
| `ddx-mvolv` | Assessment | Canine mesenteric volvulus / not an intussusception-alone |
| `ddx-pyloric` | Assessment | Canine pyloric stenosis / not a GDV-alone |
| `ddx-gulcer` | Assessment | Canine gastric ulcer / not an Addison-alone |
| `ddx-giperf` | Assessment | Canine GI perforation / not an ulcer-alone |
| `ddx-gastritis` | Assessment | Canine gastritis / not an ulcer-alone |
| `ddx-helico` | Assessment | Canine Helicobacter / not a gastritis-alone |
| `ddx-gastfb` | Assessment | Canine gastric FB / not a gastritis-alone |
| `ddx-intfb` | Assessment | Canine intestinal FB / not a gastric-FB-alone |
| `ddx-colfb` | Assessment | Canine colonic FB / not an intestinal-FB-alone |
| `ddx-tricho` | Assessment | Feline trichobezoar / not a gastric-FB-alone |
| `ddx-megacol` | Assessment | Feline megacolon / not a colonic-FB-alone |
| `ddx-colitis` | Assessment | Feline colitis / not a megacolon-alone |
| `ddx-tritrich` | Assessment | Feline tritrichomonas / not a colitis-alone |
| `ddx-giardia` | Assessment | Feline giardia / not a tritrichomonas-alone |
| `ddx-cryptosp` | Assessment | Feline cryptosporidium / not a giardia-alone |
| `ddx-doxyeso` | Assessment | Feline doxycycline esophagitis / not a stricture-alone |
| `ddx-metrotox` | Assessment | Canine metronidazole neurotoxicity / not a vestibular-alone |
| `ddx-nsaidster` | Assessment | Canine NSAID-steroid stack / not an ulcer-alone |
| `ddx-fqsuc` | Assessment | Canine fluoroquinolone chelation / not a sucralfate-alone |
| `ddx-fqtheo` | Assessment | Canine fluoroquinolone-theophylline stack / not a chelation-alone |
| `ddx-fqcyclo` | Assessment | Canine fluoroquinolone-cyclosporine stack / not a theophylline-alone |
| `ddx-enroret` | Assessment | Feline enrofloxacin retina / not a SARDS-alone |
| `ddx-fqcart` | Assessment | Canine fluoroquinolone cartilage / not an adult UTI-alone |
| `ddx-fqpreg` | Assessment | Canine fluoroquinolone pregnancy / not a pyometra-alone |
| `ddx-prado` | Assessment | Canine pradofloxacin / not a Baytril-alone |
| `ddx-fqgaba` | Assessment | Canine fluoroquinolone GABA / not a seizure-alone |
| `ddx-ciprocol` | Assessment | Canine ciprofloxacin colitis / not an AHDS-alone |
| `ddx-fqtend` | Assessment | Canine fluoroquinolone tendinopathy / not a CCL-alone |
| `ddx-fqphoto` | Assessment | Canine fluoroquinolone photosensitivity / not a sunburn-alone |
| `ddx-fqhema` | Assessment | Canine fluoroquinolone hemolytic anemia / not an IMHA-alone |
| `ddx-fqmito` | Assessment | Canine fluoroquinolone mitotoxicity / not a neuropathy-alone |
| `ddx-fqnitro` | Assessment | Canine fluoroquinolone-nitrofurantoin stack / not a UTI-alone |
| `ddx-fqcryst` | Assessment | Canine fluoroquinolone crystalluria / not a UTI-alone |
| `ddx-fqlab` | Assessment | Canine fluoroquinolone laboratory interference / not a hepatitis-alone |
| `ddx-aminoaki` | Assessment | Canine aminoglycoside nephrotoxicity / not an AKI-alone |
| `ddx-aminooto` | Assessment | Canine aminoglycoside ototoxicity / not a vestibular-alone |
| `ddx-aminonmb` | Assessment | Canine aminoglycoside neuromuscular blockade / not a myasthenia-alone |
| `ddx-aminoloop` | Assessment | Canine aminoglycoside-loop diuretic ototoxicity stack / not a vestibular-alone |
| `ddx-aminonsaid` | Assessment | Canine aminoglycoside-NSAID nephrotoxicity stack / not an AKI-alone |
| `ddx-aminobeta` | Assessment | Canine aminoglycoside-beta-lactam syringe mix / not a sepsis-alone |
| `ddx-aminoampho` | Assessment | Canine aminoglycoside-amphotericin nephrotoxicity stack / not an AKI-alone |
| `ddx-aminocis` | Assessment | Canine aminoglycoside-cisplatin nephrotoxicity stack / not an AKI-alone |
| `ddx-aminoanaer` | Assessment | Canine aminoglycoside anaerobic coverage gap / not a peritonitis-alone |
| `ddx-aminocsf` | Assessment | Canine aminoglycoside poor CSF penetration / not a meningitis-alone |
| `ddx-aminopus` | Assessment | Canine aminoglycoside reduced activity in abscess / not an abscess-alone |
| `ddx-aminooral` | Assessment | Canine aminoglycoside poor oral absorption / not a diarrhea-alone |
| `ddx-aminotm` | Assessment | Canine topical aminoglycoside with ruptured TM / not an otitis-alone |
| `ddx-tetrafan` | Assessment | Canine expired tetracycline Fanconi / not an AKI-alone |
| `ddx-tetrateeth` | Assessment | Canine tetracycline tooth discoloration / not a dental-alone |
| `ddx-tetrachel` | Assessment | Canine tetracycline cation chelation / not a dairy-alone |
| `ddx-tetraphoto` | Assessment | Canine tetracycline photosensitivity / not a sunburn-alone |
| `ddx-tetrahep` | Assessment | Canine tetracycline hepatotoxicity / not an icterus-alone |
| `ddx-penhyper` | Assessment | Canine penicillin hypersensitivity / not an allergy-alone |
| `ddx-procaineiv` | Assessment | Canine procaine penicillin IV CNS / not a seizure-alone |
| `ddx-kpeniv` | Assessment | Canine potassium penicillin too-fast IV / not an arrest-alone |
| `ddx-benziv` | Assessment | Canine benzathine penicillin never IV / not an IM-alone |
| `ddx-napeniv` | Assessment | Canine sodium penicillin too-fast IV / not a hypernatremia-alone |
| `ddx-pengneg` | Assessment | Canine penicillin gram-negative coverage gap / not a sepsis-alone |
| `ddx-cephcross` | Assessment | Canine cephalosporin penicillin cross-reactivity / not an allergy-alone |
| `ddx-cehimha` | Assessment | Canine cephalosporin-associated IMHA / not an IMHA-alone |
| `ddx-cehitp` | Assessment | Canine cephalosporin-associated thrombocytopenia / not an ITP-alone |
| `ddx-cehneut` | Assessment | Canine cephalosporin-associated neutropenia / not a sepsis-alone |
| `ddx-cehcdiff` | Assessment | Canine cephalosporin-associated C. difficile / not a diarrhea-alone |
| `ddx-cehneg` | Assessment | Canine first-generation cephalosporin gram-negative coverage gap / not a sepsis-alone |
| `ddx-cehag` | Assessment | Canine cephalosporin-aminoglycoside nephrotoxicity stack / not an AKI-alone |
| `ddx-cehstaph` | Assessment | Canine third-generation cephalosporin staphylococcal coverage gap / not a pyoderma-alone |
| `ddx-cehentero` | Assessment | Canine cephalosporin enterococcal coverage gap / not a UTI-alone |
| `ddx-cehanaer` | Assessment | Canine cephalosporin anaerobic coverage gap / not a peritonitis-alone |
| `ddx-cehcsf` | Assessment | Canine cephalosporin poor CSF penetration / not a meningitis-alone |
| `ddx-cehsz` | Assessment | Canine cephalosporin-associated seizures / not a seizure-alone |
| `ddx-cehmtt` | Assessment | Canine cephalosporin MTT-side-chain hypoprothrombinemia / not a coagulopathy-alone |
| `ddx-cehdis` | Assessment | Canine cephalosporin MTT disulfiram-like reaction / not an intoxication-alone |
| `ddx-cehctx` | Assessment | Canine ceftriaxone biliary sludge / not a cholecystitis-alone |
| `ddx-cehcaiv` | Assessment | Canine ceftriaxone-calcium IV precipitation / not a line-clog-alone |
| `ddx-cehnl` | Assessment | Canine ceftriaxone nephrolithiasis / not a urolith-alone |
| `ddx-cehbili` | Assessment | Canine ceftriaxone bilirubin displacement / not a jaundice-alone |
| `ddx-cehdat` | Assessment | Canine cephalosporin false-positive Direct Coombs / not an IMHA-alone |
| `ddx-cehfep` | Assessment | Canine cefepime neurotoxicity / not a seizure-alone |
| `ddx-cehctxha` | Assessment | Canine ceftriaxone-associated IMHA / not an IMHA-alone |
| `ddx-cehctan` | Assessment | Canine cefotetan-associated IMHA / not an IMHA-alone |
| `ddx-cehain` | Assessment | Canine cephalosporin-associated AIN / not an AKI-alone |
| `ddx-cehssl` | Assessment | Canine cephalosporin serum sickness-like reaction / not an allergy-alone |
| `ddx-cehdress` | Assessment | Canine cephalosporin-associated DRESS / not an allergy-alone |
| `ddx-cehsjs` | Assessment | Canine cephalosporin-associated SJS/TEN / not an allergy-alone |
| `ddx-cehagep` | Assessment | Canine cephalosporin-associated AGEP / not an allergy-alone |
| `ddx-cehfde` | Assessment | Canine cephalosporin-associated FDE / not an allergy-alone |
| `ddx-cehdfev` | Assessment | Canine cephalosporin-associated drug fever / not an FUO-alone |
| `ddx-cehvasc` | Assessment | Canine cephalosporin-associated vasculitis / not an allergy-alone |
| `ddx-cehlabd` | Assessment | Canine cephalosporin-associated linear IgA / not an allergy-alone |
| `ddx-cehbpem` | Assessment | Canine cephalosporin-associated bullous pemphigoid / not an allergy-alone |
| `ddx-cehpemph` | Assessment | Canine cephalosporin-associated pemphigus / not an allergy-alone |
| `ddx-ceheba` | Assessment | Canine cephalosporin-associated EBA / not an allergy-alone |
| `ddx-cehlich` | Assessment | Canine cephalosporin-associated lichenoid / not an allergy-alone |
| `ddx-cehdile` | Assessment | Canine cephalosporin-associated DILE / not an allergy-alone |
| `ddx-cehem` | Assessment | Canine cephalosporin-associated EM / not an SJS/TEN-alone |
| `ddx-cehsweet` | Assessment | Canine cephalosporin-associated Sweet / not an allergy-alone |
| `ddx-cehpg` | Assessment | Canine cephalosporin-associated PG / not an allergy-alone |
| `ddx-cehdili` | Assessment | Canine cephalosporin-associated DILI / not a sepsis-alone |
| `ddx-cehpanc` | Assessment | Canine cephalosporin-associated pancreatitis / not a GI-alone |
| `ddx-cehpie` | Assessment | Canine cephalosporin-associated PIE / not a pneumonia-alone |
| `ddx-cehhp` | Assessment | Canine cephalosporin-associated HP / not a pneumonia-alone |
| `ddx-cehboop` | Assessment | Canine cephalosporin-associated BOOP / not a pneumonia-alone |
| `ddx-cehmyo` | Assessment | Canine cephalosporin-associated myocarditis / not a sepsis-alone |
| `ddx-cehperi` | Assessment | Canine cephalosporin-associated pericarditis / not a sepsis-alone |
| `ddx-cehasep` | Assessment | Canine cephalosporin-associated aseptic meningitis / not a meningitis-alone |
| `ddx-cehenc` | Assessment | Canine cephalosporin-associated encephalitis / not a seizure-alone |
| `ddx-cehmyel` | Assessment | Canine cephalosporin-associated myelitis / not a seizure-alone |
| `ddx-cehadem` | Assessment | Canine cephalosporin-associated ADEM / not a seizure-alone |
| `ddx-cehgbs` | Assessment | Canine cephalosporin-associated Guillain-Barré / not a seizure-alone |
| `ddx-cehcidp` | Assessment | Canine cephalosporin-associated CIDP / not a seizure-alone |
| `ddx-cehmfs` | Assessment | Canine cephalosporin-associated Miller Fisher / not a seizure-alone |
| `ddx-cehmg` | Assessment | Canine cephalosporin-associated myasthenia / not a seizure-alone |
| `ddx-cehkounis` | Assessment | Canine cephalosporin-associated Kounis / not a seizure-alone |
| `ddx-cehbbe` | Assessment | Canine cephalosporin-associated Bickerstaff / not a seizure-alone |
| `ddx-cehphren` | Assessment | Canine cephalosporin-associated phrenic neuropathy / not a seizure-alone |
| `ddx-cehon` | Assessment | Canine cephalosporin-associated optic neuritis / not a seizure-alone |
| `ddx-cehcn` | Assessment | Canine cephalosporin-associated cranial neuropathy / not a seizure-alone |
| `ddx-cehfacn` | Assessment | Canine cephalosporin-associated facial neuropathy / not a seizure-alone |
| `ddx-cehtrig` | Assessment | Canine cephalosporin-associated trigeminal neuropathy / not a seizure-alone |
| `ddx-cehvestn` | Assessment | Canine cephalosporin-associated vestibulocochlear neuropathy / not a seizure-alone |
| `ddx-cehocn` | Assessment | Canine cephalosporin-associated oculomotor neuropathy / not a seizure-alone |
| `ddx-cehabdn` | Assessment | Canine cephalosporin-associated abducens neuropathy / not a seizure-alone |
| `ddx-cehtroch` | Assessment | Canine cephalosporin-associated trochlear neuropathy / not a seizure-alone |
| `ddx-cehhypo` | Assessment | Canine cephalosporin-associated hypoglossal neuropathy / not a seizure-alone |
| `ddx-cehglph` | Assessment | Canine cephalosporin-associated glossopharyngeal neuropathy / not a seizure-alone |
| `ddx-cehvag` | Assessment | Canine cephalosporin-associated vagus neuropathy / not a seizure-alone |
| `ddx-cehacc` | Assessment | Canine cephalosporin-associated accessory neuropathy / not a seizure-alone |
| `ddx-ceholf` | Assessment | Canine cephalosporin-associated olfactory neuropathy / not a seizure-alone |
| `ddx-uti` | Assessment | Sporadic cystitis |
| `ddx-rabbit` | Assessment | Rabbit not eating |
| `dc-master` | Discharge | Generic ER home |
| `dc-return` | Discharge | Come-back triggers only |
| `dc-gi` | Discharge | GI home care |
| `dc-panc` | Discharge | After pancreatitis / SNAP talk |
| `dc-exocrine` | Discharge | After EPI / enzyme talk |
| `dc-tcoll` | Discharge | After tracheal collapse / cough talk |
| `dc-boas` | Discharge | After BOAS / airway talk |
| `dc-megaeso` | Discharge | After megaesophagus / feeding talk |
| `dc-praa` | Discharge | After vascular ring / PRAA talk |
| `dc-esofb` | Discharge | After esophageal FB / endoscopy talk |
| `dc-esostr` | Discharge | After esophageal stricture / balloon talk |
| `dc-esophagitis` | Discharge | After esophagitis / reflux talk |
| `dc-cricoph` | Discharge | After cricopharyngeal / swallow talk |
| `dc-hiatal` | Discharge | After hiatal hernia / reflux talk |
| `dc-ppdh` | Discharge | After PPDH / hernia talk |
| `dc-dh` | Discharge | After traumatic DH / repair talk |
| `dc-umbilical` | Discharge | After umbilical hernia / close talk |
| `dc-inguinal` | Discharge | After inguinal hernia / close talk |
| `dc-linfb` | Discharge | After linear FB / string talk |
| `dc-intuss` | Discharge | After intussusception / reduce talk |
| `dc-mvolv` | Discharge | After mesenteric volvulus / explore talk |
| `dc-pyloric` | Discharge | After pyloric stenosis / outflow talk |
| `dc-gulcer` | Discharge | After gastric ulcer / NSAID talk |
| `dc-giperf` | Discharge | After GI perforation / explore talk |
| `dc-gastritis` | Discharge | After gastritis / vomiting talk |
| `dc-helico` | Discharge | After Helicobacter / organism talk |
| `dc-gastfb` | Discharge | After gastric FB / endoscopy talk |
| `dc-intfb` | Discharge | After intestinal FB / explore talk |
| `dc-colfb` | Discharge | After colonic FB / endoscopy talk |
| `dc-tricho` | Discharge | After trichobezoar / hairball talk |
| `dc-megacol` | Discharge | After megacolon / obstipation talk |
| `dc-colitis` | Discharge | After colitis / large-bowel talk |
| `dc-tritrich` | Discharge | After Tritrichomonas / PCR talk |
| `dc-giardia` | Discharge | After Giardia / fecal talk |
| `dc-cryptosp` | Discharge | After Cryptosporidium / fecal talk |
| `dc-doxyeso` | Discharge | After doxycycline / esophagus talk |
| `dc-metrotox` | Discharge | After metronidazole / neuro talk |
| `dc-nsaidster` | Discharge | After NSAID / steroid stack talk |
| `dc-fqsuc` | Discharge | After FQ / sucralfate stack talk |
| `dc-fqtheo` | Discharge | After FQ / theophylline stack talk |
| `dc-fqcyclo` | Discharge | After FQ / cyclosporine stack talk |
| `dc-enroret` | Discharge | After feline enrofloxacin / retina talk |
| `dc-fqcart` | Discharge | After FQ / growing-dog cartilage talk |
| `dc-fqpreg` | Discharge | After FQ / pregnancy talk |
| `dc-prado` | Discharge | After canine pradofloxacin talk |
| `dc-fqgaba` | Discharge | After FQ / GABA seizure talk |
| `dc-ciprocol` | Discharge | After cipro / colitis talk |
| `dc-fqtend` | Discharge | After FQ / tendinopathy talk |
| `dc-fqphoto` | Discharge | After FQ / photosensitivity talk |
| `dc-fqhema` | Discharge | After FQ / hemolytic anemia talk |
| `dc-fqmito` | Discharge | After FQ / mitotoxicity talk |
| `dc-fqnitro` | Discharge | After FQ / nitrofurantoin stack talk |
| `dc-fqcryst` | Discharge | After FQ / crystalluria talk |
| `dc-fqlab` | Discharge | After FQ / laboratory interference talk |
| `dc-aminoaki` | Discharge | After aminoglycoside / kidney talk |
| `dc-aminooto` | Discharge | After aminoglycoside / ear-balance talk |
| `dc-aminonmb` | Discharge | After aminoglycoside / neuromuscular blockade talk |
| `dc-aminoloop` | Discharge | After aminoglycoside / loop diuretic stack talk |
| `dc-aminonsaid` | Discharge | After aminoglycoside / NSAID stack talk |
| `dc-aminobeta` | Discharge | After aminoglycoside / beta-lactam syringe-mix talk |
| `dc-aminoampho` | Discharge | After aminoglycoside / amphotericin stack talk |
| `dc-aminocis` | Discharge | After aminoglycoside / cisplatin stack talk |
| `dc-aminoanaer` | Discharge | After aminoglycoside / anaerobic coverage-gap talk |
| `dc-aminocsf` | Discharge | After aminoglycoside / CSF penetration-gap talk |
| `dc-aminopus` | Discharge | After aminoglycoside / abscess-pus gap talk |
| `dc-aminooral` | Discharge | After aminoglycoside / oral-gut absorption talk |
| `dc-aminotm` | Discharge | After topical aminoglycoside / open-TM talk |
| `dc-tetrafan` | Discharge | After expired tetracycline / Fanconi talk |
| `dc-tetrateeth` | Discharge | After tetracycline / teeth-pregnancy talk |
| `dc-tetrachel` | Discharge | After tetracycline / cation-chelation talk |
| `dc-tetraphoto` | Discharge | After tetracycline / photosensitivity talk |
| `dc-tetrahep` | Discharge | After tetracycline / hepatotoxicity talk |
| `dc-penhyper` | Discharge | After penicillin / hypersensitivity talk |
| `dc-procaineiv` | Discharge | After procaine penicillin / IV CNS talk |
| `dc-kpeniv` | Discharge | After potassium penicillin / too-fast IV talk |
| `dc-benziv` | Discharge | After benzathine penicillin / never-IV talk |
| `dc-napeniv` | Discharge | After sodium penicillin / too-fast IV talk |
| `dc-pengneg` | Discharge | After penicillin / gram-negative coverage-gap talk |
| `dc-cephcross` | Discharge | After cephalosporin / penicillin cross-reactivity talk |
| `dc-cehimha` | Discharge | After cephalosporin-associated IMHA talk |
| `dc-cehitp` | Discharge | After cephalosporin-associated thrombocytopenia talk |
| `dc-cehneut` | Discharge | After cephalosporin-associated neutropenia talk |
| `dc-cehcdiff` | Discharge | After cephalosporin-associated C. difficile talk |
| `dc-cehneg` | Discharge | After first-generation cephalosporin / gram-negative coverage-gap talk |
| `dc-cehag` | Discharge | After cephalosporin-aminoglycoside nephrotoxicity-stack talk |
| `dc-cehstaph` | Discharge | After third-generation cephalosporin / staphylococcal coverage-gap talk |
| `dc-cehentero` | Discharge | After cephalosporin / enterococcal coverage-gap talk |
| `dc-cehanaer` | Discharge | After cephalosporin / anaerobic coverage-gap talk |
| `dc-cehcsf` | Discharge | After cephalosporin / CSF coverage-gap talk |
| `dc-cehsz` | Discharge | After cephalosporin / seizure talk |
| `dc-cehmtt` | Discharge | After MTT-cephalosporin / bleeding talk |
| `dc-cehdis` | Discharge | After MTT-cephalosporin / alcohol talk |
| `dc-cehctx` | Discharge | After ceftriaxone / biliary-sludge talk |
| `dc-cehcaiv` | Discharge | After ceftriaxone / calcium IV-incompatibility talk |
| `dc-cehnl` | Discharge | After ceftriaxone / urinary-stone talk |
| `dc-cehbili` | Discharge | After ceftriaxone / bilirubin-displacement talk |
| `dc-cehdat` | Discharge | After cephalosporin / false-positive Coombs talk |
| `dc-cehfep` | Discharge | After cefepime / encephalopathy talk |
| `dc-cehctxha` | Discharge | After ceftriaxone / hemolysis talk |
| `dc-cehctan` | Discharge | After cefotetan / hemolysis talk |
| `dc-cehain` | Discharge | After cephalosporin / AIN talk |
| `dc-cehssl` | Discharge | After cephalosporin / serum-sickness talk |
| `dc-cehdress` | Discharge | After cephalosporin / DRESS talk |
| `dc-cehsjs` | Discharge | After cephalosporin / SJS-TEN talk |
| `dc-cehagep` | Discharge | After cephalosporin / AGEP talk |
| `dc-cehfde` | Discharge | After cephalosporin / FDE talk |
| `dc-cehdfev` | Discharge | After cephalosporin / drug-fever talk |
| `dc-cehvasc` | Discharge | After cephalosporin / vasculitis talk |
| `dc-cehlabd` | Discharge | After cephalosporin / linear-IgA talk |
| `dc-cehbpem` | Discharge | After cephalosporin / bullous-pemphigoid talk |
| `dc-cehpemph` | Discharge | After cephalosporin / pemphigus talk |
| `dc-ceheba` | Discharge | After cephalosporin / EBA talk |
| `dc-cehlich` | Discharge | After cephalosporin / lichenoid talk |
| `dc-cehdile` | Discharge | After cephalosporin / DILE talk |
| `dc-cehem` | Discharge | After cephalosporin / EM talk |
| `dc-cehsweet` | Discharge | After cephalosporin / Sweet talk |
| `dc-cehpg` | Discharge | After cephalosporin / PG talk |
| `dc-cehdili` | Discharge | After cephalosporin / DILI talk |
| `dc-cehpanc` | Discharge | After cephalosporin / pancreatitis talk |
| `dc-cehpie` | Discharge | After cephalosporin / PIE talk |
| `dc-cehhp` | Discharge | After cephalosporin / HP talk |
| `dc-cehboop` | Discharge | After cephalosporin / BOOP talk |
| `dc-cehmyo` | Discharge | After cephalosporin / myocarditis talk |
| `dc-cehperi` | Discharge | After cephalosporin / pericarditis talk |
| `dc-cehasep` | Discharge | After cephalosporin / aseptic meningitis talk |
| `dc-cehenc` | Discharge | After cephalosporin / encephalitis talk |
| `dc-cehmyel` | Discharge | After cephalosporin / myelitis talk |
| `dc-cehadem` | Discharge | After cephalosporin / ADEM talk |
| `dc-cehgbs` | Discharge | After cephalosporin / Guillain-Barré talk |
| `dc-cehcidp` | Discharge | After cephalosporin / CIDP talk |
| `dc-cehmfs` | Discharge | After cephalosporin / Miller Fisher talk |
| `dc-cehmg` | Discharge | After cephalosporin / myasthenia talk |
| `dc-cehkounis` | Discharge | After cephalosporin / Kounis talk |
| `dc-cehbbe` | Discharge | After cephalosporin / Bickerstaff talk |
| `dc-cehphren` | Discharge | After cephalosporin / phrenic talk |
| `dc-cehon` | Discharge | After cephalosporin / optic neuritis talk |
| `dc-cehcn` | Discharge | After cephalosporin / cranial neuropathy talk |
| `dc-cehfacn` | Discharge | After cephalosporin / facial neuropathy talk |
| `dc-cehtrig` | Discharge | After cephalosporin / trigeminal neuropathy talk |
| `dc-cehvestn` | Discharge | After cephalosporin / vestibulocochlear neuropathy talk |
| `dc-cehocn` | Discharge | After cephalosporin / oculomotor neuropathy talk |
| `dc-cehabdn` | Discharge | After cephalosporin / abducens neuropathy talk |
| `dc-cehtroch` | Discharge | After cephalosporin / trochlear neuropathy talk |
| `dc-cehhypo` | Discharge | After cephalosporin / hypoglossal neuropathy talk |
| `dc-cehglph` | Discharge | After cephalosporin / glossopharyngeal neuropathy talk |
| `dc-cehvag` | Discharge | After cephalosporin / vagus neuropathy talk |
| `dc-cehacc` | Discharge | After cephalosporin / accessory neuropathy talk |
| `dc-ceholf` | Discharge | After cephalosporin / olfactory neuropathy talk |
| `dc-ahds` | Discharge | AHDS / bloody diarrhea |
| `dc-parvo` | Discharge | Parvo isolation / decline |
| `dc-eclampsia` | Discharge | Eclampsia / nursing tetany |
| `dc-dystocia` | Discharge | Dystocia / C-section / decline |
| `dc-larpar` | Discharge | Lar par / tie-back / decline |
| `dc-hypogly` | Discharge | Toy puppy hypoglycemia |
| `dc-txrxn` | Discharge | After a transfusion reaction |
| `dc-vest` | Discharge | Vestibular / head tilt |
| `dc-snake` | Discharge | Snakebite going home |
| `dc-he` | Discharge | Hepatic encephalopathy / liver |
| `dc-propto` | Discharge | After proptosis replace / enucleate |
| `dc-neonate` | Discharge | Fading neonate going home |
| `dc-mastitis` | Discharge | Mastitis / metritis dam |
| `dc-glaucoma` | Discharge | After acute glaucoma |
| `dc-uveitis` | Discharge | Anterior uveitis going home |
| `dc-lenslux` | Discharge | Anterior lens luxation / referral |
| `dc-hyphema` | Discharge | Hyphema going home / work-up |
| `dc-corneal` | Discharge | Corneal laceration / leak |
| `dc-sards` | Discharge | Sudden vision loss / referral |
| `dc-eyelid` | Discharge | After lid-margin repair |
| `dc-chemeye` | Discharge | After chemical / alkali eye flush |
| `dc-melt` | Discharge | Melting ulcer / descemetocele / referral |
| `dc-anes` | Discharge | After anesthesia / recovery |
| `dc-indolent` | Discharge | After indolent / SCCED debridement |
| `dc-seq` | Discharge | Corneal sequestrum / referral |
| `dc-fhv` | Discharge | Feline herpes keratitis / ulcer |
| `dc-fek` | Discharge | Eosinophilic keratitis / plaques |
| `dc-kcs` | Discharge | KCS / dry eye going home |
| `dc-cherry` | Discharge | Cherry eye / gland replacement |
| `dc-dacryo` | Discharge | After NL flush / dacryocystitis |
| `dc-orbit` | Discharge | Orbital cellulitis / abscess |
| `dc-mmm` | Discharge | Masticatory myositis / cannot open jaw |
| `dc-tetanus` | Discharge | Tetanus / lockjaw going home |
| `dc-tick` | Discharge | After tick paralysis search |
| `dc-botul` | Discharge | Botulism / spoiled-food watch |
| `dc-apn` | Discharge | APN / coonhound going home |
| `dc-mg` | Discharge | Myasthenia / megaesophagus watch |
| `dc-trigem` | Discharge | Trigeminal neuritis / cannot close |
| `dc-2m` | Discharge | 2M antibody pending / MMM |
| `dc-face` | Discharge | Facial paralysis / cannot blink |
| `dc-polyp` | Discharge | Cat polyp traction / VBO / look again |
| `dc-horner` | Discharge | Horner going home / ear and limb watch |
| `dc-aniso` | Discharge | Anisocoria / big pupil going home |
| `dc-optic` | Discharge | Sudden blind / dilated fixed / referral |
| `dc-cortex` | Discharge | Post-ictal / cortical blindness watch |
| `dc-htn` | Discharge | Systemic hypertension / BP / eye watch |
| `dc-phtn` | Discharge | Pulmonary hypertension / syncope watch |
| `dc-caval` | Discharge | After caval extraction / HW crisis |
| `dc-hard` | Discharge | Cat heartworm / HARD going home |
| `dc-pte` | Discharge | Pulmonary thromboembolism watch |
| `dc-pln` | Discharge | PLN / nephrotic going home |
| `dc-ple` | Discharge | PLE / gut protein loss going home |
| `dc-gbm` | Discharge | Mucocele / EHBO / decline surgery |
| `dc-cchs` | Discharge | Cat cholangitis / triaditis going home |
| `dc-hl` | Discharge | Hepatic lipidosis / decline feeding |
| `dc-lepto` | Discharge | Lepto going home / zoonosis |
| `dc-ehr` | Discharge | Tick-borne rickettsial going home |
| `dc-lyme` | Discharge | Lyme going home / not a urine zoonosis |
| `dc-ivdd` | Discharge | After disc / gait / cage-rest talk |
| `dc-babe` | Discharge | After babesia / hemolysis watch |
| `dc-cytx` | Discharge | After cytauxzoon / not a donor |
| `dc-fia` | Discharge | After hemoplasma / FIA |
| `dc-bart` | Discharge | After Bartonella / flea-control talk |
| `dc-bru` | Discharge | After Brucella / disco / zoonosis talk |
| `dc-blast` | Discharge | After blastomycosis / travel-fungus talk |
| `dc-crypto` | Discharge | After cryptococcosis / roman-nose talk |
| `dc-histo` | Discharge | After histoplasmosis / travel-GI talk |
| `dc-cocci` | Discharge | After valley fever / Southwest-travel talk |
| `dc-asp` | Discharge | After nasal aspergillus / soak talk |
| `dc-nmass` | Discharge | After nasal mass / epistaxis talk |
| `dc-lmass` | Discharge | After lung mass / incidental-nodule talk |
| `dc-pmet` | Discharge | After pulmonary mets / staging-chest talk |
| `dc-osa` | Discharge | After osteosarcoma / pathologic-fracture talk |
| `dc-jtap` | Discharge | After septic joint / tap talk |
| `dc-impa` | Discharge | After IMPA / multi-joint tap talk |
| `dc-ie` | Discharge | After endocarditis / echo talk |
| `dc-fuo` | Discharge | After FUO / do-not-pred talk |
| `dc-fip` | Discharge | After FIP / effusion-tap talk |
| `dc-srma` | Discharge | After SRMA / CSF talk |
| `dc-gme` | Discharge | After GME / MUO talk |
| `dc-nme` | Discharge | After NME / pug-encephalitis talk |
| `dc-oto` | Discharge | After otogenic / ear-to-brain talk |
| `dc-hydro` | Discharge | After hydrocephalus / dome-head talk |
| `dc-hydran` | Discharge | After hydranencephaly / FPV-kitten talk |
| `dc-chypo` | Discharge | After cerebellar-hypoplasia / wobble talk |
| `dc-coms` | Discharge | After Chiari / COMS / phantom-scratch talk |
| `dc-abiot` | Discharge | After cerebellar-abiotrophy talk |
| `dc-hypomy` | Discharge | After shaking-puppy / hypomyelination talk |
| `dc-shaker` | Discharge | After white-shaker / IGTS talk |
| `dc-nad` | Discharge | After neuraxonal-dystrophy / VPS11 talk |
| `dc-bandera` | Discharge | After Bandera's / Coton talk |
| `dc-lem` | Discharge | After Rottweiler LEM talk |
| `dc-hatax` | Discharge | After hereditary-ataxia / KCNJ10 talk |
| `dc-afghan` | Discharge | After Afghan-myelopathy talk |
| `dc-dm` | Discharge | After degenerative-myelopathy / SOD1 talk |
| `dc-boxax` | Discharge | After Boxer-axonopathy talk |
| `dc-wobbler` | Discharge | After wobbler / CSM talk |
| `dc-dlss` | Discharge | After DLSS / LS-stenosis talk |
| `dc-aalux` | Discharge | After atlantoaxial-lux talk |
| `dc-arach` | Discharge | After arachnoid-diverticulum talk |
| `dc-hemiv` | Discharge | After hemivertebra talk |
| `dc-caphyp` | Discharge | After caudal-articular-hypoplasia talk |
| `dc-mce` | Discharge | After cartilaginous-exostosis talk |
| `dc-dysraph` | Discharge | After spinal-dysraphism talk |
| `dc-spinab` | Discharge | After spina-bifida talk |
| `dc-tether` | Discharge | After tethered-cord talk |
| `dc-pilo` | Discharge | After dermoid-sinus talk |
| `dc-sma` | Discharge | After spinal-muscular-atrophy talk |
| `dc-pdemy` | Discharge | After Mini-Poodle-demyelination talk |
| `dc-alex` | Discharge | After Alexander / fibrinoid talk |
| `dc-globoid` | Discharge | After globoid-cell / Krabbe talk |
| `dc-ganglio` | Discharge | After gangliosidosis talk |
| `dc-manno` | Discharge | After alpha-mannosidosis talk |
| `dc-cln` | Discharge | After ceroid-lipofuscinosis talk |
| `dc-mps` | Discharge | After mucopolysaccharidosis talk |
| `dc-glyco` | Discharge | After glycogenosis talk |
| `dc-ml2` | Discharge | After mucolipidosis II talk |
| `dc-lafora` | Discharge | After Lafora talk |
| `dc-npc` | Discharge | After Niemann-Pick talk |
| `dc-gaucher` | Discharge | After Gaucher talk |
| `dc-fuco` | Discharge | After fucosidosis talk |
| `dc-bman` | Discharge | After beta-mannosidosis talk |
| `dc-cmsd` | Discharge | After canine multiple system degeneration talk |
| `dc-chrom` | Discharge | After chromatolytic neuronal degeneration talk |
| `dc-msnd` | Discharge | After multisystemic neuronal degeneration talk |
| `dc-mfe` | Discharge | After familial cerebellar ataxia talk |
| `dc-dalv` | Discharge | After Dalmatian leukodystrophy talk |
| `dc-saxon` | Discharge | After central axonopathy talk |
| `dc-spong` | Discharge | After spongiform degeneration talk |
| `dc-hqam` | Discharge | After hereditary quadriplegia talk |
| `dc-ahe` | Discharge | After Alaskan Husky encephalopathy talk |
| `dc-deen` | Discharge | After Toller degenerative encephalopathy talk |
| `dc-l2hga` | Discharge | After L-2-hydroxyglutaric aciduria talk |
| `dc-nepo` | Discharge | After neonatal encephalopathy talk |
| `dc-liss` | Discharge | After lissencephaly talk |
| `dc-pend` | Discharge | After pendular nystagmus talk |
| `dc-deaf` | Discharge | After congenital deafness talk |
| `dc-poly` | Discharge | After polymicrogyria talk |
| `dc-pdys` | Discharge | After paroxysmal dyskinesia talk |
| `dc-narc` | Discharge | After narcolepsy talk |
| `dc-dandy` | Discharge | After Dandy-Walker talk |
| `dc-conglp` | Discharge | After congenital laryngeal paralysis talk |
| `dc-cmg` | Discharge | After congenital myasthenia talk |
| `dc-cmyo` | Discharge | After congenital myoclonus talk |
| `dc-cmega` | Discharge | After congenital megaesophagus talk |
| `dc-leon` | Discharge | After Leonberger polyneuropathy talk |
| `dc-tmhn` | Discharge | After hypertrophic neuropathy talk |
| `dc-hchylo` | Discharge | After hyperchylomicronemia talk |
| `dc-mls` | Discharge | After Musladin-Lueke talk |
| `dc-ampn` | Discharge | After Alaskan Malamute polyneuropathy talk |
| `dc-phox` | Discharge | After primary hyperoxaluria talk |
| `dc-lhsn` | Discharge | After longhaired Dachshund sensory neuropathy talk |
| `dc-bcsn` | Discharge | After Border Collie sensory neuropathy talk |
| `dc-psn` | Discharge | After Pointer sensory neuropathy talk |
| `dc-bengpn` | Discharge | After Bengal polyneuropathy talk |
| `dc-cpd` | Discharge | After calcium phosphate / C7 talk |
| `dc-lppn` | Discharge | After LPPN3 / CNTNAP1 talk |
| `dc-pilose` | Discharge | After experimental pilocarpine / temporal lobe model talk |
| `dc-cmm1` | Discharge | After Weimaraner CMM1 / EFNB3 talk |
| `dc-fam8a1` | Discharge | After Russian Blue FAM8A1 / RBD talk |
| `dc-rab24` | Discharge | After RAB24 cerebellar ataxia talk |
| `dc-ralgapa1` | Discharge | After Belgian Shepherd RALGAPA1 talk |
| `dc-sdca2` | Discharge | After Malinois SDCA2 / ATP1B2 talk |
| `dc-selenop` | Discharge | After Belgian Shepherd SELENOP / CACA talk |
| `dc-kcnip4` | Discharge | After Norwegian Buhund KCNIP4 talk |
| `dc-pnpla8` | Discharge | After Australian Shepherd PNPLA8 talk |
| `dc-itpr1` | Discharge | After Italian Spinone ITPR1 talk |
| `dc-sptbn2` | Discharge | After Beagle SPTBN2 NCCD talk |
| `dc-sel1l` | Discharge | After Finnish Hound SEL1L talk |
| `dc-atg4d` | Discharge | After Lagotto ATG4D talk |
| `dc-snx14` | Discharge | After Hungarian Vizsla SNX14 talk |
| `dc-scn8a` | Discharge | After Alpine Dachsbracke SCN8A talk |
| `dc-hypothyroid` | Discharge | After hypothyroidism / T4 talk |
| `dc-tt4levo` | Discharge | After TT4-alone levothyroxine talk |
| `dc-hac` | Discharge | After HAC / Cushing talk |
| `dc-hyperthyroid` | Discharge | After hyperthyroid / methimazole talk |
| `dc-felv` | Discharge | After FeLV / FIV SNAP talk |
| `dc-vax` | Discharge | After core / non-core vaccine talk |
| `dc-itp` | Discharge | After ITP / petechiae talk |
| `dc-diabetes` | Discharge | After diabetes / fructosamine talk |
| `dc-lymphoma` | Discharge | After lymphoma / node talk |
| `dc-mct` | Discharge | After mast cell / FNA talk |
| `dc-agasaca` | Discharge | After anal-sac carcinoma / hyperCa talk |
| `dc-melanoma` | Discharge | After oral melanoma / node talk |
| `dc-oralscc` | Discharge | After oral SCC / jaw talk |
| `dc-hsa` | Discharge | After hemangiosarcoma / bleed talk |
| `dc-mamca` | Discharge | After mammary carcinoma / staging talk |
| `dc-ibd` | Discharge | After IBD / GI-lymphoma talk |
| `dc-ckd` | Discharge | After CKD / staging talk |
| `dc-hyperca` | Discharge | HyperCa ± UTI two lists |
| `dc-uti` | Discharge | Confirmed UTI / cystitis |
| `dc-uo` | Discharge | Post-unblock / decline unblock |
| `dc-aki` | Discharge | Kidney / ureter |
| `dc-addison` | Discharge | Addison start |
| `dc-dka` | Discharge | DKA / decline ICU |
| `dc-toxin` | Discharge | Generic toxin |
| `dc-lily` | Discharge | Cat lily |
| `dc-gdv` | Discharge | GDV surgery / decline |
| `dc-resp` | Discharge | Cat respiratory distress |
| `dc-sepsis` | Discharge | Sepsis / source-control / decline |
| `dc-pyo` | Discharge | Pyometra |
| `dc-fate` | Discharge | FATE |
| `dc-heat` | Discharge | Heatstroke |
| `dc-anax` | Discharge | Anaphylaxis / hives going home |
| `dc-imha` | Discharge | IMHA / hemolysis |
| `dc-tbi` | Discharge | Head trauma |
| `dc-sz` | Discharge | Seizure |
| `dc-ama` | Discharge | Against medical advice |
| `dc-euth` | Discharge | Euthanasia / aftercare (no PHI) |
| `dc-rdvm` | Discharge | rDVM follow-up |

---

## DDX (Assessment)

### `ddx-master`

Assessment / DDX — {{patient.name}} ({{patient.species}}, {{patient.breed}}, {{patient.sexTerm}})
Date: {{date}}  Clinician: {{usern.name}}

Problem list:
1. [primary]
2. [secondary]
3. [comorbidity]

Localization: [organ / system]. What would flip the plan: [one datum].

Differential (most to least):
1. [ ]
2. [ ]
3. [ ]
4. [ ]
5. [ ]

Ruled in / out tonight:
- [test]: [result] → [keeps / drops]

Do not (night gates):
- No species, no dose.
- No invented mg/kg. △ Plumb / hospital protocol.
- No NSAID or DexSP if azotemic.
- Do not drain a free abdomen without paired fluid:serum Cr and K.

Plan:
- Diagnostics: [ ]
- Treatments given: [name only; dose from order]
- Disposition: [admit / sx / home / euth / AMA]
- Owner conversation: [referral / decompression / risk]

License: this note does not replace a veterinary license.

### `ddx-uo`

UO until proven otherwise — {{patient.name}}
Intact/neutered male cat + straining / no urine / vocalizing.

DDX:
1. Urethral obstruction (plug, stone, spasm, stricture)
2. FLUTD / FIC without obstruction
3. Ureteral obstruction / pyonephrosis (if one kidney big, belly soft)
4. Constipation (do NOT discharge on this without a bladder check)
5. Addisonian-like electrolyte picture (less common in cats)
6. Spinal / LMN bladder

Tonight: bladder size [ ], UOP [mL/kg/hr or not quantified], K [ ], ECG [ ], Cr [ ].
Do not: send home as constipated. No NSAID if azotemic. △ unblock/analgesic doses in Plumb.

### `ddx-aki`

AKI / ureter — {{patient.name}}
Cr [ ]  UOP [ ] mL/kg/hr  Side of renomegaly [R/L/none]  Abdomen [soft / tense]

DDX:
1. Ureteral obstruction / hydro / pyonephrosis (unilateral big kidney + soft belly)
2. Intrinsic AKI (lily, grape/tartaric if dog, EG, pyelo, ischemia, leptospirosis if dog)
3. CKD decompensation
4. Post-renal (UO, uroabdomen) — need fluid:serum Cr/K before a therapeutic tap
5. Addison (dog) mimicking azotemia

Do not: drain a soft non-tense belly. Do not call UOP ~1 mL/kg/hr oliguria. No NSAID. No DexSP. Hold AlOH if not eating. Pain is part of the plan. △ opioid in Plumb.
Owner talk if one kidney is fluid-filled and the other is compromised: referral / decompression / euthanasia, not “watch the belly.”

### `ddx-addison`

Addisonian crisis — {{patient.name}}
Shock + relative bradycardia + hyperK [ ] + hypoNa [ ] + GI.

DDX:
1. Primary hypoadrenocorticism (typical)
2. Atypical Addison (normal electrolytes — still on the list)
3. UO / uroabdomen / AKI (azotemia + hyperK)
4. Whipworm / severe GI loss
5. Sepsis / cardiogenic shock (wrong heart-rate story)

Do not: call it AKI or send home as gastroenteritis. Do not treat the K number alone. Do not give prednisolone/hydrocortisone before ACTH (contaminates assay). DexSP does not. Do not give insulin for hyperK until glucose is known. Do not copy 2013 NaCl recipe; do not jack chronic Na <120 (myelinolysis). Book cortisol mg/dL is a unit trap (µg/dL). △ fluids/steroid/DOCP in Plumb.

### `ddx-dka`

DKA — {{patient.name}}
Glucose [ ]  Ketones [strip/blood/BHB]  pH/HCO3 [ ]  K [ ]  P [ ]

DDX:
1. DKA
2. HHS (very high glucose/osmolality, little ketone)
3. Sepsis / pancreatitis / UTI triggering decompensation
4. Hepatic lipidosis (cat) or other ketosis
5. Addison + stress hyperglycemia (wrong picture)

Do not: insulin first if still a volume wreck or already hypokalemic. Do not default bicarbonate. Do not trust a negative urine strip (misses BHB). Do not copy 2013 40–60 mL/kg/h. Goal is stop ketogenesis, not euglycemia tonight. △ insulin CRI in Plumb.
Trigger hunt: [UTI / panc / steroids / SGLT2 / other]

### `ddx-hhs`

HHS — {{patient.name}}
Glucose [ ]  Osm [ ]  Ketones [absent/trace]  Na [ ]

Not DKA. Do not dump hypotonic fluid into chronic hypernatremia. Fluids first. △ insulin if used.

### `ddx-gdv`

GDV — {{patient.name}}
Large-breed / distention / nonproductive retch / shock.

DDX:
1. GDV
2. Food bloat without volvulus
3. Mesenteric volvulus
4. Splenic torsion
5. Severe pancreatitis / peritonitis

Do not: induce emesis. Do not “watch overnight.” Do not harvest 2013 OG-tube/trocar recipes. Do not invent a lactate cutoff. Do not trocar-and-home without a gastropexy conversation.
Right lateral [reverse C / double bubble]. Avoid VD. Shock type: obstructive + hypovolemic. Post-op VPCs delayed. △ fluids / lidocaine in Plumb.

### `ddx-sepsis`

Sepsis / SIRS — {{patient.name}}
Suspected infection + organ dysfunction / shock. Fever is not required.

DDX:
1. Sepsis / septic shock (name the pocket)
2. Anaphylaxis / distributive look-alike
3. Hypovolemic or cardiogenic shock without infection
4. Addison (dog) / SIRS without a source
5. Pyometra / septic abdomen / pyothorax / uroabdomen / pneumonia / bite / catheter

Do not: invent SIRS 2/4–3/4 or HR/WBC cutoffs. Do not invent a lactate/MAP veto. Do not harvest 2013 shock-dose / hetastarch. Do not lead with high-dose DexSP. Azotemic cat: still no DexSP. Antibiotics do not replace source control.
Shock type: distributive (± hypovolemic ± cardiogenic). Culture if it does not delay the first antimicrobial. △ fluids / antimicrobial in Plumb.

### `ddx-pyo`

Pyometra — {{patient.name}}
{{patient.sexTerm}}. Diestrus / PU-PD / sick / vaginal discharge [Y/N].

DDX:
1. Closed or open pyometra
2. UTI / pyelonephritis
3. Pregnancy / mucometra
4. GI / Addison / DKA look-alikes

Do not: send home as UTI. Stabilize then OHE unless a documented medical-breed plan. △ in Plumb.

### `ddx-fate`

FATE / ATE — {{patient.name}}
Painful, cold, pulseless hind limbs. 5 Ps.

DDX:
1. Arterial thromboembolism (HCM / heart)
2. Acute spinal (T3–L3 vs L4–S3) — pulses usually present
3. Saddle thrombus vs bilateral iliac
4. Severe hypoperfusion / shock without thrombus

Do not: promise thrombolysis. Do not skip analgesia. Echo when stable. Clopidogrel conversation △ Plumb (FAT CAT).

### `ddx-lily`

True lily AKI — {{patient.name}}
Cat + Lilium / Hemerocallis / pollen / vase water.

DDX:
1. Lily toxicosis → feline AKI
2. Other nephrotoxin (EG, NSAID, lily-of-the-valley is NOT this)
3. Ureteral obstruction
4. Peace/calla (oxalate) — only if the plant ID is those genera

Do not: wait for “just GI.” Do not run this protocol for peace/calla or Convallaria. IVF, baseline + serial Cr/UOP. △ in Plumb.

### `ddx-peace`

Peace / calla lily — {{patient.name}}
Spathiphyllum / Zantedeschia. Insoluble oxalate: oral pain, not feline AKI.

Do not run the Easter-lily AKI protocol. Supportive oral / GI care. Confirm plant ID.

### `ddx-grape`

Grape / raisin / tamarind / cream of tartar — {{patient.name}}
Dog. Merck 2024 tartaric-acid family. Ribes currants are not Vitis.

DDX: Vitis/tartaric AKI vs dietary indiscretion vs other nephrotoxin.
Do not: wait for “just GI.” Do not invent a toxic dose. Do not keep the 2013 “unknown principle” as current fact. △ decontam/IVF in Plumb.

### `ddx-apap`

Acetaminophen — {{patient.name}}
{{patient.species}}. Cat/ferret: contraindicated at analgesic intent.

DDX: APAP toxicosis (metHb / liver) vs other hepatotoxin vs anemia.
NAC family = acetaminophen only. Do not blend xylitol or hepatic-failure NAC. Charcoal can bind oral NAC; separate them. △ current Plumb/hospital load.

### `ddx-xylitol`

Xylitol — {{patient.name}}
Dog until proven otherwise. Glucose NOW.

DDX: xylitol (hypoglycemia then liver) vs other sugar-alcohol vs primary liver.
Charcoal does not bind xylitol (Merck). Do not mix xylitol NAC into the APAP family. △ dextrose / NAC in Plumb if used.

### `ddx-eg`

Ethylene glycol — {{patient.name}}
Do not wait for crystals. Fomepizole or ethanol early. Do not defer a known lick to a morning creatinine. △ antidote in Plumb.

### `ddx-perm`

Permethrin on a cat — {{patient.name}}
Often a dog spot-on. Tremors/seizures. Bath the product off.

Do not treat as organophosphate. Atropine is not the plan. Methocarbamol conversation △ Plumb.

### `ddx-choc`

Chocolate / methylxanthine — {{patient.name}}
Product: [ ]  Amount: [ ]  Time: [ ]
Calculate from the actual product. Do not quote a memorized mg/kg as Plumb. △ Plumb/ASPCA.

### `ddx-linear`

Linear / plastic FB — {{patient.name}}
String / floss / yarn / vinyl wrapper. Sheet vs strip [ ]. Wrapper actually missing from the pack [ ].
Check under the tongue.

Do not yank. Do not charcoal plastic. Do not clear on a normal radiograph (often radiolucent). Merck: sawing if linear. Imaging. Endoscopy if gastric; surgery if anchored / obstructed.

### `ddx-heat`

Heatstroke — {{patient.name}}
Tepid water + airflow. Stop cooling when temperature is falling. Hospital stop-number.

Do not use ice-water immersion as the default. Watch GI, kidney, neuro, coagulation.

### `ddx-sz`

Seizure — {{patient.name}}
Cluster / status / isolated. Glucose [ ]  Temp [ ]  Toxin [ ]

DDX: idiopathic epilepsy vs toxin vs hepatic vs electrolyte vs intracranial vs heat vs hypoglycemia. Nursing / postpartum: eclampsia until calcium says otherwise.
Toy puppy / neonate seizure: glucose first. Use `ddx-hypogly`. Do not keppra-and-home.
Do not invent a midazolam/phenobarbital number. △ crash-cart / Plumb.

### `ddx-abd`

Acute abdomen — {{patient.name}}
Pain [ ]  Tense vs soft [ ]  Shock [ ]

DDX: GDV, peritonitis, pancreatitis, obstruction / linear FB, hemoabdomen, uroabdomen, pyometra, obstipation, referred spinal.
Do not drain without fluid:serum Cr/K if uroabdomen is in play. Localize before you tap.

### `ddx-gi`

Vomit / diarrhea — {{patient.name}}
Acute vs chronic. Blood [Y/N]. Toxin / FB / diet [ ].

DDX: dietary / infectious / pancreatitis / FB / Addison / toxin / metabolic / obstruction.
Do not send a diestrus sick female as “GI.” Do not send a straining male cat as “GI.”
Dog + blood in the stool: bloody diarrhea is not a diagnosis. Use `ddx-ahds`. Parvo test if young or unvaccinated even if the stool is not red.

### `ddx-ahds`

AHDS / parvo — {{patient.name}}
Bloody diarrhea is a syndrome, not a diagnosis. PCV/TS [ ]  Parvo SNAP [ ]  Vax [ ]  Age [ ]

DDX:
1. AHDS (old HGE) — hemoconcentration, fluids first
2. Parvovirus (young / unvax / neutropenic; ~25% not bloody)
3. Addison
4. Anticoagulant rodenticide / ulcer
5. FB / intussusception / pancreatitis / sepsis

Do not: send shock home as colitis. Do not skip the parvo test because the stool is brown. Do not shotgun antibiotics onto every AHDS. Do not invent a PCV/WBC cutoff. Do not harvest ampicillin tables. Isolate if parvo. Offer food when vomiting allows. △ Plumb.

### `ddx-eclampsia`

Eclampsia — {{patient.name}}
{{patient.sexTerm}}. Nursing / days post-whelping [ ]  Litter size [ ]  Tremor / tetany / seizure [ ].

DDX:
1. Eclampsia / puerperal tetany (hypocalcemia)
2. Hypoglycemia
3. Toxin / heat / primary epilepsy
4. Hypoparathyroidism (not the default nursing picture)

Do not: wait for the printer on classic tetany. Do not harvest calcium mL/kg. Do not give calcium chloride SQ. Do not load oral calcium during pregnancy (predisposes). Do not ice-water tetany fever as primary heatstroke. Glucose now. Interrupt nursing tonight. △ Plumb.

### `ddx-dystocia`

Dystocia — {{patient.name}}
{{patient.sexTerm}}. Whelping / queening. Green discharge before first baby [Y/N]. Pups out [ ]. Strain without delivery [ ].

DDX:
1. Uterine inertia (primary / secondary) — glucose and calcium on the list
2. Obstructive dystocia (malposition, oversized, narrow pelvis, brachycephalic)
3. Maternal illness / uterine rupture / torsion
4. Eclampsia overlapping labor

Do not: oxytocin into an obstruction. Do not send oxytocin home with the breeder. Do not harvest IU or hour-between-pups tables. Do not yank a stuck fetus. Green/black before baby one is placental separation — come now. C-section if stuck, distressed, or medical fails. △ Plumb.

### `ddx-hypogly`

Toy / neonatal hypoglycemia — {{patient.name}}
{{patient.species}}. Age [weeks]. Toy breed [Y/N]. Glucose [now / not yet]. Eating [Y/N]. Temp [ ].

DDX:
1. Transient toy-breed / neonatal hypoglycemia (missed meals, hepatic immaturity)
2. Sepsis / parvo / endotoxemia
3. Portosystemic shunt / hepatic
4. Parasites / malnutrition / xylitol
5. Insulinoma — older dog, not an 8-week Yorkie

Do not: keppra-first epilepsy. Pour syrup into a collapsed mouth. Harvest 2013 25%/50% dextrose tables. NPO. Send home still not eating. Call this insulinoma in a neonate.
Do next: glucose now, warm, feed if they can swallow, IV/IO dextrose △ Plumb if not. Frequent puppy meals. They hold glucose before discharge.

### `ddx-txrxn`

Transfusion reaction — {{patient.name}}
{{patient.species}}. Product [pRBC / whole blood / FFP]. Typed [DEA 1 / AB]. Crossmatch [ ]. Minutes into bag [ ].

DDX:
1. Acute hemolytic (AHTR) — pigment, PCV that did not rise
2. Febrile non-hemolytic (exclusion after you look)
3. TACO (overload) vs TRALI (uncommon)
4. Allergic / anaphylaxis (cat: often respiratory)
5. Bacterial contamination of the unit

Do not: restart the same unit. Diphenhydramine-first for hemolysis or shock. Harvest 2013 rates or diphen numbers. Universal-donor cat blood. Type A into a type B cat. Dog-to-cat xenotransfusion as default. Invent a PCV trigger. Mix calcium fluids in the line. DexSP if azotemic.
Do next: **stop the bag first.** Save the unit. Recheck PCV/TS, pigment, temp. Type and XM as indicated. TACO: no more volume. Anaphylaxis: epinephrine. △ hospital blood bank.

### `ddx-larpar`

Laryngeal paralysis / GOLPP — {{patient.name}}
{{patient.species}}. Inspiratory stridor / voice change / noisy pant. Breed/age [old large-breed vs toy honk].

DDX:
1. Laryngeal paralysis (idiopathic / GOLPP)
2. Laryngeal mass / foreign body / trauma
3. Tracheal collapse (toy-breed honk — different dog)
4. Aspiration pneumonia sitting on top of the airway
5. Heatstroke / obstruction edema
6. CHF (do NOT default Lasix because they are noisy)

Do not: Lasix + albuterol cocktail. Kennel cough. Ice-water. Wrestle for rads (rads are not diagnostic of the larynx). Harvest 2013 ace/butorphanol/DexSP/propofol/doxapram tables. Throat-exam a crashing dog without a tube ready. Flood with fluids. DexSP if azotemic.
Do next: oxygen, tepid cool, △ sedation. Crash: intubate or tracheostomy. Aspiration on the list once stable. Tie-back is the surgery conversation. GOLPP hindlimb later — tonight is the airway. Cats are uncommon; still name the space.

### `ddx-vest`

Vestibular — {{patient.name}}
Head tilt [L/R]. Nystagmus [horizontal / rotary / vertical]. Mentation [alert / dull]. Horner [Y/N]. Facial [Y/N]. Metro on board [Y/N].

DDX:
1. Peripheral idiopathic (geriatric) — exclusion, usually no Horner
2. Otitis interna / media (Horner + facial = the ear)
3. Metronidazole neurotoxicity — stop the drug
4. Central (MUO, infarct, tumor, FIP, thiamine) if vertical nystagmus / CP / dull
5. Hypothyroid neuropathy / polyp (cat) / ototoxin

Do not: DexSP/mannitol “stroke.” Harvest 2013 meclizine/diazepam tables. Chlorhex/aminoglycoside drops if TM not seen. Send dull + vertical nystagmus home as just old. Force-walk a rolling dog.
Do next: otoscopic exam, both ears. Peripheral vs central before home. Antiemetic △ Plumb. Stop metronidazole if listed.

### `ddx-snake`

Snakebite — {{patient.name}}
{{patient.species}}. Pit viper vs coral [ ]. Swelling mark time [ ]. Coags / echinocytes [ ]. Neuro [ ]. Spreading [Y/N].

DDX:
1. Crotalid (pit viper) envenomation — local swelling, necrosis, coagulopathy
2. Elapid (coral) — little local, neurologic, ventilate
3. Dry bite — do not send a spreading limb home on that word
4. Trauma / cellulitis / abscess / antivenom anaphylaxis

Do not: ice, cut, suck, tourniquet, electric shock. Chase the snake. Harvest appendix 1–5 vials or Merck epi mL. NSAID. DexSP-first. Fasciotomy as default. Vaccine as antivenom. Azotemic: still no DexSP.
Do next: quiet, limit activity. Antivenom is the specific △ hospital stock. Mark swelling. Coral: ventilate. Anaphylaxis: epinephrine first.

### `ddx-he`

HE / ALF — {{patient.name}}
{{patient.species}}. Glucose [ ]. Mentation [ ]. Jaundice [ ]. Ammonia [if drawn — not required]. Biurate crystals [Y/N]. Toxin [sago / xylitol / APAP / mushroom / none]. Swallowing [Y/N].

DDX:
1. Type A — fulminant hepatic failure (toxin, lepto, copper + NSAID, sepsis)
2. Type B — congenital / acquired portosystemic shunt (not the same as FHF)
3. Type C — cirrhosis + acquired shunts
4. Neuroglycopenia / thiamine / electrolyte lookalikes

Do not: benzodiazepines for HE. Pour lactulose into a somnolent mouth. Harvest 2013 20 mL/kg enemas or book NAC 50. Routine FFP for a long PT. DexSP / glucocorticoid. Default starve / l/d. Ammonia-tolerance test tonight. Mix NAC families.
Do next: glucose now. Lactulose if they can swallow △ Plumb. Name the toxin. HE seizure: levetiracetam. Plasma if bleeding.

### `ddx-propto`

Proptosis — {{patient.name}}
{{patient.species}} [brachy Y/N]. Lubricated [Y/N]. Pupil / PLR [ ]. Other eye [ ]. Extraocular muscles [count]. Globe intact [Y/N]. Other trauma [ ].

DDX / plan:
1. Traumatic proptosis — lids behind the equator
2. Replace + temporary tarsorrhaphy if globe intact
3. Enucleate if rupture / ≥3 extraocular muscles / optic-nerve avulsion
4. Concurrent HBC / bite / skull — ABC first

Do not: send a dry globe home. Lobby push without anesthesia. Harvest 2013 3-hour or flunixin tables. DexSP-first. Promise vision. Chlorhex in the eye. Steroid drop on an ulcer.
Do next: lubricate now. Replacement or enucleation tonight. E-collar. Cat: vision grave. △ Plumb.

### `ddx-neonate`

Fading / newborn — {{patient.name}}
Age [hours/days]. Temp [ ]. Glucose [ ]. Nursing [Y/N]. Umbilicus [ ]. Dam: type B [Y/N] mastitis/metritis [ ]. Congenital [cleft / atresia].

DDX:
1. Hypothermia / hypoglycemia / hypoxia (ABC, warm before feed)
2. Sepsis / omphalitis
3. Neonatal isoerythrolysis (type B queen)
4. Congenital defect / fading is not a diagnosis

Do not: swing. Routine doxapram. Atropine for neonatal bradycardia. Tube-feed a cold gut. Adult CPR cart. Harvest 80–100 mL/kg or Merck 0.0002 mg/g. Send home as small of the litter.
Do next: warm, rub, PPV if not vigorous. Glucose now. Look at dam and umbilicus. △ newborn crash-cart / Plumb.

### `ddx-mastitis`

Mastitis / metritis — {{patient.name}}
Postpartum day [ ]. Temp [ ]. Glands [which / gangrene Y/N]. Milk appearance [ ]. Lochia [odor / amount]. Eating [ ]. Neonates [nursing / fading].

DDX:
1. Mastitis (one or many glands) — culture even if milk looks normal
2. Metritis (not diestrus pyometra; SIPS is not systemically sick)
3. Both (hematogenous)
4. Sepsis / peritonitis / eclampsia / inflammatory mammary carcinoma

Do not: send a septic dam home as sore milk. Harvest cephalexin / PGF / oxytocin IU or 1% iodine flush. DexSP. NSAID if septic/azotemic. Wean the whole litter from one sore gland. Cabbage-only shock.
Do next: name the gland or the uterus. Gangrene is surgery tonight. Look at the neonates. Nursling-safe antibiotic △ Plumb.

### `ddx-glaucoma`

Acute glaucoma — {{patient.name}}
IOP OD [ ]  OS [ ]  fluorescein [ ]  lens [in situ / anterior / not seen]  other eye [ ].

DDX:
1. Primary glaucoma
2. Secondary (uveitis / lens luxation / intraocular tumor)
3. Not conjunctivitis until IOP is measured

Do not: send home as conjunctivitis. Atropine. Latanoprost before the lens is seen. Intravitreal gentamicin in a cat. Steroid drop on an ulcer. Harvest 2013 mmHg / mannitol / oral-CAI tables. DexSP if azotemic.
Do next: measure IOP now if globe intact. Fluorescein first. Check the lens before latanoprost. Lower pressure tonight △ Plumb / hospital. Check the other eye.

### `ddx-uveitis`

Anterior uveitis — {{patient.name}}
IOP [usually low / normal / high]  fluorescein [ ]  flare [ ]  miosis [ ]  OU vs OS/OD [ ]. Systemic signs [ ].

DDX:
1. Infectious / immune / neoplastic / traumatic / lens-induced
2. Cat: FeLV / FIV / FIP / toxo / crypto still on the list
3. Secondary glaucoma if IOP is not low
4. Not conjunctivitis until IOP and stain are done

Do not: send home as conjunctivitis. Steroid drop on an unstained cornea. Atropine if IOP is high. DexSP-only in a cat. Harvest 2013 atropine / NSAID tables. DexSP / NSAID if azotemic.
Do next: measure IOP. Fluorescein first. Find the cause. Atropine only on a hypotonic eye △ Plumb.

### `ddx-lenslux`

Lens luxation — {{patient.name}}
Lens [anterior / posterior / sublux / aphakic crescent]. IOP off the lens [ ]. Visual [dazzle / consensual]. Other eye [ ]. Breed [terrier / Shar-Pei / other].

DDX:
1. Primary (terrier / Shar-Pei, ADAMTS17)
2. Secondary (chronic uveitis — cats; hypermature cataract; chronic glaucoma)
3. Anterior luxation is not posterior luxation

Do not: latanoprost / miotics. Measure IOP on top of the lens. Harvest Merck mannitol g/kg. Treat posterior lux as tonight's ICLE. Send home if IOP is high.
Do next: refer tonight. Visual → lens-out conversation. Blind → globe-out. Check the other eye. △ Plumb / hospital.

### `ddx-hyphema`

Hyphema — {{patient.name}}
Hyphema is a sign, not a diagnosis. Stain [ ]  IOP [ ]  BP [ ]  platelets [ ]  petechiae [ ]  trauma [ ].

DDX:
1. Trauma
2. Uveitis / neoplasia / retinal tear
3. Hypertension
4. Coagulopathy / rodenticide / platelets
5. Not “just a red eye”

Do not: send home as red eye. Aspirin / NSAID for the bleed. Harvest pilocarpine / epinephrine / tPA-as-grams. Steroid on an ulcer. DexSP if azotemic.
Do next: fluorescein, IOP, BP, platelets. Quiet + E-collar. Treat the cause. TPA is not the night default. △ Plumb.

### `ddx-corneal`

Corneal laceration / cat claw — {{patient.name}}
Seidel [ ]  iris prolapse [ ]  lens [intact / capsule torn / not seen]  FB [surface / deep / intraocular]. Visual [dazzle / consensual].

DDX:
1. Partial-thickness laceration
2. Full-thickness / leak / iris prolapse
3. Lens capsule rupture (cat claw in a young dog)
4. Melting ulcer / descemetocele

Do not: yank a deep FB in the lobby. Send a leaking globe home. Steroid on a stain-positive cornea. Harvest 7–0 / 9–0 or 2 mm lens-capsule tables.
Do next: stain + Seidel. Look at the lens. E-collar. Offer referral. Lens-capsule rupture can be medical; still offer surgery. Cats: traumatic lens sarcoma conversation.

### `ddx-sards`

Sudden blindness — {{patient.name}}
Menace [ ]  dazzle [ ]  PLR [ ]  fundus [quiet / detached / not seen]  BP [ ]. History: enrofloxacin [ ] ivermectin [ ] PU/PD/PP [ ].

DDX:
1. Opaque media (already gated)
2. Retinal detachment (hypertension, mycosis, lens surgery, Shih Tzu / CEA)
3. SARDS (dog; ERG flat; fundus quiet at first)
4. Optic pathway (ERG normal → neuro)
5. Ivermectin / cat enrofloxacin

Do not: call it SARDS without an ERG. Pred / DexSP a hypertensive cat. Harvest book pred 1.0 for SARD. Skip the drug history.
Do next: name the space. BP now. Fundus or B-scan. Offer ERG / referral. Merck: no effective SARDS treatment reported.

### `ddx-eyelid`

Eyelid laceration — {{patient.name}}
Margin involved [Y/N]. Medial canthus / punctum [ ]. Fluorescein [ ]. Blink [ ]. Other trauma [ ].

DDX:
1. Lid-margin laceration (notch if not aligned)
2. Skin-only lid cut
3. Concurrent corneal / globe injury
4. Medial canthus / canaliculus involvement

Do not: glue-and-home a margin cut. Knot on the cornea. Chlorhex in the eye. Harvest 3–0 to 6–0. Skip the globe.
Do next: repair tonight. Two-layer. Figure-of-eight at the margin. E-collar. Tarsorrhaphy if they cannot blink. △ hospital suture cart.

### `ddx-chemeye`

Chemical / alkali eye — {{patient.name}}
Agent [alkali / acid / bleach / drain cleaner / unknown]. Lavage started [ ]. Minutes flushed [ ]. Lids / fornices / third eyelid swept [ ]. Fluorescein AFTER lavage [ ]. Ingested too [Y/N].

DDX:
1. Alkaline ocular burn (liquefactive; deeper; may take 12 h)
2. Acid ocular burn (coagulative; pain often limits exposure)
3. Retained product under lids / third eyelid
4. Concurrent ingested corrosive (no emesis)

Do not: neutralize (book boric-acid ointment is a trap; Merck: exothermic). Harvest 2 liters. Topical steroid. Send home still burning. Harvest an acetylcysteine table.
Do next: lavage now. Water or 0.9% saline, minimum of 20 minutes. Fluorescein after. E-collar. Pain △ Plumb.

### `ddx-melt`

Melting ulcer / descemetocele — {{patient.name}}
Depth [superficial / stromal / descemetocele / perforated]. Malacia [Y/N]. Seidel [ ]. STT [ ]. Cytology [ ]. Culture [aerobic + fungal]. Cause [KCS / lids / FB / unknown].

DDX:
1. Melting stromal ulcer (proteinase; infected until cytology says otherwise)
2. Descemetocele (fragile globe; surgery tonight)
3. Perforation / iris prolapse
4. Indolent superficial (Boxer) — not tonight’s melt; do not grid a melt or a cat

Do not: send a melting eye home. Steroid a melt. Grid a melt. Harvest serum q-hours / acetylcysteine. BNP in a cat. Systemic enro in a cat.
Do next: cytology and culture. Serum △ hospital. E-collar. Refer tonight if melting, deep, or Descemet is showing. △ Plumb.

### `ddx-anes`

Anesthesia — {{patient.name}}
ASA [framework only]. Dedicated anesthetist [Y]. ETCO2 confirms tube [ ]. Pop-off [open]. Circuit [RC / NRC]. ACE-I held [ ]. Insulin [not full if fasted]. Recovery plan [ ].

Do not: treat recovery as “done.” Oxygen-flush a non-rebreathing. Closed pop-off. Harvest AAHA mg/kg figures or MAP/ETCO2 bands. Grain-free echo as gospel. NSAID if azotemic.
Do next: recovery is still anesthesia. Hands-on + ETCO2 / SpO2 / BP / temp. Name the hypotension before a bolus. Disconnect before you turn. △ Plumb / hospital.

### `ddx-indolent`

Indolent / Boxer / SCCED — {{patient.name}}
Depth [superficial / stromal / melt]. Epithelial lip [Y/N]. STT [ ]. Lids / FB / cilia [ ]. Species [dog / cat].

DDX:
1. Indolent / SCCED (loose lip; Boxer over-represented)
2. Melting / deep stromal (other list — do not grid)
3. KCS / lid / ectopic cilia as the reason it will not heal
4. Cat: herpes / sequestrum — do not grid a cat

Do not: grid a cat. Treat a melt as a Boxer ulcer. Steroid on a stain-positive cornea. Antibiotic drops alone.
Do next: dogs — dry CTA then diamond burr or grid △ hospital. E-collar. Soft CL △ hospital.

### `ddx-seq`

Corneal sequestrum — {{patient.name}}
Color [brown / black]. Depth [hidden / superficial / deep]. Pain [ ]. Prior grid [Y/N]. Brachy / herpes [ ].

DDX:
1. Feline corneal sequestrum (necrotic stroma; unique to the cat)
2. Pigment / FB / melanoma (if not a plaque)
3. Melting ulcer underneath (other list)

Do not: pick or peel it. Grid a cat. Send home as “it will slough.” Harvest a keratectomy table.
Do next: E-collar. Keratectomy of the whole plaque. Graft if deep. Depth may be hidden. △ Plumb.

### `ddx-fhv`

FHV / dendritic ulcer — {{patient.name}}
Dendritic / geographic [ ]. URI / sneezing [ ]. Stain [fluorescein / rose bengal]. STT / lids / FB [ ]. Depth [superficial / melt / descemetocele].

DDX:
1. Feline herpes keratitis (dendritic confirms; geographic = coalesced dendrites)
2. Mechanical ulcer (lids / STT / FB) — still look
3. Melting / descemetocele (other list — not “just herpes”)
4. Sequestrum if a brown/black plaque is already there

Do not: steroid a stain-positive / FHV ulcer. Grid a cat. Send a melting eye home as just herpes. Harvest an antiviral or l-lysine table. Require PCR tonight.
Do next: E-collar. Antiviral △ Plumb / hospital. Lids / STT / FB. If melting or Descemet showing, refer tonight.

### `ddx-fek`

Eosinophilic keratitis — {{patient.name}}
Color [pink / white]. Limbal [Y/N]. Stain [ ]. Cytology [eos / not yet]. URI / dendrites [ ]. Lip lesion [Y/N].

DDX:
1. Feline eosinophilic keratitis (cytology confirms)
2. FHV ulcer / stromal keratitis (stain first — no steroid if open)
3. Sequestrum if brown/black
4. Lip rodent ulcer is the skin complex, not this cornea

Do not: steroid a stain-positive cornea. Grid a cat. Valacyclovir. Megestrol as the night default. Harvest CSA / dex percents. Send home as conjunctivitis.
Do next: fluorescein. Cytology of the plaque. FHV on the list. Immunomodulation △ ophtho / hospital after the stain. E-collar.

### `ddx-kcs`

KCS / dry eye — {{patient.name}}
STT [before drops / spoiled]. Stain [ ]. Discharge [mucopurulent / mucoid]. Neurogenic [dry nostril Y/N]. Sulfa [Y/N]. Cherry-eye history [ ].

DDX:
1. Quantitative KCS (aqueous deficiency; STT before drops)
2. Qualitative dry eye (STT may be normal)
3. Ulcer / melting on a dry eye (other list — no steroid)
4. Cat: FHV scarring

Do not: send home as conjunctivitis. Steroid combo on an ulcer. Atropine. Skin tacrolimus in the eye. Harvest CSA / STT ≥ 2 mm. Excise a cherry-eye gland.
Do next: fluorescein. Artificial tears. Lacrimogenic △ Plumb. If melting, refer tonight.

### `ddx-cherry`

Cherry eye — {{patient.name}}
Side [L / R / both]. Exposed / dry [ ]. Stain [ ]. STT [ ]. Other eye [ ].

DDX:
1. Prolapsed nictitans gland (cherry eye — a tear gland)
2. Scrolled nictitans cartilage / mass (not the default in a young brachy)
3. Horner / Haw's (whole third eyelid, no gland mass)

Do not: excise it. Cut it off in the lobby. Harvest a pocket recipe or later-KCS percents. Send a dry gland home as it will go back.
Do next: lubricate. Stain. STT. Replacement / pocket conversation. Look at the other eye.

### `ddx-dacryo`

Dacryocystitis / NLD — {{patient.name}}
Medial canthus [swell / fistula]. Jones [ ]. Flush [ ]. Tooth / carnassial [ ]. Culture [ ].

DDX:
1. Dacryocystitis / nasolacrimal obstruction (debris / FB / mass)
2. Carnassial tooth-root abscess (lookalike)
3. Refractory conjunctivitis that is actually overflow

Do not: send home as conjunctivitis. Skip the tooth. Harvest 2–0 nylon or a rabbit flush calendar. Flush a melting globe.
Do next: stain. Jones test. Flush △ hospital. Culture reflux. Image if flush fails.

### `ddx-orbit`

Orbital cellulitis — {{patient.name}}
Pain opening mouth [ ]. Exophthalmos [uni / bi]. Last molar swell [ ]. Tooth roots [ ]. Stain / blink [ ].

DDX:
1. Orbital cellulitis / retrobulbar abscess (painful mouth)
2. Tooth-root / grass awn / zygomatic sialadenitis
3. Hemorrhage or neoplasia if the mouth is painless
4. Proptosis if the lids are behind the globe (other list)

Do not: send home as conjunctivitis. Call it proptosis. Drain in the lobby without a protocol. Harvest a 4–8 week antibiotic table.
Do next: lubricate. Systemic antimicrobial △ Plumb. Drain behind the last molar if swollen △ hospital. Image if it relapses.

### `ddx-mmm`

Masticatory myositis — {{patient.name}}
Jaw open [mm / cannot]. Muscles [swollen / atrophied]. Limbs [normal]. 2M drawn before steroid [Y/N]. Serum frozen [Y/N]. Exophthalmos [ ].

DDX:
1. Masticatory myositis (type 2M; limbs spared)
2. Orbital cellulitis if one globe + last-molar swell (other list)
3. Tetanus if risus / sawhorse / generalized spasm
4. Polymyositis if the limbs are involved (2M negative)
5. Trigeminal neuritis if cannot close / dropped jaw (other list)

Do not: pry the jaw open. Steroid before the titer. Send home as picky. Harvest the printed steroid mg/kg. Harvest 1:100 / 1:500. Follow the titer for response.
Do next: serum for 2M ELISA before immunosuppression. Freeze if you treat tonight. Soft gruel or feeding tube. Immunosuppression △ Plumb.

### `ddx-tetanus`

Tetanus — {{patient.name}}
Wound [found / healed / not found]. Risus / sawhorse / third-eyelid spasm [ ]. Jaw [trismus / opens]. Limbs [stiff / normal]. Noise trigger [ ].

DDX:
1. Tetanus (C. tetani / tetanospasmin; consciousness spared)
2. Masticatory myositis if isolated jaw + temporalis + limbs normal (other list)
3. Strychnine if minutes after a bait (other conversation)
4. Distemper myoclonus if young / unvaccinated

Do not: pry the jaw open. Send home as just lockjaw. Harvest antitoxin IU or metro mg. DexSP as the plan.
Do next: quiet / dark. Search and debride the wound △ hospital. Antitoxin / metro / sedation △ Plumb. Soft food or airway.

### `ddx-tick`

Tick paralysis — {{patient.name}}
Coat search [done / repeat]. Tick or crater [found / not found]. Site [ears / toes / mouth / anus / other]. Limbs [ascend / tetra]. Chest [ ].

DDX:
1. Tick paralysis (flaccid ascending LMN; consciousness spared)
2. Botulism if carrion / spoiled food
3. Acute polyradiculoneuritis / fulminant MG
4. Coral / elapid if little local swell + neuro (other list)
5. Tetanus only if risus / sawhorse (other list)

Do not: treat flaccid as tetanus. Send home as just tired. Harvest TAS mL/kg (not commercial in the US).
Do next: search the whole coat again. Remove every tick. Respiratory watch. Acaricide △ hospital.

### `ddx-botul`

Botulism — {{patient.name}}
Carrion / spoiled food [ ]. Swallow / chew [ ]. Limbs [flaccid / tetra]. Chest [ ].

DDX:
1. Botulism (preformed toxin; ACh block)
2. Tick paralysis until the coat is searched
3. Acute polyradiculoneuritis / fulminant MG
4. Coral / elapid if the geography fits

Do not: harvest type A–E / 10 000-unit tables. Treat flaccid as tetanus. Aminoglycoside as the night antibiotic.
Do next: search the coat anyway. Respiratory watch. Antitoxin △ Plumb if toxin may still be circulating.

### `ddx-apn`

Acute polyradiculoneuritis — {{patient.name}}
Coat search [clear / tick found]. Raccoon [ ]. Raw chicken [ ]. Vaccine [1–2 wk / no]. Tail wag [ ]. Bladder [ ]. Chest [ ].

DDX:
1. APN / Coonhound (ventral roots; steroids are not helpful)
2. Tick paralysis until the coat is searched
3. Botulism if carrion / spoiled food
4. Fulminant MG if megaesophagus
5. Puppy bunny-hop rigidity = protozoal PRN (other conversation)

Do not: DexSP / pred as the plan. Send home as just tired. Harvest Tensilon mg. Skip the coat search.
Do next: respiratory watch. Supportive. Weeks to months. Physical therapy conversation.

### `ddx-mg`

Myasthenia gravis — {{patient.name}}
Form [focal / generalized / fulminant]. Megaesophagus [ ]. Exercise-rest [ ]. AChR drawn [ ]. Aspiration [ ].

DDX:
1. Fulminant MG if acute flaccid + megaesophagus
2. Generalized MG if rest-improves
3. Focal MG if face / pharynx / esophagus only
4. Tick / botulism / APN until those are off
5. Congenital if a young terrier (other conversation)

Do not: harvest Tensilon / pyridostigmine mg. Send regurg home as just GI. DexSP-first before the titer.
Do next: AChR antibody. Edrophonium △ Plumb if generalized. Upright feeding. Respiratory watch.

### `ddx-trigem`

Trigeminal neuritis — {{patient.name}}
Jaw [cannot close / dropped]. Eat / drink [ ]. Horner / facial / sensation [ ]. Trauma / TMJ [ ]. Vaccine / endemic [ ].

DDX:
1. Idiopathic trigeminal neuropathy (cannot close; recover 3–4 weeks)
2. Masticatory myositis if cannot open + temporalis (other list)
3. TMJ luxation / jaw fracture if trauma
4. Rabies if unvaccinated / endemic / other neuro
5. Lymphoma / protozoa if a cat or they do not recover

Do not: pry the jaw. Send home as picky. Harvest a steroid table. Call it MMM.
Do next: fluids and nutrition. Soft food or feeding tube. Lubricate if they cannot blink.

### `ddx-2m`

2M antibody ELISA — {{patient.name}}
Serum drawn before steroid [Y/N]. Tube [serum / whole blood]. Frozen [Y/N]. Already on steroid [ ]. Titer pending [ ]. Atrophy / fibrosis [ ].

DDX:
1. MMM if cannot open + 2M positive (confirms)
2. Still MMM if negative after steroids or fibrotic end-stage → temporalis biopsy (not frontalis)
3. Polymyositis if limbs involved (2M negative)
4. Trigeminal neuritis if cannot close (other list)

Do not: harvest 1:100 / 1:500. Follow the titer for response. Call a post-steroid negative a rule-out. Biopsy the frontalis. Send home pending as picky.
Do next: serum, not whole blood. Freeze if you treat tonight. Watch jaw motion, not the number. Immunosuppression △ Plumb after the draw.

### `ddx-face`

Facial paralysis — {{patient.name}}
Blink / palpebral [absent / weak / present]. Sensation [intact / reduced]. Horner [Y/N]. Head tilt [Y/N]. STT [ ]. Stain [ ]. Ear / TM [seen / not seen]. Dry nostril [Y/N].

DDX:
1. Idiopathic CN VII (exclusion; common in dogs, uncommon in cats)
2. Otitis media / interna if Horner ± tilt (other list)
3. Neurogenic KCS / dry nostril if the lesion is proximal
4. Hypothyroid neuropathy in the dog (not a T4 cutoff tonight)
5. Brainstem if other CN / mentation / ipsilateral limbs
6. Trauma / TECA / middle-ear mass / cat polyp

Do not: send home as conjunctivitis or just a droopy face. Call Horner this disease (Horner can blink). Harvest a steroid table. Skip the ear.
Do next: lubricate now. STT. Stain. Look in both ears. Artificial tears. Watch the cornea.

### `ddx-polyp`

Nasopharyngeal / aural polyp — {{patient.name}}
Age [ ]. Stertor [Y/N]. Soft palate retracted [Y/N]. Ear L / R [seen / not]. TM [intact / not seen]. Horner [Y/N]. Facial [Y/N]. Tilt [Y/N]. Imaging [none / bulla rads / CT].

DDX:
1. Inflammatory polyp (benign stalk from bulla / tube / pharynx; young cat)
2. Otitis media / interna if Horner ± facial ± tilt (other list)
3. Nasopharyngeal mass / foreign body / severe URI if only stertor
4. Cholesteatoma is the dog destructive cyst — rare in cats

Do not: send home as just URI or just a cold. Treat as otitis externa only. Call it cancer tonight. Harvest a traction-versus-VBO steroid table. Skip the palate.
Do next: both ears. Retract the soft palate. Traction if you can grab it; stalk left can grow back. VBO conversation if the canal is stenotic or the bulla is the home. Culture the bulla △ Plumb.

### `ddx-horner`

Horner — {{patient.name}}
Blink [present / absent]. Miosis [Y/N]. Ptosis [Y/N]. Third eyelid [ ]. Stain [ ]. Ear / TM [seen / not]. Facial [Y/N]. Tilt [Y/N]. Thoracic limb / cutaneous trunci [normal / flaccid / lost].

DDX:
1. Isolated Horner (sympathetic; they can blink) — still look in the ear
2. Otitis media / interna if facial ± tilt (other list)
3. T1–T2 / brachial plexus if the ipsilateral thoracic limb is dead
4. C1–C5 / C6–T2 myelopathy if the matching limbs are weak
5. Uveitis / ulcer / drugs if you have not stained (not Horner yet)

Do not: send home as conjunctivitis or just a small pupil. Call this CN VII (they blink). Call the small pupil CN III. Harvest a 1st/2nd/3rd-order or phenylephrine-minute table. Skip the ear because the face is normal.
Do next: stain. Both ears. Feel the limb and cutaneous trunci. Cat: polyp stays on the list.

### `ddx-aniso`

Anisocoria / big pupil — {{patient.name}}
Which pupil is wrong [big / small / not sure]. Vision [yes / no]. PLR big [Y/N]. PLR small [Y/N]. Stain [ ]. STT [ ]. IOP [ ]. Iris margin [scalloped / holes / normal]. Gut / bladder / dry eye [ ].

DDX:
1. Iris atrophy if old dog, scalloped pupil, vision stays
2. Atropine / parasympatholytic drop if the history fits
3. CN III / brainstem if other CN, mentation, or limbs go with it
4. Dysautonomia if bilateral mydriasis plus gut / bladder / third eyelid (other list)
5. Retina / optic nerve if big + blind + no PLR
6. Glaucoma if red, painful, cloudy — measure IOP (other list)

Do not: call the big pupil Horner. Call old-dog iris atrophy a CN III emergency. Harvest a dilute pilocarpine table. Send home as conjunctivitis or just a funny pupil. Dilate a high-IOP eye.
Do next: name which pupil is wrong. Stain. STT before drops. IOP if red / painful / cloudy.

### `ddx-optic`

Dilated fixed / optic neuritis — {{patient.name}}
Vision [none / reduced]. PLR [absent / present]. Disc [swollen / normal / not seen]. BP [ ]. Fundus / B-scan [ ]. ERG offered [Y/N]. Enrofloxacin / ivermectin [ ].

DDX:
1. Retina (RD / toxin / SARDS) if fundus or flat ERG says so — other list
2. Optic neuritis (disc swollen or retrobulbar-normal) — meningoencephalitis common
3. Chiasm / tract if both eyes and the pathway fits
4. Not cortex (those pupils are normal)
5. Not papilledema alone (usually still sees, still has PLR)

Do not: harvest book pred 1.0. DexSP a hypertensive or azotemic patient as the blindness plan. Call a normal disc “not optic nerve.” Call it SARDS without an ERG. Send home as just a funny pupil.
Do next: BP now. Fundus or B-scan. Offer ERG / referral. MRI / CSF if the nerve is the space.

### `ddx-cortex`

Cortical / post-ictal blindness — {{patient.name}}
Pupils [normal / dilated]. PLR [present / absent]. Just seized [Y/N]. Circle [toward L / toward R / none]. Glucose [ ]. Menace [ ].

DDX:
1. Post-ictal cortical blindness if they just seized (watch; do not invent hours)
2. Forebrain / radiation / occipital if it persists (other list)
3. Not SARDS / optic neuritis if pupils and PLR are normal
4. Unilateral forebrain if contralateral field + circle toward the lesion
5. Ivermectin can still be central (other list)

Do not: call it SARDS. Call it optic neuritis when the pupils are normal. DexSP this as a stroke. Harvest a benzo / PB table. Invent a post-ictal hour clock. Send a just-seized blind dog home as SARDS.
Do next: glucose now. Watch if post-ictal. Persistent → fundus. Dilated and fixed is the other list.

### `ddx-htn`

Systemic hypertension — {{patient.name}}
BP [ ] (calm / bouncing). TOD [eye / kidney / CNS / heart / none]. Fundus [RD / hemorrhage / tortuosity / normal / not seen]. Cause [CKD / hyperT / Cushing / DM / pheo / unknown]. Species [cat / dog].

DDX:
1. Secondary hypertension (default) — dog kidney first; cat kidney or hyperT
2. Hypertensive retinopathy / RD if sudden blind or hyphema (not SARDS)
3. Not pulmonary HTN (heartworm / PTE / left-heart — other list)
4. Not the TBI Cushing reflex (hypertension + bradycardia = late herniation)
5. Essential / primary is extremely rare — do not call it the default

Do not: harvest amlodipine or sildenafil numbers. Lasix systemic hypertension. DexSP the blind hypertensive eye. Treat one bouncing cuff with no TOD as gospel. Screen a healthy pet because humans do. Invent a dog first-line cookbook.
Do next: BP now if the disease causes hypertension or the eye/brain looks like TOD. Single high cuff + TOD is enough to treat. Cat: amlodipine / telmisartan conversation (ACEI / atenolol / Lasix generally do not drop feline systemic pressure). Dog: name the pages, △ Plumb / hospital.

### `ddx-phtn`

Pulmonary hypertension — {{patient.name}}
Syncope / collapse after exercise [Y/N]. Ascites / jugulars [Y/N]. Echo [TR / PR jet / not yet]. Cause [HW / PTE / lung / left-heart / shunt / unknown]. HW Ag [ ]. SpO2 [ ].

DDX:
1. Secondary PH (default) — heartworm, PTE, lung / hypoxemia, left-heart
2. Increased flow (VSD / PDA) or reverse PDA if polycythemia fits
3. Not systemic HTN / not amlodipine
4. Not a seizure if it is exertional syncope
5. Primary PH is rare except in people

Do not: harvest sildenafil or tadalafil numbers. Invent a TR-velocity cutoff. Lasix this as the PA-pressure drug. Dump an adulticide table tonight. Call syncope a seizure. Start amlodipine for this list.
Do next: oxygen if hypoxic. Echo, not a PA catheter. Name the cause. Sildenafil is the Merck dog conversation when they have signs (syncope / RHF) — △ Plumb. Pimobendan if left-heart PH. Treat the cause.

### `ddx-caval`

Caval syndrome — {{patient.name}}
Pigmenturia / hemoglobinuria [Y/N]. Anemia [ ]. Pulses / CRT [ ]. Echo equal-sign worms in RA / TV [Y/N / not yet]. HW Ag [ ]. Species [dog / cat].

DDX:
1. Caval syndrome (worms retrograde into RA / cava) if dark urine + forward/backward failure
2. Heartworm PH / R-CHF without intracardiac worms (other list)
3. Not IMHA (this hemolysis is mechanical)
4. Not a UTI (pigmenturia is hemoglobin)
5. Cat: HARD / one-worm death — not a dog caval script; no melarsomine

Do not: dump a melarsomine or doxycycline table tonight. Yank and lacerate the worms. Copy a preventative as mg/kg. Send hemoglobinuria home as a UTI. Harvest sildenafil numbers here.
Do next: echo now. Right-jugular extraction conversation if worms sit on the TV / RA. Stabilize. AHS later. Cat: no melarsomine.

### `ddx-hard`

Feline HARD / cat heartworm — {{patient.name}}
Cough / wheeze / vomit / crash [ ]. Indoor [Y/N]. HW Ag [ ]  HW Ab [ ]. Echo worms [Y/N / not seen]. Space [bronchial / pleural / CHF / upper].

DDX:
1. HARD (immature worms arriving, asthma-like) — not just asthma
2. Adult-worm death shock / PTE if they crash
3. Ordinary asthma / bronchitis if HW tests and echo stay quiet — still not a rule-out tonight
4. Not a dog caval / 3-dose melarsomine script
5. Pleural / CHF still named first if the chest is quiet (other list)

Do not: give melarsomine. Call it just asthma. Treat a negative Ag or Ab as a rule-out. Skip preventative because the cat is indoor. Harvest doxy 10 or a water-chase. Stack Lasix + albuterol + DexSP.
Do next: oxygen, name the space. Ag and Ab (both can lie). Echo if they crash. Preventative. Supportive / doxy △ Plumb. Extract only if echo sees RA / RV / cava worms.

### `ddx-pte`

Pulmonary thromboembolism — {{patient.name}}
Risk [IMHA / PLN / PLE / Cushing / HW / pancreatitis / neoplasia / CM / surgery / steroids / none]. Rads [normal / too quiet / infiltrate]. SpO2 / blood gas [ ]. Echo [PH / RV strain / normal / not yet]. Legs warm and pulsed [Y/N].

DDX:
1. PTE if risk disease + sudden dyspnea + rads/echo too quiet
2. CHF / pleural / airway / HARD — name the space first
3. Heartworm PTE if weeks after adulticide or worm death
4. Not FATE (cold pulseless legs)
5. Not a normal-rads rule-out

Do not: Lasix this as CHF. Promise tPA. Harvest heparin / rivaroxaban numbers. Use warfarin. DexSP the dyspnea (steroids are a risk). Send unexplained hypoxemia home as anxiety.
Do next: oxygen. Name the shock. Find the cause. Antithrombotic △ Plumb / CURATIVE / hospital.

### `ddx-pln`

PLN / nephrotic — {{patient.name}}
Dipstick protein [ ]. Sediment [quiet / blood / pus / bacteria]. UPC [ ]. Albumin [ ]. Cholesterol [ ]. Edema / ascites [ ]. BP [ ]. Azotemia [ ]. Trigger hunt [infection / inflammation / cancer / not yet].

DDX:
1. Protein-losing nephropathy if persistent renal proteinuria (quiet sediment)
2. Nephrotic tetrad if protein + low albumin + high cholesterol + third-space fluid
3. Not “just liver” and not “just CHF edema” until the urine is seen
4. Postrenal protein if the sediment is dirty — other list
5. Medullary amyloid (Shar-Pei / some Abyssinians) can be non-proteinuric CKD

Do not: Lasix the edema as CHF. DexSP as the shotgun. Harvest clopidogrel / ACEI / telmisartan numbers. Biopsy untreated hypertension or a coagulopathy. Treat UPC > 2 as proof.
Do next: UA + sediment. UPC when quiet. BP now. Look for a trigger. Antithrombotic conversation △ Plumb (AT lost with albumin). If they cannot breathe, packet 176.

### `ddx-ple`

PLE / gut hypoalbuminemia — {{patient.name}}
Albumin [ ]. Cholesterol [low / high / pending]. Diarrhea / weight loss [ ]. Urine protein [quiet / dirty / pending]. Liver function [ ]. Cortisol [ ]. TLI [ ]. Cobalamin [ ].

DDX:
1. Protein-losing enteropathy if low albumin + low cholesterol or gut signs
2. Lymphangiectasia / CIE / lymphoma (cat: ileum)
3. Not PLN if cholesterol is high and the urine is spilling protein — other list
4. Not “just liver” until a function test
5. Addison / EPI / parasites still on the list

Do not: Lasix the ascites as CHF. Skip the urine. Run a weeks-long diet trial if they are crashing. Harvest cobalamin or fenbendazole numbers. Call GI-quiet PLE “not GI.”
Do next: split liver / kidney / gut. Low-fat conversation. Fecal / fenbendazole. TLI. If crashing, work up tonight.

### `ddx-gbm`

Mucocele / EHBO — {{patient.name}}
Bilirubin [ ]. GB ultrasound [immobile / kiwi / rupture / halo / not yet]. Cranial belly [ ]. Coags [ ]. Species [dog / cat].

DDX:
1. Gallbladder mucocele if immobile / mature GB contents (not halo)
2. Extrahepatic biliary obstruction (stone / pancreatitis / mass / mucocele)
3. Bile peritonitis if the tree or GB has ruptured
4. Cat: cholecystitis / triaditis / EHBO — classic mucocele is uncommon
5. Not anaphylaxis halo and not HE until those lists are named

Do not: send a sick jaundiced kiwi home on ursodiol. Cholecystocentesis if mucocele is suspected. Cholecystotomy-only as default. Harvest ursodiol / SAMe / vitamin K numbers. Percutaneous GB tap as the pancreatitis-EHBO default.
Do next: surgeon if inflamed / obstructed / ruptured. Tap near the biliary tree only to see bile. Vitamin K conversation if chronically jaundiced △ Plumb.

### `ddx-cchs`

Feline CCHS / triaditis — {{patient.name}}
Fever [ ]. Bilirubin [ ]. Left shift [ ]. US [normal / thick ducts / EHBO / not yet]. Food offered [ ]. Bile cytology [ ].

DDX:
1. Neutrophilic / suppurative cholangitis if acute febrile yellow cat
2. Triaditis if pancreas and gut sit with the liver
3. Concurrent hepatic lipidosis — do not starve
4. Lymphocytic / destructive CCHS — biopsy conversation, not tonight’s pred
5. Not the dog kiwi / mucocele script; EHBO still the other list

Do not: DexSP / pred as the night plan. Harvest pred / chlorambucil / NAC 140. NPO 12 hours. Send home as just hepatitis. Lobby CHOP.
Do next: antimicrobials covering anaerobes + enteric gram-negatives △ Plumb. Feed. Culture bile if you sample. Look at pancreas and gut.

### `ddx-hl`

Feline hepatic lipidosis — {{patient.name}}
Days not eating [ ]. Weight loss [ ]. ALP / GGT [ ]. K / Phos [ ]. Neck ventroflexion [ ]. Why they stopped [ ].

DDX:
1. Hepatic lipidosis if an overconditioned cat stopped eating
2. Underlying disease (> 90%) — look before calling idiopathic
3. CCHS / pancreatitis if GGT fold exceeds ALP or they are febrile
4. Neck drop = K / phosphorus / thiamine, not default HE
5. Not a reason for ursodiol or a dextrose bag

Do not: hang dextrose. Ursodiol. Starve / NPO 12 hours. Appetite-stimulant rescue. Harvest RER / tube / NAC 140. DexSP (can start HL). Cysto or aspirate before vitamin K.
Do next: lean-weight 0.9% NaCl. K / phos / thiamine, then food. Find why they stopped. Aspirate after vitamin K.

### `ddx-lepto`

Leptospirosis — {{patient.name}}
AKI [ ]. Bilirubin [ ]. Platelets [ ]. Glucosuria with normal glucose [ ]. Vaccine [4-serovar / 2-serovar / none]. PCR / MAT [ ].

DDX:
1. Leptospirosis if dog AKI ± jaundice ± mild thrombocytopenia
2. Glucosuria with normal blood glucose supports the kidney tubule
3. Not IMHA if the anemia is not the story
4. Pulmonary hemorrhage if they cough — not default CHF
5. Cat: possible, usually milder; they can still shed

Do not: send home as just GI. Isolation-ward as the plan (barrier, not isolation). Skip doxy after penicillin. Treat one MAT as the serovar. Harvest doxy 5. DexSP / NSAID if azotemic.
Do next: barrier. Start treatment tonight. Acute + convalescent MAT and PCR. Owner zoonosis talk.

### `ddx-ehr`

Ehrlichia / Anaplasma / RMSF — {{patient.name}}
Fever [ ]. Platelets [ ]. 4Dx [ ]. Morulae [none / neutrophil / platelet / monocyte]. Neuro / petechiae [ ]. Tick [ ].

DDX:
1. Ehrlichia / Anaplasma if fever + thrombocytopenia ± tick
2. RMSF if vasculitis / neuro / edema — treat before the titer
3. Neutrophil morulae = Anaplasma or E. ewingii (smear cannot split)
4. Not lepto unless kidney + jaundice sit with it
5. Not IMHA if the anemia is not the story

Do not: treat a well 4Dx as active infection. Wait for serology if RMSF is the picture. Harvest doxy 5 / 10 / 28 days. Chloramphenicol. DexSP / NSAID if azotemic.
Do next: smear. Start the doxy conversation △ Plumb. PCR if you need the species.

### `ddx-lyme`

Lyme / borreliosis — {{patient.name}}
C6 / SNAP [ ]. Lameness [shifting / none]. Fever [ ]. Urine protein [ ]. Albumin [ ]. Azotemia [ ]. Platelets [ ]. Tick geography [Northeast / other].

DDX:
1. Lyme arthritis if shifting lameness + fever in an endemic dog
2. Putative Lyme nephropathy if proteinuric / azotemic — causal link not proven
3. Still 177 if the urine is spilling protein
4. Not lepto unless kidney + jaundice sit with it
5. Low platelets stay the rickettsial list

Do not: treat a well Lyme+ as active infection. Send nephritis home as just doxy. Harvest doxy 10 / amoxicillin 20 / mycophenolate 5–10. Whole-cell ELISA / IFA / Western blot. DexSP / NSAID if azotemic.
Do next: name the room (joint vs kidney). UA + UPC. Tick preventative. △ Plumb.

### `ddx-ivdd`

Senior gait / IVDD — {{patient.name}}
Gait [short stride / knuckling / non-ambulatory]. Ataxia [ ]. Deep pain [bark-head-turn / withdrawal only / none]. Neck or back pain [ ]. Voice / stridor [ ]. Head tilt [ ]. Kidneys [ ].

DDX:
1. IVDD if acute pain ± ataxia / paraparesis (chondrodystrophoid young-hard; large-breed slower)
2. Pain / OA if short stride and no ataxia — old age is not a diagnosis
3. Degenerative myelopathy if older, nonpainful, proprioceptive early
4. Voice / stridor is still lar par (other list)
5. Head tilt is still vestibular (other list)

Do not: send knuckling home as arthritis. NSAID a walking disc without cage rest. Harvest pred 0.5 or recovery percents. Call radiographs definitive. DexSP / NSAID if azotemic. Mistake withdrawal for deep pain.
Do next: name lameness versus ataxia. Lost deep pain → surgeon tonight. Cage rest if they stay. △ Plumb.

### `ddx-babe`

Babesia — {{patient.name}}
Smear [piroplasm / none / not yet]. Size [large / small / unknown]. PCR [ ]. Fever [ ]. PCV / TS [ ]. Hemoglobinuria [ ]. Tick / fight / transfusion [ ]. Spleen [ ].

DDX:
1. Babesiosis if intraerythrocytic piroplasms or PCR in a febrile hemolytic dog
2. Large (*B. vogeli*) vs small (*B. gibsoni*) — the drug family changes
3. Not primary IMHA until the smear is seen
4. Not allium / zinc (oxidative, other list)
5. Not lepto unless kidney + jaundice sit without hemolysis

Do not: pred a piroplasm as primary IMHA. Give imidocarb IV. Harvest imidocarb 6.6 / atovaquone 13.3. Treat gibsoni as an ordinary-babesiacide cure. Invent a PCV transfusion cutoff.
Do next: smear tonight. PCR if species unknown. Support / type-specific blood △ Plumb. Tick preventative.

### `ddx-cytx`

Cytauxzoon — {{patient.name}}
Fever [ ]. Jaundice [ ]. Smear [piroplasm / schizont / none]. FNA LN / spleen / liver [ ]. PCR [ ]. Travel / woods / lone-star [ ]. Dyspnea [ ]. Kidneys / hydration [ ].

DDX:
1. Cytauxzoonosis if a sick outdoor or traveled cat, high fever, yellow, crash
2. Schizonts occlude vessels — FNA / feathered edge before late RBC piroplasms
3. Not primary IMHA
4. Not canine babesia / imidocarb
5. Not default lipidosis or neutrophilic cholangitis until those lists are named

Do not: pred as IMHA. Imidocarb as the night plan. Harvest atovaquone 15 / azithromycin 10 / heparin 100–200. Wait for RBC piroplasms. NSAID if dry or azotemic. Call schizonts platelet clumps.
Do next: smear + FNA tonight. Start the atovaquone + azithromycin conversation △ Plumb. Quiet cage. Survivors are not blood donors.

### `ddx-fia`

Hemoplasma / FIA — {{patient.name}}
PCV / regen [ ]. Smear [on the red cell / none / aged EDTA]. PCR [ ]. FeLV / FIV [ ]. Spleen [present / gone]. Fight / fleas / transfusion [ ].

DDX:
1. *M. haemofelis* if a cat crashes with regenerative hemolysis (can be immunocompetent)
2. *Candidatus* haemominutum is common — not the crash in a healthy cat
3. Not cytauxzoon (schizonts / FNA / south woods)
4. Not pred-first IMHA even if Coombs is positive
5. Dog: usually quiet unless splenectomized

Do not: pred before the antimicrobial conversation. Treat a well PCR-positive cat. Harvest doxy 10 / 2 weeks. Trust an aged EDTA smear. Call Howell-Jolly the organism.
Do next: PCR tonight. Fresh smear. Doxy + water after the tablet. Donor PCR. △ Plumb.

### `ddx-bart`

Bartonella / cat-scratch — {{patient.name}}
Species [cat / dog]. Well vs sick [ ]. PCR / serology [ ]. Fleas [ ]. Murmur [ ]. Fever [ ]. Echo [ ]. Blood culture [ ].

DDX:
1. Cat: most are quiet bacteremic — self-limiting fever possible; **do not treat a well Bartonella-positive cat**
2. Human CSD: flea feces in the scratch / bite, not a magic claw. Owner node → their physician
3. Dog: fever, lymphadenitis, endocarditis more than the cat
4. Culture-negative aortic vegetation → Bartonella on the list; echo is the test, not Lyme-first
5. Not hemoplasma (on the red cell). Not pred-first FUO

Do not: treat a well Bartonella-positive cat. Harvest azithromycin / amp+gent / 6–8 weeks. Send culture-negative endocarditis home as just Lyme. Tell the owner they catch this from a titer. Pred as FUO first.
Do next: flea control. Echo if fever plus a new murmur. Never permethrin on a cat. △ Plumb.

### `ddx-bru`

Brucella / discospondylitis — {{patient.name}}
Intact vs neutered [ ]. Abortion / stillbirth / orchitis / epididymitis [ ]. Back pain [ ]. Disco rads [end-plate / none]. Blood culture [ ]. Urine culture [ ]. Brucella test [ ]. PPE [ ].

DDX:
1. *B. canis* — zoonosis; infection is considered to be permanent; **not a doxy-and-clear**
2. Late abortion / orchitis / epididymitis even if they are not febrile (fever is not a hallmark)
3. Discospondylitis — Staph common; **test every disco dog for Brucella**
4. Not IVDD extrusion (185). Not Lyme-first (184). Not Bartonella IE (189)
5. Other *Brucella* spp if livestock exposure — reportable in all US states

Do not: treat Brucella as a doxy-and-clear. Skip the Brucella test on a disco dog. Send discospondylitis home as just IVDD. Harvest 12–16 weeks / 2–3 months / amox-clav. Handle aborted tissue without PPE.
Do next: blood + urine culture. Brucella serology / PCR. Barrier. State report rules vary. △ Plumb.

### `ddx-blast`

Blastomycosis / travel fungus — {{patient.name}}
Travel / waterway / hunting [ ]. Midtown-only [Y/N]. Draining nodule [ ]. Harsh lungs [ ]. Eye [ ]. Cytology [broad-based budding / none]. Urine antigen [ ].

DDX:
1. *Blastomyces* after river-basin / Great Lakes / waterway travel — **Midtown is not the river-basin default**
2. Draining cutaneous nodules + respiratory disease; planum / face / nail beds
3. Broad-based budding on FNA tonight; urine antigen can cross-react with Histoplasma
4. Not pred-first IMHA or uveitis-first. Not disco (190). Not HARD (176)
5. People get it from the environment — **they do not catch this from the dog**

Do not: harvest itraconazole 5 / 3 months. Pred as IMHA. Tell the owner they catch this from the dog. Send draining tracts plus travel cough home as just pneumonia. Aspirate without PPE (needle-stick).
Do next: travel history. Cytology. Urine antigen. △ Plumb.

### `ddx-crypto`

Cryptococcosis / nasal-CNS — {{patient.name}}
Species [cat / dog]. Bridge of nose [ ]. Chronic nasal discharge [ ]. Nostril mass [ ]. CNS / eye [ ]. Smear [narrow-based + capsule / none]. Antigen [ ]. FeLV / FIV [ ].

DDX:
1. Cat: the nose — roman-nose swelling, chronic discharge, polyp-like mass; **narrow-based budding tonight**
2. Dog: often CNS / eye first, not a nose-first
3. Pigeon / soil worldwide — not a river-basin blasto script (191)
4. Not just URI. Not polyp-only (167) until you smear. Not pred-first lymphoma
5. Treat until at least two antigen tests are negative. **No flucytosine in dogs**

Do not: harvest fluconazole 10 / itra 5–10. Pred as lymphoma or IBD first. Use flucytosine in a dog. Send a roman-nose cat home as just a cold.
Do next: smear the discharge or mass. Capsular antigen. △ Plumb.

### `ddx-histo`

Histoplasmosis / GI-respiratory — {{patient.name}}
Travel / river valley / cave / roost [ ]. Midtown-only [Y/N]. Diarrhea / hepatomegaly / ascites [ ]. Cough / tachypnea [ ]. Smear [tiny yeasts in macrophages / none]. Urine antigen [ ]. Lab warned [ ].

DDX:
1. *H. capsulatum* after Mississippi / Ohio River travel — **Midtown is not the river-valley default**
2. Dogs: diarrhea / big liver / ascites. Cats: tachypnea / skin
3. **Tiny yeasts inside macrophages** on FNA or the blood smear. Urine antigen cross-reacts with Blastomyces
4. Not pred-first IBD or PLE-only (178). Not blasto broad-based (191). Not crypto capsule (192)
5. Culture is hazardous — warn the lab

Do not: harvest itraconazole 10 / 6 months. Pred as IBD. Culture without warning the lab. Send river-valley diarrhea home as just IBD.
Do next: look inside the macrophages. Urine antigen. △ Plumb.

### `ddx-cocci`

Coccidioidomycosis / valley fever — {{patient.name}}
Southwest / dust-storm travel [ ]. Midtown-only [Y/N]. Cough / seizure / lameness / drain [ ]. Spherule [ ]. Serology [exposure / sick]. Lab BSL-3 [ ].

DDX:
1. *Coccidioides* after arid Southwest travel — **Midtown is not the desert default**
2. Dogs: cough then bone / CNS / skin. Cats: draining skin first
3. **Spherules** (large, endospores) — not a macrophage speck (193), not broad-based (191)
4. Serology can be exposure in a well desert dog. Antigen is largely insensitive
5. Culture is BSL-3 / dangerously infective. Compounded bulk itra is not bioavailable. Not HW *immitis* (176)

Do not: harvest fluconazole 5–10 / 6–12 months. Culture in the lobby. Treat a well seropositive desert dog as default. Send Southwest cough or seizure home as just kennel cough.
Do next: travel history. Serology plus spherule hunt. △ Plumb.

### `ddx-asp`

Nasal aspergillosis — {{patient.name}}
Breed [dolicho / other]. Nares [depigment / ulcer / normal]. Epistaxis [ ]. CT cribriform [intact / open / not yet]. Plaques [ ]. Hyphae in tissue [ ]. Culture-only [Y/N].

DDX:
1. Canine nasal *Aspergillus* — **depigmented nares**, turbinate destruction, plaques
2. **Culture alone is not a diagnosis** — healthy noses grow it
3. Debride then topical clotrimazole. **Intact cribriform on CT before you soak**
4. Not crypto roman-nose (192). Not valley-fever dust (194). Not just a cold
5. Disseminated GSD *A. terreus* / disco is a different list — still 190 for Brucella

Do not: diagnose on culture alone. Harvest clotrimazole 0.5 g / 1 hour. Soak before the cribriform is known intact. Send depigmented-nares epistaxis home as just a cold.
Do next: CT + rhinoscopy. Hyphae in the lesion. △ Plumb.

### `ddx-nmass`

Nasal neoplasia — {{patient.name}}
Age [ ]. Discharge [uni / bilateral]. Epistaxis [ ]. Facial deformity [Y/N]. Exophthalmos [ ]. Coag [checked / not]. CT [ ]. Biopsy [ ].

DDX:
1. Nasal / sinonasal mass — **facial deformity plus epistaxis is a mass until proven**
2. Dogs: nearly all malignant; adenocarcinoma most common. Cats: lymphoma then carcinoma
3. Locally invasive, late mets. CT is vastly superior. Biopsy is definitive
4. Radiation therapy is TOC for canine nasal adenocarcinoma. Hydropulsion can yield tissue
5. Not aspergillus depigmented nares (195). Not crypto roman-nose (192). Coagulopathy stays on the epistaxis list

Do not: send facial-deformity epistaxis home as just a cold. Harvest radiation fractions / 3–5 months as lobby law. Diagnose a mass on culture alone.
Do next: CT plus biopsy. △ Plumb.

### `ddx-lmass`

Primary lung tumor — {{patient.name}}
Age [ ]. Signs [cough / none / weight loss]. Found [incidental / for cough / lame HO]. Nodes [ ]. Pleural fluid [ ]. Staging [chest / elsewhere / not yet]. Biopsy [ ].

DDX:
1. Primary lung tumor — **incidental mass is still a mass**. One-third are found on films for something else
2. Dogs: chronic nonproductive cough, or no signs. Cats: cough is rare; lethargy / weight loss can be the room
3. Hypertrophic osteopathy looks at the chest. Biopsy is definitive. Lobectomy if operable after staging
4. Metastatic lung (mammary / OSA / HSA / melanoma) is the other list
5. Not nasal epistaxis (196). Not PTE with normal rads (154). Not Midtown cough-alone

Do not: send an incidental lung mass home as just old. Harvest 120 days / 12 months / 2 months as lobby law. Skip staging before a lobectomy.
Do next: stage the chest. Biopsy. △ Plumb.

### `ddx-pmet`

Pulmonary mets — {{patient.name}}
Primary [mammary adenoCA / OSA / HSA / oral melanoma / occult / old surgery]. Nodules [single / multiple / cannonball / none yet]. Chest [rads / CT / not yet]. Cut planned [amputate / mastectomy / splenectomy / no].

DDX:
1. Metastatic pulmonary nodules — **stage the chest before you cut**
2. Usual primaries: mammary adenocarcinoma, osteosarcoma, HSA, oral melanoma
3. Rads miss printed ≤3 mm (a printed ≥40%). CT sees what films miss
4. Prognosis is poor once the lungs are involved. Solitary slow met can still be a surgery talk
5. Not a primary-lung incidental (197). Not PTE with clean rads (154). Not hemoabdomen-only (120)

Do not: cut a high-met primary before a chest film. Harvest 3 mm / 40% as lobby law. Send multiple nodules home as just old.
Do next: chest rads or CT. Hunt the primary. △ Plumb.

### `ddx-osa`

Osteosarcoma — {{patient.name}}
Site [distal radius / proximal humerus / distal femur / proximal tibia / axial]. Pathologic fracture [Y/N]. Lysis [ ]. Chest [rads / CT / not yet]. Biopsy [Jamshidi / Michele / not yet].

DDX:
1. Osteosarcoma — **Canine osteosarcoma. Not a splint-and-home. Not pulmonary-nodules-alone**
2. Nontraumatic pathologic fracture, not a plate-and-home. Distal radius, proximal humerus, distal femur, proximal tibia
3. Jamshidi / Michele confirms. Stage the chest before you cut. A bone mass is not cannonball nodules
4. Printed 1–2 / 4–6.5 / 9–12 months stay on the page. Named chemo stays on the page. Cats: less aggressive
5. Not HO (197). Not IVDD knuckle (185). Not a hit-by-car radius without lysis. Multiple nodules without a bone story stay mets

Do not: plate a pathologic fracture as trauma. Splint a pathologic fracture and send it home. Harvest an MST table. Call a bone mass pulmonary nodules. Amputate before a chest film. NSAID an azotemic patient for bone pain.
Do next: Name canine osteosarcoma. Not a splint-and-home. Not pulmonary-nodules-alone. △ Plumb. Film the bone. Biopsy. Chest before you cut.

### `ddx-jtap`

Septic arthritis — {{patient.name}}
Joint [ ]. Heat / swell [ ]. Fever [ ]. Fluid [purulent / cloudy / not yet]. Tap [ ]. Neutrophils [ ]. Culture [pending / neg / pos]. Surgery / wound [ ].

DDX:
1. Septic arthritis — **tap the hot joint tonight**. Culture-negative does not rule it out
2. Staph / strep / coliforms. Inoculation, hematogenous, or next-door. Degenerated joints are easier to infect
3. Printed 22 / 6 weeks / 3,000 stay on the page. Lavage is not the default
4. Not a sprain. Not pred-first. Not IVDD (185). Not a plate-and-home fracture (199)
5. Lyme shifting without a hot joint is still 184

Do not: send a hot joint home as a sprain. Harvest amox-clav 22 as lobby law. Treat culture-negative as “not septic.”
Do next: arthrocentesis. Cytology plus culture. Start after the tap. △ Plumb.

### `ddx-impa`

IMPA — {{patient.name}}
Joints [carpi / tarsi / other]. Fever [ ]. Shifting [Y/N]. Taps [0 / 1 / ≥3]. Neutrophils [nondeg / deg]. Culture [ ]. Tick / travel [ ]. Type [I idiopathic / II infection / III GI / IV tumor].

DDX:
1. Immune-mediated polyarthritis — **tap at least three joints**. Nondegenerate neutrophils
2. Types I–IV: hunt UTI / GI / tumor / endocarditis. Tick panel
3. Steroids after the taps, △ Plumb. Not pred-first
4. Cats: infection is more likely than IMPA. FeLV / FIV / FIP / toxoplasma sit underneath
5. Not a single hot joint (200). Not Lyme-only shifting (184)

Do not: pred-first before three taps and a culture. Harvest prednisolone / aza / cyclosporine. Call one hot joint IMPA.
Do next: three taps, especially carpi and tarsi. Culture. Tick panel. △ Plumb.

### `ddx-ie`

Infectious endocarditis — {{patient.name}}
Fever [ ]. Murmur [new / diastolic / old / none]. Valve [aortic / mitral / unknown]. Culture [blood / urine / neg / pending]. Echo [veg / not yet]. SAS [ ]. CHF [ ].

DDX:
1. Infectious endocarditis — **fever plus a new murmur is echo tonight**
2. Staph / strep / Klebsiella / E. coli. Blood cultures can be negative
3. Bartonella if culture-neg aortic (189). SAS predisposes; normal valves still get it
4. Printed 1–2 / 6–8 weeks stay on the page. No routine dental prophy for MMVD
5. Not IMPA-only (201). Not Lyme-only shifting (184). Not Lasix-as-MMVD

Do not: send fever plus a new murmur home as just a fever. Harvest amp+gent / 6–8 weeks. Dental-prophy every MMVD dog.
Do next: blood cultures. Echo. △ Plumb.

### `ddx-fuo`

FUO — {{patient.name}}
Duration [ ]. Empiric antimicrobial [Y/N / failed]. Temp [ ]. Murmur [none / new / old]. Joints [normal / one hot / many]. Sediment [ ]. Culture [urine / blood / pending / none]. Referring [Y/N].

DDX:
1. Fever of unknown origin — staged work-up. Do not pred FUO first
2. Blood culture all unexplained fever. Urine culture always, even if the sediment is quiet
3. Dogs: tap multiple joints even if they feel normal (201 owns named IMPA). Echo if murmur is 202
4. Cats: infection first, FIP on the list. FeLV / FIV
5. External cooling not recommended for true fever. Not heatstroke to ice. ANA / RF alone do not diagnose

Do not: pred FUO first. Ice true fever. Harvest pred / NSAID tables / the human 2–3 week definition. Start trial steroids if referring.
Do next: stage 1 labs / films / urine culture. Blood culture. Joint taps in the dog. Echo if murmur. △ Plumb.

### `ddx-fip`

FIP — {{patient.name}}
Age [ ]. Housing [single / multicat / shelter]. Effusion [none / belly / chest / both]. Color / stickiness [ ]. A:G [ ]. Rivalta [neg / pos / not done]. Titer [ ]. Eyes [ ]. Neuro [ ]. Referring [Y/N].

DDX:
1. Feline infectious peritonitis — **tap the effusion**. A titer is not a diagnosis
2. There is no single antemortem test. Rivalta negative makes FIP very unlikely; positive is not specific
3. Wet / dry overlap. Fluctuating fever that does not answer antimicrobials
4. Printed 15 / 84 days / 12 weeks stay on the page. Do not pred FIP first as the antiviral
5. Not FUO-only (203). Not pyothorax-only. Not uveitis-only. Not lymphoma-only

Do not: treat a coronavirus titer as FIP. Harvest GS-441524 15 / 84 days. Drain the belly just because it is there. Pred as the antiviral.
Do next: tap effusion. Cytology plus protein / A:G. Look at the eyes. △ Plumb.

### `ddx-srma`

SRMA — {{patient.name}}
Age [ ]. Breed [Beagle / BMD / Boxer / GSHP / other]. Neck pain [ ]. Fever [ ]. CSF [not yet / neutrophilic / other]. Infection screen [ ]. Joints [normal / many]. Referring [Y/N].

DDX:
1. Steroid-responsive meningitis-arteritis — **neck pain plus fever is CSF tonight**. Not a disc
2. Marked neutrophilic pleocytosis. Printed 6–8 months / 100 mg/dL stay on the page
3. Rule out infectious meningitis first. Rapid tapering can result in relapse
4. Look at the joints (201 owns named IMPA)
5. Not IVDD-only (185). Not disco (190). Not FUO-only (203)

Do not: send neck pain plus fever home as a disc. Harvest pred 2 / 6–8 months. Pred first until infection is off. Skip CSF.
Do next: CSF. Infection screen. △ Plumb.

### `ddx-gme`

GME / MUO — {{patient.name}}
Age [ ]. Breed [Poodle / small / other]. Signs [brain / neck / tetra / seizure]. MRI [mass / multifocal / not yet]. CSF [mono / neut / not yet]. Fungus / protozoa [off / pending]. Referring [Y/N].

DDX:
1. Granulomatous meningoencephalomyelitis — **MRI and CSF**. Relapse is on the page
2. Focal form can look like a mass. Enhancing masses
3. Rule out infection and fungus first. Many become refractory
4. Printed cytarabine / cyclosporine / procarbazine stay on the page
5. Not SRMA-only (205). Not FUO-only (203). Not a disc (185)

Do not: send a small-breed multifocal brain home as a disc. Harvest cytarabine / cyclosporine. Pred first until infection and fungus are off. Call a mass a tumor until MUO is on the list.
Do next: MRI. CSF. Infection / fungus screen. △ Plumb.

### `ddx-nme`

NME — {{patient.name}}
Breed [Pug / Maltese / Yorkie / Chihuahua / other]. Behavior change [ ]. Seizures [ ]. CSF [pleocytosis / not yet]. MRI [necrosis / not yet]. Referring [Y/N].

DDX:
1. Necrotizing meningoencephalitis — **pug encephalitis is ultimately fatal**. Not GME-only
2. Behavior change, seizures, CSF pleocytosis
3. Yorkie / Maltese / Chihuahua sit on the same necrosis list
4. Mild mononuclear CSF. MRI and CSF. Stop the seizure (116)
5. Not GME-only (206). Not hydrocephalus-only. Not HE-only (139)

Do not: send pug encephalitis home as idiopathic epilepsy. Harvest a pred table. Treat NME as GME-only. Skip MRI and CSF.
Do next: MRI. CSF. Stop the seizure. △ Plumb.

### `ddx-oto`

Otogenic meningitis — {{patient.name}}
Ear [left / right / both]. Mentation [alert / dull]. Fever [Y/N]. Eating [Y/N]. TM [seen / not seen]. CSF [ / not yet]. Imaging [MRI / CT / not yet]. Referring [Y/N].

DDX:
1. Otogenic meningitis / ear-to-brain — **otitis interna does not cause altered mentation**
2. Dull, febrile, inappetent = extension (meningitis / meningoencephalitis / abscess)
3. Media or interna animals are usually alert and nonfebrile
4. Look in both ears. MRI / CT. CSF. Culture the middle ear
5. Not just a tilt (137). Not polyp-only (167). Not SRMA (205). Not GME (206). Not NME (207)

Do not: send a dull febrile ear home as just a tilt. Pred as SRMA. Harvest a 3–6 week clock. Put ototoxic drops in a middle ear you cannot see.
Do next: Look in both ears. MRI / CT. CSF. Culture the middle ear. △ Plumb.

### `ddx-hydro`

Hydrocephalus — {{patient.name}}
Head [dome / normal]. Fontanelle [patent / closed / US done]. Eyes [setting-sun / other]. Seizures [Y/N]. Glucose [ ]. Imaging [US / CT / MRI / not yet]. Referring [Y/N].

DDX:
1. Hydrocephalus — **dome-head puppy is not idiopathic epilepsy**
2. Setting-sun / ventrolateral strabismus. Fontanelles often patent
3. Toy / brachycephalic. Signs often progress; some stay subclinical
4. Ultrasound through the fontanelle. CT / MRI. Stop the seizure (116)
5. Not NME-only (207). Not GME-only (206). Not HE-only (139). Not oto (208). Not hydranencephaly-only

Do not: send a dome-head seizuring puppy home as idiopathic epilepsy. Harvest omeprazole / acetazolamide / pred. Treat hydrocephalus as NME-only. Skip the fontanelle.
Do next: Ultrasound through the fontanelle. CT / MRI. Stop the seizure. Check glucose. △ Plumb.

### `ddx-hydran`

Hydranencephaly — {{patient.name}}
Skull [normal / dome]. In utero FPV [Y/N / unknown]. Circling [Y/N]. Blind [Y/N]. Head press [Y/N]. Cerebellar [wobble / no]. Imaging [ / not yet]. Referring [Y/N].

DDX:
1. Hydranencephaly — **FPV kitten, normal skull. Incomplete ependyma, not hydrocephalus**
2. Marked neocortex loss. Cavity communicates with the ventricles
3. Lethargy, propulsive circling, head pressing, blindness
4. Mainly in utero panleukopenia; dogs sporadic without a named virus
5. Not hydro-only (209). Not HE-only (139). Not GI panleuk-only. Not just cerebellar hypoplasia

Do not: treat as dome-head hydrocephalus. Send a circling blind kitten home as just a wobble. Harvest an FPV vaccine table.
Do next: Name in utero FPV. Imaging. Not a shunt-first hydro script. △ Plumb.

### `ddx-chypo`

Cerebellar hypoplasia — {{patient.name}}
Onset [from birth / later]. Tremor [Y/N]. Ataxia [Y/N]. Hypermetria [Y/N]. Progressive [N / Y]. In utero FPV [Y/N / unknown]. MRI [ / not yet]. Referring [Y/N].

DDX:
1. Cerebellar hypoplasia — **FPV wobble is nonprogressive. Not abiotrophy**
2. Tremor, ataxia, hypermetria from birth / first ambulation
3. Suitable pets. Occasional tilt or circling
4. MRI. Concomitant hydrocephalus or hydranencephaly can sit alongside
5. Not hydran-only (210). Not hydro-only (209). Not GI panleuk-only. Not COMS-only

Do not: treat a wobble kitten as progressive abiotrophy. Harvest an FPV vaccine table. Skip MRI if hydro or hydran might sit alongside.
Do next: MRI. Look for concomitant hydro or hydran. Name in utero FPV. △ Plumb.

### `ddx-coms`

Chiari-like / COMS — {{patient.name}}
Breed [Cavalier / Brussels Griffon / other]. Phantom scratch [Y/N]. Face rub [Y/N]. Ataxia [Y/N]. MRI [brain only / whole cord / not yet]. Referring [Y/N].

DDX:
1. Chiari-like / COMS — **phantom scratch is a syrinx tonight**
2. MRI the brain and the entire spinal cord. Syrinx is not necessarily continuous
3. Malformation from birth; signs often later. Many MRI-positive Cavaliers are subclinical
4. Medical management is often not curative. Printed 10 / 5 / 0.7 stay on the page
5. Not CH-only (211). Not hydro-only (209). Not IVDD-only (185). Not a skin allergy

Do not: treat phantom scratch as a skin allergy. Harvest gabapentin / pregabalin / omeprazole. MRI only the brain.
Do next: MRI the whole cord. Pain conversation △ Plumb. Surgery conversation.

### `ddx-abiot`

Cerebellar abiotrophy — {{patient.name}}
Onset [born normal then later / from first walk]. Progressive [Y/N]. Intention tremor [Y/N]. Hypermetria [Y/N]. Menace [lost / present]. Posture [normal / other]. Referring [Y/N].

DDX:
1. Cerebellar abiotrophy — **born normal, then progressive. Not hypoplasia**
2. Progressive cerebellar ataxia, intention tremor, hypermetria
3. Menace can drop from the cerebellum. Postural reactions stay normal
4. Gross can look like CH; histopath is degeneration
5. Not CH-only (211). Not COMS-only (212). Not IVDD-only (185)

Do not: treat progressive cerebellar signs as FPV wobble. Harvest a pred table. Call lost menace cortical until the cerebellum is named.
Do next: Name the onset. Progressive after a normal start is this list. △ Plumb.

### `ddx-hypomy`

Congenital hypomyelination — {{patient.name}}
Age [2–8 weeks / other]. Tremor [generalized / other]. Breed [Springer / Chow / Weimaraner / Bernese / other]. Resolving [Y/N / unknown]. MRI [ / not yet]. Referring [Y/N].

DDX:
1. Congenital hypomyelination — **shaking puppy at 2–8 weeks. Some resolve**
2. Springer / Chow / Weimaraner / Bernese. FNIP2 stays on the page
3. Chow / Weimaraner / Bernese often called dysmyelination because whole-body tremor usually resolves
4. Rare in cats. MRI confirms
5. Not abiotrophy-only (213). Not CH-only (211). Not white-shaker-only

Do not: treat a shaking puppy as progressive abiotrophy. Harvest a pred table. Call it adult white-shaker syndrome.
Do next: MRI. Name the breed and the week. △ Plumb.

### `ddx-shaker`

White shaker / IGTS — {{patient.name}}
Age [ / <5 y]. Weight [ / <15 kg]. Color [white / other]. Tremor [whole-body / head]. Glucose [ / not yet]. MRI [normal / not yet]. CSF [ / not yet]. Referring [Y/N].

DDX:
1. White shaker / IGTS — **exclusion first, not pred-first. MRI is often normal**
2. Little-white-shaker is a misnomer; other colors and sizes are on the page
3. CSF can be normal. Relapses described. Printed 1 / 2 / 4 stay on the page
4. Not hypomyelin-only (214). Not CH-only (211). Not abiotrophy-only (213)
5. Cat tremor is permethrin first, not this dump

Do not: pred a tremor until glucose, toxin, and infection are off. Harvest a pred table. Call a 2–8 week shaking puppy white-shaker.
Do next: Glucose now. MRI/CSF if referring. △ Plumb.

### `ddx-nad`

Neuraxonal dystrophy — {{patient.name}}
Age [3–24 mo / other]. Breed [Rottweiler / Papillon / Collie / Chihuahua / tricolor cat / other]. Proprioception [normal / delayed]. Head tremor [Y/N]. Referring [Y/N].

DDX:
1. Neuraxonal dystrophy — **Rottweiler VPS11. Proprioception stays. Not LEM**
2. Onset 3–24 months in Rottweilers; slow over years. Papillon PLA2G6
3. Axonal spheroids. Tricolor cats are on the page
4. Not LEM-only (delayed proprioception, no head tremor). Not IVDD-only (185)
5. Not white-shaker-only (215). Not hypomyelin-only (214). Not abiotrophy-only (213)

Do not: pred as white-shaker. Harvest a pred table. Call delayed proprioception neuraxonal dystrophy.
Do next: Name proprioception. Genetic-test conversation. △ Plumb.

### `ddx-bandera`

Bandera's neonatal ataxia — {{patient.name}}
Breed [Coton de Tulear / other]. Walk [never / other]. Cerebellum [normal / small / not imaged]. DNA [ / not yet]. Referring [Y/N].

DDX:
1. Bandera's — **Coton from birth, never walks. Cerebellum looks normal**
2. Autosomal recessive. Nonprogressive. DNA test. GRM1 stays on the page
3. Not CH-only (211). Not abiotrophy-only (213). Not NAD-only (216)
4. Not hypomyelin-only (214). Not white-shaker-only (215)
5. Cat does not fire

Do not: treat as FPV wobble. Harvest a pred table. Send home as they will learn to walk.
Do next: DNA-test conversation. Not a walk-it-off puppy. △ Plumb.

### `ddx-lem`

Rottweiler LEM — {{patient.name}}
Age [2–3 y / other]. Breed [Rottweiler / Great Dane / other]. Proprioception [delayed / normal]. Head tremor [N / Y]. Referring [Y/N].

DDX:
1. Rottweiler LEM — **delayed proprioception, no head tremor. Not NAD**
2. Later onset 2–3 years. Bilateral symmetrical spinal demyelination
3. NAPEPLD stays on the page. Great Dane is on the test page
4. Not NAD-only (216). Not IVDD-only (185). Not Bandera-only (217)
5. Cat does not fire

Do not: pred as NAD or white-shaker. Harvest a pred table. Call preserved proprioception LEM.
Do next: Name proprioception and head tremor. Genetic-test conversation. △ Plumb.

### `ddx-hatax`

Hereditary ataxia — {{patient.name}}
Age [2–6 mo / 6–12 mo / other]. Breed [Jack Russell / Parson / Smooth Fox / other]. Myokymia [Y/N]. Seizures [Y/N]. Referring [Y/N].

DDX:
1. Hereditary ataxia — **JRT KCNJ10. Myokymia is this list. Not a disc**
2. Parson / Jack / Smooth Fox. Onset 2–6 months; some 6–12
3. Progressive; some stabilize. CAPN1 rare variant
4. Not LEM-only (218). Not IVDD-only (185). Not NAD-only (216)
5. Cat does not fire

Do not: send home as a disc. Harvest a pred table. Treat myokymia as a skin twitch.
Do next: Name myokymia and seizures. Genetic-test conversation. △ Plumb.

### `ddx-afghan`

Afghan myelopathy — {{patient.name}}
Age [first year / other]. Breed [Afghan / Kooikerhondje / other]. Paraplegia [within 1 week / other]. Forelimbs [Y/N / days]. Referring [Y/N].

DDX:
1. Afghan myelopathy — **paraplegia within a week. Forelimbs next. Poor prognosis**
2. First year. Demyelination and necrosis of the cord
3. Kooikerhondje 3–12 months is on the same poor-prognosis page
4. Not IVDD-only (185). Not KCNJ10-only (219). Not LEM-only (218)
5. Cat does not fire

Do not: send home as a disc to rest. Harvest a pred table. Treat as KCNJ10 myokymia.
Do next: Name the week. Prognosis conversation. △ Plumb.

### `ddx-dm`

Degenerative myelopathy — {{patient.name}}
Age [>8 years / other]. Breed [GSD / Corgi / Boxer / Ridgeback / Chesapeake / other]. Pain [none / other]. SOD1 [homo / hetero / not tested]. Imaging [MRI / myelo / not yet]. CSF [ ]. PT [Y/N].

DDX:
1. Degenerative myelopathy — **painless and slow. SOD1 is risk, not proof**
2. Usually >8 years. Proprioceptive deficits early — not orthopedic
3. MRI / CSF to exclude a disc or inflammation. Printed 1–3 years stay on the page
4. Not IVDD-only (185). Not Afghan-only (220). Not LEM-only (218)
5. Cat does not fire. Skip horse EDM / EMND

Do not: send home as arthritis. Harvest a pred table. Treat SOD1 as proof.
Do next: Name pain and the years. Image to exclude a disc. △ Plumb.

### `ddx-boxax`

Progressive axonopathy — {{patient.name}}
Age [1–7 months / other]. Breed [Boxer / other]. Patellar reflex [lost / reduced / other]. Proprioception [lost / other]. Dysmetria [Y/N]. Comfort [living / other].

DDX:
1. Boxer axonopathy — **1–7 months. Lost proprioception. Can live comfortably**
2. Autosomal recessive. Patellar hyporeflexia, severe dysmetria, spastic paresis
3. Axonal spheroids CNS and PNS. Patellar loss still looks spinal, not a neuropathy
4. Not DM-only (221). Not NAD-only (216). Not SRMA-only (205)
5. Cat does not fire

Do not: send home as a neuropathy-only. Harvest a pred table. Call it old-Boxer DM.
Do next: Name the months. Comfort conversation. △ Plumb.

### `ddx-wobbler`

Wobbler / CSM — {{patient.name}}
Age [~7 years Doberman / months–4 years giant / other]. Breed [Doberman / Great Dane / Mastiff / Rottweiler / other]. Gait [two-engine / tetra / other]. Neck pain [Y/N / variable]. Imaging [MRI / CT / myelo / survey only].

DDX:
1. Wobbler / CSM — **two-engine gait. MRI, not survey films**
2. DAWS middle-aged Doberman ~7 years. Bony young giant Dane / Mastiff / Rottweiler
3. Neck pain variable. Printed 0.5 / 50% / 80% stay on the page
4. Not IVDD-only (185). Not boxax-only (222). Not SRMA-only (205)
5. Cat does not fire. Skip horse

Do not: harvest pred 0.5. Confirm on survey films. Send a tetraparetic neck home as a pull.
Do next: Name the engine gait. Image the neck. △ Plumb.

### `ddx-dlss`

DLSS — {{patient.name}}
Age [3–7 years / other]. Breed [GSD / large / other]. LS extension pain [Y/N]. Tail [weak / other]. Incontinence [Y/N]. Imaging [MRI / CT / epidurography / survey only].

DDX:
1. DLSS — **pain on LS extension. Image the LS junction**
2. L7–S1 / flavum. Transitional vertebrae increase risk
3. Printed 1 / day 1–14–42 / 4–6 weeks stay on the page. Incontinence may not resolve
4. Not wobbler-only (223). Not DM-only (221). Not IVDD-only (185)
5. Cat does not fire

Do not: harvest methylpred 1. Confirm on plain films. Send incontinence home as arthritis.
Do next: Name the LS pain. Image the junction. △ Plumb.

### `ddx-aalux`

Atlantoaxial — {{patient.name}}
Age [first few years / other]. Breed [Yorkie / Chihuahua / Pomeranian / other]. Flexion [avoided / other]. Dens [aplastic / hypoplastic / not seen]. Imaging [lat rads / CT / other]. Surgeon [called / not yet].

DDX:
1. Atlantoaxial — **do not flex the neck. Ventral fix. Guarded**
2. Young toy / miniature. Occasionally large-breed and cats
3. Aplastic dens or ligament laxity. C1–C5. Rads and CT
4. Not wobbler-only (223). Not DLSS-only (224). Not SRMA-only (205)
5. Cat can fire

Do not: flex the neck. Harvest a surgery table. Send a tetraparetic toy neck home as a pull.
Do next: Immobilize. Do not flex. Image. Surgeon. △ Plumb.

### `ddx-arach`

Arachnoid diverticulum — {{patient.name}}
Age [young / other]. Signs [progressive ataxia / weakness / other]. Imaging [MRI / myelo / not yet]. Surgery [discussed / not yet]. Recurrence [discussed / not yet].

DDX:
1. Arachnoid diverticulum — **MRI or myelo. Recurrence possible**
2. Young dogs. CSF accumulation. Focal myelopathy. Some congenital
3. Progressive ataxia and weakness
4. Not AA-only (225). Not wobbler-only (223). Not COMS/syrinx-only (212)
5. Cat does not fire

Do not: harvest a surgery table. Send progressive young-dog ataxia home as a disc. Call it a syrinx or COMS.
Do next: Image (MRI or myelo). Recurrence conversation. △ Plumb.

### `ddx-hemiv`

Hemivertebra — {{patient.name}}
Breed [Pug / Frenchie / English Bulldog / GSHP / other]. Type [hemi / block / butterfly / other]. Neurologic [none / ataxia / paresis / other]. Imaging [rads / CT / MRI / not yet]. Compression [yes / no / unknown]. Surgeon [called / not yet].

DDX:
1. Hemivertebra — **often incidental. Pug more than Frenchie**
2. Shortened / misshapen, block, or butterfly. Screw-tailed breeds
3. Printed 80% of neurologically normal Pugs / Frenchies / English Bulldogs stay on the page
4. Not arachnoid-only (226). Not AA-only (225). Not wobbler-only (223)
5. Cat does not fire

Do not: harvest a surgery table. Harvest 80 percent. Send a compressive screw-tail home as incidental.
Do next: Name the malformation. Image (rads or CT; MRI if cord). Surgeon if compressive. △ Plumb.

### `ddx-caphyp`

Caudal articular hypoplasia — {{patient.name}}
Breed [Pug / Frenchie / English Bulldog / other]. Levels [one / multiple / unknown]. Instability [yes / no / unknown]. Imaging [rads / CT / MRI / not yet]. Surgeon [called / not yet].

DDX:
1. Caudal articular hypoplasia — **instability. Often multiple vertebrae**
2. Pugs, French Bulldogs, English Bulldogs
3. Stabilization might help; often several vertebrae
4. Not hemivertebra-only (227). Not arachnoid-only (226). Not AA-only (225)
5. Cat does not fire

Do not: harvest a surgery table. Send Pug facet instability home as incidental hemivertebra.
Do next: Name the facet. Image. Surgeon if unstable. △ Plumb.

### `ddx-mce`

Cartilaginous exostosis — {{patient.name}}
Breed [GSD / other]. Sites [rib / long bone / vertebra / other]. Compression [yes / no / unknown]. Surgery [discussed / not yet]. Recurrence [discussed / not yet].

DDX:
1. Multiple cartilaginous exostosis — **benign. Recurrence common**
2. Most common in German Shepherd Dogs. Cartilage or bone
3. Ribs, long bones, or vertebrae. Might be familial
4. Not caudal-articular-only (228). Not hemivertebra-only (227). Not DLSS-only (224)
5. Cat does not fire

Do not: harvest a surgery table. Send a vertebral mass home as incidental OA.
Do next: Name the mass. Image. Surgeon. Recurrence conversation. △ Plumb.

### `ddx-dysraph`

Spinal dysraphism — {{patient.name}}
Breed [Weimaraner / other]. Age [4–6 weeks / other]. Gait [bunny-hop / other]. Bilateral flexor [yes / no / not tested]. Imaging [myelo / MRI / not yet].

DDX:
1. Spinal dysraphism — **bunny-hop by 4–6 weeks. Usually nonprogressive**
2. Also myelodysplasia. Neural tissues, not vertebrae
3. Inherited in Weimaraners. Bilateral flexor reflex. No treatment
4. Not spina-bifida-only (231). Not hypomyelin-only (214). Not MCE-only (229)
5. Cat does not fire

Do not: harvest a surgery table. Send a 5-week bunny-hop home as hip dysplasia. Call it spina bifida-only.
Do next: Name the gait. Image if needed. Do not promise surgery. △ Plumb.

### `ddx-spinab`

Spina bifida — {{patient.name}}
Species [dog / cat]. Type [occulta / manifesta / unknown]. Incontinence [urine / feces / none]. Meningomyelocele [yes / no / unknown]. Imaging [rads / CT / MRI / not yet].

DDX:
1. Spina bifida — **occulta silent. Manifesta LMN incontinent**
2. Dogs and cats. Vertebral arch fails to fuse. Screw-tail most common
3. Substantial deficits: poor. Sacrocaudal dysgenesis / Manx AD on the page
4. Not dysraphism-only (230). Not hemivertebra-only (227). Not DLSS-only (224)
5. Cat can fire

Do not: harvest a surgery table. Send incontinence home as house-training. Call it dysraphism-only.
Do next: Name occulta vs manifesta. Image. Incontinence conversation. △ Plumb.

### `ddx-tether`

Tethered cord — {{patient.name}}
Age [13 months / 8 weeks / other]. Signs [low back pain / skipping gait / anxiety / incontinence / other]. Dynamic MRI [yes / not yet]. Filum [tight / unknown]. Detether [discussed / not yet].

DDX:
1. Tethered cord — **dynamic MRI. Median 13 months**
2. Occult tethered without another malformation such as spina bifida
3. Tight filum. Skipping gait. Printed 64% stay on the page
4. Not spina-bifida-only (231). Not dysraphism-only (230). Not DLSS-only (224)
5. Cat does not fire

Do not: harvest a surgery table. Harvest 64 percent. Send skipping gait home as a sprain.
Do next: Dynamic MRI. Detether conversation. △ Plumb.

### `ddx-pilo`

Dermoid sinus — {{patient.name}}
Breed [Ridgeback / other]. Tract [open / unknown]. Neuro [none / meningitis / myelitis / other]. Imaging [yes / not yet]. Surgeon [called / not yet]. Culture [yes / not yet].

DDX:
1. Dermoid sinus — **excise to dura. Can seed meningitis**
2. Dogs and cats. AR in Rhodesian Ridgebacks. Lined by skin
3. Printed antimicrobial tables stay on the page
4. Not tethered-only (232). Not spina-bifida-only (231). Not oto-only (208)
5. Cat can fire

Do not: harvest a surgery table. Harvest a printed antimicrobial table. Send a Ridgeback dorsal sinus home as a skin tag.
Do next: Name the tract. Image. Surgeon to dura. Culture. △ Plumb.

### `ddx-sma`

Spinal muscular atrophy — {{patient.name}}
Breed [Brittany / Rottweiler / Lapland / Stockard / Pointer / GSD / other]. Onset [early / intermediate / delayed / 5–7 weeks / 11–14 weeks / ~5 months / other]. Form [generalized LMN / focal thoracic-limb / other]. Coat search [done / not yet].

DDX:
1. Spinal muscular atrophy — **looks like a neuropathy. No treatment**
2. Brittany early / intermediate / delayed. Rottweiler motor neuron disease named
3. Neurogenic atrophy. Motor-neuron loss. No surgery table
4. Not APN-only (204). Not boxax-only (222). Not dermoid-only (233)
5. Cat does not fire

Do not: harvest a surgery table. Send a flaccid puppy home as tired. Call it APN-only.
Do next: Name the LMN. No treatment conversation. △ Plumb.

### `ddx-pdemy`

Mini Poodle demyelination — {{patient.name}}
Age [2–4 months / other]. Course [rapid tetraplegia / other]. Breed [Miniature Poodle / other]. Coat search [done / not yet].

DDX:
1. Poodle demyelination — **2–4 months. Rapidly to tetraplegia**
2. Presumed inherited. Primarily spinal cord. Rare. No treatment
3. Not SMA-only (234). Not APN-only (204). Not boxax-only (222). Not Afghan-only (220)
4. Bare Poodle / bare demyelination does not fire
5. Cat does not fire

Do not: harvest a surgery table. Send a 3-month Poodle home as a disc. Call it SMA-only.
Do next: Name the demyelination. No treatment conversation. △ Plumb.

### `ddx-alex`

Fibrinoid leukodystrophy — {{patient.name}}
Breed [Labrador / Scottish Terrier / Miniature Poodle / Bernese / French Bulldog / other]. Onset [2 months–4 years / other]. Personality [changed / not]. Rosenthal [named / unknown].

DDX:
1. Fibrinoid leukodystrophy — **personality changes. Rosenthal fibers**
2. Alexander disease. Brain and spinal cord. GFAP stays on the page
3. Prognosis is poor. No surgery table
4. Not PDEM-only (235). Not SMA-only (234). Not LEM-only (218)
5. Cat does not fire

Do not: harvest a surgery table. Send personality change home as behavior. Call it PDEM-only.
Do next: Name the leukodystrophy. Poor-prognosis conversation. △ Plumb.

### `ddx-globoid`

Globoid cell / Krabbe — {{patient.name}}
Breed [Cairn / WHWT / other]. Course [ascending / cerebellar / both / other]. Species [dog / cat]. Genetic test [yes / not yet].

DDX:
1. Globoid cell — **ascending or cerebellar. Dogs and cats**
2. Krabbe disease. Galactosylceramide beta-galactosidase. GALC stays on the page
3. Printed 2–3 month death clock and AAV line stay on the page
4. Not Alexander-only (236). Not PDEM-only (235). Not globoid-heart tamponade
5. Cat can fire

Do not: harvest a surgery table. Harvest a 2–3 month death clock. Send a Cairn puppy home as a disc. Call it Alexander-only.
Do next: Name the storage. Genetic-test conversation. △ Plumb.

### `ddx-ganglio`

Gangliosidosis — {{patient.name}}
Type [GM1 / GM2 / Derry / Sandhoff / Tay-Sachs / other]. Breed [Siamese / Korat / Beagle / other]. Cornea [clouded / clear / not checked]. Course [cerebellar / visual / behavior / other]. Genetic test [yes / not yet].

DDX:
1. Gangliosidosis — **cerebellar. Corneal clouding**
2. GM1 / Derry / GLB1 and GM2 / HEXA / HEXB stay on the page
3. Printed 6-month / 3-month clocks and AAV line stay on the page
4. Not Krabbe-only (237). Not Alexander-only (236). Not CH-only (211)
5. Cat can fire

Do not: harvest a surgery table. Harvest a 3-month or 6-month clock. Send a Siamese wobble home as FPV. Call it Krabbe-only.
Do next: Name the storage. Look at the cornea. Genetic-test conversation. △ Plumb.

### `ddx-manno`

Alpha-mannosidosis — {{patient.name}}
Breed [Persian / domestic / other]. Retina [abnormal / not checked]. Skeleton [abnormal / not checked]. Course [cerebellar / other].

DDX:
1. Alpha-mannosidosis — **cerebellar. Retina and skeleton**
2. Mainly cats. Persian / domestic stay on the storage table
3. Printed adenoviral IT line stays on the page. Skip cattle / guinea pigs
4. Not ganglio-only (238). Not globoid-only (237). Not CH-only (211)
5. Cat can fire. Dog does not fire

Do not: harvest a surgery table. Harvest adenoviral gene therapy. Send a Persian wobble home as FPV. Call it ganglio-only.
Do next: Name the storage. Look at retina and skeleton. △ Plumb.

### `ddx-cln`

Ceroid lipofuscinosis — {{patient.name}}
Species [dog / cat]. Course [behavior / central blindness / aggression / ataxia / seizure / other]. Onset [late / earlier / not dated]. Genetic test [yes / not yet].

DDX:
1. Ceroid lipofuscinosis — **behavior and central blindness. Late-onset**
2. Batten disease. CLN5 / CLN7 / CLN8 / MFSD8 / PPT1 stay on the page
3. Printed 12–24 month and years clocks stay on the page. Fatal. Gene therapy being investigated stays on the page
4. Not manno-only (239). Not ganglio-only (238). Not SARDS-only (147)
5. Dog or cat can fire. Bare Setter / Cocker does not fire

Do not: harvest a surgery table. Harvest a 12–24 month clock. Send behavior and central blindness home as SARDS. Call it manno-only.
Do next: Name the storage. Behavior and central blindness. Genetic-test conversation. △ Plumb.

### `ddx-mps`

Mucopolysaccharidosis — {{patient.name}}
Species [cat / dog]. Face [flattened / not]. Cornea [clouded / clear / not checked]. Bones [dysplasia / not checked]. Type [I / II / III / VI / VII / unknown]. Genetic test [yes / not yet].

DDX:
1. Mucopolysaccharidosis — **flattening of the face. Bone dysplasia**
2. Primarily cats; some subtypes dogs. Plott Hounds stay on the page
3. Types I / II / III / VI / VII. ARSB / GUSB stay on the page. Printed 9-month and decomp lines stay on the page
4. Not NCL-only (240). Not ganglio-only (238). Not manno-only (239)
5. Dog or cat can fire. Bare Plott does not fire

Do not: harvest a surgery table. Harvest a 9-month clock. Send a flattened face home as FPV. Call it ganglio-only.
Do next: Name the storage. Look at the face and bones. Genetic-test conversation. △ Plumb.

### `ddx-glyco`

Glycogenosis — {{patient.name}}
Species [dog / cat]. Type [II / III / IV / VII / unknown]. Course [weakness / exercise intolerance / myopathy / tremor / dysphagia / other].

DDX:
1. Glycogenosis — **weakness and exercise intolerance**
2. Types II / III / IV / VII. Not well described. Young dogs and cats
3. II Lapland / III GSD and Akita / IV Norwegian Forest AR / VII ESS stay on the page
4. Not MPS-only (241). Not NCL-only (240). Not SMA-only (234)
5. Dog or cat can fire. Bare GSD / Springer / Forest does not fire

Do not: harvest a surgery table. Send a weak puppy home as tired. Call it MPS-only. Call it SMA-only.
Do next: Name the storage. Weakness and exercise intolerance. △ Plumb.

### `ddx-ml2`

Mucolipidosis II — {{patient.name}}
Face [dysmorphic / not]. Mentation [dull from birth / other]. Skeleton [malformed / not checked]. Eyes [retina not checked / degenerate / blind / other].

DDX:
1. Mucolipidosis II — **facial dysmorphia. Dull from birth**
2. AR. DSH cats. Skeletal malformations
3. Printed radiographic lines and 4-month retinal/blindness stay on the page
4. Not MPS-only (241). Not glyco-only (242). Not CH-only (211)
5. Cat can fire. Dog does not fire. Bare DSH does not fire

Do not: harvest a surgery table. Harvest a 4-month clock. Send a dull kitten home as FPV. Call it MPS-only.
Do next: Name the storage. Look at the face and skeleton. △ Plumb.

### `ddx-lafora`

Lafora — {{patient.name}}
Onset [late / other]. Trigger [visual / auditory / none / unknown]. Myoclonus [Y/N]. Genetic test [yes / not yet].

DDX:
1. Lafora — **myoclonic seizures. Late in life**
2. Miniature wirehaired Dachshund most common. NHLRC1 stays on the page
3. Visual or auditory triggers allowed. Other exam findings not commonly reported
4. Not glyco-only (242). Not ml2-only (243). Not NCL-only (240). Packet 116 still owns crash-cart numbers
5. Dog can fire. Cat does not fire. Bare Dachshund / Beagle / Poodle / Chihuahua does not fire

Do not: harvest a surgery table. Harvest a seizure table. Send late myoclonus home as geriatric. Call it glyco-only.
Do next: Name the storage. Myoclonic late. Genetic-test conversation. △ Plumb. Do not copy a 116 table.

### `ddx-npc`

Niemann-Pick — {{patient.name}}
Belly [enlarged / hepatosplenomegaly / not checked]. Course [cerebellar / neuropathic / other]. Type [A / C / A variant / unknown].

DDX:
1. Niemann-Pick — **cerebellar. Hepatosplenomegaly**
2. Cats. NPC2 stays on the page. Types A and C stay on the page
3. Printed cyclodextrin line stays on the page
4. Not ganglio-only (238). Not CH-only (211). Not Lafora-only (244)
5. Cat can fire. Dog does not fire. Bare cat does not fire

Do not: harvest a surgery table. Harvest cyclodextrin. Send a cerebellar kitten home as FPV. Call it ganglio-only.
Do next: Name the storage. Feel the belly. Look cerebellar. △ Plumb.

### `ddx-gaucher`

Glucocerebrosidosis — {{patient.name}}
Breed [Australian Silky / other]. Course [cerebellar / tremor / hyperactivity / other]. Onset [4–6 months / other / not dated].

DDX:
1. Glucocerebrosidosis — **cerebellar. Hyperactivity**
2. Gaucher disease. Rare. Australian Silky Terriers stay on the page
3. Printed 4–6 month onset stays on the page. Multifocal. Tremors allowed
4. Not ganglio-only (238). Not NPC-only (245). Not CH-only (211)
5. Dog can fire. Cat does not fire. Bare Silky / terrier does not fire

Do not: harvest a surgery table. Harvest a 4–6 month clock. Send a Silky wobble home as a disc. Call it ganglio-only.
Do next: Name the storage. Cerebellar and hyperactivity. △ Plumb.

### `ddx-fuco`

Fucosidosis — {{patient.name}}
Voice [dysphonia / not]. Personality [changed / not]. Course [ataxia / dysphagia / hearing / vision / seizure / other]. Genetic test [yes / not yet].

DDX:
1. Fucosidosis — **personality change. Dysphonia**
2. English Springer Spaniels. Printed 6 to >24 month clock stays on the page
3. Lymphocyte vacuolation and DNA testing stay on the page. Printed BMT / enzyme-infusion lines stay on the page
4. Not Gaucher-only (246). Not Alexander-only (236). Packet 116 still owns crash-cart numbers
5. Dog can fire. Cat does not fire. Bare Springer does not fire

Do not: harvest a surgery table. Harvest BMT. Harvest a 6-month or 24-month clock. Send a Springer home as behavior. Call it Gaucher-only. Call it Alexander-only.
Do next: Name the storage. Personality and voice. Genetic-test conversation. △ Plumb. Do not copy a 116 table.

### `ddx-bman`

Beta-mannosidosis — {{patient.name}}
Central [yes / not]. Peripheral [yes / not]. Course [one dog / stray / other]. Genetic test [yes / not yet].

DDX:
1. Beta-mannosidosis — **central and peripheral neuropathy**
2. One dog. Printed stray at approximately 1 year stays on the page
3. MANBA stays on the page. Skip goats and cattle
4. Not manno-only (239). Not fuco-only (247). Not SMA-only (234). Not APN-only (204)
5. Dog can fire. Cat does not fire. Bare mannosidosis does not fire. Bare neuropathy does not fire

Do not: harvest a surgery table. Harvest MANBA. Send a neuropathy home as APN. Call it manno-only. Call it SMA-only.
Do next: Name the storage. Central and peripheral. △ Plumb.

### `ddx-cmsd`

Canine multiple system degeneration — {{patient.name}}
Cerebellar [yes / not]. Brainstem [yes / not]. Gait [festination / dysmetria / other]. Breed [Kerry / Crested / other].

DDX:
1. Canine multiple system degeneration — **cerebellar and brainstem**
2. Kerry Blue Terriers and Chinese Crested dogs. Printed 4-month / 12–18 month clocks stay on the page
3. Festination (quick shuffling short-stepped gait) stays on the page. AR. No treatment
4. Not bman-only (248). Not manno-only (239). Not CH-only (211)
5. Dog can fire. Cat does not fire. Bare Kerry / Crested does not fire

Do not: harvest a surgery table. Harvest a 4-month or 12–18 month clock. Send a Kerry wobble home as CH. Call it manno-only. Call it bman-only.
Do next: Name the degeneration. Cerebellar and brainstem. △ Plumb.

### `ddx-chrom`

Chromatolytic neuronal degeneration — {{patient.name}}
Cerebellar [yes / not]. Cataplexy [yes / not]. Course [puppy / other]. Breed [Cairn / other].

DDX:
1. Chromatolytic neuronal degeneration — **cerebellar. Cataplectic collapse**
2. Cairn Terriers. Printed young-puppy paraparesis stays on the page
3. Neurons in brain, spinal cord, and sensory ganglia stay on the page. Printed no treatment / euthanasia stay on the page
4. Not cmsd-only (249). Not SMA-only (234). Not CH-only (211). Not globoid-only (237)
5. Dog can fire. Cat does not fire. Bare Cairn / terrier does not fire

Do not: harvest a surgery table. Harvest euthanasia. Send a Cairn wobble home as CH. Call it cmsd-only. Call it SMA-only.
Do next: Name the degeneration. Cerebellar and cataplexy. △ Plumb.

### `ddx-msnd`

Multisystemic neuronal degeneration — {{patient.name}}
Behavior [abnormal / not]. Cerebellar [yes / not]. Breed [red-haired Cocker / Mini Poodle / other].

DDX:
1. Multisystemic neuronal degeneration — **abnormal behavior. Cerebellar**
2. Red-haired Cocker Spaniels. Brainstem nuclei stay on the page
3. Printed Mini Poodle 3–4 week rolling / opisthotonos stay on the page. Printed no treatment / euthanasia stay on the page
4. Not chrom-only (250). Not cmsd-only (249). Not NCL-only (240). Not CH-only (211)
5. Dog can fire. Cat does not fire. Bare Cocker / Poodle does not fire

Do not: harvest a surgery table. Harvest euthanasia. Send a Cocker wobble home as NCL. Call it chrom-only. Call it cmsd-only.
Do next: Name the degeneration. Behavior and cerebellar. △ Plumb.

### `ddx-mfe`

Familial cerebellar ataxia — {{patient.name}}
Blindness [yes / not]. Cerebellar [yes / not]. Breed [Bullmastiff / other]. Fission [named / not].

DDX:
1. Familial cerebellar ataxia — **blindness. Cerebellar**
2. Bullmastiffs. Mitochondrial fission encephalopathy stays on the page
3. Printed spongiform deep nuclei and abnormal myelin stay on the page. Printed no treatment / euthanasia stay on the page
4. Not msnd-only (251). Not hydro-only (209). Not CH-only (211). Not hereditary-ataxia-only (219)
5. Dog can fire. Cat does not fire. Bare Bullmastiff does not fire. Bare hydrocephalus does not fire

Do not: harvest a surgery table. Harvest euthanasia. Send a Bullmastiff home as hydro-only. Call it msnd-only. Call it CH-only.
Do next: Name the ataxia. Blindness and cerebellar. △ Plumb.

### `ddx-dalv`

Dalmatian leukodystrophy — {{patient.name}}
Vision [deficit / not]. Cavitation [yes / not]. Course [3–6 mo / other]. Breed [Dalmatian / other].

DDX:
1. Dalmatian leukodystrophy — **visual deficits. White-matter cavitation**
2. Very rare. Printed 3–6 month clock and tetraparesis stay on the page
3. Dilatation of ventricles and widespread myelin loss stay on the page. Printed no treatment / euthanasia stay on the page
4. Not mfe-only (252). Not hydro-only (209). Not NCL-only (240). Not Alexander-only (236)
5. Dog can fire. Cat does not fire. Bare Dalmatian does not fire. Bare leukodystrophy does not fire

Do not: harvest a surgery table. Harvest a 3–6 month clock. Harvest euthanasia. Send a Dalmatian home as hydro-only. Call it mfe-only. Call it NCL-only.
Do next: Name the leukodystrophy. Vision and cavitation. △ Plumb.

### `ddx-saxon`

Central axonopathy — {{patient.name}}
Tremors [yes / not]. Progressive [yes / not]. Breed [Scottish Terrier / other].

DDX:
1. Central axonopathy — **tremors. Progressive**
2. Scottish Terriers. Printed 10–12 week clock stays on the page
3. NAD-similar and diffuse white matter degeneration stay on the page. Printed paraparesis stays on the page. No treatment
4. Not dalv-only (253). Not NAD-only (216). Not Alexander-only (236). Not Boxer-axonopathy-only (222)
5. Dog can fire. Cat does not fire. Bare Scottish Terrier does not fire. Bare axonopathy does not fire

Do not: harvest a surgery table. Harvest a 10–12 week clock. Send a Scottish Terrier home as NAD-only. Call it dalv-only. Call it Alexander-only.
Do next: Name the axonopathy. Tremors and progressive. △ Plumb.

### `ddx-spong`

Spongiform degeneration — {{patient.name}}
Ataxia [yes / not]. Head tremor [yes / not]. Species [dog / cat]. Course [young / other].

DDX:
1. Spongiform degeneration — **ataxia. Head tremor**
2. Young dogs and cats. Named breeds stay on the page. Egyptian Mau / Burmese stay on the page
3. Spongy white or gray matter stays on the page. Printed mutation and poor-prognosis lines stay on the page
4. Not saxon-only (254). Not shaker-only (215). Not CH-only (211). Not Alexander-only (236)
5. Dog or cat can fire. Bare Labrador / Sheltie / Silky does not fire

Do not: harvest a surgery table. Send a young wobble home as CH. Call it saxon-only. Call it shaker-only.
Do next: Name the degeneration. Ataxia and head tremor. △ Plumb.

### `ddx-hqam`

Hereditary quadriplegia — {{patient.name}}
Amblyopia [yes / not]. Swimmer [yes / not]. Breed [Irish Setter / other]. Seizure [from birth / not].

DDX:
1. Hereditary quadriplegia — **amblyopia. Swimmers**
2. Irish Setters. AR, homozygous lethal. Printed birth-seizure / nystagmus stay on the page
3. Printed no treatment / euthanasia stay on the page. Packet 116 still owns crash-cart numbers
4. Not spong-only (255). Not NCL-only (240). Not MFE-only (252). Not 116-only
5. Dog can fire. Cat does not fire. Bare Setter does not fire. Bare swimmer does not fire

Do not: harvest a surgery table. Harvest euthanasia. Copy a 116 table. Send a Setter home as NCL. Call it spong-only.
Do next: Name the quadriplegia. Amblyopia and swimmers. △ Plumb. Do not copy a 116 table.

### `ddx-ahe`

Alaskan Husky encephalopathy — {{patient.name}}
Acute ataxia [yes / not]. Blindness [yes / not]. Breed [Husky / Yorkie / other]. Leigh-like [named / not].

DDX:
1. Alaskan Husky encephalopathy — **acute ataxia. Blindness**
2. Leigh-like. Printed SLC19A3 and 7-month to 2.5-year clock stay on the page
3. Printed Yorkie similar without a named mutation stays on the page. Packet 116 still owns crash-cart numbers
4. Not hqam-only (256). Not NCL-only (240). Not MFE-only (252). Not 116-only
5. Dog can fire. Cat does not fire. Bare Husky / Yorkie does not fire

Do not: harvest a surgery table. Harvest a 7-month or 2.5-year clock. Harvest thiamine. Copy a 116 table. Send a Husky home as NCL. Call it hqam-only.
Do next: Name the encephalopathy. Acute ataxia and blindness. △ Plumb. Do not copy a 116 table.

### `ddx-deen`

Degenerative encephalopathy — {{patient.name}}
REM sleep disorder [yes / not]. Anxiety [yes / not]. Breed [Toller / other]. Genetic test [offered / not].

DDX:
1. Degenerative encephalopathy — **REM sleep disorder. Anxiety**
2. Printed 2-month to 5-year clock, caudate, and OCD stay on the page
3. Printed guarded prognosis and antiepileptic medications might help stay on the page. Packet 116 still owns crash-cart numbers
4. Not ahe-only (257). Not hqam-only (256). Not NCL-only (240). Not 116-only
5. Dog can fire. Cat does not fire. Bare Toller does not fire

Do not: harvest a surgery table. Harvest a 2-month or 5-year clock. Harvest an AED table. Copy a 116 table. Send a Toller home as AHE. Call it ahe-only.
Do next: Name the encephalopathy. REM sleep and anxiety. △ Plumb. Do not copy a 116 table.

### `ddx-l2hga`

L-2-hydroxyglutaric aciduria — {{patient.name}}
Aggression [yes / not]. Hyperactivity [yes / not]. Breed [Yorkie / Staffie / WHWT / other]. Urine organic acids [sent / not].

DDX:
1. L-2-hydroxyglutaric aciduria — **aggression. Hyperactivity**
2. Printed L2HGDH, urine organic acids, and 8-month clock stay on the page
3. Printed mutation not described in WHWT stays on the page. Packet 116 still owns crash-cart numbers
4. Not deen-only (258). Not ahe-only (257). Not NCL-only (240). Not 116-only
5. Dog can fire. Cat does not fire. Bare Yorkie / Staffie / WHWT do not fire

Do not: harvest a surgery table. Harvest an 8-month clock. Harvest L2HGDH. Copy a 116 table. Send a Yorkie home as AHE. Call it deen-only.
Do next: Name the aciduria. Aggression and hyperactivity. △ Plumb. Do not copy a 116 table.

### `ddx-nepo`

Neonatal encephalopathy — {{patient.name}}
Stunted [yes / not]. Weak from birth [yes / not]. Breed [Standard Poodle / other]. Genetic test [offered / not].

DDX:
1. Neonatal encephalopathy — **stunted. Weak from birth**
2. Printed ATF2 and 4–5 week clock stay on the page
3. Printed fatal and genetic test stay on the page. Packet 116 still owns crash-cart numbers
4. Not l2hga-only (259). Not IE-only (202). Not NME-only (207). Not hydro-only (209). Not 116-only
5. Dog can fire. Cat does not fire. Bare Poodle does not fire

Do not: harvest a surgery table. Harvest a 4–5 week clock. Harvest ATF2. Copy a 116 table. Send a Poodle home as IE. Call it l2hga-only.
Do next: Name the encephalopathy. Stunted and weak from birth. △ Plumb. Do not copy a 116 table.

### `ddx-liss`

Lissencephaly — {{patient.name}}
Mild behavior [yes / not]. Smooth gyri [yes / not]. Breed [Lhasa / Pekingese / Kelpie / Korat / other]. CH association [named / not].

DDX:
1. Lissencephaly — **mild behavior. Smooth gyri**
2. Printed Lhasa / Pekingese / Kelpie and Korat microencephaly stay on the page
3. Printed CH association stays on the page. Packet 211 still owns CH. Packet 116 still owns crash-cart numbers
4. Not nepo-only (260). Not hydro-only (209). Not hydran-only (210). Not NME-only (207). Not 116-only
5. Dog or cat can fire. Bare Lhasa / Pekingese / Kelpie do not fire

Do not: harvest a surgery table. Harvest a hydro table. Copy a 116 table. Send a Lhasa home as IE. Call it nepo-only.
Do next: Name the lissencephaly. Mild behavior and smooth gyri. △ Plumb. Do not copy a 116 table.

### `ddx-pend`

Pendular nystagmus — {{patient.name}}
Visual pathway [yes / not]. Fast/slow phase [none / present]. Breed [Siamese / Himalayan / Persian / other]. Other neuro signs [none / yes].

DDX:
1. Pendular nystagmus — **visual pathway. No clinical importance**
2. Printed no fast or slow phase and pendulum-like arcs stay on the page
3. Printed nonprogressive. Packet 137 still owns bare nystagmus / vestibular. Packet 116 still owns crash-cart numbers
4. Not liss-only (261). Not oto-only (208). Not 137-only. Not 116-only
5. Cat can fire. Dog does not fire. Bare Siamese / nystagmus do not fire

Do not: harvest a surgery table. Harvest a vestibular table. Copy a 116 table. Send a Siamese home as oto. Call it liss-only.
Do next: Name the nystagmus. Visual pathway and no clinical importance. △ Plumb. Do not copy a 116 table.

### `ddx-deaf`

Congenital deafness — {{patient.name}}
Pigment-associated [yes / not / Doberman-Puli not]. Breed [Dalmatian / Doberman / Puli / other]. White cat blue eye [yes / not]. BAER [offered / not].

DDX:
1. Congenital deafness — **pigment-associated. BAER**
2. Printed Dalmatian-first breed list and Doberman/Puli not-pigment-associated stay on the page
3. Printed blue-eye white cats stay on the page. Packet 253 still owns DALV. Packet 116 still owns crash-cart numbers
4. Not pend-only (262). Not dalv-only (253). Not liss-only (261). Not 116-only
5. Dog or cat can fire. Bare Dalmatian / bare deaf do not fire

Do not: harvest a surgery table. Harvest a BAER table. Copy a 116 table. Send a Dalmatian home as DALV. Call it pend-only.
Do next: Name the deafness. Pigment-associated and BAER. △ Plumb. Do not copy a 116 table.

### `ddx-poly`

Polymicrogyria — {{patient.name}}
Visual disturbances [yes / not]. Extra gyri [yes / not]. Breed [Standard Poodle / other]. Ventricles [asymmetric / not / not imaged].

DDX:
1. Polymicrogyria — **visual disturbances. Extra gyri**
2. Printed smaller and more numerous gyri stay on the page
3. Printed ventriculomegaly / hydrocephalus stay on the page. Packet 209 still owns hydro. Packet 116 still owns crash-cart numbers
4. Not deaf-only (263). Not liss-only (261). Not nepo-only (260). Not 116-only
5. Dog can fire. Cat does not fire. Bare Poodle / bare gyri do not fire

Do not: harvest a surgery table. Harvest a hydro table. Copy a 116 table. Send a Poodle home as NEPO. Call it liss-only.
Do next: Name the gyri. Visual disturbances and extra gyri. △ Plumb. Do not copy a 116 table.

### `ddx-pdys`

Paroxysmal dyskinesia — {{patient.name}}
Conscious during episode [yes / not]. Autonomic signs [none / yes]. Breed [Wheaten / Cavalier / Border Terrier / Chinook / other]. Duration [minutes / hours].

DDX:
1. Paroxysmal dyskinesia — **conscious. No autonomic signs**
2. Printed episodic falling / Spike's disease stay on the page. Printed PIGN / BCAN stay on the page
3. Printed minutes-to-hours clock stays on the page. Packet 116 still owns crash-cart numbers
4. Not poly-only (264). Not IE-only (202). Not 116-only
5. Dog can fire. Cat does not fire. Bare Cavalier / Wheaten / Border Terrier do not fire

Do not: harvest a surgery table. Copy a 116 table. Send a Cavalier home as IE. Call it poly-only.
Do next: Name the dyskinesia. Conscious and no autonomic signs. △ Plumb. Do not copy a 116 table.

### `ddx-narc`

Narcolepsy — {{patient.name}}
Conserved consciousness [yes / not]. Excitement trigger [yes / not]. Cataplexy [yes / not]. Breed [Doberman / Labrador / Dachshund / other / cat].

DDX:
1. Narcolepsy — **conserved consciousness. Excitement**
2. Printed Hcrtr2 / flaccid paralysis / cataplexy stay on the page. Printed differentiate from syncope stays on the page
3. Printed physostigmine and imipramine stay on the page. Packet 135 still owns puppy hypoglycemia. Packet 116 still owns crash-cart numbers
4. Not pdys-only (265). Not chrom-only (250). Not IE-only (202). Not 116-only
5. Dog or cat can fire. Bare Doberman / Labrador / Dachshund do not fire. Bare collapse / syncope do not fire

Do not: harvest a surgery table. Harvest a physostigmine table. Harvest an imipramine table. Copy a 116 table. Send a Doberman home as IE. Call it pdys-only.
Do next: Name the narcolepsy. Conserved consciousness and excitement. △ Plumb. Do not copy a 116 table.

### `ddx-dandy`

Dandy-Walker — {{patient.name}}
Vermis hypoplasia [yes / not]. Fourth ventricle cystlike [yes / not]. Breed [Eurasier / Toy Fox Terrier / other].

DDX:
1. Dandy-Walker — **vermis hypoplasia. Fourth ventricle**
2. Printed VLDLR / familial / Eurasier / Toy Fox Terrier stay on the page. Printed hydrocephalus stays on the page
3. Packet 211 still owns named cerebellar hypoplasia. Packet 209 still owns named hydrocephalus. Packet 116 still owns crash-cart numbers
4. Not ch-only (211). Not hydro-only (209). Not COMS-only (212). Not 116-only
5. Dog can fire. Cat does not fire. Bare Eurasier / Toy Fox Terrier do not fire

Do not: harvest a surgery table. Harvest a hydro table. Harvest a COMS gabapentin table. Copy a 116 table. Send a Eurasier home as CH. Call it ch-only.
Do next: Name the Dandy-Walker. Vermis and fourth ventricle. △ Plumb. Do not copy a 116 table.

### `ddx-conglp`

Congenital laryngeal paralysis — {{patient.name}}
Young dog [yes / not]. Laryngoscopy [yes / not]. Neuropathy [none / Dalmatian-Pyrenees / other]. Breed [Bouvier / Husky / Rottweiler / Bull Terrier / other].

DDX:
1. Congenital laryngeal paralysis — **young dog, not GOLPP**
2. Printed Bouvier AD / Husky / Rottweiler / Bull Terrier under-one-year stay on the page
3. Printed Dalmatian / Pyrenees neuropathy and laryngoscopy stay on the page. Packet 134 still owns GOLPP oxygen and not-Lasix
4. Not golpp-only (134). Not 134-only
5. Dog can fire. Cat does not fire. Bare laryngeal paralysis / stridor do not fire

Do not: harvest a surgery table. Harvest a tie-back table. Copy a 134 table. Send a Bouvier home as GOLPP. Call it golpp-only.
Do next: Name the congenital laryngeal paralysis. Young dog, not GOLPP. △ Plumb. Do not copy a 134 table.

### `ddx-cmg`

Congenital myasthenia — {{patient.name}}
Exercise-induced weakness [yes / not]. Circulating AChR antibody [none / present / pending]. Megaesophagus [yes / not]. Species [dog / cat].

DDX:
1. Congenital myasthenia — **exercise-induced weakness. No circulating antibody**
2. Printed CHRNE / CHAT / COLQ stay on the page. Printed 5–10 week dog / 10–16 week cat clocks stay on the page
3. Printed megaesophagus, cat ventroflexion, pyridostigmine, and Labrador anticholinergic-worsen stay on the page. Packet 163 still owns fulminant / acquired MG
4. Not fulminant-only (163). Not 163-only. Not 268-only
5. Dog or cat can fire. Bare myasthenia / megaesophagus / Labrador do not fire

Do not: harvest a surgery table. Harvest a pyridostigmine table. Harvest a Tensilon table. Copy a 163 table. Send a Labrador home as acquired MG. Call it fulminant-only.
Do next: Name the congenital myasthenia. Exercise-induced weakness. No circulating antibody. △ Plumb. Do not copy a 163 table.

### `ddx-cmyo`

Congenital myoclonus — {{patient.name}}
Stimulus-induced hypertonicity [yes / not]. Relaxed at rest [yes / not]. Breed [Labrador / other].

DDX:
1. Congenital myoclonus — **stimulus-induced hypertonicity. Relaxed at rest**
2. Printed familial reflex myoclonus / extensor rigidity with movement stay on the page
3. Printed diazepam and clonazepam not effective stay on the page. Packet 244 still owns Lafora. Packet 116 still owns crash-cart numbers
4. Not lafora-only (244). Not cmg-only (269). Not 116-only
5. Dog can fire. Cat does not fire. Bare Labrador / bare myoclonus do not fire

Do not: harvest a surgery table. Harvest a diazepam table. Harvest a clonazepam table. Copy a 116 table. Send a Labrador home as Lafora. Call it lafora-only.
Do next: Name the congenital myoclonus. Stimulus-induced. Relaxed at rest. △ Plumb. Do not copy a 116 table.

### `ddx-cmega`

Congenital megaesophagus — {{patient.name}}
Regurgitation [yes / not]. Aspiration pneumonia [yes / not]. Breed [Wire Fox / Mini Schnauzer / Siamese / other].

DDX:
1. Congenital megaesophagus — **regurgitation. Aspiration pneumonia**
2. Printed Wire Fox / Mini Schnauzer and possible GSD / Dane / Setter / Newf / Shar-Pei / Greyhound / Siamese stay on the page
3. Printed sildenafil stays on the page. Packet 163 still owns fulminant / acquired MG. Packet 269 still owns congenital myasthenia
4. Not 163-only. Not cmg-only (269). Not 270-only
5. Dog or cat can fire. Bare megaesophagus / regurgitation / Schnauzer do not fire

Do not: harvest a surgery table. Harvest a sildenafil table. Copy a 163 table. Send a Schnauzer home as acquired MG. Call it 163-only.
Do next: Name the congenital megaesophagus. Regurgitation and aspiration. △ Plumb. Do not copy a 163 table.

### `ddx-leon`

Leonberger polyneuropathy — {{patient.name}}
Distal neuropathy [yes / not]. High-stepping gait [yes / not]. Bark change [yes / not].

DDX:
1. Leonberger polyneuropathy — **distal neuropathy. High-stepping gait**
2. Printed 1–9 year clock / change in bark / dyspnea stay on the page
3. Printed no treatment, X-linked pedigree, and UC San Diego genetic test stay on the page. Packet 268 still owns congenital LP. Packet 134 still owns GOLPP
4. Not golpp-only (134). Not 268-only. Not 271-only
5. Dog can fire. Cat does not fire. Bare Leonberger / polyneuropathy / high-stepping do not fire

Do not: harvest a surgery table. Harvest a 1–9 year clock. Copy a 268 table. Send a Leonberger home as GOLPP. Call it golpp-only.
Do next: Name the Leonberger polyneuropathy. Distal neuropathy. High-stepping gait. △ Plumb. Do not copy a 268 table.

### `ddx-tmhn`

Hypertrophic neuropathy — {{patient.name}}
Hypotonia [yes / not]. Sensory preserved [yes / not]. Breed [Tibetan Mastiff / other].

DDX:
1. Hypertrophic neuropathy — **hypotonia. Sensory preserved**
2. Printed Tibetan Mastiff AR / 7.5–10 week clock stay on the page
3. Printed marked hyporeflexia, demyelination / remyelination, may stabilize and remain weak stay on the page. Packet 272 still owns Leonberger
4. Not leon-only (272). Not 271-only. Not 268-only
5. Dog can fire. Cat does not fire. Bare Tibetan Mastiff / hypotonia / hyporeflexia do not fire

Do not: harvest a surgery table. Harvest a 7.5–10 week clock. Copy a 272 table. Send a Mastiff home as Leonberger. Call it leon-only.
Do next: Name the hypertrophic neuropathy. Hypotonia. Sensory preserved. △ Plumb. Do not copy a 272 table.

### `ddx-hchylo`

Hyperchylomicronemia — {{patient.name}}
Cream of tomato soup [yes / not]. Low-fat diet [yes / not]. Triglyceride [high / not].

DDX:
1. Hyperchylomicronemia — **cream of tomato soup. Low-fat diet**
2. Printed LPL / high cholesterol and triglyceride / 8-month clock stay on the page
3. Printed lipid granules in nerves stay on the page. Packet 178 still owns PLE. Packet 273 still owns hypertrophic neuropathy
4. Not ple-only (178). Not 273-only. Not 272-only
5. Cat can fire. Dog does not fire. Bare hyperlipidemia / low-fat / triglyceride do not fire

Do not: harvest a surgery table. Harvest an 8-month clock. Harvest a low-fat recipe. Copy a 273 table. Send a cat home as PLE. Call it ple-only.
Do next: Name the hyperchylomicronemia. Cream of tomato soup. Low-fat diet. △ Plumb. Do not copy a 273 table.

### `ddx-mls`

Musladin-Lueke — {{patient.name}}
Tiptoe posture [yes / not]. Thickened ear cartilage [yes / not]. Wide-set eyes [yes / not].

DDX:
1. Musladin-Lueke — **tiptoe posture. Thickened ear cartilage**
2. Printed ADAMTSL2 / muscle fibrosis and contractures / shortly after birth stay on the page
3. Printed wide-set eyes and seizures stay on the page. Packet 274 still owns hyperchylomicronemia. Packet 116 still owns seizures
4. Not 274-only. Not 273-only. Not 116-only
5. Dog can fire. Cat does not fire. Bare Beagle / tiptoe / seizure do not fire

Do not: harvest a surgery table. Harvest ADAMTSL2. Harvest a seizure table. Copy a 274 table. Send a Beagle home as hyperchylomicronemia. Call it 274-only.
Do next: Name the Musladin-Lueke. Tiptoe posture. Thickened ear cartilage. △ Plumb. Do not copy a 274 table.

### `ddx-ampn`

Alaskan Malamute polyneuropathy — {{patient.name}}
Axonal necrosis [yes / not]. Muscle atrophy [yes / not]. Exercise intolerance [yes / not].

DDX:
1. Alaskan Malamute polyneuropathy — **axonal necrosis. Muscle atrophy**
2. Printed NDRG1 / 10–18 month clock / laryngeal paralysis stay on the page
3. Printed EMG fibrillation / positive sharp waves stay on the page. Packet 275 still owns Musladin-Lueke. Packet 268 still owns congenital LP. Packet 134 still owns GOLPP
4. Not 275-only. Not 272-only. Not 268-only
5. Dog can fire. Cat does not fire. Bare Malamute / polyneuropathy / laryngeal paralysis do not fire

Do not: harvest a surgery table. Harvest NDRG1. Harvest a 10–18 month clock. Copy a 275 table. Send a Malamute home as Musladin-Lueke. Call it 275-only.
Do next: Name the Alaskan Malamute polyneuropathy. Axonal necrosis. Muscle atrophy. △ Plumb. Do not copy a 275 table.

### `ddx-phox`

Primary hyperoxaluria — {{patient.name}}
Plantigrade stance [yes / not]. Oxalate in urine [yes / not]. Renal disease [yes / not].

DDX:
1. Primary hyperoxaluria — **plantigrade stance. Oxalate in urine**
2. Printed l-glyceric aciduria / AR neurofilament / 5–9 month cat and 3–4 week dog clocks stay on the page
3. Printed AGXT / GRHPR and no neurologic signs in dogs stay on the page. Packet 276 still owns AMPN. Packet 242 still owns glycogenosis
4. Not 276-only. Not 275-only. Not 242-only
5. Dog or cat can fire. Bare plantigrade / oxalate / Coton / Tibetan Spaniel do not fire

Do not: harvest a surgery table. Harvest AGXT. Harvest a 5–9 month clock. Harvest a 3–4 week clock. Copy a 276 table. Send a plantigrade patient home as glycogenosis. Call it 276-only.
Do next: Name the primary hyperoxaluria. Plantigrade stance. Oxalate in urine. △ Plumb. Do not copy a 276 table.

### `ddx-lhsn`

Longhaired Dachshund sensory neuropathy — {{patient.name}}
Pelvic limb ataxia [yes / not]. Self-mutilation [yes / not]. Pain sensation [depressed / not].

DDX:
1. Longhaired Dachshund sensory neuropathy — **pelvic limb ataxia. Self-mutilation**
2. Printed 8–12 week clock / urinary and GI disturbance stay on the page
3. Printed loss of myelinated fibers stay on the page. Packet 277 still owns primary hyperoxaluria. Packet 244 still owns Lafora. IVDD still owns dachshund TL
4. Not 277-only. Not 244-only. Not ivdd-only
5. Dog can fire. Cat does not fire. Bare Dachshund / ataxia / self-mutilation do not fire

Do not: harvest a surgery table. Harvest an 8–12 week clock. Copy a 277 table. Send a Dachshund home as IVDD. Call it 277-only.
Do next: Name the longhaired Dachshund sensory neuropathy. Pelvic limb ataxia. Self-mutilation. △ Plumb. Do not copy a 277 table.

### `ddx-bcsn`

Border Collie sensory neuropathy — {{patient.name}}
Lack of proprioception [yes / not]. Relentless [yes / not]. Ataxia [yes / not].

DDX:
1. Border Collie sensory neuropathy — **lack of proprioception. Relentless**
2. Printed AR / 5–7 month clock / abnormal sensory testing stay on the page
3. Printed FAM134B and euthanasia as the common end point stay on the page. Packet 278 still owns longhaired Dachshund SN. Packet 219 still owns hereditary ataxia
4. Not 278-only. Not 219-only. Not 277-only
5. Dog can fire. Cat does not fire. Bare Border Collie / ataxia / proprioception do not fire

Do not: harvest a surgery table. Harvest FAM134B. Harvest a 5–7 month clock. Copy a 278 table. Send a Border Collie home as hereditary ataxia. Call it 278-only.
Do next: Name the Border Collie sensory neuropathy. Lack of proprioception. Relentless. △ Plumb. Do not copy a 278 table.

### `ddx-psn`

Pointer sensory neuropathy — {{patient.name}}
Digit self-mutilation [yes / not]. Pelvic pain absent [yes / not]. Thoracic pain [depressed / not].

DDX:
1. Pointer sensory neuropathy — **digit self-mutilation. Pelvic pain absent**
2. Printed English Pointer AR / Shorthaired Pointer Europe / <6 month clock stay on the page
3. Printed dorsal-root-ganglia neuronal loss stay on the page. Packet 279 still owns Border Collie SN. Packet 278 still owns longhaired Dachshund SN
4. Not 279-only. Not 278-only. Not ivdd-only
5. Dog can fire. Cat does not fire. Bare Pointer / self-mutilation / digit do not fire

Do not: harvest a surgery table. Harvest a <6 month clock. Copy a 279 table. Send a Pointer home as longhaired Dachshund. Call it 279-only.
Do next: Name the Pointer sensory neuropathy. Digit self-mutilation. Pelvic pain absent. △ Plumb. Do not copy a 279 table.

### `ddx-bengpn`

Bengal polyneuropathy — {{patient.name}}
Relapsing [yes / not]. Demyelination [yes / not]. Plantigrade [yes / not].

DDX:
1. Bengal polyneuropathy — **relapsing. Demyelination**
2. Printed 3–44 month clock / plantigrade stance / stiff or stilted gait stay on the page
3. Printed remyelination and recovery / residual deficits / relapses stay on the page. Packet 280 still owns Pointer SN. Packet 277 still owns PHOX
4. Not 280-only. Not 277-only. Not 279-only
5. Cat can fire. Dog does not fire. Bare Bengal / plantigrade / polyneuropathy do not fire

Do not: harvest a surgery table. Harvest a 3–44 month clock. Copy a 280 table. Send a Bengal home as hyperoxaluria. Call it 280-only.
Do next: Name the Bengal polyneuropathy. Relapsing. Demyelination. △ Plumb. Do not copy a 280 table.

### `ddx-cpd`

Calcium phosphate — {{patient.name}}
C7 dorsal displacement [yes / not]. Not wobbler [yes / not]. Compressive myelopathy [yes / not].

DDX:
1. Calcium phosphate — **C7 dorsal displacement. Not wobbler**
2. Printed mineralization of soft tissues and bone deformity / 1–2 month clock stay on the page
3. Printed distinct from caudal cervical spondylomyelopathy stay on the page. Packet 223 still owns wobbler
4. Not wobbler-only. Not 281-only. Not 223-only
5. Dog can fire. Cat does not fire. Bare Great Dane / calcium / C7 / mineralization do not fire

Do not: harvest a surgery table. Harvest a 1–2 month clock. Copy a 281 table. Send a Great Dane home as wobbler. Call it wobbler-only.
Do next: Name the calcium phosphate. C7 dorsal displacement. Not wobbler. △ Plumb. Do not copy a 281 table.

### `ddx-lppn`

LPPN3 — {{patient.name}}
CNTNAP1 [yes / pending / not]. Laryngeal paralysis noted [yes / not]. Not calcium phosphate [yes / not].

DDX:
1. Laryngeal paralysis polyneuropathy / LPPN3 — **CNTNAP1. Not calcium phosphate**
2. Printed homozygous p.G937E / LMN / axonal degeneration / large nerve fiber loss stay on the page
3. Printed test even if laryngeal paralysis is not noted stays on the page. Packet 282 still owns calcium phosphate
4. Not 282-only. Not 134-only. Not 272-only
5. Dog can fire. Cat does not fire. Bare Great Dane / laryngeal paralysis / polyneuropathy / stridor do not fire

Do not: harvest a surgery table. Harvest a 1.5–1.8 year clock. Copy a 282 table. Send a Great Dane home as calcium phosphate. Call it 134-only.
Do next: Name the LPPN3. CNTNAP1. Not calcium phosphate. △ Plumb. Do not copy a 282 table.

### `ddx-pilose`

Experimental pilocarpine — {{patient.name}}
Temporal lobe model [yes / not]. Not diagnostic drops [yes / not].

DDX:
1. Experimental pilocarpine — **Temporal lobe model. Not diagnostic drops**
2. Printed convulsing / sub-convulsing tables stay on the page
3. Packet 169 still owns dilute diagnostic drops. Packet 116 still owns cluster / status
4. Not 169-only. Not 116-only
5. Dog or cat can fire. Horse does not fire. Bare pilocarpine / bare status do not fire

Do not: harvest a convulsing-dose table. Harvest a sub-convulsing table. Copy a 116 table. Send a research model home as 169. Call it 116-only.
Do next: Name the experimental pilocarpine. Temporal lobe model. Not diagnostic drops. △ Plumb. Do not copy a 116 table.

### `ddx-cmm1`

CMM1 — {{patient.name}}
EFNB3 frameshift [yes / not]. Not NKX2-8 dysraphism [yes / not].

DDX:
1. CMM1 — **EFNB3 frameshift. Not NKX2-8 dysraphism**
2. Printed c.643_644dup / 3 of 11 / saltatorial gait stay on the page
3. Packet 230 still owns NKX2-8 spinal dysraphism
4. Not 230-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Weimaraner / bunny-hop do not fire

Do not: harvest a 3–4 week clock. Harvest an 8-week euthanasia clock. Copy a 230 table. Send a Weimaraner home as NKX2-8 dysraphism. Call it 230-only.
Do next: Name the CMM1. EFNB3 frameshift. Not NKX2-8 dysraphism. △ Plumb. Do not copy a 230 table.

### `ddx-fam8a1`

FAM8A1 — {{patient.name}}
RBD with retention [yes / not]. Not Toller DEEN [yes / not].

DDX:
1. FAM8A1 — **FAM8A1 frameshift. RBD with retention. Not Toller DEEN**
2. Printed c.485_507del / urinary overflow / bilateral mydriasis stay on the page
3. Packet 258 still owns Toller DEEN. Packet 169 still owns Key-Gaskell. Packet 266 still owns narcolepsy
4. Not 258-only
5. Cat can fire. Dog does not fire. Horse does not fire. Bare Russian Blue / rem sleep / mydriasis do not fire

Do not: harvest a 23-bp table. Harvest a 1.5% allele-frequency table. Copy a 258 table. Send a Russian Blue home as Key-Gaskell. Call it 258-only.
Do next: Name the FAM8A1. RBD with retention. Not Toller DEEN. △ Plumb. Do not copy a 258 table.

### `ddx-rab24`

RAB24 — {{patient.name}}
RAB24 missense [yes / not]. Not MFE blindness [yes / not].

DDX:
1. RAB24 — **RAB24 missense. Not MFE blindness**
2. Printed c.239G>T / p.(Gly80Val) / MRI atrophy stay on the page
3. Packet 252 still owns familial cerebellar ataxia / MFE. Packet 213 still owns abiotrophy. Packet 219 still owns hereditary ataxia
4. Not 252-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare cerebellar ataxia / Gordon Setter / OES do not fire

Do not: harvest a 5-month clock. Harvest a 1576-genome table. Copy a 252 table. Send a bulldog-cross home as MFE. Call it 252-only.
Do next: Name the RAB24. Missense. Not MFE blindness. △ Plumb. Do not copy a 252 table.

### `ddx-ralgapa1`

RALGAPA1 — {{patient.name}}
RALGAPA1 deletion [yes / not]. Not RAB24 missense [yes / not].

DDX:
1. RALGAPA1 — **RALGAPA1 deletion. Not RAB24 missense**
2. Printed exon-35 deletion / Purkinje cytoplasmic granules stay on the page
3. Packet 287 still owns RAB24 missense. Packet 252 still owns MFE. Packet 255 still owns spongiform degeneration
4. Not 287-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Belgian Shepherd / cerebellar ataxia do not fire

Do not: harvest a 6-week clock. Harvest a 5-week euthanasia clock. Harvest a 5% carrier table. Copy a 287 table. Send a Belgian home as RAB24. Call it 287-only.
Do next: Name the RALGAPA1. Deletion. Not RAB24 missense. △ Plumb. Do not copy a 287 table.

### `ddx-sdca2`

SDCA2 — {{patient.name}}
ATP1B2 SINE [yes / not]. Not RALGAPA1 [yes / not].

DDX:
1. SDCA2 — **SDCA2. ATP1B2 SINE. Not RALGAPA1**
2. Printed 227-bp SINE / aberrant splicing stay on the page
3. Packet 288 still owns RALGAPA1. Packet 255 still owns unnamed spongiform degeneration. Packet 219 still owns KCNJ10 / SDCA1
4. Not 288-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Malinois / spongy degeneration / cerebellar ataxia do not fire

Do not: harvest a 227-bp table. Harvest a 10.6 Mb interval. Copy a 288 table. Send a Malinois home as RALGAPA1. Call it 288-only.
Do next: Name the SDCA2. ATP1B2 SINE. Not RALGAPA1. △ Plumb. Do not copy a 288 table.

### `ddx-selenop`

SELENOP — {{patient.name}}
SELENOP deletion [yes / not]. CACA [yes / not]. Not SDCA2 [yes / not].

DDX:
1. SELENOP — **SELENOP deletion. CACA. Not SDCA2**
2. Printed whole-gene deletion / CNS atrophy stay on the page
3. Packet 289 still owns SDCA2. Packet 288 still owns RALGAPA1. Packet 255 still owns unnamed spongiform degeneration
4. Not 289-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Belgian Shepherd / cerebellar ataxia do not fire

Do not: harvest a 2-week clock. Harvest a 30% selenium table. Copy a 289 table. Send a Belgian home as SDCA2. Call it 289-only.
Do next: Name the SELENOP. CACA. Not SDCA2. △ Plumb. Do not copy a 289 table.

### `ddx-kcnip4`

KCNIP4 — {{patient.name}}
KCNIP4 missense [yes / not]. Not SELENOP [yes / not].

DDX:
1. KCNIP4 — **KCNIP4 missense. Not SELENOP**
2. Printed g.88890674T>C / reduced protein stay on the page
3. Packet 290 still owns SELENOP. Packet 219 still owns KCNJ10 / hereditary ataxia. Packet 287 still owns RAB24
4. Not 290-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Buhund / cerebellar ataxia do not fire

Do not: harvest an 802-genome table. Harvest a 4-affected count. Copy a 290 table. Send a Buhund home as SELENOP. Call it 290-only.
Do next: Name the KCNIP4. Missense. Not SELENOP. △ Plumb. Do not copy a 290 table.

### `ddx-pnpla8`

PNPLA8 — {{patient.name}}
PNPLA8 frameshift [yes / not]. Not KCNIP4 [yes / not].

DDX:
1. PNPLA8 — **PNPLA8 frameshift. Not KCNIP4**
2. Printed c.1169_1170dupTT / His391PhefsTer394 stay on the page
3. Packet 291 still owns KCNIP4. Packet 219 still owns KCNJ10 / hereditary ataxia. Packet 290 still owns SELENOP
4. Not 291-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Australian Shepherd / hereditary ataxia do not fire

Do not: harvest a 4.7% carrier table. Harvest an 85-Aussie table. Copy a 291 table. Send an Aussie home as KCNIP4. Call it 291-only.
Do next: Name the PNPLA8. Frameshift. Not KCNIP4. △ Plumb. Do not copy a 291 table.

### `ddx-itpr1`

ITPR1 — {{patient.name}}
ITPR1 GAA expansion [yes / not]. Not PNPLA8 [yes / not].

DDX:
1. ITPR1 — **ITPR1 GAA expansion. Not PNPLA8**
2. Printed intron-35 GAA expansion stays on the page
3. Packet 292 still owns PNPLA8. Packet 219 still owns KCNJ10 / hereditary ataxia. Packet 291 still owns KCNIP4
4. Not 292-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Spinone / spinocerebellar ataxia do not fire

Do not: harvest a 4-month clock. Harvest a 1-year euthanasia table. Copy a 292 table. Send a Spinone home as PNPLA8. Call it 292-only.
Do next: Name the ITPR1. GAA expansion. Not PNPLA8. △ Plumb. Do not copy a 292 table.

### `ddx-sptbn2`

SPTBN2 — {{patient.name}}
SPTBN2 8-bp deletion [yes / not]. Not ITPR1 [yes / not].

DDX:
1. SPTBN2 — **SPTBN2 8-bp deletion. Not ITPR1**
2. Printed exon-29 8-bp deletion / β-III spectrin stay on the page
3. Packet 293 still owns ITPR1. Packet 213 still owns unnamed abiotrophy. Packet 217 still owns Bandera / GRM1
4. Not 293-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Beagle / cerebellar abiotrophy do not fire

Do not: harvest a 4-week clock. Harvest a 68-fold table. Copy a 293 table. Send a Beagle home as ITPR1. Call it 293-only.
Do next: Name the SPTBN2. 8-bp deletion. Not ITPR1. △ Plumb. Do not copy a 293 table.

### `ddx-sel1l`

SEL1L — {{patient.name}}
SEL1L missense [yes / not]. Not SPTBN2 [yes / not].

DDX:
1. SEL1L — **SEL1L missense. Not SPTBN2**
2. Printed c.1972T>C / Ser658Pro stay on the page
3. Packet 294 still owns SPTBN2. Packet 213 still owns unnamed abiotrophy. Packet 217 still owns Bandera / GRM1
4. Not 294-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Finnish Hound / cerebellar ataxia do not fire

Do not: harvest a 3-month clock. Harvest a 10% carrier table. Copy a 294 table. Send a Finnish Hound home as SPTBN2. Call it 294-only.
Do next: Name the SEL1L. Missense. Not SPTBN2. △ Plumb. Do not copy a 294 table.

### `ddx-atg4d`

ATG4D — {{patient.name}}
ATG4D missense [yes / not]. Not SEL1L [yes / not].

DDX:
1. ATG4D — **ATG4D missense. Not SEL1L**
2. Printed c.1288G>A / A430T stay on the page
3. Packet 295 still owns SEL1L. Packet 217 still owns Bandera / GRM1. Packet 213 still owns unnamed abiotrophy
4. Not 295-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Lagotto / cerebellar ataxia do not fire

Do not: harvest a 23-month clock. Harvest a 2300-Lagotto table. Copy a 295 table. Send a Lagotto home as SEL1L. Call it 295-only.
Do next: Name the ATG4D. Missense. Not SEL1L. △ Plumb. Do not copy a 295 table.

### `ddx-snx14`

SNX14 — {{patient.name}}
SNX14 splice donor [yes / not]. Not ATG4D [yes / not].

DDX:
1. SNX14 — **SNX14 splice donor. Not ATG4D**
2. Printed c.2653+1G>A / exon-26 splice donor stay on the page
3. Packet 296 still owns ATG4D. Packet 295 still owns SEL1L. Packet 213 still owns unnamed abiotrophy
4. Not 296-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Vizsla / cerebellar ataxia do not fire

Do not: harvest a 3-month clock. Harvest a 133-Vizsla table. Copy a 296 table. Send a Vizsla home as ATG4D. Call it 296-only.
Do next: Name the SNX14. Splice donor. Not ATG4D. △ Plumb. Do not copy a 296 table.

### `ddx-scn8a`

SCN8A — {{patient.name}}
SCN8A missense [yes / not]. Not SNX14 [yes / not].

DDX:
1. SCN8A — **SCN8A missense. Not SNX14**
2. Printed c.4898G>T / Gly1633Val stay on the page
3. Packet 297 still owns SNX14. Packet 219 still owns KCNJ10 / hereditary ataxia. Packet 296 still owns ATG4D
4. Not 297-only
5. Dog can fire. Cat does not fire. Horse does not fire. Bare Dachsbracke / spinocerebellar ataxia do not fire

Do not: harvest a 3-week clock. Harvest a 600-control table. Copy a 297 table. Send a Dachsbracke home as SNX14. Call it 297-only.
Do next: Name the SCN8A. Missense. Not SNX14. △ Plumb. Do not copy a 297 table.

### `ddx-hypothyroid`

Hypothyroidism — {{patient.name}}
Canine hypothyroidism [yes / not]. Not T4-alone [yes / not]. Sick euthyroid [yes / not]. Greyhound / sighthound [yes / not].

DDX:
1. Canine hypothyroidism — **Canine hypothyroidism. Not T4-alone**
2. Printed lymphocytic thyroiditis / idiopathic atrophy stay on the page
3. Nonthyroidal illness, glucocorticoids, phenobarbital, sulfonamides, Greyhound T4
4. Adult cat: usually iatrogenic after hyperthyroid treatment
5. Dog can fire. Cat can fire as iatrogenic. Horse does not fire. Bare Golden / lethargy / alopecia / T4 do not fire

Do not: harvest a 22-mcg table. Harvest an 80% cholesterol table. Copy a T4-alone table. Send a fat Golden home as hypothyroid on T4 alone. Harvest a 20–40% TSH table.
Do next: Name canine hypothyroidism. Not T4-alone. △ Plumb. Do not copy a levothyroxine table.

### `ddx-tt4levo`

Levothyroxine on TT4-alone — {{patient.name}}
Canine levothyroxine on TT4-alone [yes / not]. Not fT4-confirmed [yes / not]. Never-measured free T4 [yes / not]. Packet 299 hypothyroidism [ ]. Packet 185 IVDD [ ]. Packet 300 HAC [ ]. Weight-only dose-up [ ].

DDX:
1. Named levothyroxine / thyroxine plus total T4 / TT4 / slightly low T4 — **Canine levothyroxine on TT4-alone. Not fT4-confirmed**
2. Peterson JAVMA 1997 PMID 9394888: pair TT4 with fT4 / TSH. Dixon JSAP 1999 PMID 10088086 loc-adjacent. Stop treating a slightly low T4 as a start. △ Plumb
3. Packet 299 owns named hypothyroidism. Packet 185 owns IVDD. Packet 300 owns HAC. Packet 301 owns feline hyperthyroidism. On-treatment panel is monitoring, not a new diagnosis. Bare levothyroxine stays 299. Bare slightly low T4 stays dark. Paired free T4 without negation stays 299
4. Do not harvest a 22-mcg table. Do not raise levothyroxine for weight. Kantrowitz 2001 leftover NTI is 299. Kantrowitz 1999 leftover phenobarbital T4 is leftover anticonvulsant. Freudenberg 2026 leftover recency is not this loc. Bertin 2024 leftover equine thyroid is leftover horse
5. Dog or cat can fire. Horse does not fire. Dual never-measured free T4 still fires this loc. Dual paired free T4 stays 299. Dual hypothyroidism without levothyroxine-plus-TT4 language stays 299. Do not copy a levothyroxine table

Do not: harvest a 22-mcg table. Raise levothyroxine for weight. Treat leftover hypothyroidism-alone as this loc. Treat 299 as this loc. Treat a paired free T4 as this loc alone.
Do next: Name canine levothyroxine on TT4-alone. Not fT4-confirmed. △ Plumb. Packet 299 still owns named hypothyroidism. Do not copy a levothyroxine table.

### `ddx-hac`

Hyperadrenocorticism — {{patient.name}}
Canine hyperadrenocorticism [yes / not]. Not Cushing reflex [yes / not]. Sick / nonadrenal illness [yes / not]. Iatrogenic steroid [yes / not].

DDX:
1. Canine hyperadrenocorticism — **Canine hyperadrenocorticism. Not Cushing reflex**
2. LDDST is the screen when signs are present; 8-hour cortisol is the screen
3. UCCR at home excludes; a high UCCR is not a rule-in. ALP alone is not Cushing
4. ACTH stim is for iatrogenic HAC, not first-line spontaneous disease
5. Dog can fire. Cat can fire (uncommon; diabetes / fragile skin). Horse does not fire. Bare ALP / PU/PD / potbelly do not fire. Cushing reflex does not fire

Do not: harvest a UCCR table. Harvest an LDDST table. Copy a trilostane table. Send a panting Poodle home as Cushing on ALP alone. Harvest an 8-hour cutoff.
Do next: Name canine hyperadrenocorticism. Not Cushing reflex. △ Plumb. Do not copy a trilostane table.

### `ddx-hyperthyroid`

Hyperthyroidism — {{patient.name}}
Feline hyperthyroidism [yes / not]. Not a wellness T4 [yes / not]. Palpable nodule [yes / not]. CKD risk [yes / not]. Hypertension [yes / not].

DDX:
1. Feline hyperthyroidism — **Feline hyperthyroidism. Not a wellness T4**
2. High T4 in a clinically affected cat confirms. fT4 is not a screening test
3. Radioiodine is the curative conversation. Methimazole controls, does not cure
4. Treatment can unmask CKD. Measure BP (packet 172)
5. Cat can fire. Dog fires as carcinoma until proven otherwise. Horse does not fire. Bare weight loss / old cat / T4 do not fire

Do not: harvest a methimazole table. Harvest an I-131 table. Use PTU in cats. Send a skinny yowling cat home as old. Treat a one-time high T4 in a well cat.
Do next: Name feline hyperthyroidism. Not a wellness T4. △ Plumb. Do not copy a methimazole table.

### `ddx-felv`

FeLV / FIV — {{patient.name}}
FeLV antigen [pos / neg / pending]. FIV antibody [pos / neg / pending]. Not SNAP-alone [confirm / pending]. Kitten <6 mo [yes / not]. Vaccine history [FeLV / FIV / unknown].

DDX:
1. FeLV / FIV — **FeLV antigen, FIV antibody. Not SNAP-alone**
2. Confirm a positive, especially if well / low-risk. Tears and saliva are not FeLV samples
3. FeLV vaccine is not an antigen-positive. FIV vaccine antibodies can persist
4. Kitten FIV-positive may be maternal. Printed 6-month retest stays on the page
5. Cat can fire. Dog does not fire. Horse does not fire. Bare stomatitis / sick cat / SNAP do not fire

Do not: harvest a SNAP cutoff. Harvest an interferon table. Euthanize on one SNAP. Send a kitten FIV-positive home as infected. Call FeLV vaccine a positive antigen test.
Do next: Name FeLV antigen, FIV antibody. Not SNAP-alone. △ Plumb. Do not copy an interferon table.

### `ddx-vax`

Vaccination — {{patient.name}}
AAHA core vs non-core [yes / not]. Not a mL table [yes / not]. Lifestyle risk [yes / not]. Overdue / unknown [yes / not].

DDX:
1. Vaccination — **AAHA core vs non-core. Not a mL table**
2. Dog 2024: distemper, adenovirus, parvovirus, +/- parainfluenza, Leptospira, rabies are core
3. Cat 2020: FHV-1, FCV, FPV, rabies, FeLV if <1 year are core
4. Non-core is lifestyle. Test before FeLV vaccine. Vaccine reaction is epinephrine
5. Dog or cat can fire. Horse does not fire. Bare vaccine / unvaccinated / rabies-neuro do not fire

Do not: harvest a mL table. Harvest a 3-year clock. Harvest a distal-limb map. Copy the 2017 lepto-as-noncore line. Send a 16-week puppy home without the last core.
Do next: Name AAHA core vs non-core. Not a mL table. △ Plumb / label. Do not copy a site-sarcoma table.

### `ddx-itp`

Immune thrombocytopenia — {{patient.name}}
Canine ITP [yes / not]. Not Cavalier macrothrombocytopenia [yes / not]. Smear verified [yes / not]. Secondary trigger [tick / drug / neoplasia / none found]. Bleeding [yes / not].

DDX:
1. Immune thrombocytopenia — **Canine ITP. Not Cavalier macrothrombocytopenia**
2. Cavalier / terrier beta-1-tubulin macrothrombocytopenia is a count, not this list
3. Secondary ITP: vector-borne, drug, neoplasia. Mild thrombocytopenia is still lepto / ehrlichia
4. Evans is ITP plus IMHA. Vincristine is an adjunct with steroids, not a leftover
5. Dog or cat can fire. Horse does not fire. Bare petechiae / Cavalier / thrombocytopenia do not fire

Do not: harvest a 30k table. Harvest a vincristine table. Call Cavalier macrothrombocytopenia ITP. Call mild thrombocytopenia ITP. Treat a machine-low count without a smear. Vincristine an MDR1 herding dog as default. Start cyclosporine the same night as vincristine. Send petechiae home as fleas.
Do next: Name canine ITP. Not Cavalier macrothrombocytopenia. △ Plumb. Look for a secondary trigger. Do not copy a vincristine table.

### `ddx-diabetes`

Diabetes mellitus — {{patient.name}}
Canine diabetes [yes / not]. Not a stress glucose [yes / not]. Glucosuria [yes / not]. Fructosamine / home glucose [yes / not / pending]. Ketones [none / DKA / HHS].

DDX:
1. Diabetes mellitus — **Canine diabetes. Not a stress glucose**
2. Cat: stress hyperglycemia is not diabetes until fructosamine or a home glucose says it is
3. Glucosuria alone is Fanconi / proximal tubule until hyperglycemia is persistent
4. DKA and HHS are the decompensated gates. Dogs are insulin-dependent. Cats can remit
5. Dog or cat can fire. Horse does not fire. Bare PU/PD / hyperglycemia / DM-as-myelopathy do not fire

Do not: harvest a U/kg insulin table. Harvest a fructosamine cutoff. Diagnose diabetes on a stressed cat glucose. Diagnose on glucosuria alone. Call DKA a stable diabetic. Start oral glipizide as the dog default.
Do next: Name canine diabetes. Not a stress glucose. △ Plumb. Confirm persistent hyperglycemia with glucosuria. Do not copy a U/kg table.

### `ddx-lymphoma`

Lymphoma — {{patient.name}}
Canine lymphoma [yes / not]. Not a CHOP table [yes / not]. Cytology monomorphic [yes / mixed / pending]. Phenotype [B / T / unknown]. FeLV/FIV [cat / n/a]. HyperCa [yes / not].

DDX:
1. Lymphoma — **Canine lymphoma. Not a CHOP table**
2. Reactive / mixed node is not lymphoma. Small-cell still needs biopsy or PARR
3. HyperCa of malignancy is a second list. Do not DexSP before PTH/tissue
4. Cat: test FeLV/FIV. GI small-cell is not a crash CHOP. Indolent / T-zone is not a crash CHOP
5. Dog or cat can fire. Horse does not fire. Bare lymphadenopathy / Golden do not fire

Do not: harvest a CHOP table. Harvest a prednisone table. Start pred before tissue if you can still get a diagnosis. Call a mixed reactive node lymphoma. CHOP a small-cell GI cat as large-cell. Harvest a WHO stage table. Harvest an MST table.
Do next: Name canine lymphoma. Not a CHOP table. △ Plumb. Cytology of a monomorphic node can diagnose tonight. Do not copy a CHOP table.

### `ddx-mct`

Mast cell tumor — {{patient.name}}
Canine MCT [yes / not]. Not a grade table [yes / not]. FNA [yes / not]. Histopath grade [pending / low / high]. GI ulcer [yes / not]. Draining node [aspirated / not].

DDX:
1. Mast cell tumor — **Canine MCT. Not a grade table**
2. Cytology diagnoses. Histopath grades. Do not grade on the smear
3. GI ulcer from histamine. Do not add an NSAID. Do not squeeze the mass
4. Cat: Patnaik is not the cat system. Mastitis is the gland, not this list
5. Dog or cat can fire. Horse does not fire. Bare skin mass / Boxer do not fire

Do not: harvest a grade table. Harvest a 3-cm margin table. Grade MCT on cytology. Squeeze the mass as the night plan. Add an NSAID to a degranulating MCT. Harvest a Patnaik table. Harvest a vinblastine table.
Do next: Name canine MCT. Not a grade table. △ Plumb. FNA tonight. Grade is histopath. Look for GI ulcer. Do not copy a margin table.

### `ddx-agasaca`

Anal sac adenocarcinoma — {{patient.name}}
Canine AGASACA [yes / not]. Not hyperCa-alone [yes / not]. Rectal / sacs [done / not]. iCa [ ]. Sublumbar nodes [ ]. Hepatoid [not this list].

DDX:
1. Apocrine gland anal sac adenocarcinoma — **Canine AGASACA. Not hyperCa-alone**
2. Firm nonexpressible sac is a tumor until biopsy. Scooting / abscess is the other list
3. HyperCa of malignancy in the dog: lymphoma or this. Rectal the sacs
4. Hepatoid adenoma is castration-responsive. AGASACA is not
5. Dog can fire. Cat does not fire. Horse does not fire. Bare scooting / anal glands do not fire

Do not: harvest an MST table. Skip the rectal exam on a hyperCa dog. Call scooting AGASACA. Call a hepatoid adenoma AGASACA. Castrate AGASACA as the plan. Close calcium because you expressed the glands.
Do next: Name canine AGASACA. Not hyperCa-alone. △ Plumb. Rectal the sacs. Measure iCa. Do not copy an MST table.

### `ddx-melanoma`

Oral melanoma — {{patient.name}}
Canine oral melanoma [yes / not]. Not a dental tartar [yes / not]. Amelanotic [yes / not]. Nodes aspirated [yes / not / normal-sized]. Chest [rads / CT / not yet].

DDX:
1. Oral malignant melanoma — **Canine oral melanoma. Not a dental tartar**
2. Amelanotic is not an epulis. Pigmented is not tartar. Biopsy is the diagnosis
3. Aspirate mandibular nodes even if they feel normal. Chest before you cut
4. Dog oral triad: melanoma, SCC, fibrosarcoma. Cat oral melanoma is rare
5. Dog or cat can fire. Horse does not fire. Bare tartar / epulis / halitosis do not fire

Do not: harvest an MST table. Skip the nodes because they feel normal. Call amelanotic melanoma an epulis. Call tartar a pigmented mass. Harvest an Oncept table. Skip the chest film.
Do next: Name canine oral melanoma. Not a dental tartar. △ Plumb. Biopsy. Aspirate the nodes even if they feel normal. Chest before you cut.

### `ddx-oralscc`

Oral squamous cell carcinoma — {{patient.name}}
Feline oral SCC [yes / not]. Not a loose-tooth extraction [yes / not]. Jaw rads [yes / not]. Biopsy [yes / pending]. Sublingual / mandible [ ].

DDX:
1. Oral squamous cell carcinoma — **Feline oral SCC. Not a loose-tooth extraction**
2. The usual cat oral malignancy. Locally invasive into bone. Owner often thinks dental
3. Radiograph the jaw. Biopsy. Do not extract the tooth and send the jaw home
4. Dog: SCC is second after melanoma. Not oral melanoma (309). Not tartar
5. Dog or cat can fire. Horse does not fire. Bare tartar / loose tooth / hyperCa-SCC do not fire

Do not: harvest an MST table. Extract the tooth and send the jaw home. Call a loose tooth dental-only. Harvest a piroxicam table. Call this oral melanoma.
Do next: Name feline oral SCC. Not a loose-tooth extraction. △ Plumb. Radiograph the jaw. Biopsy. Do not copy an MST table.

### `ddx-hsa`

Hemangiosarcoma — {{patient.name}}
Canine hemangiosarcoma [yes / not]. Not a wait-and-see hemoabdomen [yes / not]. FAST [ ]. Chest [rads / CT / not yet]. Site [spleen / liver / right atrium / dermal]. Bleed [hemoabdomen / tamponade / none].

DDX:
1. Hemangiosarcoma — **Canine hemangiosarcoma. Not a wait-and-see hemoabdomen. Not pulmonary-nodules-alone**
2. Surgery is palliative to arrest hemorrhage. Splenectomy is the bleed conversation. Chest before you cut
3. Bare hemoabdomen is still the PCV/TS pair (120). Tamponade stays tamponade. Dermal solar is the other list
4. Do not use the letters HSA (human serum albumin). Not vitamin K unless rodenticide
5. Dog or cat can fire. Horse does not fire. Bare collapse / pale gums do not fire

Do not: harvest an MST table. Send named hemangiosarcoma home to wait. Call a splenic or cardiac mass pulmonary nodules. Harvest a doxorubicin table. Call dermal solar HSA the visceral crash.
Do next: Name canine hemangiosarcoma. Not a wait-and-see hemoabdomen. △ Plumb. FAST. Stage the chest before you cut. Do not copy an MST table.

### `ddx-mamca`

Mammary carcinoma — {{patient.name}}
Canine mammary carcinoma [yes / not]. Not a cyst-and-home [yes / not]. Histology [ ]. Chest [rads / CT / not yet]. Inflammatory [yes / not]. Intact [Y/N].

DDX:
1. Mammary carcinoma — **Canine mammary carcinoma. Not a cyst-and-home. Not pulmonary-nodules-alone**
2. FNA may not distinguish benign from malignant. Regard as potentially malignant. Histology. Stage the chest before you cut
3. Dogs: about half malignant. Cats: most malignant. Inflammatory mammary is not mastitis
4. Bare mastitis / mammary swelling stay the gland. Bare mammary tumor stays dark
5. Dog or cat can fire. Horse does not fire

Do not: harvest an MST table. Call FNA a benign rule-out. Call a mammary mass pulmonary nodules. Harvest an OHE table. Call inflammatory mammary carcinoma mastitis.
Do next: Name canine mammary carcinoma. Not a cyst-and-home. △ Plumb. Histology. Stage the chest before you cut. Do not copy an MST table.

### `ddx-ibd`

IBD vs GI lymphoma — {{patient.name}}
Feline IBD vs GI lymphoma [yes / not]. Not a steroid-responsive diarrhea [yes / not]. Diet trial [ ]. Deworm [ ]. Ileum biopsied [yes / not / pending]. PARR [ ].

DDX:
1. IBD vs GI lymphoma — **Feline IBD vs GI lymphoma. Not a steroid-responsive diarrhea**
2. Continuum in cats. Diet and deworm first if stable. Ileum if you biopsy. PARR is clonality
3. Endoscopic mucosa can miss lymphoma. Small-cell GI is not a crash CHOP (306)
4. Dogs: most chronic enteropathy is food-responsive. PLE is 178. Nodal lymphoma is 306
5. Dog or cat can fire. Horse does not fire. Bare vomiting / diarrhea do not fire

Do not: harvest a pred table. Harvest a chlorambucil table. Pred IBD first. Skip the ileum if you biopsy a cat. Treat endoscopic mucosa as a full-thickness rule-out.
Do next: Name feline IBD vs GI lymphoma. Not a steroid-responsive diarrhea. △ Plumb. Diet and deworm first if stable. Ileum if you biopsy. Do not copy a pred table.

### `ddx-ckd`

CKD — {{patient.name}}
Feline CKD [yes / not]. Not a fluids-only night [yes / not]. Stable / hydrated [yes / not]. Creatinine trend [ ]. SDMA [ ]. USG [ ]. UPC [ ]. BP [ ]. Imaging for obstruction [ ]. Urine culture [ ].

DDX:
1. CKD — **Feline CKD. Not a fluids-only night**
2. Stage after they are stable and hydrated. BP. UPC. Not every azotemic patient needs SQ fluids
3. Look for obstruction or UTI that decompensates. Packet 172 owns HTN. Packet 177 owns PLN. Packet 301 owns hyperT
4. Bare PU/PD stay dark. Bare creatinine / iris stay the azotemic-cat NSAID/DexSP gate
5. Dog or cat can fire. Horse does not fire

Do not: harvest an IRIS creatinine table. Harvest a phosphorus binder table. Call this a fluids-only night. Stage on one dehydrated creatinine. Skip BP and UPC.
Do next: Name feline CKD. Not a fluids-only night. △ Plumb. Stage a stable, hydrated patient. BP. UPC. Do not copy an IRIS creatinine table.

### `ddx-hyperca`

Hypercalcemia — {{patient.name}}
iCa [ ]  tCa [ ]  sample [anaerobic / air / frozen SST]. UTI [confirmed / no / pending]. PTH [ ]  PTHrP [ ]. Imaging [stones / mass / not yet].

DDX:
1. Idiopathic (most common in cats; exclusion)
2. Neoplasia (lymphoma + SCC in cats) — PTHrP negative does not rule out
3. CKD / hyperparathyroid / vitamin D / granuloma
4. Confirmed UTI is a second list, not the calcium explanation

Do not: close calcium because UTI grew. DexSP before PTH/tissue. Harvest a bisphosphonate or fluid table. Treat frozen-SST iCa as gospel. 14-day / FQ-first for sporadic cystitis.
Do next: two problem lists. Repeat iCa anaerobic. Image for CaOx. ISCAID 3–5 d if sporadic lower UTI. △ Plumb.

### `ddx-resp`

Dyspnea — {{patient.name}}
Oxygen / hands off first. Name the space before the syringe.

Pattern: inspiratory (upper) vs expiratory push/wheeze (bronchial / asthma) vs quiet restrictive (pleural) vs B-lines + big LA (CHF) vs pale (anemia) vs cold legs (FATE) vs vaccine/sting (anaphylaxis).

Dog + inspiratory stridor / voice change: use `ddx-larpar`. Not kennel cough. Not a Lasix cocktail.

DDX: CHF, asthma/bronchitis, pleural effusion, pneumothorax, aspiration, PTE, obstruction, anemia, ATE, anaphylaxis. Older-cat new cough: pneumonia still on the list.

Do not: stack Lasix + albuterol + DexSP. Do not wrestle for rads. Do not Lasix a quiet chest. Do not DexSP an azotemic cat. Do not harvest puff / terbutaline / DexSP tables. Do not send open-mouth home as anxiety. △ Plumb.

### `ddx-chf`

Shock type — {{patient.name}}
Hypovolemic vs cardiogenic vs distributive vs obstructive.

If cardiogenic: no shock-bolus-as-default. If hypovolemic: AAHA 2024 — bolus ≠ overnight drip. Reassess perfusion, electrolytes, UOP.
If distributive (anaphylaxis): epinephrine is the crash drug, not diphenhydramine / DexSP. Dog: liver/portal, hives may be absent. Cat: respiratory. Gallbladder halo is not pathognomonic — look at the heart.

### `ddx-anax`

Anaphylaxis — {{patient.name}}
{{patient.species}}. Trigger: [vaccine / sting / drug / food / unknown]. Hives [Y/N]. Collapse [Y/N].
Dog shock organ = liver / portal (GI). Cat = respiratory. Do not wait for skin signs.
Gallbladder halo [Y/N] — not pathognomonic (tamponade / right heart also). Heart FAST [ ].
Abdominal fluid: pair PCV/TS.
Do not: lead with diphenhydramine or DexSP. Do not harvest 2013 epi/fluid tables. No RECOVER high-dose epi. Azotemic cat: still no DexSP. △ crash-cart / Plumb.

### `ddx-hemo`

Hemoabdomen — {{patient.name}}
PCV/TS pair [abdomen vs peripheral]. Fast [ ].

DDX: ruptured mass (spleen/liver), trauma, coagulopathy (anticoagulant rodenticide), GDV-associated tear, ATE not this.
Vitamin K only if the rodenticide family is anticoagulant. Four families exist.

### `ddx-imha`

IMHA — {{patient.name}}
{{patient.species}}. Anemia [spun PCV]. SAT 4:1 [persists / disperses]. Smear monolayer [spherocytes dog only]. DAT [ ]. Bilirubin/Hb [ ]. TS [holds vs falls].
ACVIM 2019: immune destruction + hemolysis. Cats: do not use spherocytes as a criterion.
DDX: primary IMHA vs infectious vs zinc vs allium/Heinz vs blood loss vs microangiopathic.
Do not: pred garlic. Invent a PCV transfusion cutoff. DexSP if azotemic. Harvest 2013 immunosuppressant tables. Skip dog thromboprophylaxis conversation. Universal-donor cat blood. △ Plumb.

### `ddx-tbi`

Head trauma / TBI — {{patient.name}}
LOC [ ]. Pupils [ ]. Cushing (high BP + bradycardia) [Y/N]. Glucose [ ]. Volume status [ ].
Secondary injury. CPP = MAP − ICP. Steroids contraindicated.
Do not: DexSP. Hypotonic fluid. Mannitol while dry. Lasix for ICP. Harvest 2013 osmotic tables. Wait for a skull film.
Do next: oxygen, perfusion, glucose, head up / no neck pressure, serial neuro. Osmotic drug △ hospital / Plumb.

### `ddx-uroabd`

Uroabdomen — {{patient.name}}
Do not therapeutic-tap without paired fluid and serum creatinine and potassium.
DDX: uroabdomen vs ascites vs septic peritonitis vs hemoabdomen.
Soft non-tense + unilateral renomegaly is the kidney/ureter until those pairs say otherwise.

### `ddx-panc`

Pancreatitis — {{patient.name}}
Canine pancreatitis [yes / not]. Not a SNAP-alone [yes / not]. SNAP [negative / abnormal]  Spec PLI [ ]  AUS cranial [ ]  eating [ ].

DDX:
1. Pancreatitis — **Canine pancreatitis. Not a SNAP-alone**
2. Cluster: signs + imaging + pancreatic lipase. SNAP is a screen. Negative makes pancreatitis unlikely. Abnormal SNAP needs quantitative PLI
3. Do not diagnose on SNAP without signs and imaging. Do not start antibiotics for uncomplicated pancreatitis
4. Cats stay Forman: cluster, opioid, do not withhold food. Linear FB still on the list
5. Dogs fire. Horse does not fire. Bare vomiting / SNAP without the word pancreatitis stay dark

Do not: harvest a SNAP cutoff. Harvest a fluid table. Call this a SNAP-alone. Starve unless vomiting is uncontrolled despite antiemetic.
Do next: Name canine pancreatitis. Not a SNAP-alone. △ Plumb. Cluster: signs plus imaging plus quantitative PLI if SNAP is abnormal. Do not copy a SNAP cutoff.

Cat Forman extras: SNAP fPL weak/equivocal = abnormal SNAP, not a diagnosis and not a negative. Do not copy this SNAP onto a housemate. Do not withhold food (hepatic lipidosis). Opioids are the primary analgesics. Buprenorphine is adequate for most cats. Gabapentin does not replace the opioid for an acute bout. Sucralfate is coating, not pancreatitis therapy.

### `ddx-exocrine`

EPI — {{patient.name}}
Canine EPI [yes / not]. Not a bland-diet [yes / not]. TLI [ ]. Cobalamin [ ]. Folate [ ]. Eating [ ]. Stool volume [ ].

DDX:
1. EPI — **Canine EPI. Not a bland-diet**
2. Serum TLI is the diagnosis. Powder enzymes with food. Cobalamin in most dogs and almost all cats
3. Do not send named EPI home on chicken and rice without enzymes. Low-fat is not the fat-assimilation plan
4. Packet 178 owns PLE. Packet 316 owns named pancreatitis. Fecal elastase is not TLI
5. Dog or cat can fire. Horse does not fire. Bare diarrhea stay dark. Do not use the letters EPI (epinephrine)

Do not: harvest a TLI cutoff. Harvest an enzyme table. Call this a bland-diet. Use fecal elastase as TLI.
Do next: Name canine EPI. Not a bland-diet. △ Plumb. Serum TLI. Enzymes with food. Cobalamin. Do not copy a TLI cutoff.

### `ddx-tcoll`

Tracheal collapse — {{patient.name}}
Canine tracheal collapse [yes / not]. Not a Lasix night [yes / not]. Extra- vs intra-thoracic [ ]. Rads [ ]. Fluoroscopy [ ]. Weight [ ]. Pulmonary edema [yes / not].

DDX:
1. Collapse — **Canine tracheal collapse. Not a Lasix night**
2. Extra-thoracic is inspiratory. Intra-thoracic is expiratory. Rads can miss dynamic collapse. Fluoroscopy names the site
3. Weight, cool, less excitement. Medical first. Stent and rings are salvage and do not erase the cough
4. Packet 134 owns lar par. CHF owns pulmonary edema. Lasix waits for edema, not a honk
5. Dogs fire. Cat and horse do not fire. Bare cough stay dark

Do not: harvest a stent table. Harvest a cough-suppressant table. Call this a Lasix night. Lasix a honking Yorkie as CHF until pulmonary edema is the localization.
Do next: Name canine tracheal collapse. Not a Lasix night. △ Plumb. Oxygen. Cool. Weight. Do not copy a stent or hydrocodone table.

### `ddx-boas`

BOAS — {{patient.name}}
Canine BOAS [yes / not]. Not a wait-and-see stertor [yes / not]. Stenotic nares [ ]. Elongated palate [ ]. Everted saccules [ ]. Heat / obesity [ ]. Eating [ ].

DDX:
1. BOAS — **Canine BOAS. Not a wait-and-see stertor**
2. Nares you can see awake. Palate and saccules need anesthesia. Medical care does not fix the anatomy
3. Surgery when it interferes with breathing. Oxygen. Cool. Heat and obesity worsen
4. Packet 134 owns lar par. Packet 318 owns tracheal collapse. Bare stertor stay dark
5. Dog or cat can fire. Horse does not fire. Bare pug / bulldog stay the dystocia list

Do not: harvest a stenotic-nares grade table. Harvest a sedative table. Call this a wait-and-see stertor. Send named BOAS home as a cute snore.
Do next: Name canine BOAS. Not a wait-and-see stertor. △ Plumb. Oxygen. Cool. Surgery conversation. Do not copy a nares-grade table.

### `ddx-megaeso`

Megaesophagus — {{patient.name}}
Canine megaesophagus [yes / not]. Not a pneumonia-alone [yes / not]. Thoracic films [ ]. MG / Addison [ ]. Upright feeding [ ]. Respiratory signs [ ].

DDX:
1. Megaesophagus — **Canine megaesophagus. Not a pneumonia-alone**
2. Thoracic films: air, fluid, or food in a dilated esophagus. Adult workup looks for MG, Addison, lead, and a vascular ring
3. Idiopathic function is not fixed by surgery or a motility drug. Upright feeding. Respiratory signs may hide the esophagus
4. Packet 271 owns congenital. Packet 163 owns MG. Bare regurgitation stay dark
5. Dog or cat can fire. Horse does not fire. Do not send this home as kennel cough

Do not: harvest a barium table. Harvest a metoclopramide table. Call this a pneumonia-alone. Pour barium into a dog that already aspirates.
Do next: Name canine megaesophagus. Not a pneumonia-alone. △ Plumb. Upright feeding. Look for MG and Addison. Do not copy a barium table.

### `ddx-praa`

Vascular ring — {{patient.name}}
Canine vascular ring [yes / not]. Not a megaesophagus-alone [yes / not]. PRAA [ ]. Weaning regurg [ ]. Rightward trachea on DV/VD [ ]. CT before cut [ ].

DDX:
1. Vascular ring — **Canine vascular ring. Not a megaesophagus-alone**
2. Esophagus trapped at the heart base. Focal cranial-to-heart dilation is not generalized megaesophagus
3. Rightward tracheal deviation on DV/VD. CT before surgery. Transect the ligamentum. PDA if present is ligate-and-cut
4. Packet 320 owns named megaesophagus. Packet 271 owns congenital. Bare regurgitation stay dark
5. Dog or cat can fire. Horse does not fire. Do not send named PRAA home as weaning

Do not: harvest a barium table. Harvest a ligation table. Call this a megaesophagus-alone. Pour barium into a puppy that already aspirates.
Do next: Name canine vascular ring. Not a megaesophagus-alone. △ Plumb. Weaning regurg. Rightward trachea on DV/VD. CT before cut. Do not copy a ligation table.

### `ddx-esofb`

Esophageal FB — {{patient.name}}
Canine esophageal FB [yes / not]. Not a megaesophagus-alone [yes / not]. Bone / fishhook / needle / rawhide [ ]. Thoracic inlet / heart base / caudal esophagus [ ]. Perforation [ ]. Endoscopy [ ].

DDX:
1. Esophageal FB — **Canine esophageal FB. Not a megaesophagus-alone**
2. Lodge at the thoracic inlet, heart base, or caudal esophagus. Comes out tonight
3. Neck and chest films. Endoscopy first. Surgery if perforated or stuck. Stricture is the common late hit
4. Packet 320 owns named megaesophagus. Packet 321 owns PRAA. Linear string yank stays GI
5. Dog or cat can fire. Horse does not fire. Do not send this home as gagging

Do not: harvest a barium table. Harvest an endoscopic-retrieval table. Call this a megaesophagus-alone. Pour barium if perforation is on the list.
Do next: Name canine esophageal FB. Not a megaesophagus-alone. △ Plumb. Neck and chest films. Endoscopy conversation. Do not copy a retrieval table.

### `ddx-esostr`

Esophageal stricture — {{patient.name}}
Canine esophageal stricture [yes / not]. Not a megaesophagus-alone [yes / not]. After FB / anesthesia / doxy [ ]. Fluoro esophagram [ ]. Balloon [ ]. Esophagitis [ ].

DDX:
1. Esophageal stricture — **Canine esophageal stricture. Not a megaesophagus-alone**
2. Pathologic narrowing. Most in the thorax. PRAA and a mass can mimic
3. Fluoro esophagram. Balloon first. Stents salvage. Surgery less successful. Treat the esophagitis
4. Packet 322 owns named esophageal FB. Packet 321 owns PRAA. Packet 320 owns named megaesophagus
5. Dog or cat can fire. Horse does not fire. Do not send this home as gagging

Do not: harvest a balloon-dilation table. Harvest a barium table. Call this a megaesophagus-alone. Copy a B-tube inflation table.
Do next: Name canine esophageal stricture. Not a megaesophagus-alone. △ Plumb. Fluoro esophagram. Balloon conversation. Do not copy a balloon-dilation table.

### `ddx-esophagitis`

Esophagitis — {{patient.name}}
Canine esophagitis [yes / not]. Not a megaesophagus-alone [yes / not]. FB / reflux / doxy [ ]. Endoscopy [ ]. Aspiration [ ]. Pain [ ].

DDX:
1. Esophagitis — **Canine esophagitis. Not a megaesophagus-alone**
2. Inflammation from FB, reflux after anesthesia, doxy, caustic, neoplasia, or Spirocerca. Cats: also calicivirus
3. Endoscopy over plain films. Acid suppression and mucosal protection stay on the page
4. Packet 323 owns named stricture. Packet 322 owns named esophageal FB. Packet 320 owns named megaesophagus
5. Dog or cat can fire. Horse does not fire. Do not send this home as gagging

Do not: harvest a sucralfate table. Harvest an omeprazole table. Call this a megaesophagus-alone. Copy a cisapride table.
Do next: Name canine esophagitis. Not a megaesophagus-alone. △ Plumb. Endoscopy. Look for FB, reflux, and doxy. Do not copy a sucralfate table.

### `ddx-cricoph`

Cricopharyngeal achalasia — {{patient.name}}
Canine cricopharyngeal achalasia [yes / not]. Not a megaesophagus-alone [yes / not]. Fluoro swallow [ ]. Nasal reflux [ ]. Aspiration [ ]. Myotomy / myectomy [ ].

DDX:
1. Cricopharyngeal achalasia — **Canine cricopharyngeal achalasia. Not a megaesophagus-alone**
2. UES fails to relax. Dysphagia is the hallmark. Nasal reflux. Weaning Spaniel overrepresented
3. Fluoro swallow. Barium retained in the caudal pharynx. Myotomy or myectomy. LES achalasia is megaesophagus
4. Packet 320 owns named megaesophagus. Packet 163 owns MG. Packet 321 owns PRAA. Bare dysphagia stay dark
5. Dogs fire. Cat does not fire. Horse does not fire. Do not send this home as weaning

Do not: harvest a myectomy table. Harvest a barium table. Call this a megaesophagus-alone. Copy a 65-percent surgery table.
Do next: Name canine cricopharyngeal achalasia. Not a megaesophagus-alone. △ Plumb. Fluoro swallow. Myotomy/myectomy conversation. Do not copy a myectomy table.

### `ddx-hiatal`

Hiatal hernia — {{patient.name}}
Canine hiatal hernia [yes / not]. Not a megaesophagus-alone [yes / not]. Type I sliding [ ]. Fluoro [ ]. Esophagitis [ ]. BOAS [ ].

DDX:
1. Hiatal hernia — **Canine hiatal hernia. Not a megaesophagus-alone**
2. Type I sliding: LES and fundus displace into the thorax. Intermittent, so films can miss
3. Treat the esophagitis. Surgery is hiatal plication, esophagopexy, and left gastropexy
4. Packet 320 owns named megaesophagus. Packet 319 owns BOAS. Packet 324 owns esophagitis. Bare hernia stay umbilical/inguinal
5. Dog or cat can fire. Horse does not fire. Do not send this home as normal brachycephalic vomit

Do not: harvest a fundoplication table. Harvest a barium table. Call this a megaesophagus-alone. Treat a missed survey film as proof it is gone.
Do next: Name canine hiatal hernia. Not a megaesophagus-alone. △ Plumb. Fluoro. Treat the esophagitis. Do not copy a fundoplication table.

### `ddx-ppdh`

PPDH — {{patient.name}}
Canine PPDH [yes / not]. Not a hiatal-alone [yes / not]. Incidental vs signs [ ]. Thoracic films [ ]. Other congenital defects [ ]. Herniorrhaphy [ ].

DDX:
1. PPDH — **Canine PPDH. Not a hiatal-alone**
2. Failed septum transversum. Abdominal contents in the pericardial sac. Weimaraners and DLH
3. Incidental can watch. Signs: herniorrhaphy. Do not tap as tamponade
4. Packet 326 owns hiatal. Bare hernia stay umbilical/inguinal. Bare diaphragmatic hernia stay trauma
5. Dog or cat can fire. Horse does not fire. Do not send this home as a globoid heart

Do not: harvest a mesh table. Tap named PPDH as tamponade. Call this a hiatal-alone. Delay surgery when signs are present.
Do next: Name canine PPDH. Not a hiatal-alone. △ Plumb. Thoracic films. Incidental can watch. Signs: herniorrhaphy. Do not copy a mesh table.

### `ddx-dh`

Traumatic DH — {{patient.name}}
Canine traumatic DH [yes / not]. Not a PPDH-alone [yes / not]. Hit-by-car / trauma [ ]. Stomach in the chest [ ]. Oxygen first [ ]. Repair [ ].

DDX:
1. Traumatic DH — **Canine traumatic DH. Not a PPDH-alone**
2. Trauma more common in dogs. Acute dyspnea. Stomach in the thorax can bloat
3. Stabilize first: oxygen, then repair. Do not wait for films if crashing
4. Packet 327 owns PPDH. Packet 326 owns hiatal. Bare hernia stay umbilical/inguinal
5. Dog or cat can fire. Horse does not fire. Do not send this home as a bruise

Do not: harvest a re-expansion pulmonary edema table. Call this a PPDH-alone. Wait for films if crashing. Copy a re-expansion table as lobby law.
Do next: Name canine traumatic DH. Not a PPDH-alone. △ Plumb. Oxygen. Stabilize. Then repair. Do not copy a re-expansion table.

### `ddx-umbilical`

Umbilical hernia — {{patient.name}}
Canine umbilical hernia [yes / not]. Not a DH-alone [yes / not]. Reducible [ ]. Intestine vs fat [ ]. Cryptorchid [ ]. Close now vs at OHE [ ].

DDX:
1. Umbilical hernia — **Canine umbilical hernia. Not a DH-alone**
2. Ring, sac, contents. Fat or omentum, or intestine. Weimaraners, Pekingese, Basenjis, Airedales
3. Palpate. Close most to lower incarceration risk. Small ones at OHE
4. Packet 328 owns traumatic DH. Packet 327 owns PPDH. Bare hernia stay inguinal until named
5. Dog or cat can fire. Horse does not fire. Do not send this home as a cosmetic navel

Do not: harvest a mesh table. Call this a DH-alone. Ignore concurrent cryptorchidism. Copy a mesh table as lobby law.
Do next: Name canine umbilical hernia. Not a DH-alone. △ Plumb. Palpate. Close most. Small ones at OHE. Do not copy a mesh table.

### `ddx-inguinal`

Inguinal hernia — {{patient.name}}
Canine inguinal hernia [yes / not]. Not an umbilical-alone [yes / not]. Scrotal [ ]. Uterus in a bitch [ ]. Vomiting / strangulation [ ]. Close tonight [ ].

DDX:
1. Inguinal hernia — **Canine inguinal hernia. Not an umbilical-alone**
2. Quiet groin or scrotal bulge, or vomiting if bowel is strangulated. Bitches can herniate uterus
3. Palpate. Close. Strangulation is surgery tonight
4. Packet 329 owns umbilical. Bare hernia stay unnamed. Do not send this home as a lymph node
5. Dog or cat can fire. Horse does not fire. Do not copy a laparoscopic ring table

Do not: harvest a mesh table. Harvest a laparoscopic ring table. Call this an umbilical-alone. Forget the uterus in a bitch.
Do next: Name canine inguinal hernia. Not an umbilical-alone. △ Plumb. Palpate. Close. Strangulation is surgery tonight. Do not copy a mesh table.

### `ddx-linfb`

Linear FB — {{patient.name}}
Canine linear FB [yes / not]. Not an esophageal-FB-alone [yes / not]. Tongue-base anchor [ ]. Cut not yank [ ]. Plication [ ]. Surgery [ ].

DDX:
1. Linear FB — **Canine linear FB. Not an esophageal-FB-alone**
2. One end anchors at the tongue base or stomach. Peristalsis bunches bowel and saws the wall
3. Never yank. Cut the anchor. Endoscopy is not the linear plan
4. Packet 322 owns esophageal FB. Bare foreign body stay unnamed. Do not send this home as a hairball
5. Dog or cat can fire. Horse does not fire. Do not copy an enterotomy table

Do not: yank the visible string. Harvest an enterotomy table. Call this an esophageal-FB-alone. Use endoscopy as the linear plan.
Do next: Name canine linear FB. Not an esophageal-FB-alone. △ Plumb. Tongue base. Cut the anchor. Imaging. Surgery. Do not copy an enterotomy table.

### `ddx-intuss`

Intussusception — {{patient.name}}
Canine intussusception [yes / not]. Not a linear-FB-alone [yes / not]. Ileocecocolic [ ]. Target US [ ]. Parvo / parasites / FB [ ]. Reduce vs resect [ ].

DDX:
1. Intussusception — **Canine intussusception. Not a linear-FB-alone**
2. Ileocecocolic is the common site. Parasites, parvo, FB, or idiopathic. Target rings on US
3. Reduce or resect. Endoscopy is not the plan
4. Packet 331 owns linear FB. Bare foreign body stay unnamed. Do not send this home as AHDS
5. Dog or cat can fire. Horse does not fire. Do not copy a barium table

Do not: harvest a barium table. Harvest a 36–48 hour watch table. Call this a linear-FB-alone. Skip parvo in a young dog.
Do next: Name canine intussusception. Not a linear-FB-alone. △ Plumb. Target US. Reduce or resect. Do not copy a barium table.

### `ddx-mvolv`

Mesenteric volvulus — {{patient.name}}
Canine mesenteric volvulus [yes / not]. Not an intussusception-alone [yes / not]. Shock [ ]. Ileus vs rapid progression [ ]. GDV off the table [ ]. Explore now [ ].

DDX:
1. Mesenteric volvulus — **Canine mesenteric volvulus. Not an intussusception-alone**
2. Not GDV. Shock and a painful belly. Films look like ileus, then progress fast
3. The entire small bowel may already be dead. Fluids. Explore now
4. Packet 332 owns intussusception. GDV stays gastric. Bare volvulus stay unnamed
5. Dog or cat can fire. Horse does not fire. Do not copy a mortality table

Do not: harvest a mortality table. Call this an intussusception-alone. Send this home as ileus. Watch overnight like a gastric bloat.
Do next: Name canine mesenteric volvulus. Not an intussusception-alone. △ Plumb. Fluids. Explore now. Do not copy a mortality table.

### `ddx-pyloric`

Pyloric stenosis — {{patient.name}}
Canine pyloric stenosis [yes / not]. Not a GDV-alone [yes / not]. Congenital brachycephalic vs later small-breed [ ]. Vomit hours after meals [ ]. Contrast / endoscopy / biopsy [ ]. Surgery [ ].

DDX:
1. Pyloric stenosis — **Canine pyloric stenosis. Not a GDV-alone**
2. Hypertrophied pyloric muscle. Congenital in Boxer / Boston / English Bulldog. Later in Lhasa / Shih Tzu / Maltese
3. Contrast or endoscopy with biopsy. Surgery after esophagitis and dehydration are addressed
4. Packet 319 owns BOAS. GDV stays gastric. Packet 333 owns mesenteric volvulus. Bare stenosis stay unnamed
5. Dog or cat can fire. Horse does not fire. Do not copy a pyloroplasty table

Do not: harvest a pyloroplasty table. Call this a GDV-alone. Send this home as food bloat. Skip esophagitis and dehydration before surgery.
Do next: Name canine pyloric stenosis. Not a GDV-alone. △ Plumb. Contrast or endoscopy. Then surgery. Do not copy a pyloroplasty table.

### `ddx-gulcer`

Gastric ulcer — {{patient.name}}
Canine gastric ulcer [yes / not]. Not an Addison-alone [yes / not]. NSAID [ ]. Liver / MCT / neoplasia [ ]. Endoscopy [ ]. PPI over H2 [ ]. Perforation [ ].

DDX:
1. Gastric ulcer — **Canine gastric ulcer. Not an Addison-alone**
2. NSAID, neoplasia, and liver disease are the common dog causes. Addison is on the list, not the only list
3. Stop the NSAID. Endoscopy is the gold standard. PPI over H2. Do not combine H2 with a PPI
4. Packet 312 owns MCT. Addison stays Addison. Packet 334 owns pyloric stenosis. Bare ulcer stay cornea/mouth
5. Dog or cat can fire. Horse does not fire. Do not copy a sucralfate table

Do not: harvest a sucralfate table. Harvest an omeprazole table. Call this an Addison-alone. Stack NSAID with a steroid.
Do next: Name canine gastric ulcer. Not an Addison-alone. △ Plumb. Stop NSAID. Endoscopy. PPI over H2. Do not copy a sucralfate table.

### `ddx-giperf`

GI perforation — {{patient.name}}
Canine GI perforation [yes / not]. Not an ulcer-alone [yes / not]. Free gas / septic fluid [ ]. Shock [ ]. Explore [ ]. NSAID / ulcer source [ ].

DDX:
1. GI perforation — **Canine GI perforation. Not an ulcer-alone**
2. Pain, pallor, shock. Free gas or septic fluid. Surgery now. A PPI is not the perforation plan
3. Packet 335 owns non-perforated ulcer. Bile peritonitis stays 179. Bare perforation stay cornea
4. Do not tap as the treatment. Do not send this home on acid suppression
5. Dog or cat can fire. Horse does not fire. Do not copy a 60% mortality table

Do not: harvest a 60% mortality table. Call this an ulcer-alone. Send this home on acid suppression. Tap as the treatment.
Do next: Name canine GI perforation. Not an ulcer-alone. △ Plumb. Fluids. Explore. Lavage. Do not copy a mortality table.

### `ddx-gastritis`

Gastritis — {{patient.name}}
Canine gastritis [yes / not]. Not an ulcer-alone [yes / not]. Dietary indiscretion [ ]. Chronic / biopsy [ ]. Helicobacter with lesions [ ]. Ulcer / perforation [ ].

DDX:
1. Gastritis — **Canine gastritis. Not an ulcer-alone**
2. Vomiting and cranial abdominal pain. Acute is often dietary indiscretion. Chronic needs biopsy. PPI is not routine unless ulcer is suspected
3. Packet 335 owns ulcer. Packet 336 owns perforation. Helicobacter is common in healthy pets. Bare gastroenteritis stay unnamed
4. Do not treat incidental Helicobacter as H. pylori ulcer law. Do not send this home as AHDS
5. Dog or cat can fire. Horse does not fire. Do not copy a sucralfate table

Do not: harvest a sucralfate table. Harvest an omeprazole table. Call this an ulcer-alone. Treat Helicobacter because the organism is found in healthy pets.
Do next: Name canine gastritis. Not an ulcer-alone. △ Plumb. Supportive. Antiemetic. Biopsy for chronic. Do not copy a sucralfate table.

### `ddx-helico`

Helicobacter — {{patient.name}}
Canine Helicobacter infection [yes / not]. Not a gastritis-alone [yes / not]. Cytology / biopsy [ ]. Signs and gastric lesions [ ]. Incidental organism [ ]. Hygiene talk [ ].

DDX:
1. Helicobacter — **Canine Helicobacter infection. Not a gastritis-alone**
2. Common in healthy dogs and cats. A direct causative gastritis link is not established. Peptic ulceration is rare
3. Packet 337 owns gastritis without the organism. Treat only with signs and gastric lesions. Do not promise eradication
4. Zoonotic risk is uncertain. Recommend hygiene. Do not copy a 2–3 week antimicrobial table
5. Dog or cat can fire. Horse does not fire. Do not copy a triple-therapy table

Do not: harvest a triple-therapy table. Harvest an omeprazole table. Call this a gastritis-alone. Treat incidental Helicobacter as H. pylori ulcer law.
Do next: Name canine Helicobacter infection. Not a gastritis-alone. △ Plumb. Cytology or biopsy. Treat signs and lesions. Do not copy a triple-therapy table.

### `ddx-gastfb`

Gastric FB — {{patient.name}}
Canine gastric FB [yes / not]. Not a gastritis-alone [yes / not]. Endoscopy if gastric [ ]. Linear FB [ ]. Esophageal FB [ ]. Perforation / barium [ ].

DDX:
1. Gastric FB — **Canine gastric FB. Not a gastritis-alone**
2. Endoscopy can retrieve a gastric object. Endoscopy is not the linear-FB plan. Fluids. Films or US
3. Packet 331 owns linear FB. Packet 322 owns esophageal FB. Packet 337 owns gastritis. Bare foreign body stay unnamed
4. Do not yank. Do not push with a prokinetic. Do not use barium if perforation is on the list
5. Dog or cat can fire. Horse does not fire. Do not copy a 36–48 hour table

Do not: harvest a 36–48 hour watch table. Call this a gastritis-alone. Yank. Push with a prokinetic.
Do next: Name canine gastric FB. Not a gastritis-alone. △ Plumb. Fluids. Films or US. Endoscopy if gastric. Do not copy a 36–48 hour table.

### `ddx-intfb`

Intestinal FB — {{patient.name}}
Canine intestinal FB [yes / not]. Not a gastric-FB-alone [yes / not]. Past the pylorus [ ]. Explore [ ]. Linear FB [ ]. Perforation / barium [ ].

DDX:
1. Intestinal FB — **Canine intestinal FB. Not a gastric-FB-alone**
2. Endoscopy is not the distal-bowel plan. Explore if the object is past the pylorus. Fluids. Films or US
3. Packet 339 owns gastric FB. Packet 331 owns linear FB. Packet 322 owns esophageal FB. Bare foreign body stay unnamed
4. Do not yank. Do not milk a linear string. Do not use barium if perforation is on the list
5. Dog or cat can fire. Horse does not fire. Do not copy a 36–48 hour table

Do not: harvest a 36–48 hour watch table. Call this a gastric-FB-alone. Yank. Milk a linear string.
Do next: Name canine intestinal FB. Not a gastric-FB-alone. △ Plumb. Fluids. Films or US. Explore. Do not copy a 36–48 hour table.

### `ddx-colfb`

Colonic FB — {{patient.name}}
Canine colonic FB [yes / not]. Not an intestinal-FB-alone [yes / not]. Incidental [ ]. Causing signs [ ]. Endoscopy over colotomy [ ]. Constipation [ ].

DDX:
1. Colonic FB — **Canine colonic FB. Not an intestinal-FB-alone**
2. Often incidental. Usually does not need removal. If it is causing signs, endoscopy is preferred over opening the colon
3. Packet 340 owns intestinal FB. Packet 339 owns gastric FB. Packet 331 owns linear FB. Bare foreign body stay unnamed
4. Do not open the colon as the default. Do not send this home as constipation-alone
5. Dog or cat can fire. Horse does not fire. Do not copy a colotomy table

Do not: harvest a colotomy table. Call this an intestinal-FB-alone. Open the colon as the default. Send this home as constipation-alone.
Do next: Name canine colonic FB. Not an intestinal-FB-alone. △ Plumb. Fluids. Endoscopy if it is causing signs. Do not copy a colotomy table.

### `ddx-tricho`

Trichobezoar — {{patient.name}}
Feline trichobezoar [yes / not]. Not a gastric-FB-alone [yes / not]. Obstructing [ ]. Repeated vomiting [ ]. Films / US [ ]. Endoscopy or explore [ ].

DDX:
1. Trichobezoar — **Feline trichobezoar. Not a gastric-FB-alone**
2. Cats can obstruct on a hairball. Repeated vomiting is not a hairball-alone. Fluids. Films or US
3. Packet 339 owns gastric FB. Packet 340 owns intestinal FB. Packet 331 owns linear FB. Bare hairball stay unnamed
4. Do not send this home on mineral oil. Do not skip films because it is only hair
5. Dog or cat can fire. Horse does not fire. Do not copy a laxative table

Do not: harvest a laxative table. Harvest a mineral-oil table. Call this a gastric-FB-alone. Send this home on mineral oil.
Do next: Name feline trichobezoar. Not a gastric-FB-alone. △ Plumb. Fluids. Films or US. Endoscopy or explore if it obstructs. Do not copy a laxative table.

### `ddx-megacol`

Megacolon — {{patient.name}}
Feline megacolon [yes / not]. Not a colonic-FB-alone [yes / not]. Obstipation [ ]. Phosphate enema [ ]. Deobstipate under anesthesia [ ]. Colectomy talk [ ].

DDX:
1. Megacolon — **Feline megacolon. Not a colonic-FB-alone**
2. Obstipation cannot evacuate. Megacolon is a hypomotile dilated colon. Hydrate. Phosphate enemas are not for cats
3. Packet 341 owns colonic FB. Packet 315 owns CKD. Bare constipation stay unnamed. Long-standing megacolon is not a cisapride night
4. Oral mineral oil is an aspiration trap. Colectomy conversation if medical fails
5. Dog or cat can fire. Horse does not fire. Do not copy an enema table

Do not: harvest an enema table. Harvest a cisapride table. Call this a colonic-FB-alone. Give a phosphate enema to a cat.
Do next: Name feline megacolon. Not a colonic-FB-alone. △ Plumb. Hydrate. Deobstipate under anesthesia if needed. Do not copy an enema table.

### `ddx-colitis`

Colitis — {{patient.name}}
Feline colitis [yes / not]. Not a megacolon-alone [yes / not]. Large-bowel diarrhea [ ]. Fecal / deworm [ ]. Tritrichomonas [ ]. Diet trial [ ]. AHDS [ ].

DDX:
1. Colitis — **Feline colitis. Not a megacolon-alone**
2. Mucus, hematochezia, tenesmus, urgency. Deworm even if the fecal is negative. Diet trial if stable
3. Packet 343 owns megacolon. AHDS stays AHDS. Horse colitis stays equine. Sulfasalazine is not for cats
4. Do not shotgun antimicrobials onto every large-bowel night. Do not skip Tritrichomonas in a cat
5. Dog or cat can fire. Horse does not fire this loc. Do not copy a sulfasalazine table

Do not: harvest a sulfasalazine table. Harvest an enema table. Call this a megacolon-alone. Send this home as AHDS.
Do next: Name feline colitis. Not a megacolon-alone. △ Plumb. Fecal. Diet trial if stable. Deworm. Do not copy a sulfasalazine table.

### `ddx-tritrich`

Tritrichomonas — {{patient.name}}
Feline tritrichomonas [yes / not]. Not a colitis-alone [yes / not]. PCR [ ]. Fresh smear [ ]. Pentatrichomonas [ ]. Giardia [ ]. Ronidazole [ ].

DDX:
1. Tritrichomonas — **Feline tritrichomonas. Not a colitis-alone**
2. Typically large-bowel diarrhea in cats. PCR is the diagnosis conversation. A fresh smear is not species-specific
3. Packet 344 owns colitis without the organism. Cattle T. foetus stays reproductive. Do not call this Giardia-alone
4. Do not send this home as diet-responsive colitis. Do not treat a dry fecal smear as T. foetus
5. Cat can fire. Dog, horse, and cattle do not fire this loc. Do not copy a ronidazole table

Do not: harvest a ronidazole table. Call this a colitis-alone. Call this Giardia-alone. Treat a dry fecal smear as T. foetus.
Do next: Name feline tritrichomonas. Not a colitis-alone. △ Plumb. Very fresh smear or PCR. Do not copy a ronidazole table.

### `ddx-giardia`

Giardia — {{patient.name}}
Feline giardia [yes / not]. Not a tritrichomonas-alone [yes / not]. Several fecals / antigen [ ]. Fatty mucus stool [ ]. Tritrichomonas [ ]. AHDS [ ].

DDX:
1. Giardia — **Feline giardia. Not a tritrichomonas-alone**
2. Small-intestine malabsorption. Pale, fatty, mucus stool. Watery diarrhea and blood are unusual. Cysts shed intermittently
3. Packet 345 owns Tritrichomonas. Packet 344 owns colitis. Trophozoites are not trichomonads. Zoonotic transmission is relatively rare by assemblage
4. Hygiene. Bathe. Do not send this home as AHDS
5. Dog or cat can fire. Horse does not fire. Do not copy a fenbendazole table

Do not: harvest a fenbendazole table. Harvest a metronidazole table. Call this a tritrichomonas-alone. Confuse trophozoites with trichomonads.
Do next: Name feline giardia. Not a tritrichomonas-alone. △ Plumb. Several fecals or antigen. Hygiene. Bathe. Do not copy a fenbendazole table.

### `ddx-cryptosp`

Cryptosporidium — {{patient.name}}
Feline cryptosporidium [yes / not]. Not a giardia-alone [yes / not]. Acid-fast / PCR [ ]. Fluids [ ]. Giardia [ ]. AHDS [ ].

DDX:
1. Cryptosporidium — **Feline cryptosporidium. Not a giardia-alone**
2. Tiny acid-fast oocysts. A positive PCR is infection, not proof the diarrhea is from crypto. No fully effective drug
3. Packet 346 owns Giardia. Packet 345 owns Tritrichomonas. Zoonotic especially if immunocompromised. Hygiene
4. Supportive fluids and electrolytes. Do not send this home as AHDS
5. Dog or cat can fire. Horse does not fire. Do not copy a nitazoxanide table

Do not: harvest a nitazoxanide table. Harvest an azithromycin table. Harvest a paromomycin table. Copy a calf halofuginone table onto a cat. Call this a giardia-alone.
Do next: Name feline cryptosporidium. Not a giardia-alone. △ Plumb. Acid-fast smear or PCR. Fluids. Hygiene. Do not copy a nitazoxanide table.

### `ddx-doxyeso`

Doxycycline esophagus — {{patient.name}}
Feline doxycycline esophagitis [yes / not]. Not a stricture-alone [yes / not]. Dry-pill [yes / not]. Follow with food or water [ ]. Packet 323 stricture [ ]. Packet 324 esophagitis [ ].

DDX:
1. Doxycycline esophagus — **Feline doxycycline esophagitis. Not a stricture-alone**
2. Dry-pilling a tablet or capsule in a cat is esophageal erosion and can become a stricture. Follow solid doxycycline with food or water
3. Packet 323 owns named stricture without the drug. Packet 324 owns named esophagitis without the drug. Bare doxycycline stays dark
4. Do not copy a balloon table as if the drug did not matter. Do not send this home as gagging
5. Dog or cat can fire. Horse does not fire. Clindamycin dry-pill is not this loc. Do not copy a doxycycline table

Do not: harvest a doxycycline mg/kg table. Harvest a liquid-chase milliliter table. Dry-pill a cat. Call this a stricture-alone. Send named doxycycline esophagitis home as gagging.
Do next: Name feline doxycycline esophagitis. Not a stricture-alone. △ Plumb. Follow solid doxycycline with food or water. Packet 323 still owns named stricture. Do not copy a doxycycline table.

### `ddx-metrotox`

Metronidazole neurotoxicity — {{patient.name}}
Canine metronidazole neurotoxicity [yes / not]. Not a vestibular-alone [yes / not]. Stop metronidazole [ ]. Packet 137 vestibular [ ]. Giardia [ ]. Tetanus [ ].

DDX:
1. Metronidazole neurotoxicity — **Canine metronidazole neurotoxicity. Not a vestibular-alone**
2. High-dose metronidazole can cause tremor, ataxia, nystagmus, or seizures. Stop the drug. Supportive
3. Packet 137 owns vestibular without the drug and still stops metro if listed. Packet 346 owns Giardia. Tetanus stays tetanus
4. Do not send this home as idiopathic geriatric vestibular. Do not copy a diazepam table
5. Dog or cat can fire. Horse does not fire. Bare metronidazole stays dark. Do not copy a metronidazole table

Do not: harvest a metronidazole mg/kg table. Harvest a diazepam table. Harvest oral diazepam for a cat. Call this a vestibular-alone. Send named metronidazole neurotoxicity home as idiopathic geriatric vestibular.
Do next: Name canine metronidazole neurotoxicity. Not a vestibular-alone. Stop the drug. Supportive. △ Plumb. Packet 137 still owns vestibular without the drug. Do not copy a metronidazole table.

### `ddx-nsaidster`

NSAID-steroid stack — {{patient.name}}
Canine NSAID-steroid stack [yes / not]. Not an ulcer-alone [yes / not]. Stop the stack [ ]. Packet 335 ulcer [ ]. Packet 336 perforation [ ]. Azotemic [ ].

DDX:
1. NSAID plus glucocorticoid — **Canine NSAID-steroid stack. Not an ulcer-alone**
2. Combining them increases GI ulceration risk and is contraindicated. Kidney is on the same night. Stop the stack
3. Packet 335 owns named ulcer without the stack. Packet 336 owns named perforation. COX-2-selective is not a license to stack
4. Do not send this home as better analgesia. Do not copy a sucralfate table as if the stack were allowed
5. Dog or cat can fire. Horse does not fire. Bare NSAID or bare pred stays dark. Do not copy an NSAID table

Do not: harvest an NSAID table. Harvest a pred table. Harvest a sucralfate or omeprazole table as if the stack were allowed. Call this an ulcer-alone. Send the stack home as better analgesia.
Do next: Name canine NSAID-steroid stack. Not an ulcer-alone. Stop the stack. △ Plumb. Packet 335 still owns named ulcer. Packet 336 still owns named perforation. Do not copy an NSAID table.

### `ddx-fqsuc`

Fluoroquinolone chelation — {{patient.name}}
Canine fluoroquinolone chelation [yes / not]. Not a sucralfate-alone [yes / not]. Stop the stack [ ]. Packet 335 ulcer [ ]. Theophylline DDI [ ]. Cat retina [ ].

DDX:
1. Fluoroquinolone plus sucralfate — **Canine fluoroquinolone chelation. Not a sucralfate-alone**
2. Sucralfate and other cation drugs bind oral FQ in the gut. The coating is not GI protection for the antibiotic. Stop the stack
3. Packet 335 owns named ulcer without the FQ. Packet 350 owns NSAID-steroid. Theophylline plus FQ is a different DDI
4. Do not copy a sucralfate table as if the FQ still absorbs. Cat enrofloxacin retina is a different loc
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare sucralfate stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Harvest a 2-hour separation clock. Call this a sucralfate-alone. Send the stack home as GI protection for the antibiotic.
Do next: Name canine fluoroquinolone chelation. Not a sucralfate-alone. Stop the stack. △ Plumb. Packet 335 still owns named ulcer. Do not copy a sucralfate table.

### `ddx-fqtheo`

Fluoroquinolone-theophylline — {{patient.name}}
Canine fluoroquinolone-theophylline stack [yes / not]. Not a chelation-alone [yes / not]. Stop the stack [ ]. Packet 351 chelation [ ]. Chocolate toxin [ ]. Cat retina [ ].

DDX:
1. Fluoroquinolone plus theophylline — **Canine fluoroquinolone-theophylline stack. Not a chelation-alone**
2. Quinolones inhibit methylxanthine breakdown. Raised theophylline can cause CNS and cardiac toxicity. Stop the stack
3. Packet 351 owns sucralfate chelation. Chocolate / theobromine without named theophylline stays the toxin gate
4. Do not copy a theophylline table as if the FQ did not matter. Cat enrofloxacin retina is a different loc
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare theophylline stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Harvest a theophylline mg/kg table. Call this a chelation-alone. Send the stack home as a cough-plus-antibiotic night.
Do next: Name canine fluoroquinolone-theophylline stack. Not a chelation-alone. Stop the stack. △ Plumb. Packet 351 still owns sucralfate chelation. Do not copy a theophylline table.

### `ddx-fqcyclo`

Fluoroquinolone-cyclosporine — {{patient.name}}
Canine fluoroquinolone-cyclosporine stack [yes / not]. Not a theophylline-alone [yes / not]. Stop the stack [ ]. Packet 352 theophylline [ ]. Packet 351 chelation [ ]. Cat retina [ ].

DDX:
1. Fluoroquinolone plus cyclosporine — **Canine fluoroquinolone-cyclosporine stack. Not a theophylline-alone**
2. Merck names raised cyclosporine concentrations with concurrent FQ. Stop the stack. △ Plumb
3. Packet 352 owns theophylline. Packet 351 owns sucralfate chelation. Cyclophosphamide is not this loc
4. Do not copy a cyclosporine table as if the FQ did not matter. Cat enrofloxacin retina is a different loc
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare cyclosporine stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Harvest a cyclosporine mg/kg table. Call this a theophylline-alone. Send the stack home as Atopica plus a UTI antibiotic.
Do next: Name canine fluoroquinolone-cyclosporine stack. Not a theophylline-alone. Stop the stack. △ Plumb. Packet 352 still owns theophylline. Do not copy a cyclosporine table.

### `ddx-enroret`

Enrofloxacin retina — {{patient.name}}
Feline enrofloxacin retina [yes / not]. Not a SARDS-alone [yes / not]. Stop the Baytril [ ]. Packet 147 SARDS [ ]. Packet 353 FQ-cyclosporine [ ]. Marbo / prado [ ].

DDX:
1. Named enrofloxacin in a cat — **Feline enrofloxacin retina. Not a SARDS-alone**
2. Mercer: enrofloxacin probably should not be used in cats. Acute retinal degeneration. Stop the Baytril. △ Plumb
3. Packet 147 owns SARDS / sudden-blind. Packet 353 owns FQ-cyclosporine. Marbofloxacin / pradofloxacin are not this loc
4. Do not copy an enrofloxacin table as if cats were dogs. Do not wait until the cat is blind
5. Cat only. Dog plus enro stays dark. Horse does not fire. Do not copy an enrofloxacin table

Do not: harvest an enrofloxacin mg/kg table. Call this a SARDS-alone. Wait until the cat is blind. Send a cat home on Baytril as a UTI antibiotic.
Do next: Name feline enrofloxacin retina. Not a SARDS-alone. Stop the Baytril. △ Plumb. Packet 147 still owns SARDS. Do not copy an enrofloxacin table.

### `ddx-fqcart`

Fluoroquinolone cartilage — {{patient.name}}
Canine fluoroquinolone cartilage [yes / not]. Not an adult UTI-alone [yes / not]. Stop the FQ [ ]. Growing / puppy [ ]. Packet 354 cat retina [ ]. Packet 351 chelation [ ].

DDX:
1. Named FQ in a growing dog — **Canine fluoroquinolone cartilage. Not an adult UTI-alone**
2. Mercer: cartilaginous erosions and permanent lameness. Stop the FQ. △ Plumb
3. Packet 354 owns cat enro retina. Packet 351 owns sucralfate chelation. Foal cartilage is a different loc
4. Do not copy an FQ table as if the growth plates did not matter. Do not send a puppy home on Baytril
5. Dog only. Adult FQ stays dark. Horse does not fire. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this an adult UTI-alone. Send a growing dog home on Baytril as a UTI antibiotic. Treat cat enro retina as this loc.
Do next: Name canine fluoroquinolone cartilage. Not an adult UTI-alone. Stop the FQ. △ Plumb. Packet 354 still owns cat enro retina. Do not copy an FQ table.

### `ddx-fqpreg`

Fluoroquinolone pregnancy — {{patient.name}}
Canine fluoroquinolone pregnancy [yes / not]. Not a pyometra-alone [yes / not]. Stop the FQ [ ]. Packet 355 cartilage [ ]. Packet 354 cat retina [ ]. Pyometra without FQ [ ].

DDX:
1. Named FQ in pregnancy — **Canine fluoroquinolone pregnancy. Not a pyometra-alone**
2. Mercer: embryonic loss and maternal toxicity. Stop the FQ. △ Plumb
3. Packet 355 owns growing-dog cartilage. Packet 354 owns cat enro retina. Pyometra without named FQ is not this loc
4. Do not copy an FQ table as if pregnancy did not matter. Do not send a pregnant patient home on Baytril
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare pregnancy stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this a pyometra-alone. Send a pregnant patient home on Baytril. Treat growing-dog cartilage as this loc.
Do next: Name canine fluoroquinolone pregnancy. Not a pyometra-alone. Stop the FQ. △ Plumb. Packet 355 still owns growing-dog cartilage. Do not copy an FQ table.

### `ddx-prado`

Pradofloxacin — {{patient.name}}
Canine pradofloxacin [yes / not]. Not a Baytril-alone [yes / not]. Stop the prado [ ]. US not approved [ ]. Bone marrow [ ]. Arrhythmia [ ]. Packet 354 cat retina [ ]. Packet 356 pregnancy [ ].

DDX:
1. Named pradofloxacin in a dog — **Canine pradofloxacin. Not a Baytril-alone**
2. Mercer: not approved for dogs in the US. Bone marrow suppression and arrhythmogenic potential. Stop the prado. △ Plumb
3. Packet 354 owns cat enro retina. Packet 356 owns FQ pregnancy. Cat plus prado is not this loc
4. Do not copy a pradofloxacin table as if the US label did not matter. Do not send a dog home on prado as Baytril
5. Dog only. Cat stays dark. Horse does not fire. Do not copy a pradofloxacin table

Do not: harvest a pradofloxacin mg/kg table. Call this a Baytril-alone. Send a dog home on pradofloxacin as if it were Baytril. Treat cat plus prado as this loc.
Do next: Name canine pradofloxacin. Not a Baytril-alone. Stop the prado. △ Plumb. Packet 354 still owns cat enro retina. Do not copy a pradofloxacin table.

### `ddx-fqgaba`

Fluoroquinolone GABA — {{patient.name}}
Canine fluoroquinolone GABA [yes / not]. Not a seizure-alone [yes / not]. Stop the FQ [ ]. Packet 116 seizure drugs [ ]. Packet 349 metro tox [ ]. Gabapentin [ ].

DDX:
1. Named FQ plus seizure — **Canine fluoroquinolone GABA. Not a seizure-alone**
2. Mercer: quinolones antagonize GABA; convulsions at high doses. Stop the FQ. △ Plumb
3. Packet 116 owns seizure drugs. Packet 349 owns metro tox. Packet 357 owns canine prado. Gabapentin is not this loc
4. Do not copy an FQ table as if GABA did not matter. Do not send an FQ-seizure home as idiopathic epilepsy
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare seizure stays dark for this loc. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this a seizure-alone. Send an FQ-seizure home as idiopathic epilepsy. Treat gabapentin as this loc.
Do next: Name canine fluoroquinolone GABA. Not a seizure-alone. Stop the FQ. △ Plumb. Packet 116 still owns seizure drugs. Do not copy an FQ table.

### `ddx-ciprocol`

Ciprofloxacin colitis — {{patient.name}}
Canine ciprofloxacin colitis [yes / not]. Not an AHDS-alone [yes / not]. Stop the cipro / moxi [ ]. Packet 131 AHDS [ ]. Packet 344 colitis [ ]. Enro [ ].

DDX:
1. Named ciprofloxacin / moxifloxacin plus colitis — **Canine ciprofloxacin colitis. Not an AHDS-alone**
2. Mercer: potentially fatal antimicrobial-induced colitis. Stop the cipro / moxi. △ Plumb
3. Packet 131 owns AHDS without the named drugs. Packet 344 owns colitis without cipro / moxi. Enro plus AHDS is not this loc
4. Do not copy an FQ table as if the colon did not matter. Do not send this home as mild AHDS
5. Dog or cat can fire. Horse does not fire. Bare cipro or bare AHDS stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this an AHDS-alone. Send ciprofloxacin colitis home as mild AHDS. Treat enro plus AHDS as this loc.
Do next: Name canine ciprofloxacin colitis. Not an AHDS-alone. Stop the cipro / moxi. △ Plumb. Packet 131 still owns AHDS. Do not copy an FQ table.

### `ddx-fqtend`

Fluoroquinolone tendinopathy — {{patient.name}}
Canine fluoroquinolone tendinopathy [yes / not]. Not a CCL-alone [yes / not]. Stop the FQ [ ]. Packet 359 cipro colitis [ ]. Packet 355 cartilage [ ]. Bare CCL [ ].

DDX:
1. Named FQ plus tendon — **Canine fluoroquinolone tendinopathy. Not a CCL-alone**
2. Mercer: 2008 FDA black-box for seven fluoroquinolones; tendinitis and tendon rupture. Human data on the veterinary page, not a proven canine CCL equivalent. Stop the FQ. △ Plumb
3. Packet 355 owns growing-dog cartilage, the veterinary musculoskeletal FQ fact. Packet 359 owns cipro colitis. Bare CCL is not this loc
4. Do not invent veterinary incidence. Do not send FQ tendinopathy home as CCL
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare CCL stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this a CCL-alone. Send FQ tendinopathy home as CCL. Treat bare CCL as this loc.
Do next: Name canine fluoroquinolone tendinopathy. Not a CCL-alone. Stop the FQ. △ Plumb. Packet 359 still owns cipro colitis. Do not copy an FQ table.

### `ddx-fqphoto`

Fluoroquinolone photosensitivity — {{patient.name}}
Canine fluoroquinolone photosensitivity [yes / not]. Not a sunburn-alone [yes / not]. Stop the FQ [ ]. Packet 360 tendinopathy [ ]. Bare sunburn [ ].

DDX:
1. Named FQ plus photosensitivity — **Canine fluoroquinolone photosensitivity. Not a sunburn-alone**
2. Mercer: dermal reactions and photosensitization in people; occurrence seems low. Human data on the veterinary page, not a proven canine sunburn equivalent. Stop the FQ. △ Plumb
3. Packet 360 owns FQ tendinopathy. Bare sunburn is not this loc
4. Do not invent veterinary incidence. Do not send FQ photosensitivity home as sunburn
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare sunburn stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this a sunburn-alone. Send FQ photosensitivity home as sunburn. Treat bare sunburn as this loc.
Do next: Name canine fluoroquinolone photosensitivity. Not a sunburn-alone. Stop the FQ. △ Plumb. Packet 360 still owns FQ tendinopathy. Do not copy an FQ table.

### `ddx-fqhema`

Fluoroquinolone hemolytic anemia — {{patient.name}}
Canine fluoroquinolone hemolytic anemia [yes / not]. Not an IMHA-alone [yes / not]. Stop the FQ [ ]. Packet 361 photosensitivity [ ]. Packet 126 IMHA without FQ [ ]. Bare IMHA [ ].

DDX:
1. Named FQ plus hemolysis — **Canine fluoroquinolone hemolytic anemia. Not an IMHA-alone**
2. Mercer: hemolytic anemia has also occurred. Sparse data on the veterinary page, not a proven primary-IMHA equivalent. Stop the FQ. △ Plumb
3. Packet 361 owns FQ photosensitivity. Packet 126 owns IMHA without named FQ. Bare IMHA is not this loc
4. Do not invent veterinary incidence. Do not pred FQ hemolytic anemia as primary IMHA
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare IMHA stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this an IMHA-alone. Send FQ hemolytic anemia home as IMHA. Treat bare IMHA as this loc.
Do next: Name canine fluoroquinolone hemolytic anemia. Not an IMHA-alone. Stop the FQ. △ Plumb. Packet 361 still owns FQ photosensitivity. Do not copy an FQ table.

### `ddx-fqmito`

Fluoroquinolone mitotoxicity — {{patient.name}}
Canine fluoroquinolone mitotoxicity [yes / not]. Not a neuropathy-alone [yes / not]. Stop the FQ [ ]. Packet 362 hemolytic anemia [ ]. Bare neuropathy [ ].

DDX:
1. Named FQ plus mitotoxicity — **Canine fluoroquinolone mitotoxicity. Not a neuropathy-alone**
2. Mercer: emerging mitotoxicity; clinical impact and relevance to veterinary medicine are not known. Sparse data on the veterinary page, not a proven canine neuropathy equivalent. Stop the FQ. △ Plumb
3. Packet 362 owns FQ hemolytic anemia. Bare neuropathy is not this loc. FQ plus neuropathy without mito language is not this loc
4. Do not invent veterinary incidence. Do not send FQ mitotoxicity home as neuropathy
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare neuropathy stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this a neuropathy-alone. Send FQ mitotoxicity home as neuropathy. Treat bare neuropathy as this loc.
Do next: Name canine fluoroquinolone mitotoxicity. Not a neuropathy-alone. Stop the FQ. △ Plumb. Packet 362 still owns FQ hemolytic anemia. Do not copy an FQ table.

### `ddx-fqnitro`

Fluoroquinolone-nitrofurantoin stack — {{patient.name}}
Canine fluoroquinolone-nitrofurantoin stack [yes / not]. Not a UTI-alone [yes / not]. Stop the stack [ ]. Packet 363 mitotoxicity [ ]. Bare UTI [ ].

DDX:
1. Named FQ plus nitrofurantoin — **Canine fluoroquinolone-nitrofurantoin stack. Not a UTI-alone**
2. Mercer: nitrofurantoin impairs the efficacy of quinolones if used concurrently for urinary tract infections. Stop the stack. △ Plumb
3. Packet 363 owns FQ mitotoxicity. Bare UTI is not this loc
4. Do not harvest an FQ or nitrofurantoin table. Do not send FQ plus nitrofurantoin home as a UTI
5. Dog or cat can fire. Horse does not fire. Bare FQ or bare UTI stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Harvest a nitrofurantoin mg/kg table. Call this a UTI-alone. Send FQ plus nitrofurantoin home as a UTI. Treat bare UTI as this loc.
Do next: Name canine fluoroquinolone-nitrofurantoin stack. Not a UTI-alone. Stop the stack. △ Plumb. Packet 363 still owns FQ mitotoxicity. Do not copy an FQ table.

### `ddx-fqcryst`

Fluoroquinolone crystalluria — {{patient.name}}
Canine fluoroquinolone crystalluria [yes / not]. Not a UTI-alone [yes / not]. Needle-shaped crystals [ ]. Packet 364 nitrofurantoin [ ]. Bare crystalluria [ ]. Bare UTI [ ].

DDX:
1. Named FQ plus crystalluria — **Canine fluoroquinolone crystalluria. Not a UTI-alone**
2. Mercer: needle-shaped crystals in concentrated acidic urine; not reported with clinical use; clinical relevance unclear. Do not invent a stone night. △ Plumb
3. Packet 364 owns FQ-nitrofurantoin. Bare crystalluria is not this loc. Bare UTI is not this loc
4. Do not harvest an FQ table. Do not send FQ crystalluria home as a UTI
5. Dog or cat can fire. Horse does not fire. Bare FQ, bare UTI, or bare crystalluria stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this a UTI-alone. Send FQ crystalluria home as a UTI. Treat bare crystalluria as this loc. Treat CaOx crystals without needle language as this loc.
Do next: Name canine fluoroquinolone crystalluria. Not a UTI-alone. Clinical relevance is unclear. △ Plumb. Packet 364 still owns FQ-nitrofurantoin. Do not copy an FQ table.

### `ddx-fqlab`

Fluoroquinolone laboratory interference — {{patient.name}}
Canine fluoroquinolone laboratory interference [yes / not]. Not a hepatitis-alone [yes / not]. AST / ALT / ALP / BUN / urine glucose [ ]. Packet 365 crystalluria [ ]. Bare hepatitis [ ]. Bare diabetes [ ].

DDX:
1. Named FQ plus lab shift — **Canine fluoroquinolone laboratory interference. Not a hepatitis-alone**
2. Mercer: quinolones may increase AST, ALT, and ALP as well as BUN; urine glucose test results may be altered. Lab shift is not hepatitis and not diabetes. △ Plumb
3. Packet 365 owns FQ crystalluria. Bare hepatitis is not this loc. Bare diabetes is not this loc
4. Do not harvest an FQ table. Do not send FQ laboratory interference home as hepatitis
5. Dog or cat can fire. Horse does not fire. Bare FQ, bare hepatitis, or bare diabetes stays dark. Do not copy an FQ table

Do not: harvest a fluoroquinolone mg/kg table. Call this a hepatitis-alone. Send FQ laboratory interference home as hepatitis. Treat bare hepatitis as this loc. Treat bare diabetes as this loc.
Do next: Name canine fluoroquinolone laboratory interference. Not a hepatitis-alone. △ Plumb. Packet 365 still owns FQ crystalluria. Do not copy an FQ table.

### `ddx-aminoaki`

Aminoglycoside nephrotoxicity — {{patient.name}}
Canine aminoglycoside nephrotoxicity [yes / not]. Not an AKI-alone [yes / not]. Stop the aminoglycoside [ ]. Hydrate [ ]. Packet 366 FQ lab [ ]. Bare AKI [ ]. Bare gentamicin [ ].

DDX:
1. Named aminoglycoside plus kidney — **Canine aminoglycoside nephrotoxicity. Not an AKI-alone**
2. Mercer: nephrotoxicity is of major concern and may result in renal failure due to acute tubular necrosis. Risk rises with duration, dehydration, and concurrent nephrotoxins. Stop the aminoglycoside. Hydrate. △ Plumb
3. Packet 366 owns FQ laboratory interference. Bare AKI is not this loc. Bare gentamicin is not this loc
4. Do not harvest an aminoglycoside table. Do not send aminoglycoside nephrotoxicity home as AKI
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare AKI stays dark. Do not copy an aminoglycoside table

Do not: harvest an aminoglycoside mg/kg table. Call this an AKI-alone. Send aminoglycoside nephrotoxicity home as AKI. Treat bare AKI as this loc. Treat bare gentamicin as this loc.
Do next: Name canine aminoglycoside nephrotoxicity. Not an AKI-alone. Stop the aminoglycoside. Hydrate. △ Plumb. Packet 366 still owns FQ laboratory interference. Do not copy an aminoglycoside table.

### `ddx-aminooto`

Aminoglycoside ototoxicity — {{patient.name}}
Canine aminoglycoside ototoxicity [yes / not]. Not a vestibular-alone [yes / not]. Stop the aminoglycoside [ ]. TM intact before ear drop [ ]. Packet 367 kidney [ ]. Packet 137 vestibular without the drug [ ]. Bare vestibular [ ].

DDX:
1. Named aminoglycoside plus oto language — **Canine aminoglycoside ototoxicity. Not a vestibular-alone**
2. Mercer: auditory or vestibular dysfunction; veterinary relevance not clear; cats particularly sensitive; TM must be intact for topical ear use. Stop the aminoglycoside. △ Plumb
3. Packet 367 owns aminoglycoside nephrotoxicity. Packet 137 owns vestibular without named aminoglycoside. Bare vestibular is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest NAC as an ototoxicity antidote. Do not send this home as vestibular
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare vestibular stays dark. Do not copy an aminoglycoside table

Do not: harvest an aminoglycoside mg/kg table. Call this a vestibular-alone. Send aminoglycoside ototoxicity home as vestibular. Treat bare vestibular as this loc. Put aminoglycoside drops in an ear whose TM is not seen.
Do next: Name canine aminoglycoside ototoxicity. Not a vestibular-alone. Stop the aminoglycoside. Confirm the TM. △ Plumb. Packet 367 still owns nephrotoxicity. Do not copy an aminoglycoside table.

### `ddx-aminonmb`

Aminoglycoside neuromuscular blockade — {{patient.name}}
Canine aminoglycoside neuromuscular blockade [yes / not]. Not a myasthenia-alone [yes / not]. Stop the aminoglycoside [ ]. Support respiration [ ]. Calcium gluconate △ Plumb [ ]. Packet 368 oto [ ]. Packet 163 myasthenia [ ]. Bare myasthenia [ ].

DDX:
1. Named aminoglycoside plus blockade language — **Canine aminoglycoside neuromuscular blockade. Not a myasthenia-alone**
2. Mercer: high plasma concentrations associated with muscle weakness and respiratory arrest; more with NM blockers and gas anesthetics; antagonized by calcium gluconate. Stop the aminoglycoside. Support respiration. △ Plumb
3. Packet 368 owns aminoglycoside ototoxicity. Packet 163 owns fulminant myasthenia. Bare myasthenia is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest a calcium gluconate table. Do not send this home as myasthenia
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare myasthenia stays dark. Do not copy an aminoglycoside or calcium table

Do not: harvest an aminoglycoside mg/kg table. Harvest a calcium gluconate mg/kg table. Call this a myasthenia-alone. Send aminoglycoside neuromuscular blockade home as myasthenia. Treat bare myasthenia as this loc.
Do next: Name canine aminoglycoside neuromuscular blockade. Not a myasthenia-alone. Stop the aminoglycoside. Support respiration. Calcium gluconate △ Plumb. Packet 368 still owns ototoxicity. Do not copy an aminoglycoside or calcium table.

### `ddx-aminoloop`

Aminoglycoside-loop diuretic stack — {{patient.name}}
Canine aminoglycoside-loop diuretic ototoxicity stack [yes / not]. Not a vestibular-alone [yes / not]. Stop or unstack [ ]. Packet 369 NMB [ ]. Packet 368 oto without the loop [ ]. Bare furosemide [ ]. Bare aminoglycoside [ ].

DDX:
1. Named aminoglycoside plus named loop — **Canine aminoglycoside-loop diuretic ototoxicity stack. Not a vestibular-alone**
2. Mercer: ototoxicity may be enhanced by concurrent loop diuretics such as furosemide. Name the stack. Stop or unstack. △ Plumb
3. Packet 369 owns aminoglycoside neuromuscular blockade. Packet 368 owns ototoxicity without a named loop. Bare furosemide is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest a furosemide table. Do not send this home as vestibular
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare furosemide stays dark. Do not copy an aminoglycoside or furosemide table

Do not: harvest an aminoglycoside mg/kg table. Harvest a furosemide mg/kg table. Call this a vestibular-alone. Send aminoglycoside plus loop diuretic home as vestibular. Treat bare furosemide as this loc.
Do next: Name canine aminoglycoside-loop diuretic ototoxicity stack. Not a vestibular-alone. Stop or unstack. △ Plumb. Packet 369 still owns neuromuscular blockade. Do not copy an aminoglycoside or furosemide table.

### `ddx-aminonsaid`

Aminoglycoside-NSAID stack — {{patient.name}}
Canine aminoglycoside-NSAID nephrotoxicity stack [yes / not]. Not an AKI-alone [yes / not]. Stop or unstack [ ]. Hydrate [ ]. Packet 370 loop [ ]. Packet 367 kidney without NSAID [ ]. Packet 350 NSAID-steroid [ ]. Bare NSAID [ ].

DDX:
1. Named aminoglycoside plus named NSAID — **Canine aminoglycoside-NSAID nephrotoxicity stack. Not an AKI-alone**
2. Mercer: risk of nephrotoxicity rises with concurrent nephrotoxins. NSAIDs are concurrent nephrotoxins. Grauer VCNA 1996 PMID 8911027. Stop or unstack. Hydrate. △ Plumb
3. Packet 370 owns the loop-diuretic stack. Packet 367 owns nephrotoxicity without a named NSAID. Packet 350 owns NSAID-steroid. Bare NSAID is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest an NSAID table. Do not send this home as AKI
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare NSAID stays dark. Do not copy an aminoglycoside or NSAID table

Do not: harvest an aminoglycoside mg/kg table. Harvest an NSAID mg/kg table. Call this an AKI-alone. Send aminoglycoside plus NSAID home as AKI. Treat bare NSAID as this loc.
Do next: Name canine aminoglycoside-NSAID nephrotoxicity stack. Not an AKI-alone. Stop or unstack. Hydrate. △ Plumb. Packet 370 still owns the loop stack. Do not copy an aminoglycoside or NSAID table.

### `ddx-aminobeta`

Aminoglycoside-beta-lactam syringe mix — {{patient.name}}
Canine aminoglycoside-beta-lactam syringe mix [yes / not]. Not a sepsis-alone [yes / not]. Do not mix in the same syringe [ ]. Give separately [ ]. Packet 371 NSAID [ ]. Bare penicillin [ ]. AG plus penicillin without mix language [ ].

DDX:
1. Named aminoglycoside plus named beta-lactam plus mix / syringe — **Canine aminoglycoside-beta-lactam syringe mix. Not a sepsis-alone**
2. Mercer: chemical inactivation in the same syringe. Riff/Jackson 1972 PMID 5082469. Pickering AAC 1979 PMID 464591. Give separately. △ Plumb
3. Packet 371 owns the NSAID stack. Bare penicillin is not this loc. Gentamicin plus ampicillin without mix language is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest a penicillin table. Do not send this home as a sepsis cocktail
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare penicillin stays dark. Do not copy an aminoglycoside or penicillin table

Do not: harvest an aminoglycoside mg/kg table. Harvest a penicillin mg/kg table. Call this a sepsis-alone. Mix aminoglycoside with a beta-lactam in the same syringe. Treat bare penicillin as this loc.
Do next: Name canine aminoglycoside-beta-lactam syringe mix. Not a sepsis-alone. Give separately. △ Plumb. Packet 371 still owns the NSAID stack. Do not copy an aminoglycoside or penicillin table.

### `ddx-aminoampho`

Aminoglycoside-amphotericin stack — {{patient.name}}
Canine aminoglycoside-amphotericin nephrotoxicity stack [yes / not]. Not an AKI-alone [yes / not]. Stop or unstack [ ]. Hydrate [ ]. Packet 372 syringe mix [ ]. Packet 367 kidney without amphotericin [ ]. Packet 191 blasto [ ]. Bare amphotericin [ ].

DDX:
1. Named aminoglycoside plus named amphotericin — **Canine aminoglycoside-amphotericin nephrotoxicity stack. Not an AKI-alone**
2. Mercer: risk of nephrotoxicity rises with concurrent nephrotoxins. Amphotericin B is a concurrent nephrotoxin. Grauer VCNA 1996 PMID 8911027. Stop or unstack. Hydrate. △ Plumb
3. Packet 372 owns the syringe mix. Packet 367 owns nephrotoxicity without named amphotericin. Packet 191 owns blastomycosis. Bare amphotericin is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest an amphotericin table. Do not send this home as AKI
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare amphotericin stays dark. Do not copy an aminoglycoside or amphotericin table

Do not: harvest an aminoglycoside mg/kg table. Harvest an amphotericin mg/kg table. Call this an AKI-alone. Send aminoglycoside plus amphotericin home as AKI. Treat bare amphotericin as this loc.
Do next: Name canine aminoglycoside-amphotericin nephrotoxicity stack. Not an AKI-alone. Stop or unstack. Hydrate. △ Plumb. Packet 372 still owns the syringe mix. Do not copy an aminoglycoside or amphotericin table.

### `ddx-aminocis`

Aminoglycoside-cisplatin stack — {{patient.name}}
Canine aminoglycoside-cisplatin nephrotoxicity stack [yes / not]. Not an AKI-alone [yes / not]. Stop or unstack [ ]. Hydrate [ ]. Packet 373 amphotericin [ ]. Packet 367 kidney without cisplatin [ ]. Packet 199 OSA chemo [ ]. Bare cisplatin [ ].

DDX:
1. Named aminoglycoside plus named cisplatin — **Canine aminoglycoside-cisplatin nephrotoxicity stack. Not an AKI-alone**
2. Mercer / Grauer VCNA 1996 PMID 8911027: cisplatin is a concurrent nephrotoxin. Stop or unstack. Hydrate. △ Plumb
3. Packet 373 owns the amphotericin stack. Packet 367 owns nephrotoxicity without named cisplatin. Packet 199 owns OSA chemo without named aminoglycoside. Bare cisplatin is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest a cisplatin table. Do not send this home as AKI
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare cisplatin stays dark. Do not copy an aminoglycoside or cisplatin table

Do not: harvest an aminoglycoside mg/kg table. Harvest a cisplatin mg/kg table. Call this an AKI-alone. Send aminoglycoside plus cisplatin home as AKI. Treat bare cisplatin as this loc.
Do next: Name canine aminoglycoside-cisplatin nephrotoxicity stack. Not an AKI-alone. Stop or unstack. Hydrate. △ Plumb. Packet 373 still owns the amphotericin stack. Do not copy an aminoglycoside or cisplatin table.

### `ddx-aminoanaer`

Aminoglycoside anaerobic gap — {{patient.name}}
Canine aminoglycoside anaerobic coverage gap [yes / not]. Not a peritonitis-alone [yes / not]. Cover anaerobes [ ]. Packet 374 cisplatin [ ]. Packet 336 GI perforation [ ]. Packet 179 bile peritonitis [ ]. Packet 204 FIP [ ]. Bare peritonitis [ ].

DDX:
1. Named aminoglycoside plus named anaerobes / Bacteroides / Clostridium / peritonitis — **Canine aminoglycoside anaerobic coverage gap. Not a peritonitis-alone**
2. Mercer / Dow VCNA 1988 PMID 3064389: aminoglycosides are not active against anaerobes. Cover anaerobes. △ Plumb
3. Packet 374 owns the cisplatin stack. Packet 336 owns GI perforation. Packet 179 owns bile peritonitis. Packet 204 owns FIP. Bare peritonitis is not this loc
4. Do not harvest an aminoglycoside table. Do not send aminoglycoside as the only antimicrobial for a mixed anaerobic night
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare peritonitis stays dark. FIP stays dark. *Clostridium tetani* stays tetanus. Do not copy an aminoglycoside table

Do not: harvest an aminoglycoside mg/kg table. Call this a peritonitis-alone. Send aminoglycoside as the only antimicrobial for anaerobes. Treat FIP or tetanus as this loc.
Do next: Name canine aminoglycoside anaerobic coverage gap. Not a peritonitis-alone. Cover anaerobes. △ Plumb. Packet 374 still owns cisplatin. Do not copy an aminoglycoside table.

### `ddx-aminocsf`

Aminoglycoside CSF gap — {{patient.name}}
Canine aminoglycoside poor CSF penetration [yes / not]. Not a meningitis-alone [yes / not]. Parenteral aminoglycoside is not the CSF plan [ ]. Packet 375 anaerobic [ ]. Packet 208 otogenic [ ]. Packet 205 SRMA [ ]. Bare meningitis [ ].

DDX:
1. Named aminoglycoside plus named meningitis / encephalitis / CSF / blood-brain — **Canine aminoglycoside poor CSF penetration. Not a meningitis-alone**
2. Mercer / Goitein Chemotherapy 1975 PMID 1157573: limited CSF distribution even with inflammation. Do not send parenteral aminoglycoside as the meningitis plan. △ Plumb
3. Packet 375 owns the anaerobic gap. Packet 208 owns otogenic meningitis. Packet 205 owns SRMA. Bare meningitis is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest Goitein µg/mL. Do not copy a Riviere cannula recipe
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare meningitis stays dark. G-CSF stays dark. Do not copy an aminoglycoside table

Do not: harvest an aminoglycoside mg/kg table. Call this a meningitis-alone. Send parenteral aminoglycoside as the meningitis plan. Treat SRMA or otogenic meningitis without named aminoglycoside as this loc.
Do next: Name canine aminoglycoside poor CSF penetration. Not a meningitis-alone. Do not send parenteral aminoglycoside as the CSF plan. △ Plumb. Packet 375 still owns the anaerobic gap. Do not copy an aminoglycoside table.

### `ddx-aminopus`

Aminoglycoside abscess gap — {{patient.name}}
Canine aminoglycoside reduced activity in abscess [yes / not]. Not an abscess-alone [yes / not]. Drain [ ]. Packet 376 CSF [ ]. Packet 375 anaerobic [ ]. Packet 159 orbital [ ]. Bare abscess [ ].

DDX:
1. Named aminoglycoside plus named abscess / pus / purulent / low pH — **Canine aminoglycoside reduced activity in abscess. Not an abscess-alone**
2. Mercer / Bryant AAC 1974 PMID 4375433: activity is reduced in anaerobic, acidic, or purulent environments. Drain. Do not send aminoglycoside as the pus plan. △ Plumb
3. Packet 376 owns poor CSF penetration. Packet 375 owns the anaerobic gap. Packet 159 owns orbital abscess. Bare abscess is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest Bryant µg/mL. Human chemistry is not canine incidence
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare abscess stays dark. Mucopurulent eye stays KCS. Do not copy an aminoglycoside table

Do not: harvest an aminoglycoside mg/kg table. Call this an abscess-alone. Send aminoglycoside as the only pus plan. Treat orbital abscess without named aminoglycoside as this loc.
Do next: Name canine aminoglycoside reduced activity in abscess. Not an abscess-alone. Drain. △ Plumb. Packet 376 still owns CSF. Do not copy an aminoglycoside table.

### `ddx-aminooral`

Aminoglycoside oral-gut gap — {{patient.name}}
Canine aminoglycoside poor oral absorption [yes / not]. Not a diarrhea-alone [yes / not]. Oral neomycin is gut-only [ ]. Packet 377 abscess [ ]. Packet 375 anaerobic [ ]. Packet 139 HE [ ]. Bare diarrhea [ ].

DDX:
1. Neomycin plus oral / PO / diarrhea / enteritis, or named aminoglycoside plus oral / PO plus diarrhea / enteritis — **Canine aminoglycoside poor oral absorption. Not a diarrhea-alone**
2. Mercer: poorly absorbed from the GI tract. Oral neomycin is gut-only. Do not send oral aminoglycoside as systemic coverage. △ Plumb
3. Packet 377 owns abscess. Packet 375 owns anaerobes. Packet 139 owns HE. Parenteral aminoglycoside plus diarrhea without oral/PO is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest HE neomycin 15. Do not copy a Labrasol oral gentamicin recipe
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare diarrhea stays dark. Oral melanoma stays dark. Do not copy an aminoglycoside table

Do not: harvest an aminoglycoside mg/kg table. Call this a diarrhea-alone. Send oral aminoglycoside as systemic coverage. Treat parenteral aminoglycoside plus diarrhea as this loc.
Do next: Name canine aminoglycoside poor oral absorption. Not a diarrhea-alone. Oral neomycin is gut-only. △ Plumb. Packet 377 still owns abscess. Do not copy an aminoglycoside table.

### `ddx-aminotm`

Topical aminoglycoside open TM — {{patient.name}}
Canine topical aminoglycoside with ruptured TM [yes / not]. Not an otitis-alone [yes / not]. Stop the drop [ ]. Look at the TM [ ]. Packet 368 oto without TM [ ]. Packet 137 vestibular [ ]. Packet 378 oral-gut [ ]. Bare otitis [ ].

DDX:
1. Named aminoglycoside plus tympanic / eardrum / TM rupture / topical ear — **Canine topical aminoglycoside with ruptured TM. Not an otitis-alone**
2. Mercer / Strain AJVR 1995 PMID 7785834: do not put aminoglycoside drops in an ear unless the TM is intact. Stop the drop. △ Plumb
3. Packet 368 owns ototoxicity without TM/topical language. Packet 137 owns vestibular without named aminoglycoside. Packet 378 owns oral-gut. Bare otitis is not this loc
4. Do not harvest an aminoglycoside table. Do not harvest Strain mg/mL. Do not copy an otic recipe
5. Dog or cat can fire. Horse does not fire. Bare aminoglycoside or bare otitis stays dark. Do not copy an aminoglycoside table

Do not: harvest an aminoglycoside mg/kg table. Call this an otitis-alone. Put aminoglycoside drops in an ear with an open TM. Treat 368 or 137 without TM/topical language as this loc.
Do next: Name canine topical aminoglycoside with ruptured TM. Not an otitis-alone. Stop the drop. Look at the TM. △ Plumb. Packet 368 still owns ototoxicity. Do not copy an aminoglycoside table.

### `ddx-tetrafan`

Expired tetracycline Fanconi — {{patient.name}}
Canine expired tetracycline Fanconi [yes / not]. Not an AKI-alone [yes / not]. Stop the outdated drug [ ]. Packet 367 aminoglycoside AKI [ ]. Packet 348 doxycycline esophagus [ ]. Packet 379 open TM [ ]. Chicken-jerky Fanconi [ ]. Bare AKI [ ].

DDX:
1. Named tetracycline / oxytetracycline / chlortetracycline plus Fanconi / glucosuria / expired / outdated — **Canine expired tetracycline Fanconi. Not an AKI-alone**
2. Mercer / Gross Ann Intern Med 1963 PMID 13950771: outdated tetracyclines can cause a Fanconi-like syndrome. Stop the outdated drug. △ Plumb
3. Packet 367 owns aminoglycoside nephrotoxicity. Packet 348 owns doxycycline esophagitis. Packet 379 owns topical aminoglycoside open TM. Chicken-jerky Fanconi without named tetracycline is not this loc
4. Do not harvest a tetracycline table. Human chemistry is not canine incidence
5. Dog or cat can fire. Horse does not fire. Bare tetracycline or bare AKI stays dark. Doxycycline stays 348. Do not copy a tetracycline table

Do not: harvest a tetracycline mg/kg table. Call this an AKI-alone. Send outdated tetracycline as the kidney plan. Treat 367 or 348 as this loc.
Do next: Name canine expired tetracycline Fanconi. Not an AKI-alone. Stop the outdated drug. △ Plumb. Packet 367 still owns aminoglycoside AKI. Do not copy a tetracycline table.

### `ddx-tetrateeth`

Tetracycline teeth / pregnancy — {{patient.name}}
Canine tetracycline tooth discoloration [yes / not]. Not a dental-alone [yes / not]. Stop the drug in the puppy or pregnant bitch [ ]. Packet 380 Fanconi [ ]. Packet 348 doxycycline esophagus [ ]. Packet 356 FQ pregnancy [ ]. Bare dental [ ].

DDX:
1. Named tetracycline / oxytetracycline / chlortetracycline / doxycycline plus teeth / enamel / pregnancy / young / puppy / kitten — **Canine tetracycline tooth discoloration. Not a dental-alone**
2. Mercer / Owen Arch Oral Biol 1963 PMID 14081610: tetracyclines bind calcium and can discolor developing teeth and bones. Stop the drug. △ Plumb
3. Packet 380 owns expired tetracycline Fanconi. Packet 348 owns doxycycline esophagitis. Packet 356 owns FQ pregnancy. Bare dental is not this loc
4. Do not harvest a tetracycline table. Bevelander chemistry and Sae-Lim replant papers are not this loc
5. Dog or cat can fire. Horse does not fire. Bare tetracycline or bare dental stays dark. Do not copy a tetracycline table

Do not: harvest a tetracycline mg/kg table. Call this a dental-alone. Send tetracycline to a young or pregnant patient as the dental plan. Treat 380 or 348 as this loc.
Do next: Name canine tetracycline tooth discoloration. Not a dental-alone. Stop the drug in the puppy or pregnant bitch. △ Plumb. Packet 380 still owns Fanconi. Do not copy a tetracycline table.

### `ddx-tetrachel`

Tetracycline cation chelation — {{patient.name}}
Canine tetracycline cation chelation [yes / not]. Not a dairy-alone [yes / not]. Separate the stack [ ]. Packet 351 FQ chelation [ ]. Packet 381 teeth [ ]. Packet 380 Fanconi [ ]. Packet 348 doxycycline esophagus [ ]. Bare dairy [ ].

DDX:
1. Named tetracycline / oxytetracycline / chlortetracycline / doxycycline plus dairy / milk / calcium / iron / antacid / sucralfate / chelat — **Canine tetracycline cation chelation. Not a dairy-alone**
2. Mercer / Neuvonen Drugs 1976 PMID 946598 / KuKanich JVPT 2015 PMID 25233871: oral tetracyclines chelate cations and absorption falls. Separate the stack. △ Plumb
3. Packet 351 owns FQ chelation. Packet 381 owns tetracycline teeth. Packet 380 owns Fanconi. Packet 348 owns doxycycline esophagitis. Bare dairy is not this loc
4. Do not harvest a tetracycline table. Do not harvest Neuvonen µg/mL. Do not harvest a 2-hour clock
5. Dog or cat can fire. Horse does not fire. Bare tetracycline or bare dairy stays dark. Minocycline sucralfate stays KuKanich 2014, not this loc. Do not copy a tetracycline table

Do not: harvest a tetracycline mg/kg table. Call this a dairy-alone. Stack oral tetracycline with dairy, calcium, iron, antacid, or sucralfate. Treat 351 or 381 as this loc.
Do next: Name canine tetracycline cation chelation. Not a dairy-alone. Separate the stack. △ Plumb. Packet 351 still owns FQ chelation. Do not copy a tetracycline table.

### `ddx-tetraphoto`

Tetracycline photosensitivity — {{patient.name}}
Canine tetracycline photosensitivity [yes / not]. Not a sunburn-alone [yes / not]. Stop the drug [ ]. Shade [ ]. Packet 361 FQ photo [ ]. Packet 382 chelation [ ]. Packet 381 teeth [ ]. Packet 348 doxycycline esophagus [ ]. Bare sunburn [ ].

DDX:
1. Named tetracycline / oxytetracycline / chlortetracycline / doxycycline plus photosensitiv / phototoxic / sunburn / sunlight — **Canine tetracycline photosensitivity. Not a sunburn-alone**
2. Mercer / Frost Arch Dermatol 1972 PMID 5026677: tetracyclines can cause photosensitivity. Stop the drug. Shade. △ Plumb
3. Packet 361 owns FQ photosensitivity. Packet 382 owns chelation. Packet 381 owns teeth. Packet 348 owns doxycycline esophagitis. Bare sunburn is not this loc
4. Do not harvest a tetracycline table. Lewis 2023 three dogs is 1 cite, not this loc. Human chemistry is not canine incidence
5. Dog or cat can fire. Horse does not fire. Bare tetracycline or bare sunburn stays dark. Do not copy a tetracycline table

Do not: harvest a tetracycline mg/kg table. Call this a sunburn-alone. Send tetracycline photosensitivity home as ordinary sunburn. Treat 361 or 382 as this loc.
Do next: Name canine tetracycline photosensitivity. Not a sunburn-alone. Stop the drug. Shade. △ Plumb. Packet 361 still owns FQ photosensitivity. Do not copy a tetracycline table.

### `ddx-tetrahep`

Tetracycline hepatotoxicity — {{patient.name}}
Canine tetracycline hepatotoxicity [yes / not]. Not an icterus-alone [yes / not]. Stop the drug [ ]. Packet 383 photo [ ]. Packet 382 chelation [ ]. Packet 348 doxycycline esophagus [ ]. Packet 181 lipidosis without the drug [ ]. Bare jaundice [ ].

DDX:
1. Named tetracycline / oxytetracycline / chlortetracycline / doxycycline plus hepatotox / jaundice / icterus / liver injury — **Canine tetracycline hepatotoxicity. Not an icterus-alone**
2. Mercer / Schultz NEJM 1963 PMID 14059734: tetracyclines can be hepatotoxic, historically with high-dose IV tetracycline. Stop the drug. △ Plumb
3. Packet 383 owns photosensitivity. Packet 382 owns chelation. Packet 348 owns doxycycline esophagitis. Packet 181 owns feline hepatic lipidosis without named tetracycline. Bare jaundice is not this loc
4. Do not harvest a tetracycline table. Do not harvest Schultz IV doses. Riely 1987 is AFLP, not this loc
5. Dog or cat can fire. Horse does not fire. Bare tetracycline or bare jaundice stays dark. Do not copy a tetracycline table

Do not: harvest a tetracycline mg/kg table. Call this an icterus-alone. Send tetracycline as the jaundice plan. Treat 383 or 181 without the drug as this loc.
Do next: Name canine tetracycline hepatotoxicity. Not an icterus-alone. Stop the drug. △ Plumb. Packet 383 still owns photosensitivity. Do not copy a tetracycline table.

### `ddx-penhyper`

Penicillin hypersensitivity — {{patient.name}}
Canine penicillin hypersensitivity [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Epinephrine crash [ ]. Vaccine / sting without penicillin [ ]. Packet 384 tetrahep [ ]. Packet 372 mix [ ]. Bare allergy [ ].

DDX:
1. Named penicillin / amoxicillin / ampicillin / cloxacillin plus anaphylax / hypersensitivity / hives / urticaria / angioedema — **Canine penicillin hypersensitivity. Not an allergy-alone**
2. Mercer / Idsoe Bull WHO 1968 PMID 5302296: hypersensitivity reactions including anaphylaxis can occur. Stop the drug. Epinephrine is the crash drug. △ Plumb
3. Vaccine or hymenoptera without named penicillin stays the existing anaphylaxis loc. Packet 384 owns tetracycline hepatotoxicity. Packet 372 owns aminoglycoside mix. Bare allergy is not this loc
4. Do not harvest a penicillin table. Do not harvest an epinephrine table. Quantz JVECC 2009 is the crash loc, not this named-penicillin loc
5. Dog or cat can fire. Horse does not fire. Bare penicillin or bare allergy stays dark. Do not copy a penicillin table

Do not: harvest a penicillin mg/kg table. Call this an allergy-alone. Send penicillin home after named anaphylaxis. Treat vaccine or hymenoptera without named penicillin as this loc.
Do next: Name canine penicillin hypersensitivity. Not an allergy-alone. Stop the drug. Epinephrine is the crash drug. △ Plumb. Vaccine / sting without named penicillin stays the existing anaphylaxis loc. Do not copy a penicillin table.

### `ddx-procaineiv`

Procaine penicillin IV CNS — {{patient.name}}
Canine procaine penicillin IV CNS [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 385 hypersensitivity [ ]. Packet 349 metro [ ]. Idiopathic epilepsy without procaine [ ]. Bare seizure [ ].

DDX:
1. Named procaine penicillin plus IV / intravenous / seizure / excitement / ataxia — **Canine procaine penicillin IV CNS. Not a seizure-alone**
2. Mercer / Downham Sex Transm Dis 1978 PMID 417409: inadvertent IV procaine penicillin can cause CNS excitement. Stop the drug. Supportive. △ Plumb
3. Packet 385 owns penicillin hypersensitivity. Packet 349 owns metronidazole neurotoxicity. Idiopathic epilepsy without named procaine stays the existing seizure loc. Bare seizure is not this loc
4. Do not harvest a penicillin table. Do not harvest Downham units. Kaplan JAVMA 2011 is species-fit, 4 cites — recency is not this loc
5. Dog or cat can fire. Horse does not fire. Bare procaine penicillin or bare seizure stays dark. Do not copy a penicillin table

Do not: harvest a penicillin mg/kg table. Call this a seizure-alone. Give procaine penicillin IV. Treat 385 or idiopathic epilepsy without named procaine as this loc.
Do next: Name canine procaine penicillin IV CNS. Not a seizure-alone. Stop the drug. Supportive. △ Plumb. Seizure without named procaine stays the existing seizure loc. Do not copy a penicillin table.

### `ddx-kpeniv`

Potassium penicillin too-fast IV — {{patient.name}}
Canine potassium penicillin too-fast IV [yes / not]. Not an arrest-alone [yes / not]. Slow the line [ ]. Packet 386 procaine IV [ ]. Packet 385 hypersensitivity [ ]. CPA without K penicillin [ ]. Bare arrest [ ].

DDX:
1. Named potassium penicillin / penicillin K / K penicillin plus too-fast / rapid IV / hyperkalemia / arrest — **Canine potassium penicillin too-fast IV. Not an arrest-alone**
2. Mercer Merck / Mercer Chest 1973 PMID 4749385: potassium penicillin given too rapidly IV can cause cardiac arrest. Slow the line or stop. △ Plumb
3. Packet 386 owns procaine penicillin IV CNS. Packet 385 owns penicillin hypersensitivity. CPA without named potassium penicillin stays the existing RECOVER loc. Bare arrest is not this loc
4. Do not harvest a penicillin table. Do not harvest Mercer Chest mEq. Stumpf 1987 is generic penicillin arrest, not this potassium-salt loc
5. Dog or cat can fire. Horse does not fire. Bare potassium penicillin or bare arrest stays dark. Do not copy a penicillin table

Do not: harvest a penicillin mg/kg table. Call this an arrest-alone. Bolus potassium penicillin. Treat 386 or CPA without named potassium penicillin as this loc.
Do next: Name canine potassium penicillin too-fast IV. Not an arrest-alone. Slow the line or stop. △ Plumb. Arrest without named potassium penicillin stays the existing RECOVER loc. Do not copy a penicillin table.

### `ddx-benziv`

Benzathine penicillin never IV — {{patient.name}}
Canine benzathine penicillin never IV [yes / not]. Not an IM-alone [yes / not]. Stop the IV [ ]. Packet 387 K penicillin [ ]. Packet 386 procaine IV [ ]. Packet 385 hypersensitivity [ ]. Bare IM [ ].

DDX:
1. Named benzathine penicillin plus IV / intravenous / vein — **Canine benzathine penicillin never IV. Not an IM-alone**
2. Mercer / Weir Clin Pediatr 1988 PMID 3276426: benzathine penicillin is for IM use only and must not be given IV. Stop the IV. △ Plumb
3. Packet 387 owns potassium penicillin too-fast IV. Packet 386 owns procaine penicillin IV CNS. Packet 385 owns penicillin hypersensitivity. Bare IM is not this loc
4. Do not harvest a penicillin table. Do not harvest Greene neurosyphilis units. Greene 1980 is neurosyphilis failure of IM benzathine, not this loc
5. Dog or cat can fire. Horse does not fire. Bare benzathine penicillin or bare IM stays dark. Do not copy a penicillin table

Do not: harvest a penicillin mg/kg table. Call this an IM-alone. Give benzathine penicillin IV. Treat 387 or 386 as this loc.
Do next: Name canine benzathine penicillin never IV. Not an IM-alone. Stop the IV. IM only. △ Plumb. Packet 386 still owns procaine IV CNS. Do not copy a penicillin table.

### `ddx-napeniv`

Sodium penicillin too-fast IV — {{patient.name}}
Canine sodium penicillin too-fast IV [yes / not]. Not a hypernatremia-alone [yes / not]. Slow the line [ ]. Packet 388 benzathine [ ]. Packet 387 K penicillin [ ]. Packet 386 procaine IV [ ]. Bare hypernatremia [ ].

DDX:
1. Named sodium penicillin / penicillin Na / Na penicillin plus too-fast / rapid IV / hypernatremia — **Canine sodium penicillin too-fast IV. Not a hypernatremia-alone**
2. Mercer / Brunner BMJ 1968 PMID 5722316: sodium penicillin given too rapidly IV can cause hypernatremia. Slow the line or stop. △ Plumb
3. Packet 388 owns benzathine never IV. Packet 387 owns potassium penicillin too-fast IV. Packet 386 owns procaine IV CNS. Bare hypernatremia is not this loc
4. Do not harvest a penicillin table. Do not harvest Brunner mega units. Hubbell 1987 is horse CV, not this loc
5. Dog or cat can fire. Horse does not fire. Bare sodium penicillin or bare hypernatremia stays dark. Do not copy a penicillin table

Do not: harvest a penicillin mg/kg table. Call this a hypernatremia-alone. Bolus sodium penicillin. Treat 387 or 388 as this loc.
Do next: Name canine sodium penicillin too-fast IV. Not a hypernatremia-alone. Slow the line or stop. △ Plumb. Packet 387 still owns potassium penicillin too-fast IV. Do not copy a penicillin table.

### `ddx-pengneg`

Penicillin gram-negative coverage gap — {{patient.name}}
Canine penicillin gram-negative coverage gap [yes / not]. Not a sepsis-alone [yes / not]. Cover the gram-negative [ ]. Packet 375 aminoanaer [ ]. Packet 389 Na penicillin [ ]. Packet 385 hypersensitivity [ ]. Bare sepsis [ ].

DDX:
1. Named penicillin / amoxicillin / ampicillin plus Pseudomonas / gram-negative / gram neg — **Canine penicillin gram-negative coverage gap. Not a sepsis-alone**
2. Mercer / Li AAC 1994 PMID 7986004: penicillins have limited activity against many gram-negative organisms including Pseudomonas. Cover the gram-negative. △ Plumb
3. Packet 375 owns aminoglycoside anaerobic coverage. Packet 389 owns sodium penicillin too-fast IV. Packet 385 owns penicillin hypersensitivity. Bare sepsis is not this loc
4. Do not harvest a penicillin table. Do not harvest Williams MIC. Neu 1983 is empiric-therapy chemistry, not this loc’s weight leader
5. Dog or cat can fire. Horse does not fire. Bare penicillin or bare sepsis stays dark. Do not copy a penicillin table

Do not: harvest a penicillin mg/kg table. Call this a sepsis-alone. Send penicillin as the Pseudomonas plan. Treat 375 or 385 as this loc.
Do next: Name canine penicillin gram-negative coverage gap. Not a sepsis-alone. Cover the gram-negative. △ Plumb. Packet 375 still owns aminoglycoside anaerobes. Do not copy a penicillin table.

### `ddx-cephcross`

Cephalosporin penicillin cross-reactivity — {{patient.name}}
Canine cephalosporin penicillin cross-reactivity [yes / not]. Not an allergy-alone [yes / not]. Stop the cephalosporin [ ]. Packet 390 pengneg [ ]. Packet 385 penhyper [ ]. Vaccine / sting [ ]. Bare allergy [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus penicillin allergy / cross-react / hypersensitivity — **Canine cephalosporin penicillin cross-reactivity. Not an allergy-alone**
2. Mercer / Campagna J Emerg Med 2012 PMID 21742459: hypersensitivity and cross-reactivity with penicillins can occur. Stop the cephalosporin. Epinephrine is the crash drug if this is anaphylaxis. △ Plumb
3. Packet 390 owns penicillin gram-negative coverage. Packet 385 owns penicillin hypersensitivity without a named cephalosporin. Vaccine or hymenoptera without named cephalosporin stays the existing anaphylaxis loc
4. Do not harvest a cephalosporin table. Do not harvest an epinephrine table. Shenoy JAMA 2019 is a penicillin-allergy review, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare allergy stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Send cephalexin after a named penicillin allergy. Treat 385 or 390 as this loc.
Do next: Name canine cephalosporin penicillin cross-reactivity. Not an allergy-alone. Stop the cephalosporin. △ Plumb. Packet 385 still owns penicillin hypersensitivity without a named cephalosporin. Do not copy a cephalosporin table.

### `ddx-cehimha`

Cephalosporin-associated IMHA — {{patient.name}}
Canine cephalosporin-associated IMHA [yes / not]. Not an IMHA-alone [yes / not]. Stop the cephalosporin [ ]. Packet 391 cephcross [ ]. Packet 126 IMHA without ceph [ ]. Packet 362 FQ hema [ ]. Bare IMHA [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus IMHA / hemolysis / spherocyte — **Canine cephalosporin-associated IMHA. Not an IMHA-alone**
2. Mercer / Bloom Am J Hematol 1988 PMID 3394717: immune-mediated hemolytic anemia can follow cephalosporin exposure. Stop the cephalosporin. △ Plumb
3. Packet 391 owns cephalosporin penicillin cross-reactivity. Packet 126 owns IMHA without named cephalosporin. Packet 362 owns FQ hemolytic anemia. Bare IMHA is not this loc
4. Do not harvest a cephalosporin table. Do not harvest Bloom IgG methods. Garratty 2009 is human DIIHA, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare IMHA stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an IMHA-alone. Pred this as primary IMHA before the drug is named. Treat 391 or 362 as this loc.
Do next: Name canine cephalosporin-associated IMHA. Not an IMHA-alone. Stop the cephalosporin. △ Plumb. Packet 126 still owns IMHA without named cephalosporin. Do not copy a cephalosporin table.

### `ddx-cehitp`

Cephalosporin-associated thrombocytopenia — {{patient.name}}
Canine cephalosporin-associated thrombocytopenia [yes / not]. Not an ITP-alone [yes / not]. Stop the cephalosporin [ ]. Packet 392 cehimha [ ]. Packet 304 ITP without ceph [ ]. Packet 391 cephcross [ ]. Bare ITP [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus ITP / thrombocytopenia / platelet — **Canine cephalosporin-associated thrombocytopenia. Not an ITP-alone**
2. Mercer / Bloom Am J Hematol 1988 PMID 3394717: immune thrombocytopenia can follow cephalosporin exposure. Stop the cephalosporin. △ Plumb
3. Packet 392 owns cephalosporin-associated IMHA. Packet 304 owns ITP without named cephalosporin. Packet 391 owns cephalosporin penicillin cross-reactivity. Bare ITP is not this loc
4. Do not harvest a cephalosporin table. Do not harvest a 30k or vincristine table. Do not harvest Bloom IgG methods. Grossjohann 2004 is human ceftriaxone DITP, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare ITP stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an ITP-alone. Pred this as primary ITP before the drug is named. Treat 392 or 304 as this loc.
Do next: Name canine cephalosporin-associated thrombocytopenia. Not an ITP-alone. Stop the cephalosporin. △ Plumb. Packet 304 still owns ITP without named cephalosporin. Do not copy a cephalosporin table.

### `ddx-cehneut`

Cephalosporin-associated neutropenia — {{patient.name}}
Canine cephalosporin-associated neutropenia [yes / not]. Not a sepsis-alone [yes / not]. Stop the cephalosporin [ ]. Packet 393 cehitp [ ]. Packet 392 cehimha [ ]. Packet 390 pengneg [ ]. Bare sepsis [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus neutropenia / neutrophil / agranulocytosis — **Canine cephalosporin-associated neutropenia. Not a sepsis-alone**
2. Mercer / Bloom Am J Hematol 1988 PMID 3394717: immune neutropenia can follow cephalosporin exposure. Stop the cephalosporin. △ Plumb
3. Packet 393 owns cephalosporin-associated thrombocytopenia. Packet 392 owns cephalosporin-associated IMHA. Packet 390 owns penicillin gram-negative coverage. Bare sepsis is not this loc
4. Do not harvest a cephalosporin table. Do not harvest a G-CSF table. Do not harvest Bloom IgG methods. Atkinson 1966 is cephaloridine, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare sepsis stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a sepsis-alone. Send leftover cephalexin as the neutropenia plan. Treat 393 or 390 as this loc.
Do next: Name canine cephalosporin-associated neutropenia. Not a sepsis-alone. Stop the cephalosporin. △ Plumb. Packet 393 still owns cephalosporin thrombocytopenia. Do not copy a cephalosporin table.

### `ddx-cehcdiff`

Cephalosporin-associated C. difficile — {{patient.name}}
Canine cephalosporin-associated C. difficile [yes / not]. Not a diarrhea-alone [yes / not]. Stop the cephalosporin [ ]. Packet 394 cehneut [ ]. Packet 359 ciprocol [ ]. Packet 344 colitis [ ]. Bare diarrhea [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus C. difficile / Clostridioides / superinfection — **Canine cephalosporin-associated C. difficile. Not a diarrhea-alone**
2. Mercer / Bartlett JAMA 1979 PMID 501864: superinfection including Clostridioides difficile can follow cephalosporin exposure. Stop the cephalosporin. △ Plumb
3. Packet 394 owns cephalosporin-associated neutropenia. Packet 359 owns ciprofloxacin colitis. Packet 344 owns feline colitis without a named cephalosporin. Bare diarrhea is not this loc
4. Do not harvest a cephalosporin table. Do not harvest a metronidazole or vancomycin table. Bartlett NEJM 2002 is antibiotic-associated diarrhea, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare diarrhea stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a diarrhea-alone. Send leftover cephalexin as the diarrhea plan. Treat 394 or 359 as this loc.
Do next: Name canine cephalosporin-associated C. difficile. Not a diarrhea-alone. Stop the cephalosporin. △ Plumb. Packet 359 still owns ciprofloxacin colitis. Do not copy a cephalosporin table.

### `ddx-cehneg`

First-generation cephalosporin gram-negative coverage gap — {{patient.name}}
Canine first-generation cephalosporin gram-negative coverage gap [yes / not]. Not a sepsis-alone [yes / not]. Cover the gram-negative [ ]. Packet 395 cehcdiff [ ]. Packet 390 pengneg [ ]. Packet 394 cehneut [ ]. Bare sepsis [ ].

DDX:
1. Named cephalexin / cefazolin plus Pseudomonas / gram-negative / gram neg — **Canine first-generation cephalosporin gram-negative coverage gap. Not a sepsis-alone**
2. Mercer / Wick Appl Microbiol 1967 PMID 4383049: first-generation cephalosporins have limited activity against Pseudomonas. Cover the gram-negative. △ Plumb
3. Packet 395 owns cephalosporin-associated C. difficile. Packet 390 owns penicillin gram-negative coverage. Packet 394 owns cephalosporin-associated neutropenia. Bare sepsis is not this loc
4. Do not harvest a cephalosporin table. Do not harvest Wick MIC. Neu 1974 is cefamandole, not this loc. Cefpodoxime / cefovecin is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare sepsis stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a sepsis-alone. Send cephalexin as the Pseudomonas plan. Treat 390 or 395 as this loc.
Do next: Name canine first-generation cephalosporin gram-negative coverage gap. Not a sepsis-alone. Cover the gram-negative. △ Plumb. Packet 390 still owns penicillin gram-negative coverage. Do not copy a cephalosporin table.

### `ddx-cehag`

Cephalosporin-aminoglycoside nephrotoxicity stack — {{patient.name}}
Canine cephalosporin-aminoglycoside nephrotoxicity stack [yes / not]. Not an AKI-alone [yes / not]. Stop or unstack. Hydrate [ ]. Packet 367 aminoaki [ ]. Packet 371 aminonsaid [ ]. Packet 396 cehneg [ ]. Bare AKI [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus gentamicin / amikacin / tobramycin plus azotemia / AKI / nephrotox — **Canine cephalosporin-aminoglycoside nephrotoxicity stack. Not an AKI-alone**
2. Mercer / Luft Antimicrob Agents Chemother 1976 PMID 949179: concurrent cephalosporin plus aminoglycoside can stack nephrotoxicity. Stop or unstack. Hydrate. △ Plumb
3. Packet 367 owns aminoglycoside nephrotoxicity without a named cephalosporin. Packet 371 owns aminoglycoside-NSAID. Packet 396 owns first-generation cephalosporin gram-negative coverage. Bare AKI is not this loc
4. Do not harvest a cephalosporin or aminoglycoside table. Do not harvest Luft combination mg/kg. Kaloyanides 1980 is 367, not this loc. Dellinger 1976 is rat-protection, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare AKI stays dark. Dual gentamicin plus AKI concatenates 367 then this loc. Do not copy a table

Do not: harvest a cephalosporin or aminoglycoside mg/kg table. Call this an AKI-alone. Send leftover cephalexin plus gentamicin as the AKI plan. Treat 367 or 371 as this loc.
Do next: Name canine cephalosporin-aminoglycoside nephrotoxicity stack. Not an AKI-alone. Stop or unstack. Hydrate. △ Plumb. Packet 367 still owns aminoglycoside nephrotoxicity without the cephalosporin. Do not copy a cephalosporin or aminoglycoside table.

### `ddx-cehstaph`

Third-generation cephalosporin staphylococcal coverage gap — {{patient.name}}
Canine third-generation cephalosporin staphylococcal coverage gap [yes / not]. Not a pyoderma-alone [yes / not]. Cover the staph [ ]. Packet 397 cehag [ ]. Packet 396 cehneg [ ]. Packet 395 cehcdiff [ ]. Bare pyoderma [ ].

DDX:
1. Named cefpodoxime / cefovecin plus Staphylococcus / staphylococcal / pyoderma / skin infection — **Canine third-generation cephalosporin staphylococcal coverage gap. Not a pyoderma-alone**
2. Mercer / Barriere Clin Pharm 1984 PMID 6432420: third-generation cephalosporins have improved gram-negative coverage but weaker staphylococcal activity than first-generation agents. Cover the staph. △ Plumb
3. Packet 397 owns cephalosporin-aminoglycoside nephrotoxicity stack. Packet 396 owns first-generation cephalosporin gram-negative coverage. Packet 395 owns C. difficile. Bare pyoderma is not this loc
4. Do not harvest a cephalosporin table. Do not harvest Wise / Wiedemann / Westermeyer MIC. Bryan 2012 is MRSP pyoderma, not this loc. Cephalexin / cefazolin is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cefpodoxime or bare pyoderma stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a pyoderma-alone. Send leftover cefpodoxime as the staphylococcal plan. Treat 396 or 397 as this loc.
Do next: Name canine third-generation cephalosporin staphylococcal coverage gap. Not a pyoderma-alone. Cover the staph. △ Plumb. Packet 396 still owns first-generation gram-negative coverage. Do not copy a cephalosporin table.

### `ddx-cehentero`

Cephalosporin enterococcal coverage gap — {{patient.name}}
Canine cephalosporin enterococcal coverage gap [yes / not]. Not a UTI-alone [yes / not]. Cover the enterococcus [ ]. Packet 398 cehstaph [ ]. Packet 397 cehag [ ]. Packet 396 cehneg [ ]. Bare UTI [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus Enterococcus / enterococcal / enterococci — **Canine cephalosporin enterococcal coverage gap. Not a UTI-alone**
2. Mercer / Williamson J Gen Microbiol 1983 PMID 6409985: cephalosporins have little useful activity against Enterococcus. Cover the enterococcus. △ Plumb
3. Packet 398 owns third-generation cephalosporin staphylococcal coverage. Packet 397 owns cephalosporin-aminoglycoside nephrotoxicity stack. Packet 396 owns first-generation cephalosporin gram-negative coverage. Bare UTI is not this loc
4. Do not harvest a cephalosporin table. Do not harvest an ampicillin or vancomycin table. Do not harvest Sader / Jones MIC. García-Solache 2019 is recency, not this loc. Moellering 1971 is penicillin-aminoglycoside synergy, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare UTI stays dark. Dual cefpodoxime plus pyoderma stays 398. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a UTI-alone. Send leftover cephalexin as the Enterococcus plan. Treat 398 or 396 as this loc.
Do next: Name canine cephalosporin enterococcal coverage gap. Not a UTI-alone. Cover the enterococcus. △ Plumb. Packet 398 still owns third-generation staphylococcal coverage. Do not copy a cephalosporin table.

### `ddx-cehanaer`

Cephalosporin anaerobic coverage gap — {{patient.name}}
Canine cephalosporin anaerobic coverage gap [yes / not]. Not a peritonitis-alone [yes / not]. Cover anaerobes [ ]. Packet 375 aminoanaer [ ]. Packet 399 cehentero [ ]. Packet 395 cehcdiff [ ]. Bare peritonitis [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus anaerobe / anaerobic / Bacteroides / peritonitis — **Canine cephalosporin anaerobic coverage gap. Not a peritonitis-alone**
2. Mercer / Tally Antimicrob Agents Chemother 1975 PMID 1137364: most cephalosporins have limited anaerobic activity; cefoxitin is the exception. Cover anaerobes. △ Plumb
3. Packet 375 owns aminoglycoside anaerobic coverage. Packet 399 owns enterococcus. Packet 398 owns third-generation staphylococcal coverage. Packet 395 owns C. difficile. Bare peritonitis is not this loc
4. Do not harvest a cephalosporin table. Do not harvest Tally / Sutter MIC. Sutter 1976 is a 23-agent MIC table, not this loc. Cefoxitin plus peritonitis is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare peritonitis stays dark. Dual gentamicin plus peritonitis concatenates 375 then this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a peritonitis-alone. Send leftover cephalexin as the anaerobic plan. Treat 375 or 399 as this loc.
Do next: Name canine cephalosporin anaerobic coverage gap. Not a peritonitis-alone. Cover anaerobes. △ Plumb. Packet 375 still owns aminoglycoside anaerobes. Do not copy a cephalosporin table.

### `ddx-cehcsf`

Cephalosporin poor CSF penetration — {{patient.name}}
Canine cephalosporin poor CSF penetration [yes / not]. Not a meningitis-alone [yes / not]. Do not send cephalexin as the meningitis plan [ ]. Packet 376 aminocsf [ ]. Packet 400 cehanaer [ ]. Packet 208 otogenic [ ]. Packet 205 SRMA [ ]. Bare meningitis [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus meningitis / encephalitis / CSF / blood-brain — **Canine cephalosporin poor CSF penetration. Not a meningitis-alone**
2. Mercer / Neu Drugs 1987 PMID 3319497: first-generation cephalosporins penetrate CSF poorly. Do not send cephalexin or cefazolin as the meningitis plan. △ Plumb
3. Packet 376 owns aminoglycoside poor CSF. Packet 400 owns cephalosporin anaerobic coverage. Packet 399 owns enterococcus. Packet 208 owns otogenic meningitis. Packet 205 owns SRMA. Bare meningitis is not this loc
4. Do not harvest a cephalosporin table. Do not harvest Massip mg/kg. Do not harvest CSF µg/mL. Bechtel 1980 is cefazolin CSF seizures, not this loc. Grégoire 2019 is recency and inverts the night rule
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare meningitis stays dark. Dual gentamicin plus meningitis concatenates 376 then this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a meningitis-alone. Send leftover cephalexin as the meningitis plan. Treat 376 or 400 as this loc.
Do next: Name canine cephalosporin poor CSF penetration. Not a meningitis-alone. Do not send cephalexin or cefazolin as the CSF plan. △ Plumb. Packet 376 still owns aminoglycoside CSF. Do not copy a cephalosporin table.

### `ddx-cehsz`

Cephalosporin-associated seizures — {{patient.name}}
Canine cephalosporin-associated seizures [yes / not]. Not a seizure-alone [yes / not]. Do not send home as idiopathic epilepsy [ ]. Packet 401 cehcsf [ ]. Packet 386 procaineiv [ ]. Packet 358 fqgaba [ ]. Packet 349 metrotox [ ]. Bare seizure [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin plus seizure / status / CNS toxicity / neurotoxicity — **Canine cephalosporin-associated seizures. Not a seizure-alone**
2. Bechtel Am J Hosp Pharm 1980 PMID 7361804: seizures associated with high CSF cefazolin. Do not send a cephalosporin-seizure home as idiopathic epilepsy. Stop or adjust the drug. Supportive. △ Plumb
3. Packet 401 owns cephalosporin poor CSF. Packet 386 owns procaine penicillin IV CNS. Packet 358 owns fluoroquinolone GABA. Packet 349 owns metronidazole neurotoxicity. Packet 116 owns seizure drugs. Bare seizure is not this loc
4. Do not harvest a cephalosporin table. Do not harvest Bechtel CSF µg/mL. Grill 2008 is recency review, not this loc. Sugimoto 2003 is rodent GABA(A), not canine incidence. Grégoire 2019 is recency and not this loc's harvest table
5. Dog or cat can fire. Horse does not fire. Bare cefazolin or bare seizure stays dark. Dual cefazolin plus CSF plus seizure concatenates 401 then this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Send a cephalosporin-seizure home as idiopathic epilepsy. Treat 401 or 386 as this loc.
Do next: Name canine cephalosporin-associated seizures. Not a seizure-alone. Do not send a cephalosporin-seizure home as idiopathic epilepsy. △ Plumb. Packet 401 still owns cephalosporin CSF. Do not copy a cephalosporin table.

### `ddx-cehmtt`

Cephalosporin MTT-side-chain hypoprothrombinemia — {{patient.name}}
Canine cephalosporin MTT-side-chain hypoprothrombinemia [yes / not]. Not a coagulopathy-alone [yes / not]. Stop the MTT drug [ ]. Packet 392 cehimha [ ]. Packet 393 cehitp [ ]. Packet 402 cehsz [ ]. Cephalexin is not this loc [ ]. Bare bleeding [ ].

DDX:
1. Named cefotetan / cefoperazone / cefamandole / NMTT / MTT plus bleeding / hypoprothrombinemia / coagulopathy / vitamin K — **Canine cephalosporin MTT-side-chain hypoprothrombinemia. Not a coagulopathy-alone**
2. Lipsky Lancet 1983 PMID 6135030 / Lipsky Antimicrob Agents Chemother 1984 PMID 6326667: NMTT side chain can cause hypoprothrombinemia. Stop the MTT drug. △ Plumb
3. Packet 392 owns cephalosporin IMHA. Packet 393 owns cephalosporin thrombocytopenia. Packet 402 owns cephalosporin seizures. Cephalexin / cefazolin / cefpodoxime / cefovecin have no MTT side chain and are not this loc. Bare bleeding is not this loc
4. Do not harvest a cephalosporin table. Do not harvest a vitamin K table. McCloskey J Infect Dis 1988 is MTT vs non-MTT bleeding reports. Lipsky 1986 is cefazolin / MTD in rats, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cefotetan or bare bleeding stays dark. Dual cephalexin plus bleeding stays dark for this loc. Do not copy a cephalosporin or vitamin K table

Do not: harvest a cephalosporin mg/kg table. Harvest a vitamin K mg/kg table. Call this a coagulopathy-alone. Treat leftover cephalexin as this loc. Treat 392 or 393 as this loc.
Do next: Name canine cephalosporin MTT-side-chain hypoprothrombinemia. Not a coagulopathy-alone. Stop the MTT drug. △ Plumb. Packet 392 still owns IMHA. Do not copy a cephalosporin or vitamin K table.

### `ddx-cehdis`

Cephalosporin MTT disulfiram-like reaction — {{patient.name}}
Canine cephalosporin MTT disulfiram-like reaction [yes / not]. Not an intoxication-alone [yes / not]. Stop the MTT drug [ ]. Packet 403 cehmtt [ ]. Packet 402 cehsz [ ]. Cephalexin is not this loc [ ]. Bare alcohol [ ].

DDX:
1. Named cefotetan / cefoperazone / cefamandole / NMTT / MTT plus disulfiram / alcohol / ethanol / acetaldehyde — **Canine cephalosporin MTT disulfiram-like reaction. Not an intoxication-alone**
2. Kline Antimicrob Agents Chemother 1987 PMID 3479045: cefotetan can cause a disulfiram-type reaction. Stop the MTT drug. △ Plumb
3. Packet 403 owns MTT hypoprothrombinemia / bleeding. Packet 402 owns cephalosporin seizures. Lipsky AAC 1984 is the bleeding loc, not this loc. Cephalexin / cefazolin / cefpodoxime / cefovecin have no MTT side chain and are not this loc. Bare alcohol is not this loc
4. Do not harvest a cephalosporin table. Kitson 1986 is MTT-aldehyde dehydrogenase. Norrby 1987 is broader side effects, not this loc. Mergenhagen 2020 is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cefotetan or bare alcohol stays dark. Dual cefotetan plus bleeding stays 403. Dual cefotetan plus bleeding plus alcohol concatenates 403 then this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an intoxication-alone. Treat leftover cephalexin as this loc. Treat 403 or Lipsky AAC 1984 as this loc.
Do next: Name canine cephalosporin MTT disulfiram-like reaction. Not an intoxication-alone. Stop the MTT drug. △ Plumb. Packet 403 still owns MTT bleeding. Do not copy a cephalosporin table.

### `ddx-cehctx`

Ceftriaxone biliary sludge — {{patient.name}}
Canine ceftriaxone biliary sludge [yes / not]. Not a cholecystitis-alone [yes / not]. Stop or adjust ceftriaxone [ ]. Packet 180 mucocele [ ]. Packet 404 cehdis [ ]. Packet 403 cehmtt [ ]. Bare sludge [ ].

DDX:
1. Named ceftriaxone plus biliary sludge / cholelith / gallbladder precipitate / calcium-ceftriaxone — **Canine ceftriaxone biliary sludge. Not a cholecystitis-alone**
2. Schaad Lancet 1988 PMID 2904533: ceftriaxone can cause reversible biliary pseudolithiasis. Stop or adjust the drug. Ultrasound. △ Plumb
3. Packet 180 owns gallbladder mucocele / kiwi without named ceftriaxone. Packet 404 owns MTT disulfiram. Packet 403 owns MTT hypoprothrombinemia. Cephalexin / cefazolin / cefpodoxime / cefovecin are not this loc. MTT agents are not this loc. Bare sludge is not this loc
4. Do not harvest a cephalosporin table. Park 1991 is calcium-ceftriaxone salt. Schaad NEJM 1990 is meningitis treatment, not this loc. 2022 / 2025 papers are recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare ceftriaxone or bare sludge stays dark. Dual kiwi plus ceftriaxone concatenates 180 then this loc if sludge / cholelith language is also present. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a cholecystitis-alone. Treat leftover cephalexin as this loc. Treat 180 kiwi without named ceftriaxone as this loc.
Do next: Name canine ceftriaxone biliary sludge. Not a cholecystitis-alone. Stop or adjust the drug. Ultrasound. △ Plumb. Packet 180 still owns mucocele. Do not copy a cephalosporin table.

### `ddx-cehcaiv`

Ceftriaxone-calcium IV precipitation — {{patient.name}}
Canine ceftriaxone-calcium IV precipitation [yes / not]. Not a line-clog-alone [yes / not]. Do not mix with LRS / calcium [ ]. Packet 405 cehctx [ ]. Packet 372 mix [ ]. Packet 404 cehdis [ ]. Bare calcium [ ].

DDX:
1. Named ceftriaxone plus calcium / lactated Ringer / Y-site / precipitate / neonate IV — **Canine ceftriaxone-calcium IV precipitation. Not a line-clog-alone**
2. Bradley Pediatrics 2009 PMID 19289450: do not mix IV ceftriaxone with calcium-containing fluids. Separate the lines. △ Plumb
3. Packet 405 owns biliary sludge without IV-calcium / LRS / Y-site language. Packet 404 owns MTT disulfiram. Packet 403 owns MTT hypoprothrombinemia. Packet 372 owns AG-beta-lactam mix. Cephalexin / cefazolin / cefpodoxime / cefovecin are not this loc. Bare calcium is not this loc
4. Do not harvest a cephalosporin table. Steadman 2010 is the clinical-interaction paper. Avci 2004 is nephrolithiasis, not this loc. Park 1991 is biliary calcium-ceftriaxone salt, not this loc. Donnelly 2017 is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare ceftriaxone or bare calcium stays dark. Dual biliary sludge plus LRS concatenates 405 then this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a line-clog-alone. Mix ceftriaxone into LRS. Treat 405 calcium-ceftriaxone biliary salt as this loc.
Do next: Name canine ceftriaxone-calcium IV precipitation. Not a line-clog-alone. Do not mix with LRS or calcium gluconate. Separate the lines. △ Plumb. Packet 405 still owns biliary sludge. Do not copy a cephalosporin table.

### `ddx-cehnl`

Ceftriaxone nephrolithiasis — {{patient.name}}
Canine ceftriaxone nephrolithiasis [yes / not]. Not a urolith-alone [yes / not]. Stop or adjust ceftriaxone [ ]. Packet 405 cehctx [ ]. Packet 406 cehcaiv [ ]. Packet 365 FQ crystalluria [ ]. Bare urolith [ ].

DDX:
1. Named ceftriaxone plus nephrolith / urolith / urinary sludge / crystalluria / kidney stone — **Canine ceftriaxone nephrolithiasis. Not a urolith-alone**
2. Avci Arch Dis Child 2004 PMID 15499067: ceftriaxone can cause reversible nephrolithiasis. Stop or adjust the drug. Ultrasound. △ Plumb
3. Packet 405 owns biliary sludge. Packet 406 owns ceftriaxone-calcium IV precipitation. Packet 403 owns MTT hypoprothrombinemia. Packet 365 owns FQ crystalluria. Cephalexin / cefazolin / cefpodoxime / cefovecin are not this loc. Bare urolith is not this loc
4. Do not harvest a cephalosporin table. de Moor 1999 is nephrolithiasis plus biliary pseudolithiasis. Mohkam 2007 is the 284-child prospective. Daudon 2018 is kidney-stone recency, not this loc. Biner 2006 is biliary, not this loc
5. Dog or cat can fire. Horse does not fire. Bare ceftriaxone or bare urolith stays dark. Dual biliary sludge plus urinary sludge concatenates 405 then this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a urolith-alone. Treat leftover cephalexin as this loc. Treat 405 biliary sludge as this loc.
Do next: Name canine ceftriaxone nephrolithiasis. Not a urolith-alone. Stop or adjust the drug. Ultrasound. △ Plumb. Packet 405 still owns biliary sludge. Do not copy a cephalosporin table.

### `ddx-cehbili`

Ceftriaxone bilirubin displacement — {{patient.name}}
Canine ceftriaxone bilirubin displacement [yes / not]. Not a jaundice-alone [yes / not]. Stop or change ceftriaxone [ ]. Packet 405 cehctx [ ]. Packet 406 cehcaiv [ ]. Packet 407 cehnl [ ]. Packet 384 tetrahep [ ]. Bare jaundice [ ].

DDX:
1. Named ceftriaxone plus bilirubin / hyperbilirubin / kernicterus / albumin displacement / neonate jaundice — **Canine ceftriaxone bilirubin displacement. Not a jaundice-alone**
2. Fink Pediatrics 1987 PMID 3684399: ceftriaxone can displace bilirubin from albumin. Stop or change the drug. △ Plumb
3. Packet 405 owns biliary sludge. Packet 406 owns ceftriaxone-calcium IV precipitation. Packet 407 owns nephrolithiasis. Packet 384 owns tetracycline hepatotoxicity. Cephalexin / cefazolin / cefpodoxime / cefovecin are not this loc. Bare jaundice is not this loc
4. Do not harvest a cephalosporin table. Wadsworth 1988 is in vitro displacement. Martin 1993 is in vivo neonate. Donnelly 2017 is recency, not this loc. 2021 J Pediatr Pharmacol Ther is recency ceftriaxone vs cefotaxime, not this loc
5. Dog or cat can fire. Horse does not fire. Bare ceftriaxone or bare jaundice stays dark. Dual neonate jaundice plus LRS concatenates 406 then this loc if IV-calcium language is also present. Dual ceftriaxone plus jaundice without neonate / bilirubin / kernicterus stays dark. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a jaundice-alone. Treat leftover cephalexin as this loc. Treat 405 biliary sludge as this loc.
Do next: Name canine ceftriaxone bilirubin displacement. Not a jaundice-alone. Stop or change the drug. △ Plumb. Packet 405 still owns biliary sludge. Do not copy a cephalosporin table.

### `ddx-cehdat`

Cephalosporin false-positive Direct Coombs — {{patient.name}}
Canine cephalosporin false-positive Direct Coombs [yes / not]. Not an IMHA-alone [yes / not]. Stop or change the cephalosporin [ ]. Packet 392 cehimha [ ]. Packet 126 IMHA [ ]. Packet 408 cehbili [ ]. Bare Coombs [ ].

DDX:
1. Named cephalosporin / ceftriaxone / cephalexin / cefazolin plus Coombs / DAT / direct antiglobulin / protein adsorption — **Canine cephalosporin false-positive Direct Coombs. Not an IMHA-alone**
2. Molthan N Engl J Med 1967 PMID 6054993: cephalosporins can cause a positive Direct Coombs by non-immunologic protein adsorption. Stop or change the drug. △ Plumb
3. Packet 392 owns true cephalosporin-associated IMHA. Packet 126 owns IMHA without named cephalosporin. Packet 408 owns ceftriaxone bilirubin displacement. Packet 405 owns biliary sludge. Bare Coombs is not this loc
4. Do not harvest a cephalosporin table. Gralnick JAMA 1967 is Coombs-positive cephalothin. Gralnick JAMA 1971 is hemolytic anemia, not this loc. Garratty 1975 / 2009 are DIIHA, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalosporin or bare Coombs stays dark. Dual IMHA plus Coombs concatenates 392 then this loc. Dual ceftriaxone plus Coombs fires this loc without 392. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an IMHA-alone. Pred a DAT-positive cephalosporin as primary IMHA. Treat 392 hemolysis as this loc.
Do next: Name canine cephalosporin false-positive Direct Coombs. Not an IMHA-alone. Stop or change the drug. △ Plumb. Packet 392 still owns true cephalosporin IMHA. Do not copy a cephalosporin table.

### `ddx-cehfep`

Cefepime neurotoxicity — {{patient.name}}
Canine cefepime neurotoxicity [yes / not]. Not a seizure-alone [yes / not]. Stop cefepime [ ]. EEG [ ]. Packet 402 cehsz [ ]. Packet 401 cehcsf [ ]. Packet 386 procaine [ ]. Bare seizure [ ].

DDX:
1. Named cefepime plus neurotoxicity / encephalopathy / nonconvulsive status / myoclonus / confusion — **Canine cefepime neurotoxicity. Not a seizure-alone**
2. Fugate Crit Care 2013 PMID 24200036: cefepime can cause severe underappreciated encephalopathy. Stop the drug. EEG. △ Plumb
3. Packet 402 owns cephalosporin-associated seizures / high CSF cefazolin. Packet 401 owns poor CSF. Packet 386 owns procaine penicillin IV CNS. Packet 409 owns false-positive Coombs. Packet 116 owns seizure without named cefepime neurotoxicity language. Cephalexin / cefazolin / cefpodoxime / cefovecin / ceftriaxone are not this loc. Bare seizure is not this loc
4. Do not harvest a cephalosporin table. Chatellier 2002 is renal-failure neurotoxicity. Jallon 2000 is reversible encephalopathy. Bechtel 1980 is high CSF cefazolin, not this loc. 2022 Neurocrit Care is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cefepime or bare seizure stays dark. Dual cefazolin plus seizure stays 402. Dual cefepime plus seizure without encephalopathy / neurotoxicity / nonconvulsive / myoclonus / confusion stays dark for this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover cefazolin as this loc. Treat 402 high-CSF cefazolin as this loc.
Do next: Name canine cefepime neurotoxicity. Not a seizure-alone. Stop the drug. EEG. △ Plumb. Packet 402 still owns cefazolin seizures. Do not copy a cephalosporin table.

### `ddx-cehctxha`

Ceftriaxone-associated IMHA — {{patient.name}}
Canine ceftriaxone-associated IMHA [yes / not]. Not an IMHA-alone [yes / not]. Stop ceftriaxone [ ]. Packet 392 cehimha [ ]. Packet 409 cehdat [ ]. Packet 126 IMHA [ ]. Bare IMHA [ ].

DDX:
1. Named ceftriaxone plus IMHA / hemolysis / spherocyte / intravascular hemolysis — **Canine ceftriaxone-associated IMHA. Not an IMHA-alone**
2. Garratty Hematology 2009 PMID 20008184: ceftriaxone can cause drug-induced immune hemolytic anemia. Stop the drug. △ Plumb
3. Packet 392 owns cephalexin / cefazolin / cefpodoxime / cefovecin IMHA. Packet 409 owns false-positive Direct Coombs without hemolysis. Packet 410 owns cefepime neurotoxicity. Packet 408 owns bilirubin displacement. Packet 126 owns IMHA without named ceftriaxone. Bare IMHA is not this loc
4. Do not harvest a cephalosporin table. Arndt 1999 is second- and third-generation cephalosporin serology. Seltsam 2000 is ceftriaxone immune haemolysis. Molthan 1967 is false-positive DAT, not this loc. Bloom 1988 is cephalexin-class cytopenia, not this loc
5. Dog or cat can fire. Horse does not fire. Bare ceftriaxone or bare IMHA stays dark. Dual Coombs plus IMHA concatenates 409 then this loc. Dual cephalexin plus IMHA stays 392. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an IMHA-alone. Treat leftover cephalexin as this loc. Treat 409 Coombs-without-hemolysis as this loc.
Do next: Name canine ceftriaxone-associated IMHA. Not an IMHA-alone. Stop the drug. △ Plumb. Packet 392 still owns cephalexin IMHA. Do not copy a cephalosporin table.

### `ddx-cehctan`

Cefotetan-associated IMHA — {{patient.name}}
Canine cefotetan-associated IMHA [yes / not]. Not an IMHA-alone [yes / not]. Stop cefotetan [ ]. Packet 411 cehctxha [ ]. Packet 392 cehimha [ ]. Packet 403 cehmtt [ ]. Packet 126 IMHA [ ]. Bare IMHA [ ].

DDX:
1. Named cefotetan plus IMHA / hemolysis / spherocyte / intravascular hemolysis — **Canine cefotetan-associated IMHA. Not an IMHA-alone**
2. Garratty Hematology 2009 PMID 20008184 / Chenoweth CID 1992 PMID 1445986: cefotetan can cause drug-induced immune hemolytic anemia. Stop the drug. △ Plumb
3. Packet 411 owns ceftriaxone-associated IMHA. Packet 392 owns cephalexin / cefazolin IMHA. Packet 409 owns false-positive Direct Coombs without hemolysis. Packet 403 owns MTT hypoprothrombinemia. Packet 404 owns MTT disulfiram. Packet 126 owns IMHA without named cefotetan. Bare IMHA is not this loc
4. Do not harvest a cephalosporin table. Gallagher 1992 is severe IMHA after cefotetan. Arndt AJCP 2002 is cefotetan-ceftriaxone antibody cross-reactivity, adjacent. Seltsam 2000 is ceftriaxone, not this loc. Lipsky AAC 1984 is MTT bleeding, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cefotetan or bare IMHA stays dark. Dual bleeding plus IMHA concatenates 403 then this loc. Dual ceftriaxone plus IMHA stays 411. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an IMHA-alone. Treat leftover ceftriaxone as this loc. Treat 403 MTT bleeding as this loc.
Do next: Name canine cefotetan-associated IMHA. Not an IMHA-alone. Stop the drug. △ Plumb. Packet 411 still owns ceftriaxone IMHA. Do not copy a cephalosporin table.

### `ddx-cehain`

Cephalosporin-associated AIN — {{patient.name}}
Canine cephalosporin-associated acute interstitial nephritis [yes / not]. Not an AKI-alone [yes / not]. Stop the drug [ ]. Packet 397 cehag [ ]. Packet 412 cehctan [ ]. Packet 411 cehctxha [ ]. Packet 392 cehimha [ ]. Bare AKI [ ].

DDX:
1. Named cephalexin / cefazolin / cefpodoxime / cefovecin / ceftriaxone / cefotetan plus AIN / interstitial nephritis / eosinophiluria / allergic nephritis — **Canine cephalosporin-associated acute interstitial nephritis. Not an AKI-alone**
2. Perazella Nat Rev Nephrol 2010 PMID 20517290: beta-lactam antibiotics including cephalosporins can cause drug-induced acute interstitial nephritis. Stop the drug. △ Plumb
3. Packet 397 owns cephalosporin-aminoglycoside nephrotoxicity stack. Packet 412 owns cefotetan IMHA. Packet 411 owns ceftriaxone IMHA. Packet 392 owns cephalexin-class IMHA. Packet 409 owns false-positive Direct Coombs. Packet 403 owns MTT bleeding. Bare AKI is not this loc
4. Do not harvest a cephalosporin table. Milman 1978 is AIN on penicillin and cephalothin. Durham 1981 is cephalothin allergic AIN. Barza 1978 is tubular nephrotoxicity, not this loc. Longstreth 2004 is cephalexin ATN, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare AKI stays dark. Dual IMHA plus AIN concatenates 392 then this loc. Dual gentamicin plus AKI stays 397. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an AKI-alone. Treat leftover cephalexin plus a creatinine bump as this loc. Treat 397 aminoglycoside stack as this loc.
Do next: Name canine cephalosporin-associated acute interstitial nephritis. Not an AKI-alone. Stop the drug. △ Plumb. Packet 397 still owns the aminoglycoside stack. Do not copy a cephalosporin table.

### `ddx-cehssl`

Cephalosporin serum sickness-like reaction — {{patient.name}}
Canine cephalosporin serum sickness-like reaction [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 391 cephcross [ ]. Packet 385 penhyper [ ]. Packet 413 cehain [ ]. Bare urticaria [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin plus serum sickness / delayed urticaria / arthralgia / erythema multiforme — **Canine cephalosporin serum sickness-like reaction. Not an allergy-alone**
2. Stricker J Clin Epidemiol 1992 PMID 1474414 / Kearns J Pediatr 1994 PMID 7965438: cefaclor can cause serum sickness-like reactions. Stop the drug. △ Plumb
3. Packet 391 owns cephalosporin penicillin cross-reactivity. Packet 385 owns penicillin hypersensitivity. Packet 413 owns cephalosporin AIN. Vaccine or hymenoptera without named cephalosporin stays the existing anaphylaxis loc. Bare urticaria is not this loc
4. Do not harvest a cephalosporin table. Platt 1988 names cefaclor and cephalexin SSLR. Vial 1992 is an eight-case cefaclor series. 2019 JACI Pract is immediate cephalosporin allergy, not this loc. Romano 2004 is T-cell penicillin-ceph cross-reactivity, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare urticaria stays dark. Dual penicillin allergy plus serum sickness concatenates 391 then this loc. Dual AIN stays 413. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus hives as this loc. Treat 391 penicillin cross-reactivity as this loc.
Do next: Name canine cephalosporin serum sickness-like reaction. Not an allergy-alone. Stop the drug. △ Plumb. Packet 391 still owns penicillin cross-reactivity. Do not copy a cephalosporin table.

### `ddx-cehdress`

Cephalosporin-associated DRESS — {{patient.name}}
Canine cephalosporin-associated DRESS [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 414 cehssl [ ]. Packet 413 cehain [ ]. Packet 391 cephcross [ ]. Bare eosinophilia [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus DRESS / drug reaction with eosinophilia / DRESS syndrome / drug-induced hypersensitivity syndrome — **Canine cephalosporin-associated DRESS. Not an allergy-alone**
2. Kardaun Br J Dermatol 2013 PMID 23855313: DRESS is a multisystem adverse drug reaction. Stop the drug. △ Plumb
3. Packet 414 owns cephalosporin serum sickness-like reaction. Packet 413 owns cephalosporin AIN. Packet 391 owns penicillin cross-reactivity. Packet 385 owns penicillin hypersensitivity. Bare eosinophilia is not this loc
4. Do not harvest a cephalosporin table. Cacoub 2011 is the DRESS literature review. Bocquet 1996 coined DRESS. Hansel 2017 is ceftriaxone DRESS confirmed by patch test. Hernanto 2007 is cefadroxil, not this loc. 2023 JAMA Dermatol is SJS/TEN, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare eosinophilia stays dark. Dual SSLR plus DRESS concatenates 414 then this loc. Dual AIN stays 413. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a high eosinophil count as this loc. Treat 414 SSLR as this loc.
Do next: Name canine cephalosporin-associated DRESS. Not an allergy-alone. Stop the drug. △ Plumb. Packet 414 still owns SSLR. Do not copy a cephalosporin table.

### `ddx-cehsjs`

Cephalosporin-associated SJS/TEN — {{patient.name}}
Canine cephalosporin-associated SJS/TEN [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 415 cehdress [ ]. Packet 414 cehssl [ ]. Packet 391 cephcross [ ]. Bare rash [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus SJS / Stevens-Johnson / TEN / toxic epidermal necrolysis — **Canine cephalosporin-associated SJS/TEN. Not an allergy-alone**
2. Roujeau N Engl J Med 1994 PMID 7794310 / 1995 PMID 7477195: drugs including antibiotics can cause SJS/TEN. Stop the drug. △ Plumb
3. Packet 415 owns cephalosporin DRESS. Packet 414 owns cephalosporin SSLR / erythema multiforme. Packet 391 owns penicillin cross-reactivity. Packet 385 owns penicillin hypersensitivity. Bare rash is not this loc
4. Do not harvest a cephalosporin table. Do not harvest SCORTEN. Murray 1992 is cephalexin SJS. Lam 2008 is cephalosporin TEN. Lee JAMA Dermatol 2023 is antibiotic SJS/TEN prevalence, adjacent recency. DePestel 2008 is penicillin allergy, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare rash stays dark. Dual DRESS plus SJS concatenates 415 then this loc. Dual EM stays 414. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a rash as this loc. Treat 415 DRESS as this loc.
Do next: Name canine cephalosporin-associated SJS/TEN. Not an allergy-alone. Stop the drug. △ Plumb. Packet 415 still owns DRESS. Do not copy a cephalosporin table.

### `ddx-cehagep`

Cephalosporin-associated AGEP — {{patient.name}}
Canine cephalosporin-associated AGEP [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 416 cehsjs [ ]. Packet 415 cehdress [ ]. Packet 414 cehssl [ ]. Bare pustule [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus AGEP / acute generalized exanthematous pustulosis / generalized pustulosis — **Canine cephalosporin-associated AGEP. Not an allergy-alone**
2. Sidoroff J Cutan Pathol 2001 PMID 11168761 / Roujeau Arch Dermatol 1991 PMID 1832534: AGEP is a drug-induced pustular reaction pattern. Stop the drug. △ Plumb
3. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 414 owns cephalosporin SSLR. Packet 391 owns penicillin cross-reactivity. Packet 385 owns penicillin hypersensitivity. Bare pustule is not this loc
4. Do not harvest a cephalosporin table. DaCunha 2018 is cephalexin AGEP. Kaya 2012 is ceftriaxone AGEP. Lei 2022 is a cephalosporin AGEP series, adjacent recency. Spider-bite AGEP is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare pustule stays dark. Dual SJS plus AGEP concatenates 416 then this loc. Dual DRESS stays 415. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a pustule as this loc. Treat 416 SJS/TEN as this loc.
Do next: Name canine cephalosporin-associated AGEP. Not an allergy-alone. Stop the drug. △ Plumb. Packet 416 still owns SJS/TEN. Do not copy a cephalosporin table.

### `ddx-cehfde`

Cephalosporin-associated FDE — {{patient.name}}
Canine cephalosporin-associated fixed drug eruption [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 417 cehagep [ ]. Packet 416 cehsjs [ ]. Packet 415 cehdress [ ]. Bare rash [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus FDE / fixed drug eruption / fixed eruption — **Canine cephalosporin-associated fixed drug eruption. Not an allergy-alone**
2. Shiohara Curr Opin Allergy Clin Immunol 2009 PMID 19474709: FDE is a CD8+ intraepidermal memory reaction. Stop the drug. △ Plumb
3. Packet 417 owns cephalosporin AGEP. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 414 owns cephalosporin SSLR. Packet 391 owns penicillin cross-reactivity. Bare rash is not this loc
4. Do not harvest a cephalosporin table. Mahboob 1998 is a 450-case FDE drug series. Ozkaya 2008 is ceftriaxone FDE. Kim 2015 is cefaclor generalized FDE, adjacent. Generalized bullous FDE can imitate TEN, not the 416 loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare rash stays dark. Dual AGEP plus FDE concatenates 417 then this loc. Dual SJS stays 416. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a rash as this loc. Treat 417 AGEP as this loc.
Do next: Name canine cephalosporin-associated fixed drug eruption. Not an allergy-alone. Stop the drug. △ Plumb. Packet 417 still owns AGEP. Do not copy a cephalosporin table.

### `ddx-cehdfev`

Cephalosporin-associated drug fever — {{patient.name}}
Canine cephalosporin-associated drug fever [yes / not]. Not an FUO-alone [yes / not]. Stop the drug [ ]. Packet 418 cehfde [ ]. Packet 417 cehagep [ ]. Packet 203 FUO [ ]. Bare fever [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus drug fever / antibiotic fever / fever of the drug — **Canine cephalosporin-associated drug fever. Not an FUO-alone**
2. Mackowiak Ann Intern Med 1987 PMID 3565971: rash and eosinophilia are not required. Stop the drug. △ Plumb
3. Packet 418 owns cephalosporin FDE. Packet 417 owns cephalosporin AGEP. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Packet 203 owns FUO without drug-fever language. Bare fever is not this loc
4. Do not harvest a cephalosporin table. Patel 2010 is a drug-fever review with antimicrobials. Tabor 1986 names cephalosporins. Oizumi 1989 is parenteral cephalosporin drug fever. 2020 beta-lactam challenges are recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare fever stays dark. Dual FDE plus drug fever concatenates 418 then this loc. Dual FUO without drug-fever language stays 203. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an FUO-alone. Treat leftover cephalexin plus a fever as this loc. Treat 418 FDE as this loc.
Do next: Name canine cephalosporin-associated drug fever. Not an FUO-alone. Stop the drug. △ Plumb. Packet 418 still owns FDE. Do not copy a cephalosporin table.

### `ddx-cehvasc`

Cephalosporin-associated vasculitis — {{patient.name}}
Canine cephalosporin-associated vasculitis [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 419 cehdfev [ ]. Packet 418 cehfde [ ]. Packet 415 cehdress [ ]. Bare vasculitis [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus vasculitis / leukocytoclastic / hypersensitivity vasculitis — **Canine cephalosporin-associated vasculitis. Not an allergy-alone**
2. Carlson Histopathology 2010 PMID 20055902: LCV is small-vessel neutrophilic vasculitis. Stop the drug. △ Plumb
3. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 417 owns cephalosporin AGEP. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare vasculitis is not this loc
4. Do not harvest a cephalosporin table. Mullick 1979 is drug-related vasculitis. ten Holder 2002 names cefaclor. Ali 2017 is cefazolin LCV. Almasoud 2022 is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare vasculitis stays dark. Dual drug fever plus vasculitis concatenates 419 then this loc. Dual FDE stays 418. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a rash as this loc. Treat 419 drug fever as this loc.
Do next: Name canine cephalosporin-associated vasculitis. Not an allergy-alone. Stop the drug. △ Plumb. Packet 419 still owns drug fever. Do not copy a cephalosporin table.

### `ddx-cehlabd`

Cephalosporin-associated linear IgA — {{patient.name}}
Canine cephalosporin-associated linear IgA bullous dermatosis [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 420 cehvasc [ ]. Packet 416 cehsjs [ ]. Packet 418 cehfde [ ]. Bare blister [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus linear IgA / LABD / linear IgA disease — **Canine cephalosporin-associated linear IgA bullous dermatosis. Not an allergy-alone**
2. Wojnarowska J Am Acad Dermatol 1988 PMID 3056993: linear IgA disease is a subepidermal bullous disease with linear IgA at the BMZ. Stop the drug. △ Plumb
3. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 417 owns cephalosporin AGEP. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare blister is not this loc
4. Do not harvest a cephalosporin table. Kuechle 1994 is drug-induced LABD. Fortuna 2012 is a drug-induced LAD review; vancomycin is not this loc. Kim 2015 is ceftriaxone LABD. LABD can imitate TEN, not the 416 loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare blister stays dark. Dual vasculitis plus LABD concatenates 420 then this loc. Dual SJS stays 416. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a blister as this loc. Treat 416 SJS/TEN as this loc.
Do next: Name canine cephalosporin-associated linear IgA bullous dermatosis. Not an allergy-alone. Stop the drug. △ Plumb. Packet 420 still owns vasculitis. Do not copy a cephalosporin table.

### `ddx-cehbpem`

Cephalosporin-associated bullous pemphigoid — {{patient.name}}
Canine cephalosporin-associated bullous pemphigoid [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 421 cehlabd [ ]. Packet 416 cehsjs [ ]. Packet 418 cehfde [ ]. Bare blister [ ]. Bare BP [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus bullous pemphigoid / pemphigoid — **Canine cephalosporin-associated bullous pemphigoid. Not an allergy-alone**
2. Jordon JAMA 1967 PMID 4164640: BP sera contain antibodies specific for the basement zone. Stop the drug. △ Plumb
3. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 417 owns cephalosporin AGEP. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare blister is not this loc. Bare BP is not this loc
4. Do not harvest a cephalosporin table. Stavropoulos 2014 is drug-induced pemphigoid. Bastuji-Garin 1996 is a case-control of drugs associated with BP. Czechowicz 2001 is cephalexin BP. Ganapathineedi 2019 is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare blister stays dark. Dual linear IgA plus pemphigoid concatenates 421 then this loc. Dual SJS stays 416. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a blister as this loc. Treat 421 linear IgA as this loc.
Do next: Name canine cephalosporin-associated bullous pemphigoid. Not an allergy-alone. Stop the drug. △ Plumb. Packet 421 still owns linear IgA. Do not copy a cephalosporin table.

### `ddx-cehpemph`

Cephalosporin-associated pemphigus — {{patient.name}}
Canine cephalosporin-associated pemphigus [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 422 cehbpem [ ]. Packet 421 cehlabd [ ]. Packet 416 cehsjs [ ]. Bare blister [ ]. Pemphigoid [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus pemphigus / pemphigus vulgaris / pemphigus foliaceus — **Canine cephalosporin-associated pemphigus. Not an allergy-alone**
2. Beutner Proc Soc Exp Biol Med 1964 PMID 14233481: pemphigus sera contain antibodies to the epithelial cell surface. Stop the drug. △ Plumb
3. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 417 owns cephalosporin AGEP. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare blister is not this loc. Pemphigoid is not this loc
4. Do not harvest a cephalosporin table. Brenner 1998 is drug-induced pemphigus. Wolf 1991 is induced vs triggered. Wolf 1991 Int J Dermatol is cephalexin PV. Ghaedi 2021 is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare blister stays dark. Dual pemphigoid plus pemphigus concatenates 422 then this loc. Dual SJS stays 416. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a blister as this loc. Treat 422 pemphigoid as this loc.
Do next: Name canine cephalosporin-associated pemphigus. Not an allergy-alone. Stop the drug. △ Plumb. Packet 422 still owns bullous pemphigoid. Do not copy a cephalosporin table.

### `ddx-ceheba`

Cephalosporin-associated EBA — {{patient.name}}
Canine cephalosporin-associated epidermolysis bullosa acquisita [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 423 cehpemph [ ]. Packet 422 cehbpem [ ]. Packet 416 cehsjs [ ]. Bare blister [ ]. Congenital EB [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus epidermolysis bullosa acquisita / EBA / acquired epidermolysis bullosa — **Canine cephalosporin-associated epidermolysis bullosa acquisita. Not an allergy-alone**
2. Woodley N Engl J Med 1984 PMID 6369131: EBA antigen is the skin basement-membrane autoantigen. Stop the drug. △ Plumb
3. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare blister is not this loc. Congenital EB is not this loc
4. Do not harvest a cephalosporin table. Gammon 1984 is salt-split IIF. Roenigk 1971 is nonhereditary adult-onset EBA. Delbaldo 2002 is vancomycin EBA, not this loc. Pathak 2026 is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare blister stays dark. Dual pemphigus plus EBA concatenates 423 then this loc. Dual pemphigoid stays 422. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a blister as this loc. Treat 423 pemphigus as this loc.
Do next: Name canine cephalosporin-associated epidermolysis bullosa acquisita. Not an allergy-alone. Stop the drug. △ Plumb. Packet 423 still owns pemphigus. Do not copy a cephalosporin table.

### `ddx-cehlich`

Cephalosporin-associated lichenoid — {{patient.name}}
Canine cephalosporin-associated lichenoid drug eruption [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 424 ceheba [ ]. Packet 418 cehfde [ ]. Packet 416 cehsjs [ ]. Bare rash [ ]. Lichen planus without -like [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus lichenoid / lichenoid drug / lichen planus-like — **Canine cephalosporin-associated lichenoid drug eruption. Not an allergy-alone**
2. Halevy J Am Acad Dermatol 1993 PMID 8335745: lichenoid drug eruptions can mimic idiopathic lichen planus. Stop the drug. △ Plumb
3. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare rash is not this loc. Idiopathic lichen planus is not this loc
4. Do not harvest a cephalosporin table. Van den Haute 1989 is LDE vs LP histopath. Lage 2012 is LDE vs LP histology. Agarwala 2021 is cephalexin pityriasis lichenoides-like. 2024 ceftriaxone FDE is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare rash stays dark. Dual EBA plus lichenoid concatenates 424 then this loc. Dual FDE stays 418. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a rash as this loc. Treat 418 FDE as this loc.
Do next: Name canine cephalosporin-associated lichenoid drug eruption. Not an allergy-alone. Stop the drug. △ Plumb. Packet 424 still owns EBA. Do not copy a cephalosporin table.

### `ddx-cehdile`

Cephalosporin-associated DILE — {{patient.name}}
Canine cephalosporin-associated drug-induced lupus [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 425 cehlich [ ]. Packet 418 cehfde [ ]. Packet 416 cehsjs [ ]. Bare lupus [ ]. SLE without drug-induced [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus drug-induced lupus / DILE / lupus-like — **Canine cephalosporin-associated drug-induced lupus. Not an allergy-alone**
2. Hess N Engl J Med 1988 PMID 3259288: drugs can produce a lupus-like syndrome. Stop the drug. △ Plumb
3. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare lupus is not this loc. SLE without drug-induced language is not this loc
4. Do not harvest a cephalosporin table. Yung 1994 is DILE review. Borchers 2007 is DILE review. Rubin 2005 is DILE not typical hypersensitivity. Totoritis 1988 is procainamide histone DILE, not this loc. Uz 2007 is cefuroxime DILE, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare lupus stays dark. Dual lichenoid plus DILE concatenates 425 then this loc. Dual FDE stays 418. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus lupus as this loc. Treat 425 lichenoid as this loc.
Do next: Name canine cephalosporin-associated drug-induced lupus. Not an allergy-alone. Stop the drug. △ Plumb. Packet 425 still owns lichenoid. Do not copy a cephalosporin table.

### `ddx-cehem`

Cephalosporin-associated EM — {{patient.name}}
Canine cephalosporin-associated erythema multiforme [yes / not]. Not an SJS/TEN-alone [yes / not]. Stop the drug [ ]. Packet 416 cehsjs [ ]. Packet 426 cehdile [ ]. Packet 418 cehfde [ ]. Bare rash [ ]. Emergency [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus erythema multiforme / EM — **Canine cephalosporin-associated erythema multiforme. Not an SJS/TEN-alone**
2. Bastuji-Garin Arch Dermatol 1993 PMID 8420497: EM is classified separately from SJS/TEN. Stop the drug. △ Plumb
3. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare rash is not this loc. Emergency is not this loc
4. Do not harvest a cephalosporin table. Huff 1983 is EM diagnostic criteria. Assier 1995 is EM with mucosa not SJS. Léauté-Labrèze 2000 is EM vs SJS. HSV is classic EM minor, not this loc. 2021/2023 ceftriaxone EM is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare rash stays dark. Dual SJS plus EM concatenates 416 then this loc. Dual DILE stays 426. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an SJS/TEN-alone. Treat leftover cephalexin plus a rash as this loc. Treat 416 SJS/TEN as this loc.
Do next: Name canine cephalosporin-associated erythema multiforme. Not an SJS/TEN-alone. Stop the drug. △ Plumb. Packet 416 still owns SJS/TEN. Do not copy a cephalosporin table.

### `ddx-cehsweet`

Cephalosporin-associated Sweet — {{patient.name}}
Canine cephalosporin-associated Sweet syndrome [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 427 cehem [ ]. Packet 417 cehagep [ ]. Packet 416 cehsjs [ ]. Bare rash [ ]. Bare sweet [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus Sweet syndrome / acute febrile neutrophilic dermatosis — **Canine cephalosporin-associated Sweet syndrome. Not an allergy-alone**
2. Sweet Br J Dermatol 1964 PMID 14201182: acute febrile neutrophilic dermatosis. Stop the drug. △ Plumb
3. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare rash is not this loc. Bare sweet is not this loc
4. Do not harvest a cephalosporin table. von den Driesch 1994 is Sweet review. Cohen 2007 is classical vs malignancy-associated vs drug-induced. Walker 1996 is TMP-SMX DISS, not this loc. G-CSF is the classic DISS agent, not this loc. AGEP is 417, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare rash stays dark. Dual EM plus Sweet concatenates 427 then this loc. Dual AGEP stays 417. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus a rash as this loc. Treat 417 AGEP as this loc.
Do next: Name canine cephalosporin-associated Sweet syndrome. Not an allergy-alone. Stop the drug. △ Plumb. Packet 427 still owns EM. Do not copy a cephalosporin table.

### `ddx-cehpg`

Cephalosporin-associated PG — {{patient.name}}
Canine cephalosporin-associated pyoderma gangrenosum [yes / not]. Not an allergy-alone [yes / not]. Stop the drug [ ]. Packet 428 cehsweet [ ]. Packet 427 cehem [ ]. Packet 416 cehsjs [ ]. Bare ulcer [ ]. Bare pyoderma [ ]. PG as prostaglandin [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus pyoderma gangrenosum / PG — **Canine cephalosporin-associated pyoderma gangrenosum. Not an allergy-alone**
2. Powell J Am Acad Dermatol 1996 PMID 8609250: PG has distinctive clinical and histologic variants. Stop the drug. △ Plumb
3. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare ulcer is not this loc. Bare pyoderma is not this loc
4. Do not harvest a cephalosporin table. Su 2004 is diagnostic criteria. Wollina 2007 is noninfectious neutrophilic dermatosis. Brooklyn 2006 is easy-to-misdiagnose PG. Ahronowitz 2012 is recency, not this loc. 2024 cephalexin as failed empiric is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare ulcer stays dark. Dual Sweet plus PG concatenates 428 then this loc. Dual EM stays 427. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this an allergy-alone. Treat leftover cephalexin plus an ulcer as this loc. Treat 428 Sweet as this loc.
Do next: Name canine cephalosporin-associated pyoderma gangrenosum. Not an allergy-alone. Stop the drug. △ Plumb. Packet 428 still owns Sweet. Do not copy a cephalosporin table.

### `ddx-cehdili`

Cephalosporin-associated DILI — {{patient.name}}
Canine cephalosporin-associated DILI [yes / not]. Not a sepsis-alone [yes / not]. Stop the drug [ ]. Packet 429 cehpg [ ]. Packet 405 sludge [ ]. Packet 384 tetrahep [ ]. Packet 416 cehsjs [ ]. Bare ALT [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus DILI / drug-induced liver / hepatotoxicity — **Canine cephalosporin-associated DILI. Not a sepsis-alone**
2. Danan J Clin Epidemiol 1993 PMID 8229110: DILI is a diagnosis of exclusion. Stop the drug. △ Plumb
3. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 405 owns ceftriaxone biliary sludge. Packet 391 owns penicillin cross-reactivity. Packet 384 owns tetracycline hepatotoxicity. Bare ALT is not this loc
4. Do not harvest a cephalosporin table. Aithal 2011 is phenotype standardization. Chalasani 2014 is ACG idiosyncratic DILI. Benichou 1993 is RUCAM validation. Rockey 2010 is DILIN vs RUCAM. 2022 ceftriaxone DILI case is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare ALT stays dark. Dual PG plus DILI concatenates 429 then this loc. Dual sludge stays 405. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a sepsis-alone. Treat leftover cephalexin plus an ALT as this loc. Treat 405 sludge as this loc.
Do next: Name canine cephalosporin-associated DILI. Not a sepsis-alone. Stop the drug. △ Plumb. Packet 429 still owns PG. Packet 405 still owns sludge. Do not copy a cephalosporin table.

### `ddx-cehpanc`

Cephalosporin-associated pancreatitis — {{patient.name}}
Canine cephalosporin-associated pancreatitis [yes / not]. Not a GI-alone [yes / not]. Stop the drug [ ]. Packet 430 cehdili [ ]. Packet 316 panc [ ]. Packet 405 sludge [ ]. Bare vomiting [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus pancreatitis / pancreatic — **Canine cephalosporin-associated pancreatitis. Not a GI-alone**
2. Mallory Gastroenterology 1980 PMID 6986321: drug-induced pancreatitis is a diagnosis of exclusion. Stop the drug. △ Plumb
3. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 405 owns ceftriaxone biliary sludge. Packet 391 owns penicillin cross-reactivity. Packet 316 owns named pancreatitis. Bare vomiting is not this loc
4. Do not harvest a cephalosporin table. Badalov 2007 is Class I–IV DIP. Trivedi 2005 is cephalosporins not Class I. Tenner 2013 is AP management, not this loc. 2025 ceftriaxone pancreatitis via sludge is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare vomiting stays dark. Dual DILI plus pancreatitis concatenates 430 then this loc. Dual named pancreatitis concatenates 316 then this loc. Dual sludge stays 405. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a GI-alone. Treat leftover cephalexin plus vomiting as this loc. Treat 316 named pancreatitis as this loc.
Do next: Name canine cephalosporin-associated pancreatitis. Not a GI-alone. Stop the drug. △ Plumb. Packet 430 still owns DILI. Packet 316 still owns named pancreatitis. Do not copy a cephalosporin table.

### `ddx-cehpie`

Cephalosporin-associated PIE — {{patient.name}}
Canine cephalosporin-associated eosinophilic pneumonia [yes / not]. Not a pneumonia-alone [yes / not]. Stop the drug [ ]. Packet 431 cehpanc [ ]. Packet 430 cehdili [ ]. Packet 410 cefepime [ ]. Bare cough [ ]. Leftover pie [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus eosinophilic pneumonia / PIE / pulmonary infiltrates with eosinophilia — **Canine cephalosporin-associated eosinophilic pneumonia. Not a pneumonia-alone**
2. Carrington N Engl J Med 1969 PMID 5773637: eosinophilic pneumonia has a distinctive peripheral infiltrate. Stop the drug. △ Plumb
3. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare cough is not this loc. Leftover pie is not this loc
4. Do not harvest a cephalosporin table. Allen 1994 is eosinophilic lung diseases. Solomon 2006 is drug/toxin-induced EP. Bartal 2018 is recency, not this loc. 2021 cefepime EP is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare cough stays dark. Dual pancreatitis plus PIE concatenates 431 then this loc. Dual DILI stays 430. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a pneumonia-alone. Treat leftover cephalexin plus a cough as this loc. Treat leftover pie as this loc.
Do next: Name canine cephalosporin-associated eosinophilic pneumonia. Not a pneumonia-alone. Stop the drug. △ Plumb. Packet 431 still owns pancreatitis. Do not copy a cephalosporin table.

### `ddx-cehhp`

Cephalosporin-associated HP — {{patient.name}}
Canine cephalosporin-associated hypersensitivity pneumonitis [yes / not]. Not a pneumonia-alone [yes / not]. Stop the drug [ ]. Packet 432 cehpie [ ]. Packet 338 helicobacter [ ]. Packet 431 cehpanc [ ]. Bare cough [ ]. HP as pylori [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus hypersensitivity pneumonitis / HP / extrinsic allergic alveolitis — **Canine cephalosporin-associated hypersensitivity pneumonitis. Not a pneumonia-alone**
2. Lacasse Am J Respir Crit Care Med 2003 PMID 12842854: HP is diagnosed from exposure and delayed symptoms. Stop the drug. △ Plumb
3. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Packet 338 owns Helicobacter. Bare cough is not this loc. HP as pylori is not this loc
4. Do not harvest a cephalosporin table. Richerson 1989 is HP evaluation guidelines. 2015 R1-side-chain HP is recency, not this loc. 2023 ceftriaxone HP is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare cough stays dark. Dual PIE plus HP concatenates 432 then this loc. Dual DILI stays 430. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a pneumonia-alone. Treat leftover cephalexin plus a cough as this loc. Treat Helicobacter pylori as this loc.
Do next: Name canine cephalosporin-associated hypersensitivity pneumonitis. Not a pneumonia-alone. Stop the drug. △ Plumb. Packet 432 still owns PIE. Do not copy a cephalosporin table.

### `ddx-cehboop`

Cephalosporin-associated BOOP — {{patient.name}}
Canine cephalosporin-associated organizing pneumonia [yes / not]. Not a pneumonia-alone [yes / not]. Stop the drug [ ]. Packet 433 cehhp [ ]. Packet 432 cehpie [ ]. Bare cough [ ]. COP as coprophagia [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus organizing pneumonia / BOOP / cryptogenic organizing pneumonia / COP — **Canine cephalosporin-associated organizing pneumonia. Not a pneumonia-alone**
2. Epler N Engl J Med 1985 PMID 3965933: BOOP is patchy organizing pneumonia. Stop the drug. △ Plumb
3. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 391 owns penicillin cross-reactivity. Bare cough is not this loc. COP as coprophagia is not this loc
4. Do not harvest a cephalosporin table. Cordier 1989 is idiopathic BOOP clinical profiles. Epler 2004 is drug-induced BOOP. Temozolomide BOOP is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare cough stays dark. Dual HP plus BOOP concatenates 433 then this loc. Dual PIE stays 432. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a pneumonia-alone. Treat leftover cephalexin plus a cough as this loc. Treat coprophagia as this loc.
Do next: Name canine cephalosporin-associated organizing pneumonia. Not a pneumonia-alone. Stop the drug. △ Plumb. Packet 433 still owns HP. Do not copy a cephalosporin table.

### `ddx-cehmyo`

Cephalosporin-associated myocarditis — {{patient.name}}
Canine cephalosporin-associated myocarditis [yes / not]. Not a sepsis-alone [yes / not]. Stop the drug [ ]. Packet 434 cehboop [ ]. Packet 415 cehdress [ ]. Bare tachycardia [ ]. Kounis [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus myocarditis / myocardial inflammation — **Canine cephalosporin-associated myocarditis. Not a sepsis-alone**
2. Aretz Am J Cardiovasc Pathol 1987 PMID 3455232: Dallas criteria require inflammatory infiltrate with myocyte injury. Stop the drug. △ Plumb
3. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare tachycardia is not this loc. Kounis is not this loc
4. Do not harvest a cephalosporin table. Cooper 2009 is myocarditis review. Caforio 2013 is ESC clinically suspected myocarditis. Beghetti 1998 is cefaclor hypersensitivity myocarditis. 2021 DRESS myocarditis is recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare tachycardia stays dark. Dual BOOP plus myocarditis concatenates 434 then this loc. Dual DRESS stays 415. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a sepsis-alone. Treat leftover cephalexin plus tachycardia as this loc. Treat 415 DRESS as this loc.
Do next: Name canine cephalosporin-associated myocarditis. Not a sepsis-alone. Stop the drug. △ Plumb. Packet 434 still owns BOOP. Packet 415 still owns DRESS. Do not copy a cephalosporin table.

### `ddx-cehperi`

Cephalosporin-associated pericarditis — {{patient.name}}
Canine cephalosporin-associated pericarditis [yes / not]. Not a sepsis-alone [yes / not]. Stop the drug [ ]. Packet 435 cehmyo [ ]. Packet 415 cehdress [ ]. Bare tachycardia [ ]. Effusion without pericarditis [ ]. Kounis [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus pericarditis / pericardial inflammation — **Canine cephalosporin-associated pericarditis. Not a sepsis-alone**
2. Adler Eur Heart J 2015 PMID 26320112: clinical pericarditis needs two of four criteria. Stop the drug. △ Plumb
3. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare tachycardia is not this loc. Effusion or tamponade without pericarditis language is not this loc. Kounis is not this loc
4. Do not harvest a cephalosporin table. Do not harvest an Imazio colchicine table. Maisch 2004 is prior ESC pericardial guidelines. Troughton 2004 is a pericarditis review. 2026 cefdinir myopericarditis is recency, not this loc. Davey minocycline is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare tachycardia stays dark. Dual myocarditis plus pericarditis concatenates 435 then this loc. Dual DRESS stays 415. Dual myocarditis without pericarditis language stays 435. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a sepsis-alone. Treat leftover cephalexin plus tachycardia as this loc. Treat 435 myocarditis as this loc. Treat 415 DRESS as this loc.
Do next: Name canine cephalosporin-associated pericarditis. Not a sepsis-alone. Stop the drug. △ Plumb. Packet 435 still owns myocarditis. Packet 415 still owns DRESS. Do not copy a cephalosporin table.

### `ddx-cehasep`

Cephalosporin-associated aseptic meningitis — {{patient.name}}
Canine cephalosporin-associated aseptic meningitis [yes / not]. Not a meningitis-alone [yes / not]. Stop the drug [ ]. Packet 401 cehcsf [ ]. Packet 436 cehperi [ ]. Packet 402 cehsz [ ]. Packet 410 cehfep [ ]. Bare neck pain [ ]. Infectious meningitis without aseptic language [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus aseptic meningitis / chemical meningitis / sterile meningitis — **Canine cephalosporin-associated aseptic meningitis. Not a meningitis-alone**
2. Moris Arch Intern Med 1999 PMID 10371226: DIAM is a diagnosis of exclusion. Stop the drug. △ Plumb
3. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare neck pain is not this loc. Infectious meningitis without aseptic / chemical / sterile language is not this loc
4. Do not harvest a cephalosporin table. Jolles 2000 is DIAM diagnosis and management. Marinac 1992 is drug- and chemical-induced aseptic meningitis. Creel 1995 is cephalexin / cefazolin recurrent aseptic meningitis. Nakajima 2007 and Bihan 2019 are recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare neck pain stays dark. Dual first-generation plus aseptic meningitis concatenates 401 then this loc. Dual infectious meningitis without aseptic language stays 401. Dual ceftriaxone plus aseptic meningitis fires this loc without 401. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a meningitis-alone. Treat leftover cephalexin plus neck pain as this loc. Treat 401 poor CSF as this loc. Treat infectious meningitis without aseptic language as this loc.
Do next: Name canine cephalosporin-associated aseptic meningitis. Not a meningitis-alone. Stop the drug. △ Plumb. Packet 401 still owns poor CSF. Packet 436 still owns pericarditis. Do not copy a cephalosporin table.

### `ddx-cehenc`

Cephalosporin-associated encephalitis — {{patient.name}}
Canine cephalosporin-associated encephalitis [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 401 cehcsf [ ]. Packet 410 cehfep [ ]. Packet 437 cehasep [ ]. Packet 402 cehsz [ ]. Bare seizure [ ]. Encephalopathy without encephalitis [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus encephalitis / encephalitic / meningoencephalitis — **Canine cephalosporin-associated encephalitis. Not a seizure-alone**
2. Venkatesan Clin Infect Dis 2013 PMID 23861361: encephalitis is brain-parenchyma inflammation, not leftover encephalopathy. Stop the drug. △ Plumb
3. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 437 owns cephalosporin aseptic meningitis. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Encephalopathy without encephalitis language is not this loc. CSF without encephalitis is not this loc
4. Do not harvest a cephalosporin table. Tunkel 2008 is IDSA encephalitis guidelines. Graus 2016 is autoimmune encephalitis, not this loc. Roncon-Albuquerque 2009 is ceftriaxone encephalopathy, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual first-generation plus encephalitis concatenates 401 then this loc. Dual CSF without encephalitis stays 401. Dual ceftriaxone plus encephalitis fires this loc without 401. Dual encephalopathy stays 410-adjacent. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover cephalexin plus seizure as this loc. Treat 401 poor CSF as this loc. Treat 410 cefepime encephalopathy as this loc. Treat 437 aseptic meningitis as this loc.
Do next: Name canine cephalosporin-associated encephalitis. Not a seizure-alone. Stop the drug. △ Plumb. Packet 401 still owns poor CSF. Packet 410 still owns cefepime. Packet 437 still owns aseptic meningitis. Do not copy a cephalosporin table.

### `ddx-cehmyel`

Cephalosporin-associated myelitis — {{patient.name}}
Canine cephalosporin-associated myelitis [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 438 cehenc [ ]. Packet 437 cehasep [ ]. Packet 401 cehcsf [ ]. Packet 402 cehsz [ ]. Bare seizure [ ]. Lyme-ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus myelitis / transverse myelitis / spinal cord inflammation — **Canine cephalosporin-associated myelitis. Not a seizure-alone**
2. TMCWG Neurology 2002 PMID 12236201: ATM is a focal inflammatory spinal-cord disorder, not leftover infectious myelitis. Stop the drug. △ Plumb
3. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Encephalitis without myelitis language is not this loc. Lyme TM treated with ceftriaxone is infectious myelitis, not this loc
4. Do not harvest a cephalosporin table. Scott AAN 2011 is evidence-based TM evaluation. Frohman 2010 is TM clinical-practice review. Gritsch 2022 is TNF-I / ICI myelopathy recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual myelitis without CSF / encephalitis language fires this loc without 401. Dual first-generation plus encephalitis stays 401 then 438. Dual Lyme-ceftriaxone as infectious-TM treatment is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover Lyme-ceftriaxone as this loc. Treat 438 encephalitis as this loc. Treat 437 aseptic meningitis as this loc.
Do next: Name canine cephalosporin-associated myelitis. Not a seizure-alone. Stop the drug. △ Plumb. Packet 438 still owns encephalitis. Packet 437 still owns aseptic meningitis. Do not copy a cephalosporin table.

### `ddx-cehadem`

Cephalosporin-associated ADEM — {{patient.name}}
Canine cephalosporin-associated ADEM [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 439 cehmyel [ ]. Packet 438 cehenc [ ]. Packet 437 cehasep [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus ADEM / acute disseminated encephalomyelitis / postinfectious encephalomyelitis — **Canine cephalosporin-associated ADEM. Not a seizure-alone**
2. Krupp Mult Scler 2013 PMID 23572237: ADEM requires a first polyfocal CNS event with encephalopathy not explained by fever. Pohl Neurology 2016 PMID 27572859: ADEM is a diagnosis of exclusion. Stop the drug. △ Plumb
3. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Encephalitis without ADEM language is not this loc. Myelitis without ADEM language is not this loc. Empiric ceftriaxone for presumed meningoencephalitis is not this loc
4. Do not harvest a cephalosporin table. Krupp 2007 is original IPMSSG consensus definitions. Pohl 2016 is ADEM as a diagnosis of exclusion. Empiric-ceftriaxone ADEM recency is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual ADEM without CSF / encephalitis language fires this loc without 401. Dual first-generation plus encephalitis stays 401 then 438. Dual myelitis stays 439. Dual empiric-ceftriaxone as infectious-meningoencephalitis coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover encephalitis or leftover myelitis as this loc. Treat 439 myelitis as this loc. Treat 438 encephalitis as this loc.
Do next: Name canine cephalosporin-associated ADEM. Not a seizure-alone. Stop the drug. △ Plumb. Packet 439 still owns myelitis. Packet 438 still owns encephalitis. Do not copy a cephalosporin table.

### `ddx-cehgbs`

Cephalosporin-associated Guillain-Barré — {{patient.name}}
Canine cephalosporin-associated Guillain-Barré [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 440 cehadem [ ]. Packet 439 cehmyel [ ]. Packet 438 cehenc [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus Guillain-Barré / Guillain-Barre / GBS / acute polyradiculoneuritis — **Canine cephalosporin-associated Guillain-Barré. Not a seizure-alone**
2. Asbury Ann Neurol 1990 PMID 2194422: GBS needs progressive bilateral weakness and areflexia, not leftover myelitis. Stop the drug. △ Plumb
3. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. ADEM without GBS language is not this loc. Myelitis without GBS language is not this loc. Empiric ceftriaxone for Campylobacter / E. coli / Lyme GBS is leftover-infectious treatment, not this loc
4. Do not harvest a cephalosporin table. Willison 2016 is GBS review. Leonhard 2019 is ten-step GBS diagnosis. Sejvar 2011 is Brighton GBS case definition. Empiric-ceftriaxone GBS recency is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual GBS without CSF / encephalitis language fires this loc without 401. Dual first-generation plus encephalitis stays 401 then 438. Dual myelitis stays 439. Dual ADEM stays 440. Dual empiric-ceftriaxone as leftover-infectious GBS coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover myelitis or leftover-infectious ceftriaxone as this loc. Treat 440 ADEM as this loc. Treat 439 myelitis as this loc.
Do next: Name canine cephalosporin-associated Guillain-Barré. Not a seizure-alone. Stop the drug. △ Plumb. Packet 440 still owns ADEM. Packet 439 still owns myelitis. Do not copy a cephalosporin table.

### `ddx-cehcidp`

Cephalosporin-associated CIDP — {{patient.name}}
Canine cephalosporin-associated CIDP [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 441 cehgbs [ ]. Packet 440 cehadem [ ]. Packet 439 cehmyel [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus CIDP / chronic inflammatory demyelinating polyneuropathy / chronic inflammatory demyelinating polyradiculoneuropathy — **Canine cephalosporin-associated CIDP. Not a seizure-alone**
2. Van den Bergh J Peripher Nerv Syst 2010 PMID 20433600: CIDP is progressive or relapsing over more than 2 months, not leftover GBS. Stop the drug. △ Plumb
3. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Guillain-Barré without CIDP language is not this loc. ADEM without CIDP language is not this loc. Empiric ceftriaxone for nocardiosis on CIDP immunosuppression is leftover-infectious treatment, not this loc
4. Do not harvest a cephalosporin table. Dyck 1975 coined chronic inflammatory polyradiculoneuropathy. Van den Bergh 2010 is EFNS/PNS CIDP guideline. Empiric-ceftriaxone nocardiosis recency is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual CIDP without CSF / encephalitis language fires this loc without 401. Dual GBS stays 441. Dual ADEM stays 440. Dual myelitis stays 439. Dual empiric-ceftriaxone as leftover-infectious nocardiosis coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover Guillain-Barré as this loc. Treat 441 Guillain-Barré as this loc. Treat 440 ADEM as this loc.
Do next: Name canine cephalosporin-associated CIDP. Not a seizure-alone. Stop the drug. △ Plumb. Packet 441 still owns Guillain-Barré. Packet 440 still owns ADEM. Do not copy a cephalosporin table.

### `ddx-cehmfs`

Cephalosporin-associated Miller Fisher — {{patient.name}}
Canine cephalosporin-associated Miller Fisher [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 442 cehcidp [ ]. Packet 441 cehgbs [ ]. Packet 440 cehadem [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus Miller Fisher / Miller-Fisher / anti-GQ1b — **Canine cephalosporin-associated Miller Fisher. Not a seizure-alone**
2. Fisher N Engl J Med 1956 PMID 13334797: Miller Fisher is ophthalmoplegia, ataxia, and areflexia, not leftover GBS. Stop the drug. △ Plumb
3. Packet 442 owns cephalosporin CIDP. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CIDP without Miller Fisher language is not this loc. Guillain-Barré without Miller Fisher language is not this loc. Empiric ceftriaxone for Campylobacter / Lyme Miller Fisher is leftover-infectious treatment, not this loc
4. Do not harvest a cephalosporin table. Chiba 1993 is anti-GQ1b ophthalmoplegia chemistry. Chiba 1992 is anti-GQ1b as a Miller Fisher marker. Empiric-ceftriaxone Campylobacter recency is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual Miller Fisher without CSF / encephalitis language fires this loc without 401. Dual CIDP stays 442. Dual GBS stays 441. Dual ADEM stays 440. Dual empiric-ceftriaxone as leftover-infectious Campylobacter coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover Guillain-Barré as this loc. Treat 442 CIDP as this loc. Treat 441 Guillain-Barré as this loc.
Do next: Name canine cephalosporin-associated Miller Fisher. Not a seizure-alone. Stop the drug. △ Plumb. Packet 442 still owns CIDP. Packet 441 still owns Guillain-Barré. Do not copy a cephalosporin table.

### `ddx-cehmg`

Cephalosporin-associated myasthenia — {{patient.name}}
Canine cephalosporin-associated myasthenia [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 443 cehmfs [ ]. Packet 442 cehcidp [ ]. Packet 441 cehgbs [ ]. Packet 401 cehcsf [ ]. Packet 369 amino-nmj [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus myasthenia / myasthenic / myasthenic crisis — **Canine cephalosporin-associated myasthenia. Not a seizure-alone**
2. Drachman N Engl J Med 1994 PMID 8190158: myasthenia is fatigable NMJ weakness, not leftover Miller Fisher. Stop the drug. △ Plumb
3. Packet 443 owns cephalosporin Miller Fisher. Packet 442 owns cephalosporin CIDP. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 369 owns aminoglycoside neuromuscular blockade. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Miller Fisher without myasthenia language is not this loc. CIDP without myasthenia language is not this loc. Empiric ceftriaxone for Lyme myasthenia is leftover-infectious treatment, not this loc
4. Do not harvest a cephalosporin table. Sanders 2016 is international MG consensus. Gilhus 2016 is MG clinical review. Empiric-ceftriaxone Lyme recency is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual myasthenia without CSF / encephalitis language fires this loc without 401. Dual Miller Fisher stays 443. Dual CIDP stays 442. Dual GBS stays 441. Dual empiric-ceftriaxone as leftover-infectious Lyme coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover Miller Fisher as this loc. Treat 443 Miller Fisher as this loc. Treat 442 CIDP as this loc.
Do next: Name canine cephalosporin-associated myasthenia. Not a seizure-alone. Stop the drug. △ Plumb. Packet 443 still owns Miller Fisher. Packet 442 still owns CIDP. Do not copy a cephalosporin table.

### `ddx-cehkounis`

Cephalosporin-associated Kounis — {{patient.name}}
Canine cephalosporin-associated Kounis [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 444 cehmg [ ]. Packet 435 cehmyo [ ]. Packet 436 cehperi [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus Kounis / allergic myocardial infarction / allergic acute coronary — **Canine cephalosporin-associated Kounis. Not a seizure-alone**
2. Kounis Int J Cardiol 2006 PMID 16249041: Kounis is allergic angina and allergic myocardial infarction, not leftover myocarditis. Stop the drug. △ Plumb
3. Packet 444 owns cephalosporin myasthenia. Packet 443 owns cephalosporin Miller Fisher. Packet 442 owns cephalosporin CIDP. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Myocarditis without Kounis language is not this loc. Pericarditis without Kounis language is not this loc. Saleh 2014 ceftriaxone Kounis is recency, not this loc
4. Do not harvest a cephalosporin table. Kounis 1991 coined allergic angina. Saleh 2014 is ceftriaxone recency, not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual Kounis without CSF / encephalitis language fires this loc without 401. Dual myasthenia stays 444. Dual myocarditis stays 435. Dual pericarditis stays 436. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover myocarditis as this loc. Treat 435 myocarditis as this loc. Treat 444 myasthenia as this loc.
Do next: Name canine cephalosporin-associated Kounis. Not a seizure-alone. Stop the drug. △ Plumb. Packet 444 still owns myasthenia. Packet 435 still owns myocarditis. Do not copy a cephalosporin table.

### `ddx-cehbbe`

Cephalosporin-associated Bickerstaff — {{patient.name}}
Canine cephalosporin-associated Bickerstaff [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 445 cehkounis [ ]. Packet 438 cehenc [ ]. Packet 443 cehmfs [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus Bickerstaff — **Canine cephalosporin-associated Bickerstaff. Not a seizure-alone**
2. Odaka Brain 2003 PMID 12847079: Bickerstaff is brainstem encephalitis with a GBS-overlap subgroup, not leftover encephalitis. Stop the drug. △ Plumb
3. Packet 445 owns cephalosporin Kounis. Packet 444 owns cephalosporin myasthenia. Packet 443 owns cephalosporin Miller Fisher. Packet 442 owns cephalosporin CIDP. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Encephalitis without Bickerstaff language is not this loc. Miller Fisher without Bickerstaff language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Bickerstaff 1957 coined the grave brainstem syndrome. Empiric leftover-infectious ceftriaxone is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual Bickerstaff without CSF / encephalitis language fires this loc without 401. Dual Kounis stays 445. Dual encephalitis stays 438. Dual Miller Fisher stays 443. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover encephalitis as this loc. Treat 438 encephalitis as this loc. Treat 445 Kounis as this loc.
Do next: Name canine cephalosporin-associated Bickerstaff. Not a seizure-alone. Stop the drug. △ Plumb. Packet 445 still owns Kounis. Packet 438 still owns encephalitis. Do not copy a cephalosporin table.

### `ddx-cehphren`

Cephalosporin-associated phrenic neuropathy — {{patient.name}}
Canine cephalosporin-associated phrenic neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 446 cehbbe [ ]. Packet 441 cehgbs [ ]. Packet 438 cehenc [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus phrenic — **Canine cephalosporin-associated phrenic neuropathy. Not a seizure-alone**
2. McCool N Engl J Med 2012 PMID 22397655: Phrenic neuropathy is diaphragm dysfunction from phrenic-nerve failure, not leftover Guillain-Barré. Stop the drug. △ Plumb
3. Packet 446 owns cephalosporin Bickerstaff. Packet 445 owns cephalosporin Kounis. Packet 444 owns cephalosporin myasthenia. Packet 443 owns cephalosporin Miller Fisher. Packet 442 owns cephalosporin CIDP. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Neuropathy without phrenic language is not this loc. Diaphragmatic paralysis without phrenic language is not this loc. Guillain-Barré without phrenic language is not this loc. Bickerstaff without phrenic language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Gibson 1989 is diaphragmatic-paresis pathophysiology. Bon 2019 leftover-infectious Lyme ceftriaxone is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual phrenic without CSF / encephalitis language fires this loc without 401. Dual Bickerstaff stays 446. Dual Guillain-Barré stays 441. Dual encephalitis stays 438. Dual empiric-ceftriaxone as leftover-infectious Lyme coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover Guillain-Barré as this loc. Treat 441 Guillain-Barré as this loc. Treat 446 Bickerstaff as this loc.
Do next: Name canine cephalosporin-associated phrenic neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 446 still owns Bickerstaff. Packet 441 still owns Guillain-Barré. Do not copy a cephalosporin table.

### `ddx-cehon`

Cephalosporin-associated optic neuritis — {{patient.name}}
Canine cephalosporin-associated optic neuritis [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 170 dilated-fixed [ ]. Packet 447 cehphren [ ]. Packet 438 cehenc [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus optic neuritis — **Canine cephalosporin-associated optic neuritis. Not a seizure-alone**
2. Beck N Engl J Med 1992 PMID 1734247: Optic neuritis is inflammatory optic-nerve demyelination, not leftover infectious ceftriaxone night. Stop the drug. △ Plumb
3. Packet 170 owns dilated-fixed optic neuritis as the blindness loc. Packet 447 owns cephalosporin phrenic neuropathy. Packet 446 owns cephalosporin Bickerstaff. Packet 445 owns cephalosporin Kounis. Packet 444 owns cephalosporin myasthenia. Packet 443 owns cephalosporin Miller Fisher. Packet 442 owns cephalosporin CIDP. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 434 owns cephalosporin BOOP. Packet 433 owns cephalosporin HP. Packet 432 owns cephalosporin PIE. Packet 431 owns cephalosporin pancreatitis. Packet 430 owns cephalosporin DILI. Packet 429 owns cephalosporin PG. Packet 428 owns cephalosporin Sweet. Packet 427 owns cephalosporin EM. Packet 426 owns cephalosporin DILE. Packet 425 owns cephalosporin lichenoid. Packet 424 owns cephalosporin EBA. Packet 423 owns cephalosporin pemphigus. Packet 422 owns cephalosporin bullous pemphigoid. Packet 421 owns cephalosporin linear IgA. Packet 420 owns cephalosporin vasculitis. Packet 419 owns cephalosporin drug fever. Packet 418 owns cephalosporin FDE. Packet 416 owns cephalosporin SJS/TEN. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Neuritis without optic language is not this loc. Optic without neuritis language is not this loc. Phrenic without optic neuritis language is not this loc. Empiric leftover-infectious Lyme ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Toosy 2014 is the optic-neuritis review. Blanc 2010 leftover-infectious Lyme ceftriaxone is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual optic neuritis without CSF / encephalitis language fires this loc without 401. Dual phrenic stays 447. Dual Bickerstaff stays 446. Dual encephalitis stays 438. Dual empiric-ceftriaxone as leftover-infectious Lyme coverage is not this loc. Packet 170 still concatenates as the blindness loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover infectious ceftriaxone as this loc. Treat 447 phrenic as this loc. Treat 170 dilated-fixed as this loc alone.
Do next: Name canine cephalosporin-associated optic neuritis. Not a seizure-alone. Stop the drug. △ Plumb. Packet 447 still owns phrenic. Packet 170 still owns dilated-fixed optic neuritis. Do not copy a cephalosporin table.

### `ddx-cehcn`

Cephalosporin-associated cranial neuropathy — {{patient.name}}
Canine cephalosporin-associated cranial neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 448 cehon [ ]. Packet 447 cehphren [ ]. Packet 137 CN VII [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus cranial neuropathy — **Canine cephalosporin-associated cranial neuropathy. Not a seizure-alone**
2. Keane Arch Neurol 2005 PMID 16286545: Cranial neuropathy is multiple cranial-nerve palsy, not leftover optic neuritis. Stop the drug. △ Plumb
3. Packet 448 owns cephalosporin optic neuritis. Packet 447 owns cephalosporin phrenic neuropathy. Packet 446 owns cephalosporin Bickerstaff. Packet 445 owns cephalosporin Kounis. Packet 444 owns cephalosporin myasthenia. Packet 443 owns cephalosporin Miller Fisher. Packet 442 owns cephalosporin CIDP. Packet 441 owns cephalosporin Guillain-Barré. Packet 440 owns cephalosporin ADEM. Packet 439 owns cephalosporin myelitis. Packet 438 owns cephalosporin encephalitis. Packet 437 owns cephalosporin aseptic meningitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. Packet 436 owns cephalosporin pericarditis. Packet 435 owns cephalosporin myocarditis. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Neuropathy without cranial language is not this loc. Cranial without neuropathy language is not this loc. Optic neuritis without cranial neuropathy language is not this loc. Empiric leftover-infectious Lyme ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Carroll 2009 is the multiple-cranial-neuropathies review. Krishnamurthy 1993 leftover-infectious Lyme ceftriaxone is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual cranial neuropathy without CSF / encephalitis language fires this loc without 401. Dual optic neuritis stays 448. Dual phrenic stays 447. Dual facial CN VII stays 137. Dual empiric-ceftriaxone as leftover-infectious Lyme coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover optic neuritis as this loc. Treat 448 optic neuritis as this loc. Treat 137 facial CN VII as this loc.
Do next: Name canine cephalosporin-associated cranial neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 448 still owns optic neuritis. Packet 137 still owns facial CN VII. Do not copy a cephalosporin table.

### `ddx-cehfacn`

Cephalosporin-associated facial neuropathy — {{patient.name}}
Canine cephalosporin-associated facial neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 449 cehcn [ ]. Packet 137 CN VII [ ]. Packet 448 cehon [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus facial neuropathy — **Canine cephalosporin-associated facial neuropathy. Not a seizure-alone**
2. Peitersen Acta Otolaryngol Suppl 2002 PMID 12482166: Facial neuropathy is peripheral facial-nerve palsy, not leftover cranial neuropathy. Stop the drug. △ Plumb
3. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 447 owns cephalosporin phrenic neuropathy. Packet 446 owns cephalosporin Bickerstaff. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII / idiopathic facial paralysis. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Facial paralysis without neuropathy language is not this loc. Facial without neuropathy language is not this loc. Cranial neuropathy without facial neuropathy language is not this loc. Empiric leftover-infectious Lyme ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Gilden 2004 is the NEJM Bell's palsy clinical practice. Halperin 1992 leftover-infectious Lyme ceftriaxone is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual facial neuropathy without CSF / encephalitis language fires this loc without 401. Dual cranial neuropathy stays 449. Dual facial paralysis stays 137. Dual optic neuritis stays 448. Dual empiric-ceftriaxone as leftover-infectious Lyme coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover cranial neuropathy as this loc. Treat 449 cranial neuropathy as this loc. Treat 137 facial CN VII as this loc.
Do next: Name canine cephalosporin-associated facial neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 449 still owns cranial neuropathy. Packet 137 still owns facial CN VII. Do not copy a cephalosporin table.

### `ddx-cehtrig`

Cephalosporin-associated trigeminal neuropathy — {{patient.name}}
Canine cephalosporin-associated trigeminal neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 450 cehfacn [ ]. Dropped-jaw trigeminal neuritis [ ]. Packet 449 cehcn [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus trigeminal neuropathy — **Canine cephalosporin-associated trigeminal neuropathy. Not a seizure-alone**
2. Lecky Brain 1987 PMID 3427397: Trigeminal neuropathy is sensory fifth-nerve damage, not leftover facial neuropathy. Stop the drug. △ Plumb
3. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 447 owns cephalosporin phrenic neuropathy. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing trigeminal neuritis loc owns dropped-jaw trigeminal neuritis. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Trigeminal neuritis without neuropath language is not this loc. Dropped jaw without neuropath language is not this loc. Facial neuropathy without trigeminal neuropathy language is not this loc. Empiric leftover-infectious cephalosporin is not this loc
4. Do not harvest a cephalosporin table. Spillane 1959 is the isolated trigeminal neuropathy series. Gradenigo leftover-infectious cephalosporin is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual trigeminal neuropathy without CSF / encephalitis language fires this loc without 401. Dual facial neuropathy stays 450. Dual dropped jaw stays the existing trigeminal neuritis loc. Dual cranial neuropathy stays 449. Dual empiric-cephalosporin as leftover-infectious petrous-apex coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover facial neuropathy as this loc. Treat 450 facial neuropathy as this loc. Treat dropped-jaw trigeminal neuritis as this loc alone.
Do next: Name canine cephalosporin-associated trigeminal neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 450 still owns facial neuropathy. The existing trigeminal neuritis loc still owns dropped-jaw. Do not copy a cephalosporin table.

### `ddx-cehvestn`

Cephalosporin-associated vestibulocochlear neuropathy — {{patient.name}}
Canine cephalosporin-associated vestibulocochlear neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 451 cehtrig [ ]. Named vestibular [ ]. Packet 251 metro [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus vestibulocochlear neuropathy — **Canine cephalosporin-associated vestibulocochlear neuropathy. Not a seizure-alone**
2. Starr Brain 1996 PMID 8673487: Vestibulocochlear neuropathy is eighth-nerve auditory-vestibular damage, not leftover trigeminal neuropathy. Stop the drug. △ Plumb
3. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 447 owns cephalosporin phrenic neuropathy. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. Vestibular without neuropath language is not this loc. Cochlear without vestibulo language is not this loc. Trigeminal neuropathy without vestibulocochlear neuropathy language is not this loc. Empiric leftover-infectious Lyme ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Strupp leftover vestibular neuritis is not this loc. Marguet 2000 leftover-infectious Lyme ceftriaxone is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual vestibulocochlear neuropathy without CSF / encephalitis language fires this loc without 401. Dual trigeminal neuropathy stays 451. Dual named vestibular stays the existing vestibular loc. Dual metronidazole stays 251. Dual empiric-ceftriaxone as leftover-infectious Lyme coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover trigeminal neuropathy as this loc. Treat 451 trigeminal neuropathy as this loc. Treat named vestibular as this loc alone.
Do next: Name canine cephalosporin-associated vestibulocochlear neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 451 still owns trigeminal neuropathy. The existing vestibular loc still owns named vestibular disease. Packet 251 still owns metronidazole neurotoxicity. Do not copy a cephalosporin table.

### `ddx-cehocn`

Cephalosporin-associated oculomotor neuropathy — {{patient.name}}
Canine cephalosporin-associated oculomotor neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 452 cehvestn [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus oculomotor neuropathy — **Canine cephalosporin-associated oculomotor neuropathy. Not a seizure-alone**
2. Rush Arch Ophthalmol 1981 PMID 7458744: Oculomotor neuropathy is third-nerve palsy, not leftover vestibulocochlear neuropathy. Stop the drug. △ Plumb
3. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN III without neuropath language is not this loc. Dilated or big pupil without neuropath language is not this loc. Vestibulocochlear neuropathy without oculomotor neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Richards 1992 is the 4,278-case series. Mohammad 2008 leftover tetanus-toxoid oculomotor neuropathy is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual oculomotor neuropathy without CSF / encephalitis language fires this loc without 401 and concatenates with the existing big-pupil loc. Dual vestibulocochlear neuropathy stays 452. Dual CN III without neuropath stays the existing big-pupil loc. Dual dilated-fixed optic neuritis stays 170. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover vestibulocochlear neuropathy as this loc. Treat 452 vestibulocochlear neuropathy as this loc. Treat dilated / CN III as this loc alone.
Do next: Name canine cephalosporin-associated oculomotor neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 452 still owns vestibulocochlear neuropathy. The existing big-pupil CN III loc still owns dilated / CN III. Do not copy a cephalosporin table.

### `ddx-cehabdn`

Cephalosporin-associated abducens neuropathy — {{patient.name}}
Canine cephalosporin-associated abducens neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 453 cehocn [ ]. Packet 452 cehvestn [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus abducens neuropathy — **Canine cephalosporin-associated abducens neuropathy. Not a seizure-alone**
2. Rush Arch Ophthalmol 1981 PMID 7458744: Abducens neuropathy is sixth-nerve palsy, not leftover oculomotor neuropathy. Stop the drug. △ Plumb
3. Packet 453 owns cephalosporin oculomotor neuropathy. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN VI without neuropath language is not this loc. Sixth-nerve without neuropath language is not this loc. Oculomotor neuropathy without abducens neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Richards 1992 is the 4,278-case series. Radzišauskienė 2013 leftover Lyme abducens neuropathy is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual abducens neuropathy without CSF / encephalitis language fires this loc without 401. Dual oculomotor neuropathy stays 453. Dual CN VI without neuropath stays dark for this loc. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover oculomotor neuropathy as this loc. Treat 453 oculomotor neuropathy as this loc. Treat CN VI as this loc alone.
Do next: Name canine cephalosporin-associated abducens neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 453 still owns oculomotor neuropathy. Do not copy a cephalosporin table.

### `ddx-cehtroch`

Cephalosporin-associated trochlear neuropathy — {{patient.name}}
Canine cephalosporin-associated trochlear neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 454 cehabdn [ ]. Packet 453 cehocn [ ]. Packet 452 cehvestn [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus trochlear neuropathy — **Canine cephalosporin-associated trochlear neuropathy. Not a seizure-alone**
2. Rush Arch Ophthalmol 1981 PMID 7458744: Trochlear neuropathy is fourth-nerve palsy, not leftover abducens neuropathy. Stop the drug. △ Plumb
3. Packet 454 owns cephalosporin abducens neuropathy. Packet 453 owns cephalosporin oculomotor neuropathy. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN IV without neuropath language is not this loc. Fourth-nerve without neuropath language is not this loc. Abducens neuropathy without trochlear neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Richards 1992 is the 4,278-case series. Bababeygy 2011 leftover Lyme trochlear palsy is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual trochlear neuropathy without CSF / encephalitis language fires this loc without 401. Dual abducens neuropathy stays 454. Dual CN IV without neuropath stays dark for this loc. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover abducens neuropathy as this loc. Treat 454 abducens neuropathy as this loc. Treat CN IV as this loc alone.
Do next: Name canine cephalosporin-associated trochlear neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 454 still owns abducens neuropathy. Do not copy a cephalosporin table.

### `ddx-cehhypo`

Cephalosporin-associated hypoglossal neuropathy — {{patient.name}}
Canine cephalosporin-associated hypoglossal neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 455 cehtroch [ ]. Packet 454 cehabdn [ ]. Packet 453 cehocn [ ]. Packet 452 cehvestn [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus hypoglossal neuropathy — **Canine cephalosporin-associated hypoglossal neuropathy. Not a seizure-alone**
2. Keane Arch Neurol 1996 PMID 8660159: Hypoglossal neuropathy is twelfth-nerve palsy, not leftover trochlear neuropathy. Stop the drug. △ Plumb
3. Packet 455 owns cephalosporin trochlear neuropathy. Packet 454 owns cephalosporin abducens neuropathy. Packet 453 owns cephalosporin oculomotor neuropathy. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN XII without neuropath language is not this loc. Twelfth-nerve without neuropath language is not this loc. Tongue without neuropath language is not this loc. Trochlear neuropathy without hypoglossal neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Combarros 1998 is the 9-case isolated unilateral series. Parano 1998 leftover infectious-mononucleosis hypoglossal palsy is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual hypoglossal neuropathy without CSF / encephalitis language fires this loc without 401. Dual trochlear neuropathy stays 455. Dual CN XII without neuropath stays dark for this loc. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover trochlear neuropathy as this loc. Treat 455 trochlear neuropathy as this loc. Treat tongue as this loc alone.
Do next: Name canine cephalosporin-associated hypoglossal neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 455 still owns trochlear neuropathy. Do not copy a cephalosporin table.

### `ddx-cehglph`

Cephalosporin-associated glossopharyngeal neuropathy — {{patient.name}}
Canine cephalosporin-associated glossopharyngeal neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 456 cehhypo [ ]. Packet 455 cehtroch [ ]. Packet 454 cehabdn [ ]. Packet 453 cehocn [ ]. Packet 452 cehvestn [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus glossopharyngeal neuropathy — **Canine cephalosporin-associated glossopharyngeal neuropathy. Not a seizure-alone**
2. Rushton Arch Neurol 1981 PMID 7213143: Glossopharyngeal neuropathy is ninth-nerve damage, not leftover hypoglossal neuropathy. Stop the drug. △ Plumb
3. Packet 456 owns cephalosporin hypoglossal neuropathy. Packet 455 owns cephalosporin trochlear neuropathy. Packet 454 owns cephalosporin abducens neuropathy. Packet 453 owns cephalosporin oculomotor neuropathy. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN IX without neuropath language is not this loc. Ninth-nerve without neuropath language is not this loc. Glossopharyngeal neuralgia without neuropath language is not this loc. Hypoglossal neuropathy without glossopharyngeal neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Laha 1977 is leftover glossopharyngeal neuralgia. Kohli 2021 leftover dental glossopharyngeal neuropathy is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual glossopharyngeal neuropathy without CSF / encephalitis language fires this loc without 401. Dual hypoglossal neuropathy stays 456. Dual CN IX without neuropath stays dark for this loc. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover hypoglossal neuropathy as this loc. Treat 456 hypoglossal neuropathy as this loc. Treat glossopharyngeal neuralgia as this loc alone.
Do next: Name canine cephalosporin-associated glossopharyngeal neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 456 still owns hypoglossal neuropathy. Do not copy a cephalosporin table.

### `ddx-cehvag`

Cephalosporin-associated vagus neuropathy — {{patient.name}}
Canine cephalosporin-associated vagus neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 457 cehglph [ ]. Packet 456 cehhypo [ ]. Packet 455 cehtroch [ ]. Packet 454 cehabdn [ ]. Packet 453 cehocn [ ]. Packet 452 cehvestn [ ]. Packet 447 cehphren [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus vagus neuropathy — **Canine cephalosporin-associated vagus neuropathy. Not a seizure-alone**
2. Berry Arch Otolaryngol 1980 PMID 7378018: Vagus neuropathy is tenth-nerve damage, not leftover glossopharyngeal neuropathy. Stop the drug. △ Plumb
3. Packet 457 owns cephalosporin glossopharyngeal neuropathy. Packet 456 owns cephalosporin hypoglossal neuropathy. Packet 455 owns cephalosporin trochlear neuropathy. Packet 454 owns cephalosporin abducens neuropathy. Packet 453 owns cephalosporin oculomotor neuropathy. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 447 owns cephalosporin phrenic neuropathy. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN X without neuropath language is not this loc. Tenth-nerve without neuropath language is not this loc. Laryngeal without neuropath language is not this loc. Vagal neuropathy without vagus neuropath language is not this loc. Glossopharyngeal neuropathy without vagus neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Kearsley 1981 is leftover vocal cord paralysis. Ryan 2014 leftover sensory vagal cough is not this loc. Martínez-Balzano 2014 leftover Lyme vocal cord paralysis is leftover infectious ceftriaxone
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual vagus neuropathy without CSF / encephalitis language fires this loc without 401. Dual glossopharyngeal neuropathy stays 457. Dual CN X without neuropath stays dark for this loc. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover glossopharyngeal neuropathy as this loc. Treat 457 glossopharyngeal neuropathy as this loc. Treat laryngeal paralysis as this loc alone.
Do next: Name canine cephalosporin-associated vagus neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 457 still owns glossopharyngeal neuropathy. Do not copy a cephalosporin table.

### `ddx-cehacc`

Cephalosporin-associated accessory neuropathy — {{patient.name}}
Canine cephalosporin-associated accessory neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 458 cehvag [ ]. Packet 457 cehglph [ ]. Packet 456 cehhypo [ ]. Packet 455 cehtroch [ ]. Packet 454 cehabdn [ ]. Packet 453 cehocn [ ]. Packet 452 cehvestn [ ]. Packet 447 cehphren [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus accessory neuropathy — **Canine cephalosporin-associated accessory neuropathy. Not a seizure-alone**
2. Eisen Arch Neurol 1972 PMID 5083867: Accessory neuropathy is eleventh-nerve damage, not leftover vagus neuropathy. Stop the drug. △ Plumb
3. Packet 458 owns cephalosporin vagus neuropathy. Packet 457 owns cephalosporin glossopharyngeal neuropathy. Packet 456 owns cephalosporin hypoglossal neuropathy. Packet 455 owns cephalosporin trochlear neuropathy. Packet 454 owns cephalosporin abducens neuropathy. Packet 453 owns cephalosporin oculomotor neuropathy. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 447 owns cephalosporin phrenic neuropathy. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN XI without neuropath language is not this loc. Eleventh-nerve without neuropath language is not this loc. Spinal-accessory without neuropath language is not this loc. Vagus neuropathy without accessory neuropathy language is not this loc. Glossopharyngeal neuropathy without accessory neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Olarte 1977 is leftover posterior-triangle surgical accessory palsy. King 1983 leftover iatrogenic spinal accessory palsy is not this loc. Patten 1993 leftover 11th-nerve syndrome vs adhesive capsulitis is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual accessory neuropathy without CSF / encephalitis language fires this loc without 401. Dual vagus neuropathy stays 458. Dual CN XI without neuropath stays dark for this loc. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover vagus neuropathy as this loc. Treat 458 vagus neuropathy as this loc. Treat spinal-accessory without neuropath as this loc alone.
Do next: Name canine cephalosporin-associated accessory neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 458 still owns vagus neuropathy. Do not copy a cephalosporin table.

### `ddx-ceholf`

Cephalosporin-associated olfactory neuropathy — {{patient.name}}
Canine cephalosporin-associated olfactory neuropathy [yes / not]. Not a seizure-alone [yes / not]. Stop the drug [ ]. Packet 459 cehacc [ ]. Packet 458 cehvag [ ]. Packet 457 cehglph [ ]. Packet 456 cehhypo [ ]. Packet 455 cehtroch [ ]. Packet 454 cehabdn [ ]. Packet 453 cehocn [ ]. Packet 452 cehvestn [ ]. Packet 447 cehphren [ ]. Big-pupil CN III [ ]. Packet 170 optic neuritis [ ]. Packet 401 cehcsf [ ]. Bare seizure [ ]. Empiric ceftriaxone [ ]. Bare cephalexin [ ].

DDX:
1. Named cephalexin / cefazolin / cefaclor / cefpodoxime / cefovecin / ceftriaxone plus olfactory neuropathy — **Canine cephalosporin-associated olfactory neuropathy. Not a seizure-alone**
2. Sumner Brain 1964 PMID 14156077: Olfactory neuropathy is first-nerve damage, not leftover accessory neuropathy. Stop the drug. △ Plumb
3. Packet 459 owns cephalosporin accessory neuropathy. Packet 458 owns cephalosporin vagus neuropathy. Packet 457 owns cephalosporin glossopharyngeal neuropathy. Packet 456 owns cephalosporin hypoglossal neuropathy. Packet 455 owns cephalosporin trochlear neuropathy. Packet 454 owns cephalosporin abducens neuropathy. Packet 453 owns cephalosporin oculomotor neuropathy. Packet 452 owns cephalosporin vestibulocochlear neuropathy. Packet 451 owns cephalosporin trigeminal neuropathy. Packet 450 owns cephalosporin facial neuropathy. Packet 449 owns cephalosporin cranial neuropathy. Packet 448 owns cephalosporin optic neuritis. Packet 447 owns cephalosporin phrenic neuropathy. Packet 441 owns cephalosporin Guillain-Barré. Packet 438 owns cephalosporin encephalitis. Packet 401 owns cephalosporin poor CSF. Packet 402 owns cephalosporin seizures. Packet 410 owns cefepime neurotoxicity. Packet 170 owns dilated-fixed optic neuritis. Packet 137 owns facial CN VII. The existing vestibular loc owns named vestibular disease. Packet 251 owns metronidazole neurotoxicity. The existing big-pupil CN III loc owns dilated / CN III without neuropath language. Packet 415 owns cephalosporin DRESS. Packet 391 owns penicillin cross-reactivity. Bare seizure is not this loc. CN I without neuropath language is not this loc. First-nerve without neuropath language is not this loc. Accessory neuropathy without olfactory neuropathy language is not this loc. Vagus neuropathy without olfactory neuropathy language is not this loc. Empiric leftover-infectious ceftriaxone is not this loc
4. Do not harvest a cephalosporin table. Kirschenbaum 2020 leftover COVID inflammatory olfactory neuropathy is leftover infectious. Hwang 2006 leftover SARS olfactory neuropathy is leftover infectious. Justusson 2016 leftover iatrogenic olfactory neuropathy is not this loc
5. Dog or cat can fire. Horse does not fire. Bare cephalexin or bare seizure stays dark. Dual olfactory neuropathy without CSF / encephalitis language fires this loc without 401. Dual accessory neuropathy stays 459. Dual CN I without neuropath stays dark for this loc. Dual empiric-ceftriaxone as leftover-infectious coverage is not this loc. Do not copy a cephalosporin table

Do not: harvest a cephalosporin mg/kg table. Call this a seizure-alone. Treat leftover accessory neuropathy as this loc. Treat 459 accessory neuropathy as this loc. Treat first-nerve without neuropath as this loc alone.
Do next: Name canine cephalosporin-associated olfactory neuropathy. Not a seizure-alone. Stop the drug. △ Plumb. Packet 459 still owns accessory neuropathy. Do not copy a cephalosporin table.

### `ddx-uti`

Lower urinary — {{patient.name}}
ISCAID 2019: sporadic cystitis 3–5 days, not 14. Subclinical bacteriuria is not a UTI.
Confirmed UTI is infection, not FIC. Still 3–5 d if sporadic lower tract. Fever / lumbar / azotemia = pyelo conversation.
UTI does not close hypercalcemia. Two problem lists. Image for CaOx. Do not DexSP before PTH/tissue.
Young cat without confirmation: FIC until culture says otherwise. Reserve FQ / 3rd-gen. △ Plumb. Hold NSAID if azotemic.

### `ddx-rabbit`

Rabbit not eating — {{patient.name}}
Stasis vs obstruction first. Pain and fluids. Do not start a prokinetic or syringe-feed until obstruction is off the table.

---

## Discharge (owner-facing)

### `dc-master`

Dear {{client.givenName}},

{{patient.name}} was seen at {{location.name}} on {{date}} for [reason]. {{patient.Pronoun}} is going home with you tonight.

What we found: [plain language, one or two sentences].

Medications: give exactly as labeled on the bottle / as written on the discharge sheet. Do not add pain medicine, human medicine, or leftover antibiotics.

Home care:
- [food / water / litter / activity]
- [wound / E-collar / bandage]

Please call {{location.phonenumber}} or return immediately if {{patient.name}} has trouble breathing, collapse, unrelenting pain, repeated vomiting, no urine, bloated belly, seizures, or you cannot give the prescribed care.

Follow-up: [rDVM / here] on [date].

{{provider.name}}
{{location.name}} | {{location.phonenumber}}

### `dc-return`

Return to {{location.name}} ({{location.phonenumber}}) or the nearest emergency clinic now if {{patient.name}} has: trouble breathing, pale or blue gums, collapse, seizure, unrelenting pain, a hard or bloated belly, repeated vomiting, no urine for more than [hours], or you cannot keep medications down.

### `dc-gi`

{{patient.name}} is going home after evaluation for vomiting / diarrhea.

Offer small frequent meals of food {{patient.name}} will actually eat. Water always available. No table scraps, bones, grapes, raisins, xylitol gum/peanut butter, onions, or garlic.

Cat: easy-to-digest = moist, highly digestible, small meals. Low fat is fine as that lever (not greasy leftovers). Do not use a high-fiber hairball/weight diet. Forman does not make fat the pancreatitis therapy. Do not withhold food for 12 hours if vomiting — call us. This sheet is for THIS patient's GI localization only. A housemate who only shared the snack gets `dc-toxin`, not this bland-diet / sucralfate block. Do not write “below the toxic threshold” unless APCC/Plumb named a number for THIS product.

Call {{location.phonenumber}} if vomiting continues, there is black or bloody stool, {{patient.pronoun}} will not drink, becomes lethargic, or the belly becomes tight.

Medications: as labeled only.

### `dc-panc`

{{patient.name}} was evaluated for pancreatitis. A SNAP test is not the whole diagnosis. We still use the history, the exam, and imaging, and a quantitative lipase if the SNAP was abnormal.

Give only the medicines and the food we sent, as labeled. No leftover antibiotics or leftover DexSP from the cabinet unless we named them.

Return now for repeated vomiting, a tight painful belly, not eating, or collapse. {{location.phonenumber}}

### `dc-exocrine`

{{patient.name}} has exocrine pancreatic insufficiency. This is not a bland-diet problem. They need pancreatic enzymes with food, and we check B12. Chicken and rice without enzymes is not the treatment.

Give only the enzyme powder and the other medicines we sent, as labeled. Mix the powder into the food. No leftover enzymes from another pet.

Return now for not eating, black stool, bleeding from the mouth after enzymes, or collapse. {{location.phonenumber}}

### `dc-tcoll`

{{patient.name}} has collapsing trachea. This is not a Lasix night. The cough is from a floppy windpipe, not automatically from heart fluid. Weight, staying cool, and staying calm matter. A stent does not promise the cough will stop.

Give only the medicines we sent, as labeled. No leftover water pills from the cabinet unless we named heart fluid.

Return now for trouble breathing, blue gums, collapse, or a cough that will not stop. {{location.phonenumber}}

### `dc-boas`

{{patient.name}} has a short-nose airway problem (BOAS). This is not a cute snore to wait on. The nostrils and the soft palate can block air. Heat, excitement, and extra weight make it worse. Surgery is how the anatomy is fixed; medicines do not rebuild the nose.

Give only the medicines we sent, as labeled. Keep them cool and calm. No leftover sedatives from the cabinet.

Return now for trouble breathing, blue gums, collapse, or not being able to cool down. {{location.phonenumber}}

### `dc-megaeso`

{{patient.name}} has a dilated esophagus (megaesophagus). Food sits in the esophagus instead of moving to the stomach. Cough or pneumonia can hide the esophagus. This is not kennel cough.

Feed upright, as we showed. Keep {{patient.pronoun}} upright after meals. Give only the medicines we sent, as labeled. Do not give leftover motility drugs from the cabinet. Do not give leftover barium.

Return now for trouble breathing, blue gums, fever, or food coming up from the mouth. {{location.phonenumber}}

### `dc-praa`

{{patient.name}} has a vascular ring (often a persistent right aortic arch). A vessel wraps the esophagus at the heart. Food cannot pass. This is not ordinary megaesophagus and not ordinary weaning.

Surgery is how the ring is opened. Feeding changes do not cut the ligamentum. Give only the medicines we sent, as labeled. Feed as we showed. Do not give leftover barium from the cabinet.

Return now for trouble breathing, blue gums, fever, or food coming up from the mouth. {{location.phonenumber}}

### `dc-esofb`

{{patient.name}} had something stuck in the esophagus (the tube from the mouth to the stomach). This is not ordinary megaesophagus and not a gagging night to wait on. It needed to come out.

Give only the medicines we sent, as labeled. Soft food as we showed. Do not give leftover barium from the cabinet.

Return now for trouble breathing, blue gums, fever, food coming up, or not being able to swallow. {{location.phonenumber}}

### `dc-esostr`

{{patient.name}} has a scar that narrowed the esophagus (stricture). Food cannot pass the tight ring. This is not ordinary megaesophagus and not a gagging night to wait on.

Balloon stretching is how the ring is opened. Medicines do not cut the scar. Give only the medicines we sent, as labeled. Soft food as we showed.

Return now for trouble breathing, blue gums, fever, food coming up, or not being able to swallow. {{location.phonenumber}}

### `dc-esophagitis`

{{patient.name}} has an inflamed esophagus (esophagitis). Swallowing hurts. This is not ordinary megaesophagus and not a gagging night to wait on.

Give only the medicines we sent, as labeled. Soft food, small meals, as we showed. Do not give leftover acid or coating medicines from the cabinet.

Return now for trouble breathing, blue gums, fever, food coming up, or not being able to swallow. {{location.phonenumber}}

### `dc-cricoph`

{{patient.name}} has a swallowing-muscle problem (cricopharyngeal achalasia). The upper sphincter will not open. Food sits in the throat. This is not ordinary megaesophagus and not ordinary weaning.

Surgery on that muscle is how the sphincter is opened. Medicines do not cut it. Give only the medicines we sent, as labeled. Feed as we showed.

Return now for trouble breathing, blue gums, fever, food coming up, or not being able to swallow. {{location.phonenumber}}

### `dc-hiatal`

{{patient.name}} has a hiatal hernia. Part of the stomach slides into the chest through the hole where the esophagus passes. This is not ordinary megaesophagus and not normal vomit for a short-nose dog.

Give only the medicines we sent, as labeled. Soft food, small meals, as we showed. Surgery may be needed if reflux and esophagitis do not settle.

Return now for trouble breathing, blue gums, fever, food coming up, or not being able to swallow. {{location.phonenumber}}

### `dc-ppdh`

{{patient.name}} has a hole between the belly and the sac around the heart (PPDH). Organs can sit next to the heart. This is not a sliding hiatal hernia and not ordinary heart enlargement.

If there were no signs, watching may be enough. If there were signs, surgery is how the hole is closed. Give only the medicines we sent, as labeled.

Return now for trouble breathing, blue gums, collapse, or not being able to eat. {{location.phonenumber}}

### `dc-dh`

{{patient.name}} has a tear in the diaphragm. Belly organs moved into the chest. This is not the congenital hole into the heart sac (PPDH) and not a sliding hiatal hernia.

Breathing support comes first. Surgery puts the organs back and closes the tear. Give only the medicines we sent, as labeled. Quiet rest as we showed.

Return now for trouble breathing, blue gums, collapse, or a swollen belly. {{location.phonenumber}}

### `dc-umbilical`

{{patient.name}} has a hole at the belly button (umbilical hernia). Fat or intestine can sit in the bulge. This is not a tear in the diaphragm and not the congenital hole into the heart sac.

Most of these holes are closed so intestine cannot get trapped. Small ones are often closed at spay or neuter. Give only the medicines we sent, as labeled.

Return now for a painful or stuck bulge, vomiting, or not being able to eat. {{location.phonenumber}}

### `dc-inguinal`

{{patient.name}} has a hole in the groin (inguinal hernia). Fat, intestine, or in a female the uterus can sit in the bulge. This is not a belly-button hernia.

Most of these holes are closed so intestine cannot get trapped. If there was vomiting, surgery is tonight. Give only the medicines we sent, as labeled.

Return now for a painful or stuck bulge, vomiting, or not being able to eat. {{location.phonenumber}}

### `dc-linfb`

{{patient.name}} swallowed a string, thread, or similar linear object. One end can catch under the tongue while the rest saws through the intestine. This is not an esophageal bone or hairball.

Do not pull any string you can see. We look under the tongue, image, and often operate. Give only the medicines we sent, as labeled.

Return now for vomiting, a painful belly, collapse, or string still visible. {{location.phonenumber}}

### `dc-intuss`

{{patient.name}} had bowel telescope into itself (intussusception). This is not a string foreign body and not ordinary bloody diarrhea.

Surgery is how we reduce it or cut the damaged segment. Give only the medicines we sent, as labeled. Quiet rest. Small meals as we showed.

Return now for vomiting, a painful belly, collapse, or no stool. {{location.phonenumber}}

### `dc-mvolv`

{{patient.name}} had the small intestine twist on its blood supply (mesenteric volvulus). This is not a stomach twist (GDV) and not bowel telescoping on itself.

This is a crash-and-operate disease. Give only the medicines we sent, as labeled. Quiet rest. Small meals as we showed.

Return now for collapse, vomiting, a painful belly, or no stool. {{location.phonenumber}}

### `dc-pyloric`

{{patient.name}} has a thickened stomach exit (pyloric stenosis). Food sits in the stomach and comes up hours after a meal. This is not a stomach twist (GDV) and not ordinary food bloat.

Surgery opens the outflow. Give only the medicines we sent, as labeled. Small meals as we showed.

Return now for repeated vomiting, trouble breathing, collapse, or not being able to keep water down. {{location.phonenumber}}

### `dc-gulcer`

{{patient.name}} has a stomach or intestinal ulcer. This is not ordinary bloody diarrhea and not Addison disease by itself, even though Addison can sit underneath.

Stop any NSAID unless we restart it. Give only the medicines we sent, as labeled. Small meals as we showed.

Return now for black stool, vomiting blood, a painful belly, collapse, or not being able to keep water down. {{location.phonenumber}}

### `dc-giperf`

{{patient.name}} had a hole in the gut (GI perforation). Stomach contents leaked into the belly. This is not a closed ulcer and not a gallbladder bile leak.

Surgery is how the hole is found and closed. Give only the medicines we sent, as labeled. Quiet rest. Small meals as we showed.

Return now for collapse, a painful belly, fever, or vomiting. {{location.phonenumber}}

### `dc-gastritis`

{{patient.name}} has stomach inflammation (gastritis). This is not a stomach ulcer by itself and not a hole in the gut.

Rest the stomach. Give only the medicines we sent, as labeled. Small meals as we showed. Helicobacter is common even in healthy pets, so we treat signs and lesions, not a lab finding alone.

Return now for black stool, vomiting blood, a painful belly, collapse, or not being able to keep water down. {{location.phonenumber}}

### `dc-helico`

{{patient.name}} has gastric Helicobacter. This organism is common even in healthy dogs and cats, so it is not gastritis by itself and not a human H. pylori ulcer story.

We treat signs and stomach lesions, not a lab finding alone. Give only the medicines we sent, as labeled. Wash hands after handling. Do not expect the organism to stay gone forever.

Return now for repeated vomiting, black stool, vomiting blood, or not being able to keep water down. {{location.phonenumber}}

### `dc-gastfb`

{{patient.name}} had a foreign object in the stomach (gastric FB). This is not ordinary gastritis and not a string under the tongue.

The object was removed or is being watched only if it is small, smooth, and {{patient.pronoun}} is stable. Give only the medicines we sent, as labeled. Quiet rest. Small meals as we showed.

Return now for repeated vomiting, a painful belly, collapse, or not being able to keep water down. {{location.phonenumber}}

### `dc-intfb`

{{patient.name}} had a foreign object in the intestine (intestinal FB). This is not a stomach object that endoscopy can reach, and not a string under the tongue.

Surgery is how an object past the pylorus is found and removed. Give only the medicines we sent, as labeled. Quiet rest. Small meals as we showed.

Return now for repeated vomiting, a painful belly, fever, collapse, or not being able to keep water down. {{location.phonenumber}}

### `dc-colfb`

{{patient.name}} had a foreign object in the colon (colonic FB). This is not a small-bowel obstruction that needs an explore, and not ordinary constipation.

Colon objects are often found by chance and may not need removal. If it was causing signs, endoscopy is preferred over opening the colon. Give only the medicines we sent, as labeled.

Return now for straining without stool, a painful belly, vomiting, or collapse. {{location.phonenumber}}

### `dc-tricho`

{{patient.name}} had a hairball mass (trichobezoar). Hair is not digestible. This is not ordinary hairball vomiting and not a stomach toy that we can always leave to pass.

If the mass was blocking the gut, we treated it as an obstruction. Brushing helps prevent the next one. Give only the medicines we sent, as labeled. Do not add mineral oil at home unless we wrote it.

Return now for repeated vomiting, a painful belly, not eating, or collapse. {{location.phonenumber}}

### `dc-megacol`

{{patient.name}} has a dilated, poorly moving colon (megacolon / obstipation). This is not ordinary constipation and not a colon foreign object by itself.

Stool sat in the colon until it could not pass. Hydration and, if needed, removal under anesthesia are the night plan. Phosphate enemas are not used in cats. Give only the medicines we sent, as labeled. Water always available. Litter box always clean.

Return now for straining without stool, vomiting, a painful belly, or collapse. {{location.phonenumber}}

### `dc-colitis`

{{patient.name}} has large-bowel inflammation (colitis). This is not megacolon and not shocky bloody diarrhea (AHDS) by itself.

Stool is often small, frequent, with mucus or fresh blood, and straining. Deworming can still be indicated even if one fecal was negative. Give only the medicines we sent, as labeled. The diet we named is the trial. Water always available.

Return now for black stool, repeated vomiting, collapse, or not being able to keep water down. {{location.phonenumber}}

### `dc-tritrich`

{{patient.name}} has Tritrichomonas, a protozoal cause of large-bowel diarrhea in cats. This is not ordinary colitis and not Giardia of the small intestine.

PCR is how we confirm the organism. A look at a dry smear is not enough. Give only the medicines we sent, as labeled. Keep the litter box clean. Do not add ronidazole at home unless we wrote it.

Return now for worsening diarrhea, straining with blood, not eating, or collapse. {{location.phonenumber}}

### `dc-giardia`

{{patient.name}} has Giardia, a small-intestine protozoa. This is not Tritrichomonas of the large bowel and not shocky bloody diarrhea.

Stool is often pale, fatty, and mucusy. One fecal can miss it because cysts come and go. Give only the medicines we sent, as labeled. Pick up stool promptly. A bath helps remove cysts from the coat.

Return now for watery or bloody diarrhea, not eating, or collapse. {{location.phonenumber}}

### `dc-cryptosp`

{{patient.name}} has Cryptosporidium, a tiny intestinal protozoa. This is not Giardia and not shocky bloody diarrhea.

No drug reliably clears it. Fluids and electrolytes are the treatment. Give only the medicines we sent, as labeled. Pick up stool promptly. People with weak immune systems should not handle the diarrhea.

Return now for watery diarrhea, not eating, or collapse. {{location.phonenumber}}

### `dc-doxyeso`

{{patient.name}} has esophageal injury from a doxycycline tablet given dry. This is not ordinary gagging and not megaesophagus.

Give the next doses only as we showed: with food or a drink of water after the tablet. Do not push a dry pill down. Give only the medicines we sent, as labeled.

Return now for repeated regurgitation, refusing food, or coughing after eating. {{location.phonenumber}}

### `dc-metrotox`

{{patient.name}} has neurologic signs from metronidazole. This is not ordinary old-dog vestibular disease and not a stroke.

We stopped that antibiotic. Give only the medicines we sent, as labeled. Keep {{patient.objectPronoun}} quiet and prevent falling.

Return now for worsening ataxia, seizures, or inability to walk. {{location.phonenumber}}

### `dc-nsaidster`

{{patient.name}} was on both an NSAID pain medicine and a steroid. Those two together raise the risk of a stomach ulcer and can hurt the kidneys. This is not better pain control.

We stopped the combination. Give only the medicines we sent, as labeled. Do not add leftover pain pills or leftover steroids from home.

Return now for black stool, vomiting blood, not eating, or collapse. {{location.phonenumber}}

### `dc-fqsuc`

{{patient.name}} was on both a fluoroquinolone antibiotic and sucralfate. The coating can bind the antibiotic in the stomach so less of it is absorbed. This is not extra stomach protection for the antibiotic.

We stopped the combination. Give only the medicines we sent, as labeled. Do not add leftover coating tablets from home to the antibiotic.

Return now for worsening fever, not eating, or collapse. {{location.phonenumber}}

### `dc-fqtheo`

{{patient.name}} was on both a fluoroquinolone antibiotic and theophylline. The antibiotic can raise the airway-drug level and that can cause tremors, restlessness, or a racing heart. This is not a simple cough-plus-antibiotic plan.

We stopped the combination. Give only the medicines we sent, as labeled. Do not add leftover theophylline from home to the antibiotic.

Return now for tremors, seizures, collapse, or a very fast heart rate. {{location.phonenumber}}

### `dc-fqcyclo`

{{patient.name}} was on both a fluoroquinolone antibiotic and cyclosporine. The antibiotic can raise the immune-suppressant level. This is not a simple UTI-plus-allergy plan.

We stopped the combination. Give only the medicines we sent, as labeled. Do not add leftover Atopica from home to the antibiotic.

Return now for vomiting, not eating, or collapse. {{location.phonenumber}}

### `dc-enroret`

{{patient.name}} was on enrofloxacin (Baytril). In cats this antibiotic can damage the retina and cause sudden blindness. This is not a simple UTI-and-home plan.

We stopped the Baytril. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home.

Return now for dilated pupils, bumping into things, or sudden blindness. {{location.phonenumber}}

### `dc-fqcart`

{{patient.name}} was on a fluoroquinolone antibiotic while still growing. These drugs can damage growing cartilage and cause lasting lameness. This is not a simple puppy-UTI-and-home plan.

We stopped the fluoroquinolone. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home.

Return now for lameness, joint swelling, or not wanting to walk. {{location.phonenumber}}

### `dc-fqpreg`

{{patient.name}} was on a fluoroquinolone antibiotic during pregnancy. These drugs can risk pregnancy loss and make the dam sick. This is not a simple pyometra-and-antibiotic plan.

We stopped the fluoroquinolone. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home.

Return now for vaginal discharge, straining, collapse, or not eating. {{location.phonenumber}}

### `dc-prado`

{{patient.name}} was started on pradofloxacin. This antibiotic is not approved for dogs in the US. It can suppress bone marrow and affect heart rhythm. This is not a simple Baytril-swap plan.

We stopped the pradofloxacin. Give only the medicines we sent, as labeled. Do not add leftover pradofloxacin from home.

Return now for pale gums, weakness, fainting, or a very fast or irregular heart rate. {{location.phonenumber}}

### `dc-fqgaba`

{{patient.name}} was on a fluoroquinolone antibiotic and had a seizure. These antibiotics can lower the seizure threshold. This is not a simple epilepsy-and-home plan.

We stopped the fluoroquinolone. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home.

Return now for another seizure, collapse, or not waking up. {{location.phonenumber}}

### `dc-ciprocol`

{{patient.name}} was on ciprofloxacin or moxifloxacin and developed colitis. These antibiotics can cause severe, even life-threatening, large-bowel inflammation. This is not a simple AHDS-and-home plan.

We stopped that antibiotic. Give only the medicines we sent, as labeled. Do not add leftover ciprofloxacin from home.

Return now for more bloody diarrhea, collapse, or a swollen belly. {{location.phonenumber}}

### `dc-fqtend`

{{patient.name}} was on a fluoroquinolone antibiotic and has tendon pain or a suspected tendon injury. In people these antibiotics carry a boxed warning for tendinitis and tendon rupture. That warning is not the same as a canine CCL diagnosis. This is not a simple CCL-and-home plan.

We stopped the fluoroquinolone. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home. Limit activity until we recheck.

Return now for sudden lameness, a popping sensation, or a limb that will not bear weight. {{location.phonenumber}}

### `dc-fqphoto`

{{patient.name}} was on a fluoroquinolone antibiotic and has a sun-related skin reaction. In people these antibiotics can cause photosensitivity, though it is uncommon. That warning is not the same as ordinary sunburn. This is not a simple sunburn-and-home plan.

We stopped the fluoroquinolone. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home. Keep {{patient.objectPronoun}} out of direct sun until we recheck.

Return now for spreading skin lesions, fever, or collapse. {{location.phonenumber}}

### `dc-fqhema`

{{patient.name}} was on a fluoroquinolone antibiotic and has a hemolytic anemia. These antibiotics have been associated with hemolytic anemia. That warning is not the same as ordinary immune-mediated hemolytic anemia. This is not a simple steroid-and-home IMHA plan.

We stopped the fluoroquinolone. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home.

Return now for pale gums, dark urine, collapse, or yellow skin or eyes. {{location.phonenumber}}

### `dc-fqmito`

{{patient.name}} was on a fluoroquinolone antibiotic and has a suspected mitochondrial toxicity. These antibiotics have an emerging mitochondrial toxicity in the literature; whether that applies to pets is not known. That warning is not the same as ordinary neuropathy. This is not a simple neuropathy-and-home plan.

We stopped the fluoroquinolone. Give only the medicines we sent, as labeled. Do not add leftover Baytril from home.

Return now for worsening weakness, collapse, or trouble breathing. {{location.phonenumber}}

### `dc-fqnitro`

{{patient.name}} was on a fluoroquinolone antibiotic and nitrofurantoin together. Nitrofurantoin can stop the fluoroquinolone from working if they are given at the same time for a urinary infection. This is not a simple UTI-and-home plan.

We stopped that combination. Give only the medicines we sent, as labeled. Do not add leftover Baytril or leftover nitrofurantoin from home.

Return now for straining, no urine, fever, or collapse. {{location.phonenumber}}

### `dc-fqcryst`

{{patient.name}} was on a fluoroquinolone antibiotic and the urine showed needle-shaped crystals. These antibiotics can form needle crystals in concentrated acidic urine on the lab sheet. That finding has not been reported as a clinical stone problem, and it is not the same as an ordinary urinary tract infection. This is not a simple UTI-and-home plan.

Give only the medicines we sent, as labeled. Do not add leftover Baytril from home. Offer water.

Return now for straining, no urine, fever, or collapse. {{location.phonenumber}}

### `dc-fqlab`

{{patient.name}} was on a fluoroquinolone antibiotic and a blood or urine test looked abnormal. These antibiotics can raise liver enzymes and BUN on the lab sheet, and they can change a urine glucose result. That lab shift is not the same as hepatitis, and it is not the same as diabetes. This is not a simple hepatitis-and-home plan.

Give only the medicines we sent, as labeled. Do not add leftover Baytril from home.

Return now for yellow skin or eyes, collapse, or not eating. {{location.phonenumber}}

### `dc-aminoaki`

{{patient.name}} was on an aminoglycoside antibiotic and the kidneys were at risk. These antibiotics can injure the kidney tubules, especially if {{patient.objectPronoun}} is dehydrated or on other kidney-toxic medicines. That is not the same as ordinary kidney failure from another cause. This is not a simple AKI-and-home plan.

We stopped the aminoglycoside. Give only the medicines we sent, as labeled. Keep water available. Do not add leftover gentamicin from home.

Return now for no urine, vomiting, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminooto`

{{patient.name}} was on an aminoglycoside antibiotic and has balance trouble or a hearing concern. These antibiotics can affect the inner ear in people; whether that happens at the same rate in pets is not clear. Cats can be more sensitive. That is not the same as ordinary old-dog vestibular disease. This is not a simple vestibular-and-home plan.

We stopped the aminoglycoside. Give only the medicines we sent, as labeled. Do not put leftover gentamicin drops in the ear unless we have seen the eardrum.

Return now for rolling, falling, sudden deafness, or collapse. {{location.phonenumber}}

### `dc-aminonmb`

{{patient.name}} was on an aminoglycoside antibiotic and had muscle weakness or trouble breathing. These antibiotics can block the signal from nerve to muscle when the blood level is high, especially with anesthesia. That is not the same as myasthenia gravis. This is not a simple myasthenia-and-home plan.

We stopped the aminoglycoside. Give only the medicines we sent, as labeled. Do not add leftover gentamicin from home.

Return now for weakness, trouble breathing, collapse, or not standing. {{location.phonenumber}}

### `dc-aminoloop`

{{patient.name}} was on an aminoglycoside antibiotic and a loop diuretic such as furosemide. Used together, these medicines can raise the risk of inner-ear injury. That is not the same as ordinary old-dog vestibular disease. This is not a simple vestibular-and-home plan.

We named the stack and changed the medicines. Give only the medicines we sent, as labeled. Do not add leftover gentamicin or leftover furosemide from home.

Return now for rolling, falling, sudden deafness, or collapse. {{location.phonenumber}}

### `dc-aminonsaid`

{{patient.name}} was on an aminoglycoside antibiotic and an NSAID pain medicine. Used together, these medicines can raise the risk of kidney injury. That is not the same as ordinary kidney failure from another cause. This is not a simple AKI-and-home plan.

We named the stack and changed the medicines. Give only the medicines we sent, as labeled. Keep water available. Do not add leftover gentamicin or leftover carprofen from home.

Return now for no urine, vomiting, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminobeta`

{{patient.name}} was on an aminoglycoside antibiotic and a penicillin-class antibiotic. Those two medicines can cancel each other if they are mixed in the same syringe. That is not the same as treating a simple infection. This is not a simple sepsis-and-home cocktail.

We do not mix those two in one syringe. Give only the medicines we sent, as labeled, and not in the same syringe. Do not add leftover gentamicin or leftover ampicillin from home into one syringe.

Return now for fever, collapse, or not eating. {{location.phonenumber}}

### `dc-aminoampho`

{{patient.name}} was on an aminoglycoside antibiotic and amphotericin. Used together, these medicines can raise the risk of kidney injury. That is not the same as ordinary kidney failure from another cause. This is not a simple AKI-and-home plan.

We named the stack and changed the medicines. Give only the medicines we sent, as labeled. Keep water available. Do not add leftover gentamicin or leftover amphotericin from home.

Return now for no urine, vomiting, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminocis`

{{patient.name}} was on an aminoglycoside antibiotic and cisplatin. Used together, these medicines can raise the risk of kidney injury. That is not the same as ordinary kidney failure from another cause. This is not a simple AKI-and-home plan.

We named the stack and changed the medicines. Give only the medicines we sent, as labeled. Keep water available. Do not add leftover gentamicin or leftover cisplatin from home.

Return now for no urine, vomiting, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminoanaer`

{{patient.name}} was on an aminoglycoside antibiotic for a belly or mixed infection. That family of antibiotics does not treat bacteria that live without air. Using it alone is not the same as treating peritonitis. This is not a simple peritonitis-and-home plan.

We named the coverage gap and changed the medicines. Give only the medicines we sent, as labeled. Do not add leftover gentamicin from home as the only antibiotic.

Return now for a painful or swollen belly, vomiting, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminocsf`

{{patient.name}} was on an aminoglycoside antibiotic around a brain or spinal-fluid infection. That family of antibiotics does not reach spinal fluid well, even when the lining of the brain is inflamed. Using it as the meningitis plan is not the same as treating meningitis. This is not a simple meningitis-and-home plan.

We named the coverage gap and changed the medicines. Give only the medicines we sent, as labeled. Do not add leftover gentamicin from home as the brain antibiotic.

Return now for a stiff neck, dullness, seizure, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminopus`

{{patient.name}} was on an aminoglycoside antibiotic around an abscess or pus pocket. That family of antibiotics works poorly in pus, in acid, and where there is little air. Using it as the only abscess plan is not the same as draining the pocket. This is not a simple abscess-and-home plan.

We named the coverage gap and changed the medicines. Give only the medicines we sent, as labeled. Do not add leftover gentamicin from home as the abscess antibiotic.

Return now for a painful swelling, fever, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminooral`

{{patient.name}} was on an aminoglycoside antibiotic by mouth around diarrhea. That family of antibiotics is barely absorbed from the gut. Oral neomycin stays in the intestine; it is not a whole-body antibiotic. Using it as the diarrhea plan is not the same as treating a systemic infection. This is not a simple diarrhea-and-home plan.

We named the coverage gap and changed the medicines. Give only the medicines we sent, as labeled. Do not add leftover neomycin from home as a whole-body antibiotic.

Return now for bloody diarrhea, collapse, or not drinking. {{location.phonenumber}}

### `dc-aminotm`

{{patient.name}} was on an aminoglycoside ear drop. That family of antibiotics can damage hearing and balance if the eardrum is not intact. Using the drop without seeing the eardrum is not the same as treating a simple ear infection. This is not a simple otitis-and-home plan.

We named the coverage gap and stopped the drop. Give only the medicines we sent, as labeled. Do not add leftover gentamicin or neomycin ear drops from home.

Return now for a head tilt, circling, deafness, or if the ear is more painful. {{location.phonenumber}}

### `dc-tetrafan`

{{patient.name}} was given an outdated tetracycline antibiotic. That old family of antibiotics can damage the kidney tubules and spill sugar into the urine even when the blood sugar is normal. Using leftover expired tetracycline is not the same as treating a simple kidney night. This is not a simple AKI-and-home plan.

We named the coverage gap and stopped the outdated medicine. Give only the medicines we sent, as labeled. Do not add leftover tetracycline from home.

Return now for not drinking, no urine, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-tetrateeth`

{{patient.name}} was on a tetracycline antibiotic around a young animal or a pregnancy. That family of antibiotics binds calcium and can stain developing teeth and bone. Using it as the dental or pregnancy plan is not the same as treating a simple tooth night. This is not a simple dental-and-home plan.

We named the coverage gap and stopped the medicine. Give only the medicines we sent, as labeled. Do not add leftover doxycycline or tetracycline from home.

Return now for not eating, vomiting after a pill, or if the gums or teeth look worse. {{location.phonenumber}}

### `dc-tetrachel`

{{patient.name}} was on a tetracycline antibiotic around dairy, calcium, iron, an antacid, or sucralfate. That family of antibiotics binds those minerals in the gut, so much less of the antibiotic is absorbed. Using it with milk or a coating tablet is not the same as treating the infection. This is not a simple dairy-and-home plan.

We named the coverage gap and separated the medicines. Give only the medicines we sent, as labeled. Do not give leftover doxycycline with milk, a calcium chew, or sucralfate from home.

Return now for fever, not eating, or if the infection looks worse. {{location.phonenumber}}

### `dc-tetraphoto`

{{patient.name}} was on a tetracycline antibiotic and the skin reacted in the sun. That family of antibiotics can make sun-exposed skin burn more easily. Using leftover doxycycline on a sunny walk is not the same as a simple sunburn. This is not a simple sunburn-and-home plan.

We named the coverage gap and stopped the medicine. Give only the medicines we sent, as labeled. Keep {{patient.objectPronoun}} in the shade until we say otherwise. Do not add leftover doxycycline from home.

Return now if the skin is worse, if {{patient.pronoun}} will not eat, or if the burn looks infected. {{location.phonenumber}}

### `dc-tetrahep`

{{patient.name}} was on a tetracycline antibiotic around yellow gums or liver injury. That family of antibiotics can damage the liver, especially older high-dose IV forms. Using leftover doxycycline as the jaundice plan is not the same as treating a simple yellow-gum night. This is not a simple icterus-and-home plan.

We named the coverage gap and stopped the medicine. Give only the medicines we sent, as labeled. Do not add leftover tetracycline or doxycycline from home.

Return now for deeper yellow gums, not eating, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-penhyper`

{{patient.name}} had a serious reaction to a penicillin-class antibiotic. That family of antibiotics can cause sudden hives, swelling, or shock. Using leftover amoxicillin after that reaction is not the same as treating a simple allergy. This is not a simple allergy-and-home plan.

We named the coverage gap and stopped the medicine. Give only the medicines we sent, as labeled. Do not add leftover amoxicillin or penicillin from home.

Return now for collapse, facial swelling, trouble breathing, or if the hives come back. {{location.phonenumber}}

### `dc-procaineiv`

{{patient.name}} had a reaction after procaine penicillin around a vein or a seizure. That depot penicillin is not for the vein and can cause sudden excitement or seizures if it goes intravenous. Using leftover procaine penicillin as the seizure plan is not the same as treating a simple seizure. This is not a simple seizure-and-home plan.

We named the coverage gap and stopped the medicine. Give only the medicines we sent, as labeled. Do not add leftover procaine penicillin from home.

Return now for another seizure, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-kpeniv`

{{patient.name}} had a reaction after potassium penicillin around a fast intravenous line or an arrest. That salt of penicillin carries potassium, so pushing it too fast can stop the heart. Using leftover potassium penicillin as the crash-cart plan is not the same as treating a simple arrest. This is not a simple arrest-and-home plan.

We named the coverage gap and slowed or stopped the medicine. Give only the medicines we sent, as labeled. Do not add leftover potassium penicillin from home.

Return now for collapse, a weak pulse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-benziv`

{{patient.name}} had a reaction after benzathine penicillin around a vein. That depot penicillin is for muscle only and must not go in a vein. Using leftover benzathine penicillin as an intravenous plan is not the same as a simple IM shot. This is not a simple IM-and-home plan.

We named the coverage gap and stopped the intravenous medicine. Give only the medicines we sent, as labeled. Do not add leftover benzathine penicillin from home.

Return now for collapse, trouble breathing, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-napeniv`

{{patient.name}} had a reaction after sodium penicillin around a fast intravenous line or high blood sodium. That salt of penicillin carries sodium, so pushing it too fast can raise sodium. Using leftover sodium penicillin as the salt plan is not the same as treating a simple high-sodium night. This is not a simple hypernatremia-and-home plan.

We named the coverage gap and slowed or stopped the medicine. Give only the medicines we sent, as labeled. Do not add leftover sodium penicillin from home.

Return now for collapse, extreme thirst, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-pengneg`

{{patient.name}} was on a penicillin-class antibiotic around a gram-negative or Pseudomonas infection. That family of antibiotics often does not cover those organisms. Using leftover amoxicillin as the sepsis plan is not the same as treating a simple infection. This is not a simple sepsis-and-home plan.

We named the coverage gap and changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover amoxicillin or penicillin from home.

Return now for fever, collapse, or if the infection looks worse. {{location.phonenumber}}

### `dc-cephcross`

{{patient.name}} had a reaction after a cephalosporin around a penicillin allergy or cross-reactivity concern. That family can cross-react with penicillins. Using leftover cephalexin as the allergy plan is not the same as treating a simple allergy night. This is not a simple allergy-and-home plan.

We named the coverage gap and stopped the cephalosporin. Give only the medicines we sent, as labeled. Do not add leftover cephalexin or cefpodoxime from home.

Return now for hives, facial swelling, collapse, or trouble breathing. {{location.phonenumber}}

### `dc-cehimha`

{{patient.name}} had hemolysis or immune-mediated anemia around a cephalosporin. That family of antibiotics can trigger immune destruction of red cells. Using leftover cephalexin as the IMHA plan is not the same as treating a simple IMHA night. This is not a simple IMHA-and-home plan.

We named the coverage gap and stopped the cephalosporin. Give only the medicines we sent, as labeled. Do not add leftover cephalexin or cefpodoxime from home.

Return now for pale gums, collapse, dark urine, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehitp`

{{patient.name}} had a low platelet count or immune thrombocytopenia around a cephalosporin. That family of antibiotics can trigger immune destruction of platelets. Using leftover cephalexin as the ITP plan is not the same as treating a simple ITP night. This is not a simple ITP-and-home plan.

We named the coverage gap and stopped the cephalosporin. Give only the medicines we sent, as labeled. Do not add leftover cephalexin or cefpodoxime from home.

Return now for bruising, nosebleed, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehneut`

{{patient.name}} had a low neutrophil count or agranulocytosis around a cephalosporin. That family of antibiotics can trigger immune destruction of neutrophils. Using leftover cephalexin as the sepsis plan is not the same as treating a simple infection. This is not a simple sepsis-and-home plan.

We named the coverage gap and stopped the cephalosporin. Give only the medicines we sent, as labeled. Do not add leftover cephalexin or cefpodoxime from home.

Return now for fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehcdiff`

{{patient.name}} had diarrhea around a cephalosporin and a Clostridioides difficile or superinfection concern. That family of antibiotics can let that organism overgrow. Using leftover cephalexin as the diarrhea plan is not the same as treating a simple upset stomach. This is not a simple diarrhea-and-home plan.

We named the coverage gap and stopped the cephalosporin. Give only the medicines we sent, as labeled. Do not add leftover cephalexin or cefpodoxime from home.

Return now for watery diarrhea, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehneg`

{{patient.name}} was on a first-generation cephalosporin around a gram-negative or Pseudomonas infection. That generation of cephalosporins often does not cover those organisms. Using leftover cephalexin as the sepsis plan is not the same as treating a simple infection. This is not a simple sepsis-and-home plan.

We named the coverage gap and changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin or cefazolin from home.

Return now for fever, collapse, or if the infection looks worse. {{location.phonenumber}}

### `dc-cehag`

{{patient.name}} was on a cephalosporin and an aminoglycoside around kidney injury. Those two families together can stack kidney risk. Using leftover cephalexin plus gentamicin as the AKI plan is not the same as treating a simple kidney night. This is not a simple AKI-and-home plan.

We named the stack and stopped or changed the medicines. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, gentamicin, or amikacin from home. Keep water available.

Return now for no urine, vomiting, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehstaph`

{{patient.name}} was on a third-generation cephalosporin around a staphylococcal skin infection or pyoderma. That generation of cephalosporins often covers gram-negatives better than it covers staph. Using leftover cefpodoxime or Convenia as the pyoderma plan is not the same as treating a simple skin infection. This is not a simple pyoderma-and-home plan.

We named the coverage gap and changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cefpodoxime or cefovecin from home.

Return now for spreading skin infection, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehentero`

{{patient.name}} had an Enterococcus infection around a cephalosporin. That family of antibiotics does not usefully cover Enterococcus. Using leftover cephalexin as the UTI plan is not the same as treating a simple bladder infection. This is not a simple UTI-and-home plan.

We named the coverage gap and changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, cefpodoxime, or cefovecin from home.

Return now for fever, straining to urinate, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehanaer`

{{patient.name}} had an anaerobic or peritonitis infection around a cephalosporin. Most of that family of antibiotics does not usefully cover anaerobes. Using leftover cephalexin as the peritonitis plan is not the same as treating a simple belly infection. This is not a simple peritonitis-and-home plan.

We named the coverage gap and changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, cefpodoxime, or cefovecin from home.

Return now for a painful belly, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehcsf`

{{patient.name}} had a meningitis or brain-infection concern around a cephalosporin. First-generation cephalosporins do not usefully reach the spinal fluid. Using leftover cephalexin as the meningitis plan is not the same as treating a simple infection. This is not a simple meningitis-and-home plan.

We named the coverage gap and changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, cefpodoxime, or cefovecin from home.

Return now for a stiff neck, seizure, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehsz`

{{patient.name}} had a seizure around a cephalosporin. High levels of some of those antibiotics in the spinal fluid can trigger seizures. Using leftover cefazolin or cephalexin as the seizure plan is not the same as treating a simple seizure. This is not a simple seizure-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, cefpodoxime, or cefovecin from home.

Return now for another seizure, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehmtt`

{{patient.name}} had bleeding around a cephalosporin that carries an MTT side chain (cefotetan, cefoperazone, or cefamandole). That side chain can interfere with vitamin K and clotting. Using leftover cefotetan as the bleeding plan is not the same as treating a simple coagulopathy. Leftover cephalexin is not this problem. This is not a simple bleed-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cefotetan, cefoperazone, or cefamandole from home.

Return now for new bleeding, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehdis`

{{patient.name}} had a reaction around a cephalosporin that carries an MTT side chain (cefotetan, cefoperazone, or cefamandole) and alcohol. That side chain can block alcohol breakdown the way disulfiram does, so leftover cefotetan plus a drink is not a simple intoxication. Leftover cephalexin is not this problem. This is not a simple intoxication-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cefotetan, cefoperazone, or cefamandole from home.

Return now for vomiting, collapse, flushing, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehctx`

{{patient.name}} had gallbladder sludge around ceftriaxone. That antibiotic can form a calcium salt in bile that looks like stones on ultrasound and often goes away when the drug is stopped. Using leftover ceftriaxone as a belly-pain plan is not the same as treating a simple gallbladder infection, and leftover cephalexin is not this problem. This is not a simple cholecystitis-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover ceftriaxone from home.

Return now for a painful belly, jaundice, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehcaiv`

{{patient.name}} had ceftriaxone around a calcium-containing intravenous fluid, including lactated Ringer. Those two can form a precipitate in the line. Using leftover ceftriaxone in the same drip as calcium is not a simple clogged-line problem, and leftover cephalexin is not this problem. This is not a simple line-flush-and-home plan.

We named the drug and separated or changed the fluids. Give only the medicines we sent, as labeled. Do not add leftover ceftriaxone from home.

Return now for collapse, breathing trouble, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehnl`

{{patient.name}} had urinary sludge or a kidney stone around ceftriaxone. That antibiotic can form a calcium salt in urine that looks like stones on ultrasound and often goes away when the drug is stopped. Using leftover ceftriaxone as a stone plan is not the same as treating a simple urolith, and leftover cephalexin is not this problem. This is not a simple stone-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover ceftriaxone from home.

Return now for straining to urinate, a blocked stream, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehbili`

{{patient.name}} had jaundice or high bilirubin around ceftriaxone, including in a neonate. That antibiotic can push bilirubin off albumin. Using leftover ceftriaxone as a jaundice plan is not the same as treating a simple liver problem, and leftover cephalexin is not this problem. This is not a simple jaundice-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover ceftriaxone from home.

Return now for worsening yellow color, sleepiness, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehdat`

{{patient.name}} had a positive Coombs / DAT test around a cephalosporin. That antibiotic can coat red cells with protein and turn the test positive without true immune hemolysis. Using leftover cephalexin or ceftriaxone as an anemia plan is not the same as treating IMHA. This is not a simple Coombs-and-pred-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for pale gums, collapse, dark urine, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehfep`

{{patient.name}} had confusion, twitching, or encephalopathy around cefepime. That antibiotic can irritate the brain, especially when kidneys are not clearing it, and it can look like a seizure without being simple epilepsy. Using leftover cefazolin or ceftriaxone as a seizure plan is not this problem. This is not a simple seizure-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cefepime from home.

Return now for another seizure, collapse, confusion, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehctxha`

{{patient.name}} had immune hemolysis around ceftriaxone. That antibiotic can make the immune system break down red cells. Using leftover ceftriaxone as an anemia plan is not the same as treating primary IMHA, and leftover cephalexin is a different drug loc. This is not a simple pred-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover ceftriaxone from home.

Return now for pale gums, collapse, dark urine, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehctan`

{{patient.name}} had immune hemolysis around cefotetan. That antibiotic can make the immune system break down red cells. Using leftover cefotetan as an anemia plan is not the same as treating primary IMHA, leftover ceftriaxone is a different drug loc, and leftover cephalexin is not this problem. This is not a simple pred-and-home plan.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cefotetan from home.

Return now for pale gums, collapse, dark urine, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehain`

{{patient.name}} had a kidney-inflammation reaction around a cephalosporin antibiotic. That is not the same problem as ordinary kidney injury from dehydration or from stacking another kidney-toxic drug. Using leftover cephalexin as a kidney plan is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for no urine, vomiting, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehssl`

{{patient.name}} had a delayed immune reaction around a cephalosporin antibiotic, in the serum-sickness family. That is not the same as a sudden crash allergy, and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or cefaclor from home.

Return now for spreading rash, joint pain, facial swelling, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehdress`

{{patient.name}} had a serious delayed drug reaction around a cephalosporin antibiotic, in the DRESS family. That is not a simple hives night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading rash, fever, facial swelling, yellow gums, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehsjs`

{{patient.name}} had a serious skin reaction around a cephalosporin antibiotic, in the Stevens-Johnson / toxic epidermal necrolysis family. That is not a simple rash night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for peeling skin, mouth sores, eye pain, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehagep`

{{patient.name}} had a pustular drug reaction around a cephalosporin antibiotic, in the AGEP family. That is not a simple pimple night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading pustules, fever, peeling skin, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehfde`

{{patient.name}} had a patch-like drug reaction around a cephalosporin antibiotic, in the fixed-drug-eruption family. That is not a simple rash night and leftover cephalexin is not the treatment. The same patch can come back if the same drug is given again.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading patches, blistering, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehdfev`

{{patient.name}} had a drug-fever reaction around a cephalosporin antibiotic. That is not an unexplained-fever night and leftover cephalexin is not the treatment. The fever can stop when the drug is stopped.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for return of fever, rash, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehvasc`

{{patient.name}} had a vessel-wall drug reaction around a cephalosporin antibiotic, in the vasculitis / leukocytoclastic family. That is not a simple allergy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading purpura, blistering, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehlabd`

{{patient.name}} had a blistering drug reaction around a cephalosporin antibiotic, in the linear-IgA / LABD family. That is not a simple blister night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading blisters, peeling skin, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehbpem`

{{patient.name}} had a blistering drug reaction around a cephalosporin antibiotic, in the bullous-pemphigoid family. That is not a simple blister night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading blisters, peeling skin, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehpemph`

{{patient.name}} had a blistering drug reaction around a cephalosporin antibiotic, in the pemphigus family. That is not a simple blister night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading blisters, peeling skin, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-ceheba`

{{patient.name}} had a blistering drug reaction around a cephalosporin antibiotic, in the epidermolysis-bullosa-acquisita / EBA family. That is not a simple blister night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading blisters, peeling skin, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehlich`

{{patient.name}} had a lichenoid drug reaction around a cephalosporin antibiotic, in the lichen-planus-like family. That is not a simple rash night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading rash, blistering, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehdile`

{{patient.name}} had a drug-induced lupus reaction around a cephalosporin antibiotic, in the DILE / lupus-like family. That is not a simple rash night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading rash, joint pain, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehem`

{{patient.name}} had an erythema-multiforme reaction around a cephalosporin antibiotic. That is not the same night as Stevens-Johnson / TEN, and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading rash, blistering, mouth sores, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehsweet`

{{patient.name}} had a Sweet-syndrome / acute-febrile-neutrophilic-dermatosis reaction around a cephalosporin antibiotic. That is not a simple rash night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for spreading tender plaques, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehpg`

{{patient.name}} had a pyoderma-gangrenosum reaction around a cephalosporin antibiotic. That is not a simple ulcer night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for a spreading painful ulcer, fever, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehdili`

{{patient.name}} had a drug-induced liver injury around a cephalosporin antibiotic. That is not a leftover-ALT night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for yellow gums, vomiting, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehpanc`

{{patient.name}} had pancreatitis around a cephalosporin antibiotic. That is not leftover-vomiting night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for a painful belly, repeated vomiting, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehpie`

{{patient.name}} had eosinophilic pneumonia around a cephalosporin antibiotic. That is not leftover-cough night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for worse breathing, cough, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehhp`

{{patient.name}} had hypersensitivity pneumonitis around a cephalosporin antibiotic. That is not leftover-cough night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for worse breathing, cough, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehboop`

{{patient.name}} had organizing pneumonia around a cephalosporin antibiotic. That is not leftover-cough night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for worse breathing, cough, collapse, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehmyo`

{{patient.name}} had myocarditis around a cephalosporin antibiotic. That is not leftover-tachycardia night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse breathing, a racing heart, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehperi`

{{patient.name}} had pericarditis around a cephalosporin antibiotic. That is not leftover-tachycardia night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse breathing, a racing heart, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehasep`

{{patient.name}} had aseptic meningitis around a cephalosporin antibiotic. That is not leftover-infectious-meningitis night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse neck pain, a fever that comes back, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehenc`

{{patient.name}} had encephalitis around a cephalosporin antibiotic. That is not leftover-encephalopathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a seizure, worse dullness, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehmyel`

{{patient.name}} had myelitis around a cephalosporin antibiotic. That is not leftover-Lyme-ceftriaxone night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse weakness, inability to walk, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehadem`

{{patient.name}} had ADEM around a cephalosporin antibiotic. That is not leftover-encephalitis night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a seizure, worse dullness, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehgbs`

{{patient.name}} had Guillain-Barré around a cephalosporin antibiotic. That is not leftover-myelitis night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse weakness, inability to walk, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehcidp`

{{patient.name}} had CIDP around a cephalosporin antibiotic. That is not leftover-Guillain-Barré night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse weakness, inability to walk, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehmfs`

{{patient.name}} had Miller Fisher around a cephalosporin antibiotic. That is not leftover-Guillain-Barré night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse weakness, inability to walk, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehmg`

{{patient.name}} had myasthenia around a cephalosporin antibiotic. That is not leftover-Miller-Fisher night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse weakness, inability to walk, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehkounis`

{{patient.name}} had Kounis around a cephalosporin antibiotic. That is not leftover-myocarditis night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, chest pain, worse breathing, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehbbe`

{{patient.name}} had Bickerstaff around a cephalosporin antibiotic. That is not leftover-encephalitis night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse weakness, inability to walk, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehphren`

{{patient.name}} had phrenic neuropathy around a cephalosporin antibiotic. That is not leftover-GBS night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, worse breathing, inability to walk, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehon`

{{patient.name}} had optic neuritis around a cephalosporin antibiotic. That is not leftover-infectious ceftriaxone night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, sudden blindness, worse vision, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehcn`

{{patient.name}} had cranial neuropathy around a cephalosporin antibiotic. That is not leftover-optic-neuritis night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, inability to blink, worse face or eye, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehfacn`

{{patient.name}} had facial neuropathy around a cephalosporin antibiotic. That is not leftover-cranial-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, inability to blink, worse face or eye, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehtrig`

{{patient.name}} had trigeminal neuropathy around a cephalosporin antibiotic. That is not leftover-facial-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a dropped jaw, inability to eat, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehvestn`

{{patient.name}} had vestibulocochlear neuropathy around a cephalosporin antibiotic. That is not leftover-trigeminal-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, rolling, head tilt, sudden deafness, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehocn`

{{patient.name}} had oculomotor neuropathy around a cephalosporin antibiotic. That is not leftover-vestibulocochlear-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a big pupil, drooping eyelid, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehabdn`

{{patient.name}} had abducens neuropathy around a cephalosporin antibiotic. That is not leftover-oculomotor-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a turned eye, double vision, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehtroch`

{{patient.name}} had trochlear neuropathy around a cephalosporin antibiotic. That is not leftover-abducens-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a tilted head with a turned eye, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehhypo`

{{patient.name}} had hypoglossal neuropathy around a cephalosporin antibiotic. That is not leftover-trochlear-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a lolling tongue, trouble swallowing, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehglph`

{{patient.name}} had glossopharyngeal neuropathy around a cephalosporin antibiotic. That is not leftover-hypoglossal-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, throat pain, trouble swallowing, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehvag`

{{patient.name}} had vagus neuropathy around a cephalosporin antibiotic. That is not leftover-glossopharyngeal-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a change in bark or voice, trouble swallowing, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-cehacc`

{{patient.name}} had accessory neuropathy around a cephalosporin antibiotic. That is not leftover-vagus-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a dropped shoulder, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-ceholf`

{{patient.name}} had olfactory neuropathy around a cephalosporin antibiotic. That is not leftover-accessory-neuropathy night and leftover cephalexin is not the treatment.

We named the drug and stopped or changed the medicine. Give only the medicines we sent, as labeled. Do not add leftover cephalexin, cefazolin, or ceftriaxone from home.

Return now for collapse, a lost sense of smell, or if {{patient.pronoun}} is worse. {{location.phonenumber}}

### `dc-ahds`

{{patient.name}} was treated for sudden bloody diarrhea (acute hemorrhagic diarrhea). This is not the same disease as parvovirus, Addison, or a bleeding ulcer — we tested or discussed those.

Fluids were the main treatment. Antibiotics are not automatic for every bloody-diarrhea dog. Give only the medicines we sent, as labeled. Offer small meals when vomiting has stopped. Water always available.

Return now for collapse, repeated vomiting, no urine, a swollen belly, or if {{patient.pronoun}} will not drink. Recheck as scheduled. {{location.phonenumber}}

### `dc-parvo`

{{patient.name}} has (or we could not rule out) parvovirus. This is contagious to other dogs. Isolate from unvaccinated dogs. Do not take {{patient.objectPronoun}} to a dog park, daycare, or boarding until we say the isolation clock is over.

This is hospital-level disease for most puppies.

[If declined:] Going home tonight against advice carries a high risk of dehydration and sepsis. You may return at any time.

Give only the medicines we sent. Offer food as instructed. Return now for collapse, unstoppable vomiting, or no urine. {{location.phonenumber}}

### `dc-eclampsia`

{{patient.name}} was treated for low blood calcium while nursing (eclampsia). This can look like a seizure. It is not “just epilepsy.”

Do not let the puppies or kittens nurse tonight until we say. Use the milk replacer as instructed. Give only the calcium or other medicines we sent, as labeled. Do not add human antacids or leftover steroids. Do not start calcium pills in a future pregnancy to “prevent this” unless a veterinarian has planned that after birth.

Return now for stiffness, tremors, panting, or another seizure. {{location.phonenumber}}

### `dc-larpar`

{{patient.name}} was treated for a noisy / obstructed upper airway (laryngeal paralysis). The voice box is not opening fully. This is not kennel cough and it is not a home inhaler disease.

Keep {{patient.objectPronoun}} cool, quiet, and on a harness rather than a neck collar. No hot cars, no midday walks, no extra excitement tonight.

Give only the medicines we sent, as labeled. Do not add leftover Lasix, human inhalers, or leftover steroids.

[If surgery / tie-back discussed:] Surgery can open one side of the airway. It does not cure the nerve disease. Coughing after eating and pneumonia are the risks we discussed.

[If declined:] Without opening the airway, another breathing crisis can happen, especially in heat or stress. You may return at any time.

Return now for louder breathing, blue or purple tongue, collapse, or if {{patient.pronoun}} will not settle. Watch later for cough, fever, or not eating (aspiration). {{location.phonenumber}}

### `dc-hypogly`

{{patient.name}} was treated for low blood sugar. Tiny puppies (and kittens) can drop glucose after a missed meal, stress, or illness. This is not “just tired from the trip.”

{{patient.Pronoun}} must eat frequent small meals of puppy (or kitten) food as instructed. Do not skip meals. Keep {{patient.objectPronoun}} warm. Do not pour syrup into the mouth if {{patient.pronoun}} cannot swallow — call us instead.

Return now for wobbliness, tremors, another seizure, collapse, or if {{patient.pronoun}} will not eat. Recheck as scheduled. {{location.phonenumber}}

### `dc-txrxn`

{{patient.name}} had a reaction during a blood transfusion. We stopped the bag. This can look like fever, vomiting, itching, trouble breathing, or red-brown urine.

Give only the medicines we sent, as labeled. Do not add leftover allergy pills or leftover steroids.

Return now for pale or yellow gums, red-brown urine, trouble breathing, collapse, or fever. Recheck as scheduled. {{location.phonenumber}}

### `dc-vest`

{{patient.name}} was treated for a balance / inner-ear problem (vestibular disease). This can look like a stroke. Many older dogs improve over days to weeks, but we still look for an ear infection or a medicine side effect.

Keep {{patient.objectPronoun}} padded and assisted so {{patient.pronoun}} does not fall. Give only the anti-nausea medicine we sent, as labeled. Do not add leftover steroids.

Return now for becoming dull, a worsening head tilt with a fever, not eating, or seizures. {{location.phonenumber}}

### `dc-snake`

{{patient.name}} was treated for a snake bite. Keep {{patient.objectPronoun}} quiet. Do not put ice on the wound, do not cut it, do not suck venom, and do not put a tourniquet on.

We discussed antivenom. Give only the medicines we sent, as labeled. Do not add leftover pain pills or leftover steroids.

Return now for spreading swelling, new bleeding, trouble breathing, collapse, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-he`

{{patient.name}} was treated for a liver-related brain problem (hepatic encephalopathy) or acute liver injury. This can look like a seizure or just being dull.

Give only the medicines we sent (often a stool-softening sugar called lactulose), as labeled. Aim for soft stools, not watery diarrhea. Do not add leftover steroids, leftover pain pills, or human sleep medicines.

{{patient.Pronoun}} must eat as instructed. Do not skip meals unless we said to wait.

Return now for circling, head pressing, another seizure, collapse, yellow gums, or black stool. {{location.phonenumber}}

### `dc-propto`

{{patient.name}} was treated for an eye that came out of the socket (proptosis). We lubricated it and either put it back and stitched the lids, or removed the eye.

Vision in that eye is not promised. Cats rarely keep vision. Keep the E-collar on. Give only the eye and pain medicines we sent, as labeled. Do not add leftover steroids or leftover pain pills. Do not put human eye drops or disinfectant in the eye.

Return now for the eye becoming more swollen or dry, yellow/green discharge, the stitches opening, or if {{patient.pronoun}} is in pain or not eating. {{location.phonenumber}}

### `dc-neonate`

{{patient.name}} is a newborn / very young puppy or kitten. Keep {{patient.objectPronoun}} warm. Feed only after {{patient.pronoun}} is warm and can swallow. Do not swing {{patient.objectPronoun}}. Do not pour formula into the mouth if {{patient.pronoun}} cannot swallow.

Give only the medicines we sent, as labeled. Weigh daily. Return now for nonstop crying, not nursing, cold body, trouble breathing, a red belly button, or black/cold toes. {{location.phonenumber}}

### `dc-glaucoma`

{{patient.name}} was treated for high pressure in the eye (glaucoma). This is painful and can take vision quickly. It is not simple conjunctivitis.

Give only the eye and pain medicines we sent, as labeled. Do not add leftover steroid drops or leftover pain pills. Keep the E-collar on if one was sent.

Return now if the eye becomes more cloudy or painful, if {{patient.pronoun}} stops seeing, or if {{patient.pronoun}} will not eat. The other eye still needs a check. {{location.phonenumber}}

### `dc-uveitis`

{{patient.name}} has inflammation inside the eye (uveitis). This is not simple conjunctivitis. We stained the cornea and checked the pressure.

Give only the eye and pain medicines we sent, as labeled. Do not add leftover steroid drops unless the stain was negative and we said to. Keep {{patient.objectPronoun}} out of bright light.

Return now if the eye becomes more painful or cloudy, if {{patient.pronoun}} stops seeing, or if {{patient.pronoun}} will not eat. Both eyes can be involved if this is a whole-body problem. {{location.phonenumber}}

### `dc-lenslux`

{{patient.name}} has a lens that has moved out of place. If it is in the front of the eye, this is an emergency. Referral for surgery was recommended.

Give only the medicines we sent, as labeled. Do not add leftover glaucoma drops (especially latanoprost) unless we wrote that on the label. Keep the E-collar on if one was sent.

Return now if the eye becomes more cloudy or painful, if {{patient.pronoun}} stops seeing, or if {{patient.pronoun}} will not eat. The other eye still needs a check. {{location.phonenumber}}

### `dc-hyphema`

{{patient.name}} has blood in the front of the eye (hyphema). That is a sign, not a diagnosis. We still need the work-up we discussed (blood pressure, clotting, the rest of the eye).

Give only the medicines we sent, as labeled. Do not give aspirin, leftover pain pills, or leftover steroid drops. Keep the E-collar on. Keep {{patient.objectPronoun}} quiet.

Return now if the eye fills more with blood, becomes more painful, or if {{patient.pronoun}} will not eat, has nosebleeds, or bruises. {{location.phonenumber}}

### `dc-corneal`

{{patient.name}} has a cut or puncture of the cornea. If the eye is leaking, or tissue is sticking out, this is an emergency. Referral was recommended if we discussed it.

Give only the eye medicines we sent, as labeled. Do not add leftover steroid drops. Keep the E-collar on. Do not let {{patient.objectPronoun}} rub the eye.

Return now if the eye suddenly looks smaller or wetter, if yellow goo appears, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-sards`

{{patient.name}} lost vision suddenly. We checked the eyes and the blood pressure. This is not something to wait on at home without the follow-up we discussed.

Give only the medicines we sent, as labeled. Do not add leftover steroids. Keep {{patient.objectPronoun}} in a familiar room so {{patient.pronoun}} does not fall.

Referral for a retina test (ERG) or a neurologist was recommended if we discussed it. Return now for bumping harder, a red painful eye, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-eyelid`

{{patient.name}} had a cut eyelid repaired. The lid edge has to line up or the eye cannot blink well.

Give only the medicines we sent, as labeled. Keep the E-collar on. Do not let {{patient.objectPronoun}} rub the stitches. Do not put disinfectant in the eye.

Return now if the lid edge opens, the eye becomes more red or cloudy, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-chemeye`

{{patient.name}} got a chemical in the eye. We flushed it here. Alkali (drain cleaner, lye, some bleach/dishwasher products) can keep damaging the eye after it looks quieter.

Give only the eye medicines we sent, as labeled. Do not add leftover steroid drops. Do not put vinegar, baking soda, or “neutralizer” in the eye. Keep the E-collar on.

Return now if the eye is more painful, cloudier, or smaller, if {{patient.pronoun}} cannot open it, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-melt`

{{patient.name}} has a deep or melting corneal ulcer. The clear surface of the eye can get thinner very fast. This is not a wait-at-home scratch.

Give only the eye medicines we sent, as labeled. Do not add leftover steroid drops. Keep the E-collar on. Do not let {{patient.objectPronoun}} rub the eye.

Referral to an eye surgeon was recommended if we discussed it. Return now if the eye looks smaller or wetter, if a dark spot appears, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-anes`

{{patient.name}} had anesthesia or heavy sedation. The riskiest time is often after {{patient.pronoun}} wakes up, not only while {{patient.pronoun}} is asleep.

Give only the pain and anti-anxiety medicines we sent, as labeled. Keep {{patient.objectPronoun}} warm and quiet. Do not add leftover pain pills.

Return now for trouble breathing, pale or blue gums, collapse, repeated vomiting, or if {{patient.pronoun}} will not wake or eat. {{location.phonenumber}}

### `dc-indolent`

{{patient.name}} has a superficial ulcer that does not stick down. This is not the same as a melting, deep ulcer. It often needs the loose skin scraped and, in dogs, a special polish or grid. That is not done in cats.

Give only the eye medicines we sent, as labeled. Do not add leftover steroid drops. Keep the E-collar on.

Return now if the eye gets much more painful or cloudy, if a dark spot appears, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-seq`

{{patient.name}} has a dark plaque on the clear part of the eye. In cats this is dead cornea. It is not something to pick at home, and it often needs surgery to remove.

Give only the eye medicines we sent, as labeled. Do not add leftover steroid drops. Keep the E-collar on.

Referral for surgery was recommended if we discussed it. Return now if the eye is more painful, if the dark spot grows, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-fhv`

{{patient.name}} has a feline herpesvirus eye ulcer. Branching (dendritic) ulcers are typical. This is not a reason to add leftover steroid drops.

Give only the eye medicines we sent, as labeled. Keep the E-collar on. Reduce stress at home as discussed.

Return now if the eye becomes much more painful or cloudy, if a dark spot appears, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-fek`

{{patient.name}} has raised pink or white plaques on the clear part of the eye (eosinophilic keratitis). This is not ordinary conjunctivitis, and it is not the same as a lip sore.

Give only the eye medicines we sent, as labeled. Do not add leftover steroid drops unless we said the stain was negative. Keep the E-collar on.

Return now if the eye becomes much more painful or cloudy, if a dark spot appears, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-kcs`

{{patient.name}} has dry eye (not enough watery tears). The sticky discharge is from dryness, not “just conjunctivitis.”

Give only the tear and eye medicines we sent, as labeled. Do not add leftover steroid drops unless we said the stain was negative. Keep the E-collar on if one was sent.

Return now if the eye becomes much more painful or cloudy, if a hole or jelly-like melt appears, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-cherry`

{{patient.name}} has a prolapsed tear gland of the third eyelid (cherry eye). This gland makes tears. It should be put back, not cut out.

Give only the eye medicines we sent, as labeled. Keep the gland moist as shown. Do not try to cut or pinch it at home.

Surgery to replace the gland was recommended if we discussed it. Return now if the eye becomes painful or cloudy, if the pink mass looks dry, or if {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-dacryo`

{{patient.name}} has a blocked or infected tear duct (dacryocystitis). The watery or sticky eye is overflow or pus from the duct, not ordinary conjunctivitis.

Give only the eye medicines we sent, as labeled. Keep the face clean as shown. A tooth problem can look the same — return if we asked for dental follow-up.

Return now if the inner corner swells, a hole drains, the eye becomes painful, or {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-orbit`

{{patient.name}} has infection or swelling behind the eye (orbital cellulitis). The eye is pushed forward. This is not ordinary conjunctivitis, and it is not the same as an eye that popped out of the lids.

Give only the medicines we sent, as labeled. Keep the eye wet with the lubricant we sent. Soft food may be easier if opening the mouth hurts.

Return now if {{patient.pronoun}} cannot blink, the eye looks dry or cloudy, the face swells, or {{patient.pronoun}} will not eat. {{location.phonenumber}}

### `dc-mmm`

{{patient.name}} has inflammation of the chewing muscles (masticatory myositis). The jaw will not open. This is not “being picky,” and the jaw must not be forced open.

We drew blood for the chewing-muscle antibody test (2M) before steroids if we could. That result takes days, not tonight. Give only the medicines we sent, as labeled. Offer soft food or the feeding plan we showed. Do not try to pry the mouth open at home.

Return now if {{patient.pronoun}} cannot drink, the eyes bulge, the body goes stiff, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-tetanus`

{{patient.name}} has tetanus (lockjaw from a bacterial toxin). The face or body can go stiff. This is not “just being picky,” and the jaw must not be forced open.

Keep the room quiet and dim as we showed. Give only the medicines we sent, as labeled. Soft food if the mouth will open. Do not try to pry the mouth open at home.

Return now if breathing looks hard, the body goes rigid, {{patient.pronoun}} cannot swallow, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-tick`

{{patient.name}} had tick paralysis (a toxin from a tick that makes the body go limp). This is not “just being tired,” and it is not lockjaw.

We searched the coat and removed any ticks we found. Keep searching at home as shown, including ears, toes, and under the collar. Give only the medicines we sent, as labeled.

Return now if the legs get weaker, breathing looks hard, {{patient.pronoun}} cannot swallow, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-botul`

{{patient.name}} was treated for suspected botulism (a food toxin that makes the body go limp). This is not “just being tired.”

Give only the medicines we sent, as labeled. Do not feed leftover spoiled food or carrion. Soft food if swallowing is weak.

Return now if the legs get weaker, breathing looks hard, {{patient.pronoun}} cannot swallow, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-apn`

{{patient.name}} has an immune attack on the nerve roots (polyradiculoneuritis). The legs go limp. This is not “just being tired,” and steroids are not the treatment.

Keep searching the coat as shown. Soft bedding and the physical-therapy plan we showed. Give only the medicines we sent, as labeled.

Return now if breathing looks hard, {{patient.pronoun}} cannot swallow, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-mg`

{{patient.name}} has myasthenia (the nerves cannot talk to the muscles). Food can sit in a weak esophagus and go into the lungs.

Feed upright as shown. Give only the medicines we sent, as labeled. Do not add leftover steroids unless we said to.

Return now if breathing looks hard, coughing after meals, or {{patient.pronoun}} cannot swallow. {{location.phonenumber}}

### `dc-trigem`

{{patient.name}} has inflammation of the nerve that closes the jaw (trigeminal neuritis). The mouth hangs open. This is not “being picky,” and the jaw must not be forced shut.

Offer the soft food or feeding plan we showed. Fluids if we started them. This often improves over a few weeks. Do not try to pry the mouth closed at home.

Return now if {{patient.pronoun}} cannot drink, the eye dries, the face or legs go weak, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-2m`

{{patient.name}} had blood drawn for the chewing-muscle antibody test (2M ELISA) before steroids if we could. A positive test confirms masticatory myositis. A negative test after steroids, or in a very wasted head, does not prove it is not that disease.

The jaw must not be forced open. Offer the soft food or feeding plan we showed. This blood test is not an overnight result.

Return now if {{patient.pronoun}} cannot drink, the eyes bulge, the body goes stiff, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-face`

{{patient.name}} cannot blink well on one side because the facial nerve is not moving the eyelids (facial paralysis). This is not “just a droopy face,” and it is not the same as Horner’s syndrome (those pets can still blink).

Put the lubricating drops or ointment in as we showed, as often as we wrote. Keep the Elizabethan collar on if we sent one. The ear still needs to stay clean and dry. This can last weeks or stay; the other side can later drop.

Return now if the eye looks cloudy, blue, or painful, if {{patient.pronoun}} stops eating, if a head tilt or rolling starts, or if the other side of the face drops. {{location.phonenumber}}

### `dc-polyp`

{{patient.name}} has a growth from the middle ear or the back of the nose (an inflammatory polyp). These are not cancer. They can block breathing or the ear and can grow back if the stalk is still there.

Keep the eye lubricated if we showed you how. Keep the ear clean and dry as we wrote. Do not use leftover ear drops unless we said the eardrum was seen. Surgery or another look may still be needed.

Return now if breathing is loud or hard, if {{patient.pronoun}} stops eating, if a head tilt or an eye that cannot blink starts, or if the face looks uneven. {{location.phonenumber}}

### `dc-horner`

{{patient.name}} has Horner’s syndrome: a small pupil, a droopy lid, and a raised third eyelid on one side because the sympathetic nerve to that eye is not working. {{patient.pronoun}} can still blink. This is not the same as facial paralysis.

Keep the eye clean. Use only the drops we sent. The ear still needs to stay clean and dry. We may still need another look at the ear or the front leg.

Return now if {{patient.pronoun}} cannot blink, the eye looks cloudy or painful, a head tilt or rolling starts, or the front leg on that side goes limp. {{location.phonenumber}}

### `dc-aniso`

{{patient.name}} has pupils that are not the same size. We decided which side is the problem. A large pupil that still sees is often an aging iris or a drop effect, not Horner’s syndrome (that is the small pupil).

Use only the eye medicines we sent. Do not put leftover atropine or other drops in unless we said to. Keep the eye from bright glare if it bothers {{patient.pronoun}}.

Return now if the eye turns red, cloudy, or painful, if vision is suddenly worse, if {{patient.pronoun}} starts vomiting or cannot urinate, or if the other side of the face or a leg goes weak. {{location.phonenumber}}

### `dc-optic`

{{patient.name}} suddenly cannot see well, and the pupils are large and do not shrink to light. That means the problem is in the retina or the optic nerve, not “just the brain cortex.” We still need blood pressure, a look at the back of the eye, and often a referral for an ERG or imaging.

Keep {{patient.pronoun}} in a safe, familiar room so {{patient.pronoun}} does not fall. Use only the medicines we sent. This is not a home steroid plan.

Return now if {{patient.pronoun}} seizes, cannot walk, the eye turns red or painful, or breathing gets hard. {{location.phonenumber}}

### `dc-cortex`

{{patient.name}} cannot see well right now, but the pupils still shrink to light. That usually means the problem is in the brain, not the retina or the optic nerve. If a seizure just happened, this can be the recovery phase and often improves.

Keep {{patient.pronoun}} in a quiet, familiar room so {{patient.pronoun}} does not fall. This is not a home steroid plan and not “SARDS tonight.”

Return now if another seizure starts, if the pupils become large and stay that way, if {{patient.pronoun}} cannot walk, or if breathing gets hard. {{location.phonenumber}}

### `dc-htn`

{{patient.name}} has high blood pressure that can damage the eyes, kidneys, brain, or heart. This is almost always from another disease (kidney disease or an overactive thyroid in cats; kidney disease first in dogs), not “essential hypertension like people.”

Give only the blood-pressure medicine we sent, as labeled. This is not a water-pill (Lasix) plan and not a home steroid plan. Recheck blood pressure as discussed. Keep {{patient.pronoun}} in a safe room if vision is poor.

Return now if vision suddenly worsens, if {{patient.pronoun}} seizes, cannot walk, cannot urinate, or if breathing gets hard. {{location.phonenumber}}

### `dc-phtn`

{{patient.name}} has high pressure in the lungs’ arteries (pulmonary hypertension). That is not the same as high blood pressure in the body. It often comes from heartworm, a clot, lung disease, or left-sided heart disease. Fainting after excitement or a pot-bellied right-heart look can be this disease, not “just a seizure.”

Give only the medicines we sent, as labeled. This is not a water-pill plan for the lung arteries and not a home steroid plan. Keep activity calm. Recheck and imaging as discussed.

Return now if {{patient.pronoun}} faints again, collapses, the belly swells, or breathing gets hard. {{location.phonenumber}}

### `dc-caval`

{{patient.name}} had heartworms in the right heart / vena cava (caval syndrome). Dark urine in this disease is broken-down blood from the worms shearing red cells, not a simple bladder infection. Taking the worms out through the neck vein is what saves a dog in this crisis. This is not a same-day arsenic (melarsomine) injection plan.

Give only the medicines we sent, as labeled. Strict rest as discussed. No extra steroids or leftover heartworm shots from the cabinet.

Return now if the urine turns dark again, if {{patient.pronoun}} collapses, the gums stay pale, the belly swells, or breathing gets hard. {{location.phonenumber}}

### `dc-hard`

{{patient.name}} may have heartworm disease in a cat, sometimes called HARD. It can look like asthma (cough, wheeze) or show up as vomiting. Indoor cats can still get it. A negative heartworm test does not always mean the cat is clear. This is not a dog arsenic (melarsomine) injection plan.

Give only the medicines we sent, as labeled. Keep {{patient.pronoun}} quiet. Use the preventative as discussed so new worms do not arrive.

Return now if breathing gets hard, if {{patient.pronoun}} opens the mouth to breathe, collapses, or stops eating. {{location.phonenumber}}

### `dc-pte`

{{patient.name}} may have a blood clot in the arteries of the lungs (pulmonary thromboembolism). That is not the same as a clot in the back legs. Chest x-rays can look almost normal even when breathing is hard. We treated oxygen and looked for a reason the blood is clotting.

Give only the medicines we sent, as labeled. This is not a water-pill plan and not a home steroid plan. Keep {{patient.pronoun}} quiet.

Return now if breathing gets harder, if {{patient.pronoun}} collapses or faints, gums turn blue, or a leg becomes cold and painful. {{location.phonenumber}}

### `dc-pln`

{{patient.name}} is losing protein in the urine (protein-losing nephropathy). That can drop the blood albumin, swell the belly or legs, raise blood pressure, and make blood clots more likely. This is not “just a liver problem” and not a water-pill plan for the swelling.

Give only the medicines we sent, as labeled. Recheck urine protein, albumin, and blood pressure as discussed. Keep {{patient.pronoun}} quiet.

Return now if breathing gets hard, if {{patient.pronoun}} collapses, a leg becomes cold, or the swelling suddenly worsens. {{location.phonenumber}}

### `dc-ple`

{{patient.name}} is losing protein through the gut (protein-losing enteropathy). The blood albumin is low, and the cholesterol is often low too — that is different from losing protein in the urine. Swelling or a pot belly can happen even if the stool looks almost normal.

Give only the food and medicines we sent, as labeled. This is usually a low-fat food plan, not a water-pill plan. Recheck bloodwork as discussed.

Return now if breathing gets hard, if {{patient.pronoun}} collapses, the belly swells fast, or diarrhea becomes bloody. {{location.phonenumber}}

### `dc-gbm`

{{patient.name}} has a problem in the gallbladder or bile duct (mucocele, blockage, or a leak of bile). This is not “just hepatitis” and not a halo from an allergic reaction.

[If going home against advice:] We recommended hospital care and likely surgery to remove the gallbladder or relieve the blockage. Going home tonight carries a risk of bile leaking into the belly, worsening jaundice, and shock. You may return at any time.

Give only the food and medicines we sent, as labeled. This is not a water-pill plan and not a leftover steroid plan.

Return now if the belly becomes painful or swollen, gums or eyes turn more yellow, vomiting will not stop, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-cchs`

{{patient.name}} has inflammation of the bile ducts (cholangitis). In cats this often travels with the pancreas and the gut. It is not a dog gallbladder “kiwi,” and it is not a reason to skip food.

[If going home against advice:] We recommended continued hospital fluids, food, and antibiotics. Going home tonight while still febrile or not eating carries a risk of worsening jaundice and liver fat. You may return at any time.

Give only the food and medicines we sent, as labeled. Keep offering food. This is not a leftover steroid plan unless we said so after a biopsy.

Return now if {{patient.pronoun}} will not eat, gums or eyes turn more yellow, the belly becomes painful, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-hl`

{{patient.name}} has fat building up in the liver because {{patient.pronoun}} stopped eating (hepatic lipidosis). This is not “just picky,” and it is not a leftover steroid plan.

[If going home against advice:] We recommended hospital fluids, electrolytes, and assisted feeding. Going home tonight without calories carries a high risk of worsening liver failure. You may return at any time.

Give only the food and medicines we sent, as labeled. Keep offering food as we showed. Do not add leftover steroids or human appetite pills.

Return now if {{patient.pronoun}} will not eat, the neck drops, gums or eyes turn more yellow, or {{patient.pronoun}} collapses. {{location.phonenumber}}

### `dc-lepto`

{{patient.name}} was treated for a suspected or confirmed infection called leptospirosis. It can hit the kidneys and the liver. People can catch it from urine.

Wear gloves when cleaning urine. Wash your hands after handling {{patient.name}}. Use the bathroom spot we discussed until the antibiotic course is done. Call your physician if anyone at home is worried.

Give only the medicines we sent, as labeled. This is not a leftover steroid plan.

Return now for no urine, vomiting that will not stop, yellow gums or eyes, trouble breathing, or collapse. {{location.phonenumber}}

### `dc-ehr`

{{patient.name}} was treated for a suspected tick-borne infection (ehrlichia, anaplasma, or Rocky Mountain spotted fever). A positive SNAP test means exposure, not always active disease.

Give only the medicines we sent, as labeled. Use tick prevention as discussed. This is not a leftover steroid plan.

People do not catch this from the dog’s urine. Ticks spread it. Check people and other pets for ticks.

Return now for more bruising, collapse, a seizure, or not eating. {{location.phonenumber}}

### `dc-lyme`

{{patient.name}} was evaluated for Lyme disease (a tick-borne infection). A positive SNAP or C6 test means exposure. Most dogs with a positive test are not sick from Lyme.

Give only the medicines we sent, as labeled. Use tick prevention as discussed. This is not a leftover steroid plan.

People do not catch Lyme from the dog’s urine. Ticks spread it. The dog can carry unattached ticks onto people.

Return now for new lameness, swelling of the belly or legs, no urine, collapse, or not eating. {{location.phonenumber}}

### `dc-ivdd`

{{patient.name}} was evaluated for a back or neck problem (a disc or a gait change). Slowing down is not “just old.” If the paws knuckle or the walk wobbles, that is the spine, not simple arthritis.

Give only the medicines we sent, as labeled. Strict rest as shown. Do not add leftover pain pills or steroids.

Return now if {{patient.pronoun}} cannot walk, cannot feel the toes, cannot urinate, or cries when touched. {{location.phonenumber}}

### `dc-babe`

{{patient.name}} was treated for a blood parasite called babesia. It can burst red blood cells and make the urine look dark. This is not the same as a simple bladder infection, and it is not a leftover steroid plan.

Give only the medicines we sent, as labeled. Use tick prevention as discussed. Do not share needles or allow fighting with other dogs.

People do not catch this from the dog’s urine. Ticks and, rarely, transfusion spread related parasites to people.

Return now for pale gums, collapse, dark urine, or not eating. {{location.phonenumber}}

### `dc-cytx`

{{patient.name}} was treated for a life-threatening tick-borne infection called cytauxzoonosis (sometimes called bobcat fever). This is not a leftover steroid plan and not a simple bladder infection.

Give only the medicines we sent, as labeled. Keep {{patient.pronoun}} quiet. Use tick prevention. Indoor is safest.

{{patient.name}} should not donate blood. Surviving cats can still carry the parasite.

Return now for high fever, yellow gums or eyes, hard breathing, collapse, or not eating. {{location.phonenumber}}

### `dc-fia`

{{patient.name}} was treated for a red-blood-cell infection (hemoplasma / feline infectious anemia). This is not a leftover steroid plan. A positive Coombs test does not by itself mean we start steroids.

Give only the medicines we sent, as labeled. If a doxycycline tablet was sent, follow it with water as shown so it does not stick in the throat.

Return now for pale gums, collapse, fast breathing, or not eating. {{location.phonenumber}}

### `dc-bart`

{{patient.name}} was evaluated for Bartonella (the bacteria behind cat-scratch disease). Most cats carry it quietly. We do not treat a well Bartonella-positive cat as default.

Flea control is the main public-health step. Wash scratches with soap and water. If a person in the house has a swollen lymph node after a scratch, that is their physician — do not catch this from a titer.

Give only the medicines we sent, as labeled. Return now for fever, a new or louder heart murmur, lameness, collapse, or not eating. {{location.phonenumber}}

### `dc-bru`

{{patient.name}} was evaluated for Brucella and/or a spinal disk infection (discospondylitis). This is not a leftover steroid plan and not “just a slipped disk.”

Brucella can infect people from birthing fluids, urine, and semen. Use gloves as shown. This infection is considered to be permanent — it is not a doxy-and-clear. Do not breed. State rules vary.

Give only the medicines we sent, as labeled. Return now for back pain, fever, abortion, collapse, or not eating. {{location.phonenumber}}

### `dc-blast`

{{patient.name}} was evaluated for a soil fungus (blastomycosis). People get this from the environment. They do not catch this from the dog.

This is not a leftover steroid plan and not “just pneumonia.” Give only the medicines we sent, as labeled.

Return now for harder breathing, new draining skin sores, eye pain, collapse, or not eating. {{location.phonenumber}}

### `dc-crypto`

{{patient.name}} was evaluated for a yeast infection (cryptococcosis), often in the nose or nervous system. This is not a leftover steroid plan and not “just a cold.”

Give only the medicines we sent, as labeled. Recheck antigen as discussed — treatment is long.

Return now for worse nasal discharge, seizures, blindness, collapse, or not eating. {{location.phonenumber}}

### `dc-histo`

{{patient.name}} was evaluated for a soil fungus (histoplasmosis). People get this from the environment, not from the pet. This is not a leftover steroid plan and not “just IBD.”

Give only the medicines we sent, as labeled. Recheck as discussed — treatment is long and relapse can happen.

Return now for worse diarrhea, harder breathing, collapse, or not eating. {{location.phonenumber}}

### `dc-cocci`

{{patient.name}} was evaluated for valley fever (coccidioidomycosis), a desert dust fungus. People get this from the environment, not from the pet. This is not a leftover steroid plan and not “just kennel cough.”

Give only the medicines we sent, as labeled. Recheck as discussed — treatment is long.

Return now for worse cough, seizures, lameness, collapse, or not eating. {{location.phonenumber}}

### `dc-asp`

{{patient.name}} was evaluated for a nasal fungus (aspergillosis). This is not “just a cold.” Culture of the nose by itself does not prove infection.

Give only the medicines we sent, as labeled. Keep {{patient.pronoun}} from bumping the nose as discussed.

Return now for worse nosebleeds, seizures, or not eating. {{location.phonenumber}}

### `dc-nmass`

{{patient.name}} was evaluated for a nasal mass / nosebleed. Facial change plus bleeding from the nose is not “just a cold.” A clotting problem can still sit on the same list.

Give only the medicines we sent, as labeled. Keep {{patient.pronoun}} from bumping the nose as discussed.

Return now for worse nosebleeds, a changing face, seizures, or not eating. {{location.phonenumber}}

### `dc-lmass`

{{patient.name}} was evaluated for a lung mass / nodule. A spot found on chest films for another problem is still a mass, not “just old age.”

Give only the medicines we sent, as labeled. Limit activity as discussed until the staging plan is done.

Return now for trouble breathing, collapse, not eating, or a new lame leg. {{location.phonenumber}}

### `dc-pmet`

{{patient.name}} was evaluated for possible cancer spread to the lungs. Chest films come before a big surgery on a high-risk tumor. Small spots can hide on regular x-rays.

Give only the medicines we sent, as labeled. Limit activity as discussed until staging is done.

Return now for trouble breathing, collapse, not eating, or a new lame leg. {{location.phonenumber}}

### `dc-osa`

{{patient.name}} was evaluated for a bone tumor / a break through weak bone. This is not a sprain, not a splint-and-home, and not a plate-and-home fracture. It is not pulmonary-nodules-alone. Chest films come before amputation talk.

Give only the medicines we sent, as labeled. Keep {{patient.pronoun}} quiet and off the bad leg as discussed.

Return now for worse pain, a snap in the leg, trouble breathing, or not eating. {{location.phonenumber}}

### `dc-jtap`

{{patient.name}} was evaluated for a painful swollen joint. This is not a sprain. A joint tap tells us if there is infection. A negative culture does not always mean the joint is clean.

Give only the medicines we sent, as labeled. Finish the antibiotic if one was started. Keep {{patient.pronoun}} quiet as discussed.

Return now for worse lameness, a hotter joint, fever, or not eating. {{location.phonenumber}}

### `dc-impa`

{{patient.name}} was evaluated for inflammation in more than one joint. This is not a sprain. We tap several joints and wait for culture before immune-suppressing medicines.

Give only the medicines we sent, as labeled. Keep {{patient.pronoun}} quiet as discussed.

Return now for worse lameness, fever, not walking, or not eating. {{location.phonenumber}}

### `dc-ie`

{{patient.name}} was evaluated for a possible heart-valve infection. Fever plus a new heart murmur is not “just a fever.” An ultrasound of the heart is the test. Blood cultures can be negative even when the valve is infected.

Give only the medicines we sent, as labeled. Limit activity as discussed.

Return now for trouble breathing, collapse, fever that returns, or not eating. {{location.phonenumber}}

### `dc-fuo`

{{patient.name}} was evaluated for a fever that has not gone away on its own or with a first antibiotic. This is not “just a fever” and it is not heatstroke to ice. Steroids are not the first step. We still need cultures and a staged work-up.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse fever, collapse, not eating, trouble breathing, or new lameness. {{location.phonenumber}}

### `dc-fip`

{{patient.name}} was evaluated for possible feline infectious peritonitis. A coronavirus blood titer is not a diagnosis. If fluid is present, sampling that fluid is the useful test. Steroids are not the antiviral.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for trouble breathing, a bigger belly, collapse, seizures, not eating, or fever that returns. {{location.phonenumber}}

### `dc-srma`

{{patient.name}} was evaluated for possible steroid-responsive meningitis. Neck pain plus fever is not a slipped disc. The useful test is spinal fluid. Steroids are not the first step until infection is off the list.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse neck pain, fever that returns, not walking, seizures, or not eating. {{location.phonenumber}}

### `dc-gme`

{{patient.name}} was evaluated for possible inflammatory brain or spinal disease (GME / MUO). This is not a slipped disc. MRI and spinal fluid are the tests. Steroids are not the first step until infection and fungus are off the list. Relapse can happen.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse seizures, not walking, neck pain, collapse, or not eating. {{location.phonenumber}}

### `dc-nme`

{{patient.name}} was evaluated for possible necrotizing encephalitis (sometimes called pug encephalitis). This is not ordinary epilepsy and it is not the same as GME. MRI and spinal fluid are the tests.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for more seizures, collapse, blindness, or not eating. {{location.phonenumber}}

### `dc-oto`

{{patient.name}} was evaluated for possible spread of an ear infection into the brain (otogenic meningitis / ear-to-brain). Otitis interna does not cause altered mentation. Dull or febrile means we look for extension tonight.

Give only the medicines we sent, as labeled. Do not put leftover ear drops in without a veterinarian checking the eardrum. Do not start a steroid from the cabinet.

Return now for dullness, fever, not eating, seizures, or a worsening head tilt. {{location.phonenumber}}

### `dc-hydro`

{{patient.name}} was evaluated for possible hydrocephalus (extra fluid in the brain). A dome-shaped head in a puppy is not ordinary epilepsy. Ultrasound through the open soft spot, or a CT / MRI, is the test.

Give only the medicines we sent, as labeled. Do not start omeprazole, a water pill, or a steroid from the cabinet.

Return now for more seizures, collapse, blindness, or not eating. {{location.phonenumber}}

### `dc-hydran`

{{patient.name}} was evaluated for possible hydranencephaly (loss of brain tissue after an in-utero infection, often feline panleukopenia). The skull is usually a normal shape. This is not the same as hydrocephalus (water on the brain) and it is not just a wobbly cerebellum.

Give only the medicines we sent, as labeled. Do not start a steroid or leftover vaccine protocol from the cabinet.

Return now for circling, blindness, collapse, or not eating. {{location.phonenumber}}

### `dc-chypo`

{{patient.name}} was evaluated for cerebellar hypoplasia (an underdeveloped cerebellum, often after in-utero feline panleukopenia). The wobble and tremor are usually present from the time the animal starts to walk, and they do not get worse the way a degenerative disease would. Many of these animals can be suitable pets.

Give only the medicines we sent, as labeled. Do not start a leftover vaccine protocol or a steroid from the cabinet.

Return now for worsening wobble, blindness, circling, collapse, or not eating. {{location.phonenumber}}

### `dc-coms`

{{patient.name}} was evaluated for a Chiari-like malformation (also called COMS). The “phantom scratch” at the back of the neck can be spinal-cord fluid, not an itch. MRI of the brain and the whole spine is the test.

Give only the medicines we sent, as labeled. Do not start leftover gabapentin or omeprazole from the cabinet.

Return now for worsening scratch, weakness, wobbliness, or not eating. {{location.phonenumber}}

### `dc-abiot`

{{patient.name}} was evaluated for cerebellar abiotrophy (a degenerative cerebellar disease). These animals are usually normal at birth and then become wobbly later. That is not the same as cerebellar hypoplasia from an in-utero infection, which is present from the first steps and does not get worse.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worsening wobble, falling, or not eating. {{location.phonenumber}}

### `dc-hypomy`

{{patient.name}} was evaluated for congenital hypomyelination (a myelin problem that can make a young puppy shake all over, usually at 2 to 8 weeks). In some breeds this is called dysmyelination and the tremor often gets better with time. This is not the same as adult “white shaker” disease and it is not progressive cerebellar abiotrophy.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worsening tremor, inability to eat, or collapse. {{location.phonenumber}}

### `dc-shaker`

{{patient.name}} was evaluated for idiopathic generalized tremor (white shaker / IGTS). This is a whole-body tremor that is diagnosed only after other causes are off the list (low glucose, toxin, infection). An MRI is often normal. This is not the same as a shaking puppy with congenital hypomyelination.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worsening tremor, inability to eat, collapse, or seizure. {{location.phonenumber}}

### `dc-nad`

{{patient.name}} was evaluated for neuraxonal dystrophy (a slow inherited nerve-ending disease; Rottweiler VPS11 is the named gene). Position sense is usually still there, which is how this is told apart from leukoencephalomyelopathy in the same breed. This is not white-shaker disease and it is not a disc.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for falling, inability to walk, or not eating. {{location.phonenumber}}

### `dc-bandera`

{{patient.name}} was evaluated for Bandera's neonatal ataxia (a Coton de Tulear cerebellar problem present from birth). The cerebellum usually looks normal on imaging; these puppies do not learn to walk. That is not the same as cerebellar hypoplasia from an in-utero infection, and it is not progressive abiotrophy.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for not eating, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-lem`

{{patient.name}} was evaluated for leukoencephalomyelopathy (a slow spinal myelin disease of Rottweilers; position sense is usually delayed and there is usually no head tremor). That is not the same as neuraxonal dystrophy, where position sense stays, and it is not a disc.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for falling, knuckling, or not eating. {{location.phonenumber}}

### `dc-hatax`

{{patient.name}} was evaluated for hereditary ataxia (a spinocerebellar problem of Jack Russell / Parson / Smooth Fox terriers; KCNJ10 is the named gene). Rippling muscle (myokymia) belongs on this list. This is not a disc, and it is not Rottweiler leukoencephalomyelopathy.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worsening ataxia, seizures, or not eating. {{location.phonenumber}}

### `dc-afghan`

{{patient.name}} was evaluated for Afghan hound myelopathy (a fast inherited spinal-cord disease of young Afghan Hounds; a similar poor-prognosis disease exists in Kooikerhondje dogs). Weak back legs can become paralysis within about a week, then the front legs. This is not a disc, and it is not Jack Russell hereditary ataxia.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-dm`

{{patient.name}} was evaluated for degenerative myelopathy (a slow, painless spinal-cord disease of older dogs; SOD1 is a risk gene, not proof by itself). This is not a disc, and steroids do not change the course.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for falling, inability to walk, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-boxax`

{{patient.name}} was evaluated for progressive axonopathy of Boxer dogs (an inherited spinal-cord disease of young Boxers, usually 1–7 months). The kneecap reflex can be weak, but this still looks like a spinal problem, not a simple nerve disease. There is no specific treatment; many of these dogs live relatively comfortably for a long time.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for falling, inability to walk, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-wobbler`

{{patient.name}} was evaluated for wobbler syndrome (cervical spondylomyelopathy: a neck-spinal-cord compression of large and giant-breed dogs). The gait can look like two different engines, front and back. Plain neck films do not prove this diagnosis; advanced imaging is the test. A steroid from the cabinet is not the night plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, neck pain with collapse, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-dlss`

{{patient.name}} was evaluated for degenerative lumbosacral stenosis (a low-back spinal narrowing, often in large-breed dogs such as German Shepherds). Pain when the tail-base / low back is stretched is the key finding. Plain films do not prove this diagnosis; advanced imaging of that junction is the test. A steroid from the cabinet is not the night plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new incontinence, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-aalux`

{{patient.name}} was evaluated for atlantoaxial subluxation (an unstable joint between the first and second neck bones, often in small young dogs). Do not flex the neck. Advanced imaging and a surgeon decide about ventral stabilization. The outlook is guarded.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet. Keep the neck still as we showed you.

Return now for inability to walk, worse neck pain, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-arach`

{{patient.name}} was evaluated for an arachnoid diverticulum (a CSF pocket that can compress the spinal cord, usually in young dogs). Diagnosis is MRI or myelography. Surgery can help, but the pocket can come back.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, worse ataxia, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-hemiv`

{{patient.name}} was evaluated for a congenital vertebral malformation such as a hemivertebra (a shortened or misshapen back bone, common in screw-tailed breeds). Many of these are found by chance. Imaging decides whether the cord is compressed. If surgery is needed it is often decompression plus stabilization.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, worse ataxia, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-caphyp`

{{patient.name}} was evaluated for caudal articular hypoplasia (underdeveloped facet joints of the spine, seen in Pugs, French Bulldogs, and English Bulldogs). This can make the spine unstable. Often more than one vertebra is involved. A surgeon decides if stabilization is useful.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, worse ataxia, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-mce`

{{patient.name}} was evaluated for multiple cartilaginous exostosis (benign cartilage or bone growths, most often in German Shepherds). They can sit on a rib, a long bone, or a vertebra. Surgery can remove a problem mass, but new ones can appear.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, a new painful lump, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-dysraph`

{{patient.name}} was evaluated for spinal dysraphism (a neural-tube problem of the spinal cord, also called myelodysplasia, seen in young Weimaraners and some other breeds). The bunny-hop gait is usually present by 4 to 6 weeks and typically does not get worse. There is no specific treatment.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, worse ataxia, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-spinab`

{{patient.name}} was evaluated for spina bifida (the back bones did not close over the spinal cord). If only bone is involved there may be no signs. If the cord is involved, weak back legs and urine or stool leaking are common, and the outlook can be poor.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new leaking of urine or stool, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-tether`

{{patient.name}} was evaluated for tethered cord syndrome (the end of the spinal cord is held too tight by a band called the filum, usually without another birth defect such as spina bifida). Diagnosis is a dynamic MRI. A surgeon may cut that band. The printed success number stays in our notes, not as a promise.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new leaking of urine, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-pilo`

{{patient.name}} was evaluated for a dermoid sinus (a skin-lined tract on the back, also called a pilonidal sinus, seen in Rhodesian Ridgebacks and some other dogs). The tract can open into the spinal fluid space and seed meningitis. Surgery removes it down to the covering of the cord. Medicines, if needed, follow culture and the hospital protocol.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for fever, neck pain, inability to walk, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-sma`

{{patient.name}} was evaluated for spinal muscular atrophy (an inherited lower-motor-neuron disease that can look like a neuropathy). Brittany Spaniels, some Rottweilers, and a few other breeds are on this list. There is no treatment that reverses the neuron loss. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, trouble breathing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-pdemy`

{{patient.name}} was evaluated for demyelination of Miniature Poodles (a rare inherited spinal-cord disease that starts around 2–4 months and can go to all four legs quickly). There is no treatment that reverses the myelin loss. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, trouble breathing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-alex`

{{patient.name}} was evaluated for fibrinoid leukodystrophy (also called Alexander disease). This inherited disease can change personality and the way they walk. The printed gene name stays in our notes. The outlook is poor. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, a sudden behavior change, trouble breathing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-globoid`

{{patient.name}} was evaluated for globoid cell leukodystrophy (also called Krabbe disease). This inherited storage disease can look like an ascending paralysis or a cerebellar problem. Dogs and cats are both on this list. The printed gene name and the printed clock stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, trouble breathing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-ganglio`

{{patient.name}} was evaluated for gangliosidosis (an inherited storage disease that often looks cerebellar and can cloud the cornea). Dogs and cats are both on this list. The printed gene names and the printed clocks stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new blindness, a sudden behavior change, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-manno`

{{patient.name}} was evaluated for alpha-mannosidosis (an inherited storage disease in cats that often looks cerebellar and can involve the eyes and bones). The printed gene-therapy line stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new vision change, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-cln`

{{patient.name}} was evaluated for ceroid lipofuscinosis (also called Batten disease). This inherited storage disease can change behavior and cause central blindness. It is often late-onset. Dogs and cats are both on this list. The printed gene names and the printed clocks stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a sudden behavior change, new blindness, inability to walk, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-mps`

{{patient.name}} was evaluated for mucopolysaccharidosis (an inherited storage disease that can flatten the face and change the bones). Dogs and cats are both on this list. The printed gene names and the printed clocks stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new vision change, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-glyco`

{{patient.name}} was evaluated for glycogenosis (an inherited storage disease that can look like weakness and exercise intolerance in a young dog or cat). Dogs and cats are both on this list. The printed type names stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, trouble breathing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-ml2`

{{patient.name}} was evaluated for mucolipidosis II (an inherited storage disease in cats that can flatten or reshape the face and is dull from birth). The printed radiographic lines and the printed clock stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new vision change, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-lafora`

{{patient.name}} was evaluated for Lafora disease (an inherited storage disease in dogs that can look like myoclonic seizures later in life). Flashing lights or sudden sounds can trigger it. The printed gene name stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of jerks or seizures, trouble breathing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-npc`

{{patient.name}} was evaluated for Niemann-Pick disease (an inherited storage disease in cats that can look cerebellar and enlarge the liver and spleen). The printed gene name and the printed treatment line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, a swelling belly, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-gaucher`

{{patient.name}} was evaluated for glucocerebrosidosis (also called Gaucher disease). This rare inherited storage disease can look cerebellar and hyperactive. The printed clock stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for inability to walk, new tremors, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-fuco`

{{patient.name}} was evaluated for fucosidosis (an inherited storage disease in dogs that can change personality and voice). The printed clocks and the printed transplant line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of seizures, trouble swallowing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-bman`

{{patient.name}} was evaluated for beta-mannosidosis (an inherited storage disease; one dog has been reported with central and peripheral neuropathy). The printed stray clock and the printed gene line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for new weakness, a worsening neuropathy, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-cmsd`

{{patient.name}} was evaluated for canine multiple system degeneration (an inherited cerebellar and brainstem disease reported in Kerry Blue Terriers and Chinese Crested dogs). The printed clocks stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a fall, a worsening shuffle, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-chrom`

{{patient.name}} was evaluated for chromatolytic neuronal degeneration (an inherited cerebellar disease reported in Cairn Terriers that can include cataplectic collapse). The printed puppy course stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a collapse, a fall, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-msnd`

{{patient.name}} was evaluated for multisystemic neuronal degeneration (an inherited disease reported in red-haired Cocker Spaniels that can change behavior and look cerebellar). The printed Mini Poodle similar line stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a fall, a sudden behavior change, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-mfe`

{{patient.name}} was evaluated for familial cerebellar ataxia (also called mitochondrial fission encephalopathy; reported in Bullmastiffs and can include blindness). The printed hydrocephalus line stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a fall, sudden blindness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-dalv`

{{patient.name}} was evaluated for Dalmatian leukodystrophy (a rare inherited white-matter cavitation that can take vision). The printed clock stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for sudden vision loss, a fall, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-saxon`

{{patient.name}} was evaluated for central axonopathy (an inherited progressive tremor disease reported in Scottish Terriers). The printed clock and the printed NAD-similar line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worsening tremors, a fall, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-spong`

{{patient.name}} was evaluated for a spongiform degeneration (an inherited young-animal ataxia that can include a head tremor). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a fall, worsening tremor, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-hqam`

{{patient.name}} was evaluated for hereditary quadriplegia and amblyopia (an inherited Irish Setter disease; affected puppies are called swimmers). The printed birth-seizure line stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of seizures, sudden blindness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-ahe`

{{patient.name}} was evaluated for Alaskan Husky encephalopathy (a Leigh-like inherited disease that can start as acute ataxia and blindness). The printed clock and the printed transporter line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of seizures, sudden blindness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-deen`

{{patient.name}} was evaluated for degenerative encephalopathy (an inherited Toller disease that can include a REM sleep disorder and anxiety). The printed clock and the printed genetic-test line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of seizures, a fall, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-l2hga`

{{patient.name}} was evaluated for L-2-hydroxyglutaric aciduria (an inherited metabolic disease that can include aggression and hyperactivity). The printed clock and the printed urine-organic-acid line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of seizures, sudden aggression, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-nepo`

{{patient.name}} was evaluated for neonatal encephalopathy (an inherited Standard Poodle disease; affected puppies are stunted and weak from birth). The printed clock and the printed genetic-test line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of seizures, collapse, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-liss`

{{patient.name}} was evaluated for lissencephaly (an inherited smooth-gyri brain difference that can include mild behavior change). The printed breed list and the printed CH-association line stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a cluster of seizures, sudden behavior change, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-pend`

{{patient.name}} was evaluated for pendular nystagmus (a congenital visual-pathway nystagmus that is nonprogressive and of no clinical importance). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a new head tilt, dullness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-deaf`

{{patient.name}} was evaluated for congenital deafness (a pigment-associated inherited deafness in some breeds; BAER can identify affected littermates). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a new head tilt, sudden behavior change, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-poly`

{{patient.name}} was evaluated for polymicrogyria (an inherited Standard Poodle brain difference with extra small gyri that most often shows as visual trouble). The printed ventricle line stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for sudden blindness, a fall, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-pdys`

{{patient.name}} was evaluated for paroxysmal dyskinesia (an inherited movement episode in which they stay conscious and do not show autonomic signs). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now if an episode lasts longer than usual, they are not themselves after it, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-narc`

{{patient.name}} was evaluated for narcolepsy (a sleep-wake disorder with sudden flaccid attacks in which consciousness is conserved). Excitement can trigger an episode. The printed breed list and the syncope look-alike stay in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now if an episode lasts longer than usual, they do not recover as they usually do, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-dandy`

{{patient.name}} was evaluated for Dandy-Walker syndrome (a congenital cerebellar-vermis difference with a cystlike fourth ventricle). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for a fall, worsening wobbliness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-conglp`

{{patient.name}} was evaluated for congenital laryngeal paralysis (a young-dog voice-box problem, not the old large-breed GOLPP form). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse noise when breathing, collapse, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-cmg`

{{patient.name}} was evaluated for congenital myasthenia (a young-animal nerve-to-muscle problem without circulating receptor antibody). Exercise can bring out the weakness. The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now if they cannot stand after play, regurgitate, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-cmyo`

{{patient.name}} was evaluated for congenital myoclonus (a young-dog movement problem that stiffens with stimulus and relaxes at rest). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now if they cannot stay comfortable, cannot rest, or if stiffness lasts after they are still. {{location.phonenumber}}

### `dc-cmega`

{{patient.name}} was evaluated for congenital megaesophagus (a young-animal esophagus that does not move food well). Regurgitation and inhalation pneumonia are the night risks. The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for cough, fever, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-leon`

{{patient.name}} was evaluated for Leonberger polyneuropathy (an inherited distal nerve disease with a high-stepping gait). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, louder breathing, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-tmhn`

{{patient.name}} was evaluated for hypertrophic neuropathy (an inherited Tibetan Mastiff nerve disease with floppy muscle tone and preserved sensation). The printed breed list stays in our notes. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-hchylo`

{{patient.name}} was evaluated for hereditary hyperchylomicronemia (a feline nerve problem tied to very high blood fat, with blood that can look like cream of tomato soup). A low-fat diet is the printed plan. Comfort and safety are the plan.

Give only the food and medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-mls`

{{patient.name}} was evaluated for Musladin-Lueke syndrome (a Beagle connective-tissue problem that can make them walk on tiptoe, with thickened ear cartilage). There is no printed treatment. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse stiffness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-ampn`

{{patient.name}} was evaluated for Alaskan Malamute polyneuropathy (a breed-linked nerve problem with axonal necrosis and muscle atrophy). There is no printed effective treatment. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-phox`

{{patient.name}} was evaluated for primary hyperoxaluria (l-glyceric aciduria; a rare inherited problem that can show a plantigrade stance and oxalate in the urine). There is no printed treatment. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-lhsn`

{{patient.name}} was evaluated for longhaired Dachshund sensory neuropathy (a breed-linked sensory nerve problem that can show pelvic limb ataxia and self-mutilation). There is no printed treatment. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse ataxia or self-trauma, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-bcsn`

{{patient.name}} was evaluated for Border Collie sensory neuropathy (a breed-linked sensory nerve problem with lack of proprioception that progresses relentlessly). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse ataxia, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-psn`

{{patient.name}} was evaluated for Pointer sensory neuropathy (a breed-linked sensory nerve problem that can show digit self-mutilation and absent pelvic-limb pain). There is no printed treatment. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse self-trauma, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-bengpn`

{{patient.name}} was evaluated for Bengal polyneuropathy (a chronic relapsing nerve problem from demyelination). Recovery can occur, but relapses are possible. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-cpd`

{{patient.name}} was evaluated for calcium phosphate deposition (a Great Dane puppy problem that can displace C7 and compress the spinal cord). This is not wobbler. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-lppn`

{{patient.name}} was evaluated for LPPN3 (a CNTNAP1 laryngeal-paralysis polyneuropathy reported in young Great Danes). This is not calcium-phosphate C7 disease. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-pilose`

{{patient.name}} was evaluated for experimental pilocarpine (a rodent temporal lobe model, not a night diagnostic drop). This is not 169 dilute pilocarpine and not 116 cluster protocol. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-cmm1`

{{patient.name}} was evaluated for CMM1 (an EFNB3 frameshift congenital mirror-movement gait in Weimaraners). This is not NKX2-8 spinal dysraphism. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-fam8a1`

{{patient.name}} was evaluated for FAM8A1 (an RBD-with-retention frameshift encephalopathy in Russian Blue cats). This is not Toller DEEN and not Key-Gaskell. Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-rab24`

{{patient.name}} was evaluated for RAB24 (a missense cerebellar ataxia, not Bullmastiff MFE blindness). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-ralgapa1`

{{patient.name}} was evaluated for RALGAPA1 (a Belgian Shepherd deletion ataxia, not RAB24 missense). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-sdca2`

{{patient.name}} was evaluated for SDCA2 (an ATP1B2 SINE insertion in Malinois, not RALGAPA1). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-selenop`

{{patient.name}} was evaluated for SELENOP (CACA from a whole-gene deletion, not SDCA2). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-kcnip4`

{{patient.name}} was evaluated for KCNIP4 (a Buhund missense ataxia, not SELENOP CACA). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-pnpla8`

{{patient.name}} was evaluated for PNPLA8 (an Aussie frameshift ataxia, not KCNIP4). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-itpr1`

{{patient.name}} was evaluated for ITPR1 (Spinone SCAIS from an intron-35 GAA expansion, not PNPLA8). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-sptbn2`

{{patient.name}} was evaluated for SPTBN2 (Beagle NCCD from an 8-bp deletion, not ITPR1 SCAIS). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-sel1l`

{{patient.name}} was evaluated for SEL1L (Finnish Hound missense ataxia, not SPTBN2 NCCD). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-atg4d`

{{patient.name}} was evaluated for ATG4D (Lagotto vacuolar storage ataxia, not SEL1L). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-snx14`

{{patient.name}} was evaluated for SNX14 (Vizsla CCD from an exon-26 splice donor, not ATG4D). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-scn8a`

{{patient.name}} was evaluated for SCN8A (Dachsbracke missense ataxia, not SNX14 CCD). Comfort and safety are the plan.

Give only the medicines we sent, as labeled. Do not start a steroid from the cabinet.

Return now for worse weakness, or if you cannot keep them comfortable. {{location.phonenumber}}

### `dc-hypothyroid`

{{patient.name}} was evaluated for hypothyroidism (low thyroid hormone). A single low T4 on a sick day is not the diagnosis. We still need the rest of the thyroid tests before calling this a lifelong problem.

Give only the medicines we sent, as labeled. Do not start a thyroid pill from the cabinet. Do not add leftover steroids.

Return now for collapse, not eating, or if the skin or energy is getting worse instead of better. {{location.phonenumber}}

### `dc-tt4levo`

{{patient.name}} was started on thyroid hormone after a slightly low total T4. That number alone is not a confirmed diagnosis. We still need a free T4 (or TSH) before calling this a lifelong problem, and a panel drawn while on the pill is monitoring, not a new diagnosis.

Give only the medicines we sent, as labeled. Do not increase the thyroid pill because of weight. Do not start a leftover thyroid pill from the cabinet.

Return now for restlessness, panting, vomiting, or if eating or drinking changes. {{location.phonenumber}}

### `dc-hac`

{{patient.name}} was evaluated for Cushing syndrome (too much cortisol). A high ALP or a stressed hospital urine cortisol is not the diagnosis. We still need the right adrenal tests, done when {{patient.Pronoun}} is not sick from something else.

Give only the medicines we sent, as labeled. Do not start a steroid or a Cushing pill from the cabinet.

Return now for collapse, not eating, vomiting, or if drinking and urinating are getting worse. {{location.phonenumber}}

### `dc-hyperthyroid`

{{patient.name}} was evaluated for hyperthyroidism (too much thyroid hormone). A single high T4 on a wellness panel is not the whole diagnosis. We still need signs, a recheck if needed, and a kidney and blood-pressure check before calling this lifelong.

Give only the medicines we sent, as labeled. Do not start a thyroid pill from the cabinet. The methimazole, if prescribed, is not a cure.

Return now for not eating, vomiting, facial itch, collapse, or if drinking and urinating change after treatment. {{location.phonenumber}}

### `dc-felv`

{{patient.name}} was tested for feline leukemia virus and/or feline immunodeficiency virus. One in-house SNAP is not the whole diagnosis. A positive test, especially in a kitten or a well cat, still needs confirmation.

Give only the medicines we sent, as labeled. Do not start leftover steroids or immune drugs from the cabinet. Keep {{patient.Pronoun}} indoors until we know the true status.

Return now for not eating, fever, pale gums, or if another cat in the house is newly sick. {{location.phonenumber}}

### `dc-vax`

{{patient.name}} is due for vaccines based on what every dog or cat needs (core) plus what THIS patient needs from lifestyle (non-core). The milliliter on the bottle is not a homemade recipe.

Give only the vaccines we discussed, as labeled. A little soreness at the site can happen. Facial swelling, hives, vomiting, or collapse after a vaccine is an emergency — come now.

Return now for collapse, facial swelling, or trouble breathing after a vaccine. {{location.phonenumber}}

### `dc-itp`

{{patient.name}} has a problem with platelets, the cells that help blood clot. A low number on the machine is not the whole diagnosis. Some breeds, including Cavalier King Charles Spaniels, can have large platelets and a low count without bleeding.

Give only the medicines we sent, as labeled. Do not start leftover steroids or chemotherapy from the cabinet. Keep {{patient.Pronoun}} quiet. No rough play and no extra pain pills from home.

Return now for new bruises, nosebleed, black stool, pale gums, collapse, or if the spots on the gums or skin are spreading. {{location.phonenumber}}

### `dc-diabetes`

{{patient.name}} has diabetes mellitus. One high blood sugar in a stressed cat is not the whole diagnosis. We confirm with sugar in the urine plus a glucose that stays high, or a fructosamine.

Give only the insulin and diet we sent, as labeled. Do not change the dose from memory or from leftover bottles. Keep food on a schedule. Watch for weakness, shaking, or seizures after insulin — that is an emergency.

Return now for not eating, vomiting, collapse, or if {{patient.Pronoun}} is drinking and urinating much more than yesterday. {{location.phonenumber}}

### `dc-lymphoma`

{{patient.name}} has a problem with lymphocytes, the white cells of the immune system. Enlarged lymph nodes are not the whole diagnosis. A needle sample can be enough when the cells all look the same; mixed or small cells still need more tissue.

Give only the medicines we sent, as labeled. Do not start leftover prednisone from the cabinet before the diagnosis is locked. Chemotherapy numbers are not a homemade recipe.

Return now for not eating, vomiting, trouble breathing, collapse, or if the nodes are growing fast. {{location.phonenumber}}

### `dc-mct`

{{patient.name}} has a mast cell tumor, a lump made of allergy cells. A needle sample can name it tonight. The grade, which tells us how it is likely to behave, comes from the tissue under the microscope, not from the smear.

Give only the medicines we sent, as labeled. Do not squeeze or poke the lump. Do not start leftover pain pills from the cabinet. Black stool, vomiting, or collapse can mean a stomach ulcer — come now.

Return now for vomiting, black stool, rapid growth of the lump, or collapse. {{location.phonenumber}}

### `dc-agasaca`

{{patient.name}} has a tumor of the anal sac, not just a gland that needed expressing. High blood calcium can come from this tumor. Scooting alone is not this diagnosis.

Give only the medicines we sent, as labeled. Do not start leftover steroids from the cabinet. Plenty of water. We still need staging pictures and a calcium recheck as discussed.

Return now for not drinking, vomiting, straining without stool, collapse, or if drinking and urinating much more than yesterday. {{location.phonenumber}}

### `dc-melanoma`

{{patient.name}} has a tumor in the mouth. Dark color does not prove it, and a pink mass can still be melanoma. Tartar is not this diagnosis. We still need a biopsy, a needle of the lymph nodes even if they feel normal, and chest pictures before any big surgery.

Give only the medicines we sent, as labeled. Soft food if chewing hurts. Do not start leftover chemotherapy or vaccine products from another pet.

Return now for not eating, bleeding from the mouth, trouble breathing, or collapse. {{location.phonenumber}}

### `dc-oralscc`

{{patient.name}} has a tumor in the mouth, not just a loose tooth. Cats get this more than melanoma in the mouth. The jaw bone is often already involved. Pulling the tooth does not treat the tumor.

Give only the medicines we sent, as labeled. Soft food. Do not start leftover pain pills from the cabinet. We still need jaw pictures and a biopsy as discussed.

Return now for not eating, bleeding from the mouth, a swelling of the face, or collapse. {{location.phonenumber}}

### `dc-hsa`

{{patient.name}} has a blood-vessel tumor. This is not a wait-and-see belly bleed and not lung spots alone. A ruptured spleen or a heart-base bleed can drop the blood pressure fast. Pulling the spleen tonight is a bleed conversation, not a cure promise.

Give only the medicines we sent, as labeled. Quiet rest. Do not start leftover vitamin K from the cabinet unless we said rodenticide.

Return now for collapse, pale gums, a swelling belly, trouble breathing, or not eating. {{location.phonenumber}}

### `dc-mamca`

{{patient.name}} has a mammary gland tumor, not a cyst to watch at home and not lung spots alone. A needle sample may not tell benign from malignant. We still need histology and chest pictures before surgery talk.

Give only the medicines we sent, as labeled. Do not squeeze or lance the gland. This is not mastitis unless we said so.

Return now for a hot painful gland, ulceration, trouble breathing, or not eating. {{location.phonenumber}}

### `dc-ibd`

{{patient.name}} has a chronic gut problem. This is not a steroid-first diarrhea. In cats we have to tell inflammatory bowel disease from a gut lymphoma. Diet and deworming come first if they are stable. A stomach biopsy is not enough; the ileum matters.

Give only the medicines and the food we sent, as labeled. No extra leftover steroids from the cabinet.

Return now for not eating, repeated vomiting, black stool, or collapse. {{location.phonenumber}}

### `dc-ckd`

{{patient.name}} has chronic kidney disease. This is not a fluids-only night. Staging waits until they are stable and hydrated. We still need blood pressure and a urine protein check, and we look for a blockage or a urine infection that can make this worse.

Give only the medicines and the food we sent, as labeled. No leftover pain pills or leftover DexSP from the cabinet.

Return now for not eating, repeated vomiting, no urine, or collapse. {{location.phonenumber}}

### `dc-hyperca`

{{patient.name}} has a high blood calcium. That is a separate problem from a bladder infection if both are present. The infection does not explain the calcium.

Give only the medicines we sent, as labeled. Finish the antibiotic if one was started. We still need the calcium work-up (recheck blood, imaging for stones or a mass) as discussed.

Return now for straining without urine, vomiting, not eating, more drinking, or collapse. {{location.phonenumber}}

### `dc-uti`

{{patient.name}} has a confirmed bladder infection. This is not “just stress peeing” until a veterinarian says the infection is gone.

Give only the antibiotic and pain medicine we sent, as labeled. This is usually a short course, not leftover antibiotics from the cabinet. No extra pain pills.

If calcium was also high, that is a second problem — imaging and a recheck as discussed. Return now for straining without urine, fever, vomiting, or not eating. {{location.phonenumber}}

### `dc-mastitis`

{{patient.name}} was treated for an infected mammary gland and/or a postpartum uterine infection. This can make the mother and the babies sick.

Give only the antibiotic and pain medicine we sent, as labeled. Warm compresses on the sore gland as shown. Do not add leftover steroids or leftover pain pills.

The babies may need milk replacer. Weigh them daily. Return now if the gland turns dark or opens, the mother will not eat, she has a foul discharge, she collapses, or a baby stops nursing. {{location.phonenumber}}

### `dc-dystocia`

{{patient.name}} was treated for a difficult birth (dystocia). Some puppies or kittens cannot be born with medicine alone.

[If C-section:] Incision care as discussed. The mother and the babies need warmth, food, and a quiet room. Return for straining without producing a baby, green or foul discharge, collapse, or if the mother will not nurse and the babies are fading.

[If declined:] Surgery was recommended. Going home without delivering the remaining babies is life-threatening for the mother and the unborn. You may return at any time. Do not give oxytocin at home.

{{location.phonenumber}}

### `dc-uo`

{{patient.name}} was treated for a urinary blockage / urinary emergency.

{{patient.Pronoun}} must pass urine. If {{patient.pronoun}} strains without producing urine, cries in the box, or the belly becomes hard, this is an emergency — return immediately. {{location.phonenumber}}

No pain medicines other than what we sent. No meloxicam or other NSAID unless a veterinarian has checked kidney values and told you to give it.

[If declined unblock:] We recommended emergency unblocking and hospitalization. You have chosen to go home against that recommendation. {{patient.name}} is at risk of bladder rupture, high potassium, kidney injury, and death. You may return at any time.

### `dc-aki`

{{patient.name}} has a kidney / ureter emergency. Creatinine and urine output need follow-up.

What this means: one or both kidneys are not clearing waste normally. If imaging or exam suggested a blocked or fluid-filled kidney, the options we discussed were referral for decompression, continued hospital care, or humane euthanasia. Watching a tight or painful kidney problem at home is not a treatment.

No NSAID. No steroid “just in case.” Give only the medicines we sent, as labeled.

Return now for no urine, collapse, repeated vomiting, or worsening pain. {{location.phonenumber}}
Recheck labs: [when / where].

### `dc-addison`

{{patient.name}} was treated for a suspected or confirmed Addisonian crisis (adrenal hormone deficiency). This can look like a stomach upset or kidney failure. It is not those things.

{{patient.Pronoun}} needs the hormone replacement we prescribed, as labeled, and a recheck of electrolytes as scheduled. Stress (boarding, illness) may require a steroid adjustment — call before you change anything.

Return now for collapse, trembling, black stool, or refusal to eat. {{location.phonenumber}}

### `dc-dka`

{{patient.name}} has diabetic ketoacidosis or a related diabetic emergency. This is hospital-level disease.

[If going home against advice:] We recommended continued IV fluids and insulin in hospital until ketones and electrolytes are safer. Going home tonight carries a high risk of worsening acidosis, low potassium, and death. You may return at any time.

If discharged after stabilization: give insulin and food exactly as written. Do not change the insulin dose yourself. Check [glucose / ketones] as instructed. Return for vomiting, not eating, collapse, or heavy breathing. {{location.phonenumber}}

### `dc-toxin`

{{patient.name}} was evaluated for possible toxin exposure: [product].

At home: prevent re-exposure. Bring the package if you find it. Give only medicines we sent.
This is the toxin clock for THIS patient. A housemate with abdominal pain gets a separate GI discharge — do not paste bland-diet, sucralfate, or 12-hour NPO lines here, and do not paste leftover dentistry or heart text.
Do not write “below the toxic threshold” unless APCC/Plumb named a number for THIS product and THIS weight.
Do not withhold food for 12 hours. If vomiting continues, call.
If allium (onion/garlic): watch for pale gums, weakness, red-brown urine, or yellow gums over several days. Recheck PCV/smear as scheduled — tonight’s normal PCV does not close the clock.

Return now for seizures, tremors, trouble breathing, collapse, repeated vomiting, or no urine. {{location.phonenumber}}
ASPCA Animal Poison Control (you may call): 888-426-4435 (fee may apply).

### `dc-lily`

{{patient.name}} was exposed to a true lily (or pollen / vase water). In cats this is a kidney emergency, even if {{patient.pronoun}} looks brighter tonight.

Watch urine output. Recheck kidney values as scheduled — do not skip because {{patient.pronoun}} is eating. Return immediately if {{patient.pronoun}} stops urinating, vomits repeatedly, or becomes lethargic. {{location.phonenumber}}

### `dc-resp`

{{patient.name}} was treated for trouble breathing. This can be the airway, the lung, fluid or air around the lung, or the heart — they are not the same disease and they do not get the same home medicines.

Give only the medicines we sent, as labeled. Do not add human inhalers, leftover Lasix, or leftover steroids.

Keep {{patient.objectPronoun}} quiet and away from smoke, perfume, powder litter dust, and aerosols.

Return now for open-mouth breathing, blue or pale gums, crouching and not moving, collapse, or if you cannot hear {{patient.pronoun}} breathe comfortably. {{location.phonenumber}}

### `dc-gdv`

{{patient.name}} has (or we could not rule out) gastric dilatation-volvulus — a twisted stomach. This is a surgical emergency.

[If surgery done:] Incision care as discussed. No running / jumping until the recheck. The gastropexy lowers the chance the stomach twists again; it does not make bloating impossible. Return for retching, bloated belly, pale gums, collapse, or fainting. Arrhythmias can show up the next day.

[If declined:] Without surgery this condition is usually fatal. You have declined surgery after that discussion. You may return at any time. {{location.phonenumber}}

### `dc-sepsis`

{{patient.name}} was treated for a suspected serious infection with whole-body effects (sepsis). This is hospital-level disease.

[If remaining in hospital / referred:] We are looking for the source of infection and starting antimicrobials. Surgery may be needed to remove that source.

[If declined:] Antibiotics at home are not a substitute for finding and treating the source. {{patient.Pronoun}} can worsen suddenly (collapse, organ failure). You may return at any time.

Return now for collapse, trouble breathing, pale gums, no urine, repeated vomiting, or a swollen belly. {{location.phonenumber}}

### `dc-pyo`

{{patient.name}} was evaluated for a possible infected uterus (pyometra). The recommended treatment is surgery after stabilization.

[If declined:] Antibiotics alone are not a reliable cure for pyometra. {{patient.Pronoun}} can worsen suddenly (rupture, sepsis). Return for collapse, vomiting, or a swollen belly. {{location.phonenumber}}

### `dc-fate`

{{patient.name}} has a blood clot blocking blood flow to the legs (arterial thromboembolism). This is very painful. We treated pain and discussed the heart.

Home: pain medicine as labeled only. Watch for breathing trouble (heart failure) and for the legs becoming cold or more painful again. We do not promise that clot-dissolving drugs will restore the legs.

Return now for open-mouth breathing, collapse, or unbearable pain. {{location.phonenumber}}

### `dc-anax`

{{patient.name}} was treated for an allergic / anaphylactic reaction (vaccine, insect sting, drug, or unknown trigger).

Give only the medicines we sent, as labeled. Do not add human allergy pills or leftover steroids.

Return to {{location.name}} ({{location.phonenumber}}) or the nearest emergency clinic **now** if {{patient.name}} has trouble breathing, pale or blue gums, collapse, repeated vomiting or diarrhea, a swollen face that is worsening, or you cannot wake {{patient.objectPronoun}}. A second wave of signs can show up after {{patient.pronoun}} looks better.

Prevent re-exposure: [vaccine brand / insect / drug]. Recheck: [when / where].

### `dc-imha`

{{patient.name}} was treated for immune-mediated / hemolytic anemia — the body was destroying red blood cells.

This is hospital-level disease. Give only the medicines we sent, as labeled. Do not add human steroids or leftover antibiotics.

Return now for pale or yellow gums, collapse, trouble breathing, red-brown urine, or if {{patient.pronoun}} will not eat. Recheck blood counts as scheduled — do not skip because {{patient.pronoun}} looks brighter. {{location.phonenumber}}

### `dc-tbi`

{{patient.name}} was treated for head trauma. Keep {{patient.objectPronoun}} quiet, indoors, with the collar loose (no tight pressure on the neck).

Return now for worsening dullness, a seizure, unequal pupils, vomiting that you cannot stop, trouble breathing, or collapse. Do not give human steroids or leftover pain medicine. Recheck as scheduled. {{location.phonenumber}}

### `dc-heat`

{{patient.name}} was treated for heatstroke. Keep {{patient.objectPronoun}} cool, indoors, with water available. No hot cars, no midday walks.

Vomiting, bloody stool, stumbling, or yellow gums can show up later — return if any of these appear. {{location.phonenumber}}

### `dc-sz`

{{patient.name}} had a seizure / cluster.

Keep {{patient.objectPronoun}} safe: lights low, no stairs, no swimming. Do not put your hands in {{patient.possPronoun}} mouth. Time the event. If a seizure lasts more than 3 minutes, or {{patient.pronoun}} has more than [number] in 24 hours, return immediately. {{location.phonenumber}}

Give seizure medicine as labeled only.

### `dc-ama`

Against medical advice — {{patient.name}}

I have explained the recommended diagnostics / hospitalization / surgery and the risks of leaving, including worsening, organ failure, and death. The client has chosen to leave {{location.name}} with {{patient.name}} against that recommendation. They may return at any time. {{location.phonenumber}}

Client: {{client.name}}    Clinician: {{usern.name}}    {{date}}

### `dc-euth`

{{patient.name}} was humanely euthanized at {{location.name}} on {{date}} after discussion of [quality of life / disease]. Aftercare: [private cremation / communal / take home] as elected. No owner identifiers beyond the client already on this record.

We are sorry for your loss. {{location.phonenumber}}

### `dc-rdvm`

Please have {{patient.possPronoun}} regular veterinarian ({{rdvms}}) review this visit. Recheck on [date] or sooner if {{patient.name}} is not improving. Records can be sent from {{location.name}} at {{location.phonenumber}}.

---

## Notes for the attending

- I will not log into Vetspire. If a hospital admin must approve macros, send them this file.
- Do not put owner phones, chart IDs, or case nicknames into a shared macro.
- If a number is required, it goes on the product label / order, not inside these phrases.
- Two cats, one bag: two macros. `dc-gi` is not a household stamp.
- Exotic oral beta-lactam and horse/cow one-liners stay out of the night card; use `resident_brief.py` if they appear.
