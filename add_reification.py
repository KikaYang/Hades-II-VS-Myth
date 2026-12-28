"""
Excel -> OWL ontology converter for the Hades II vs. Greek Mythology project.

Reads the 'characters' and 'relations' sheets from Hades2.xlsx, and produces:
  - hades2_ontology_fixed.trig      (source ontology, game/myth as separate named graphs)
  - hades2_ontology_fixed.ttl       (same content, flattened into one graph)
  - hades2_ontology_materialized.ttl (reasoner-expanded, for querying without a live reasoner)

Run with: python3 add_reification.py
Requires: rdflib, owlrl, openpyxl  (pip install rdflib owlrl openpyxl --break-system-packages)
"""

import re
import openpyxl
from rdflib import Dataset, Namespace, URIRef, Literal, RDF, RDFS, OWL, XSD, Graph
import owlrl

ONT = Namespace("http://hades2-ontology.org/ontology#")
ENT = Namespace("http://hades2-ontology.org/entity/")
GAME_GRAPH = URIRef("http://hades2-ontology.org/graph/game")
MYTH_GRAPH = URIRef("http://hades2-ontology.org/graph/myth")


def slug(name):
    """Turn a display name like 'The Fates' or 'Melinoë' into a safe URI local name."""
    s = name.strip().replace("ë", "e").replace("Ë", "E")
    s = re.sub(r"[^\w]+", "_", s, flags=re.UNICODE)
    return re.sub(r"_+", "_", s).strip("_")


def ent_uri(name):
    return ENT[slug(name)]


def ont_uri(local):
    return ONT[local]


ds = Dataset()
ds.bind("ont", ONT)
ds.bind("ent", ENT)
ds.bind("owl", OWL)

# ---------------------------------------------------------------------------
# 1. CLASS HIERARCHY
# ---------------------------------------------------------------------------
classes = {
    "Entity": None, "Character": "Entity", "Deity": "Character",
    "PrimordialDeity": "Deity", "Titan": "Deity", "OlympianDeity": "Deity",
    "ChthonicDeity": "Deity", "MinorDeityOrNymph": "Deity",
    "Sorceress": "Character", "Mortal": "Character", "Hero": "Mortal",
    "OrdinaryMortal": "Mortal", "DemigodOrHalfMortal": "Character",
    "Monster": "Character", "Place": "Entity", "Group": "Entity",
    "AbstractConcept": "Entity", "NarrativeEvent": "Entity", "Artifact": "Entity",
    "RelationInstance": None,  # the n-ary reification class, kept separate from Entity
}
for cls, parent in classes.items():
    c = ont_uri(cls)
    ds.add((c, RDF.type, OWL.Class))
    ds.add((c, RDFS.label, Literal(cls)))
    if parent:
        ds.add((c, RDFS.subClassOf, ont_uri(parent)))

# ---------------------------------------------------------------------------
# 2. TOP-LEVEL PROPERTY GROUPS
# ---------------------------------------------------------------------------
top_props = {
    "relatedTo": None, "familyRelation": "relatedTo", "socialRelation": "relatedTo",
    "friendshipRelation": "socialRelation", "romanticRelation": "socialRelation",
    "mentorshipRelation": "relatedTo", "allianceRelation": "relatedTo",
    "conflictRelation": "relatedTo", "functionalRelation": "relatedTo",
    "narrativeRelation": "relatedTo", "symbolicRelation": "narrativeRelation",
    "mythologyRelation": "narrativeRelation",
}
for p, parent in top_props.items():
    prop = ont_uri(p)
    ds.add((prop, RDF.type, OWL.ObjectProperty))
    ds.add((prop, RDFS.label, Literal(p)))
    if parent:
        ds.add((prop, RDFS.subPropertyOf, ont_uri(parent)))

category_to_top = {
    "family": "familyRelation", "social": "socialRelation", "mentorship": "mentorshipRelation",
    "alliance": "allianceRelation", "conflict": "conflictRelation", "functional": "functionalRelation",
    "narrative": "narrativeRelation", "symbolic": "symbolicRelation",
    "mythology": "mythologyRelation", "cosmology": "narrativeRelation",
}

# Gender-neutral "hub" properties. This is the fix for the inverse-property bug:
# father_of/mother_of both point to child_of as their single true inverse;
# son_of/daughter_of are subproperties of child_of, not separately-declared inverses.
generic_hubs = {
    "son_of": ("child_of", "familyRelation"), "daughter_of": ("child_of", "familyRelation"),
    "nephew_of": ("nibling_of", "familyRelation"), "niece_of": ("nibling_of", "familyRelation"),
    "stepson_of": ("stepchild_of", "familyRelation"), "stepdaughter_of": ("stepchild_of", "familyRelation"),
}
hub_inverse_pairs = [
    ("father_of", "child_of"), ("mother_of", "child_of"), ("parent_of", "child_of"),
    ("aunt_of", "nibling_of"), ("stepmother_of", "stepchild_of"),
]
inverse_pairs = [
    ("grandparent_of", "grandchild_of"), ("grandmother_of", "grand_daughter_of"),
    ("husband_of", "wife_of"), ("foster_mother_of", "foster_daughter_of"),
    ("employer_of", "employed_by"), ("gives_boons_to", "receives_boons_from"),
    ("mentor_of", "student_of"), ("admires", "admired_by"), ("fears", "feared_by"),
    ("overthrew", "overthrown_by"), ("imprisons", "imprisoned_by"),
    ("deceived", "deceived_by"), ("cursed", "cursed_by"), ("killed", "killed_by"),
    ("leader_of", "led_by"), ("transformed", "transformed_by"), ("freed", "freed_by"),
    ("created", "created_by"), ("abducted", "abducted_by"),
]
symmetric_props = [
    "sibling_of", "brother_of", "foster_sibling_of", "cousin_of", "consort_of",
    "friend_of", "close_friend_of", "former_friend_of", "romantic_partner_of",
    "lover_of", "former_lover_of", "ally_of", "enemy_of", "rival_of",
    "conflicted_with", "peer_of",
]

# ---------------------------------------------------------------------------
# 3. LOAD DATA FROM EXCEL
# ---------------------------------------------------------------------------
wb = openpyxl.load_workbook("Hades2.xlsx", data_only=True)
rel_rows = [tuple(r) for r in wb["relations"].iter_rows(min_row=2, values_only=True)]
char_rows = [tuple(r) for r in wb["characters"].iter_rows(min_row=2, values_only=True)]
char_type = {r[0]: (r[1] or "") for r in char_rows if r[0]}
all_relations = sorted(set(r[1] for r in rel_rows))
rel_category = {}
for r in rel_rows:
    rel_category.setdefault(r[1], r[3])

# ---------------------------------------------------------------------------
# 4. DECLARE EVERY RELATION PREDICATE FOUND IN THE DATA
# ---------------------------------------------------------------------------
declared_hubs = set(h for h, _ in generic_hubs.values())
for hub in declared_hubs:
    prop = ont_uri(hub)
    ds.add((prop, RDF.type, OWL.ObjectProperty))
    ds.add((prop, RDFS.label, Literal(hub.replace("_", " "))))
    ds.add((prop, RDFS.subPropertyOf, ont_uri("familyRelation")))

for rel in all_relations:
    prop = ont_uri(rel)
    ds.add((prop, RDF.type, OWL.ObjectProperty))
    ds.add((prop, RDFS.label, Literal(rel.replace("_", " "))))
    if rel in generic_hubs:
        hub, _ = generic_hubs[rel]
        ds.add((prop, RDFS.subPropertyOf, ont_uri(hub)))
        continue  # no direct inverseOf on these — inference flows through the hub instead
    cat = rel_category.get(rel, "narrative")
    top = category_to_top.get(cat, "narrativeRelation")
    ds.add((prop, RDFS.subPropertyOf, ont_uri(top)))
    if rel in symmetric_props:
        ds.add((prop, RDF.type, OWL.SymmetricProperty))

for a, b in hub_inverse_pairs + inverse_pairs:
    if a in all_relations or a in declared_hubs:
        ds.add((ont_uri(a), OWL.inverseOf, ont_uri(b)))

# ---------------------------------------------------------------------------
# 5. CLASSIFY EVERY INDIVIDUAL
# ---------------------------------------------------------------------------
# Manual overrides for entities whose TYPE text doesn't classify cleanly,
# or that only ever appear as relation targets (not full characters-sheet rows).
manual_class_overrides = {
    "Hyperion": "Titan", "Theia": "Titan", "Rhea": "Titan", "Gaia": "Titan", "Uranus": "Titan",
    "Iapetus": "Titan", "Atlas": "Titan", "Menoetius": "Titan", "Leto": "Titan",
    "Perses": "Titan", "Asteria": "Titan",
    "Aether": "PrimordialDeity", "Erebus": "PrimordialDeity", "Hemera": "PrimordialDeity",
    "Ananke": "PrimordialDeity",
    "Maia": "MinorDeityOrNymph", "Perse": "MinorDeityOrNymph", "Dione": "MinorDeityOrNymph",
    "Callisto": "MinorDeityOrNymph", "Thetis": "MinorDeityOrNymph", "Semele": "MinorDeityOrNymph",
    "Pasiphae": "MinorDeityOrNymph", "Idyia": "MinorDeityOrNymph",
    "Orpheus": "Hero", "Jason": "Hero", "Theseus": "Hero", "Peleus": "Hero", "Patroclus": "Hero",
    "Daedalus": "OrdinaryMortal", "Telemachus": "OrdinaryMortal", "Telegonus": "OrdinaryMortal",
    "Penelope": "OrdinaryMortal", "Paris": "OrdinaryMortal", "Alcmene": "OrdinaryMortal",
    "Aeetes": "OrdinaryMortal", "Idmon": "OrdinaryMortal", "Skelly": "Mortal", "Medusa": "Monster",
    "Achilles_armor": "Artifact", "Aegis": "Artifact", "Codex": "Artifact", "Fated_List": "Artifact",
    "Nocturnal Arms": "Artifact", "Mount_Olympus_statue": "Artifact", "Jar": "Artifact",
    "Jars": "Artifact", "Trojan_Horse": "Artifact",
    "Gods": "Group", "Trojans": "Group", "Ghosts": "Group", "Shades": "Group", "Odysseus_crew": "Group",
    "Olympus": "Place", "Styx": "Place", "Charybdis": "Place", "Doorways": "Place",
    "Flight": "NarrativeEvent", "Twelve_Labors": "NarrativeEvent",
    "Dusa": "Monster",  # confirmed in-game as a gorgon, not just "inspired by" one
}


def classify_type(type_str):
    t = (type_str or "").lower()
    if "primordial" in t: return "PrimordialDeity"
    if "titan" in t: return "Titan"
    if "olympian" in t: return "OlympianDeity"
    if "chthonic" in t or "underworld" in t: return "ChthonicDeity"
    if "sorceress" in t or "witch" in t: return "Sorceress"
    if "demigod" in t: return "DemigodOrHalfMortal"
    if "hero" in t: return "Hero"
    if "gorgon" in t: return "Monster"
    if "mortal" in t: return "Mortal"
    if "monster" in t or "cyclops" in t: return "Monster"
    if "nymph" in t or "fate" in t or "fury" in t: return "MinorDeityOrNymph"
    if t.strip() == "": return None
    return "Character"


place_names = {"Underworld", "Tartarus", "Mount_Olympus", "City_of_Ephyra",
               "Rift_of_Thessaly", "Crossroads", "Ithaca", "Crete"}
group_names = {"Titans", "Olympians", "Silver Sisters", "Sirens", "The Fates",
               "Crossroads Resistance", "Myrmidons", "Cyclopes"}
event_names = {"Persephone_Hades_union", "Persephone_abduction", "Great_Famine",
               "Endless_Winter", "Chronos_war", "Trojan_War"}

all_entities = set()
for r in rel_rows:
    all_entities.add(r[0])
    all_entities.add(r[2])

for name in sorted(all_entities):
    uri = ent_uri(name)
    ds.add((uri, RDFS.label, Literal(name)))
    if name in manual_class_overrides:
        ds.add((uri, RDF.type, ont_uri(manual_class_overrides[name])))
    elif name in char_type:
        cls = classify_type(char_type[name]) or "Character"
        ds.add((uri, RDF.type, ont_uri(cls)))
    elif name in place_names:
        ds.add((uri, RDF.type, ont_uri("Place")))
    elif name in group_names:
        ds.add((uri, RDF.type, ont_uri("Group")))
    elif name in event_names:
        ds.add((uri, RDF.type, ont_uri("NarrativeEvent")))
    else:
        ds.add((uri, RDF.type, ont_uri("AbstractConcept")))

# ---------------------------------------------------------------------------
# 6. ADD ALL TRIPLES, SPLIT INTO game/myth NAMED GRAPHS
# ---------------------------------------------------------------------------
game_g = ds.graph(GAME_GRAPH)
myth_g = ds.graph(MYTH_GRAPH)
for src, rel, tgt, cat, ctx in rel_rows:
    triple = (ent_uri(src), ont_uri(rel), ent_uri(tgt))
    (game_g if ctx == "game" else myth_g).add(triple)

# ---------------------------------------------------------------------------
# 7. REIFICATION LAYER — lets SPARQL filter by context/category directly
# ---------------------------------------------------------------------------
HAS_SUBJECT = ont_uri("hasSubject")
HAS_OBJECT = ont_uri("hasObject")
HAS_RELNAME = ont_uri("hasRelationName")
HAS_CATEGORY = ont_uri("hasCategory")
HAS_CONTEXT = ont_uri("hasContext")
for p in [HAS_SUBJECT, HAS_OBJECT]:
    ds.add((p, RDF.type, OWL.ObjectProperty))
for p in [HAS_RELNAME, HAS_CATEGORY, HAS_CONTEXT]:
    ds.add((p, RDF.type, OWL.DatatypeProperty))

default_g = ds.default_context
for i, (src, rel, tgt, cat, ctx) in enumerate(rel_rows):
    r = ENT[f"rel_{i}"]
    default_g.add((r, RDF.type, ont_uri("RelationInstance")))
    default_g.add((r, HAS_SUBJECT, ent_uri(src)))
    default_g.add((r, HAS_OBJECT, ent_uri(tgt)))
    default_g.add((r, HAS_RELNAME, Literal(rel)))
    default_g.add((r, HAS_CATEGORY, Literal(cat)))
    default_g.add((r, HAS_CONTEXT, Literal(ctx)))

# ---------------------------------------------------------------------------
# 8. WIKIDATA ALIGNMENT (owl:sameAs)
# ---------------------------------------------------------------------------
WIKIDATA = Namespace("http://www.wikidata.org/entity/")
ds.bind("wd", WIKIDATA)
wikidata_ids = {
    "Zeus": "Q34201", "Hades": "Q41410", "Poseidon": "Q41127", "Demeter": "Q40730",
    "Hera": "Q38012", "Persephone": "Q45967", "Athena": "Q37122", "Apollo": "Q37340",
    "Hephaestus": "Q44384", "Aphrodite": "Q35500", "Ares": "Q40901", "Hermes": "Q41484",
    "Dionysus": "Q41680", "Hestia": "Q41419", "Cronus": "Q44204", "Nyx": "Q131203",
    "Chaos": "Q131090", "Achilles": "Q41746", "Zagreus": "Q140406", "Hecate": "Q131575",
    "Artemis": "Q39503", "Dora": "Q131346", "Eris": "Q140001", "Nemesis": "Q185747",
    "Odysseus": "Q47231", "Selene": "Q131585", "Charon": "Q6612", "Moros": "Q1065802",
    "Icarus": "Q34041", "Circe": "Q187602", "Medea": "Q174278", "Typhon": "Q180237",
    "Prometheus": "Q83160", "Heracles": "Q122248", "Polyphemus": "Q193567", "Scylla": "Q193115",
    "Narcissus": "Q179256", "Echo": "Q207368", "Arachne": "Q190082", "Hypnos": "Q189347",
    "Thanatos": "Q199647", "The Fates": "Q180287", "Cerberus": "Q83496", "Epimetheus": "Q41054",
    "Megaera": "Q371545", "Chronos_personification": "Q272918",
}
# Melinoë gets two links: the classical myth figure, and Wikidata's separate
# item specifically for "protagonist of Hades II" (Q115647491).
melinoe_wikidata_ids = ["Q3178796", "Q115647491"]

default_g_align = ds.default_context
for name, qid in wikidata_ids.items():
    default_g_align.add((ent_uri(name), OWL.sameAs, WIKIDATA[qid]))
for qid in melinoe_wikidata_ids:
    default_g_align.add((ent_uri("Melinoe"), OWL.sameAs, WIKIDATA[qid]))

# ---------------------------------------------------------------------------
# 9. possibleContinuationOf — Dusa's hinted, deliberately unconfirmed link to Medusa
# ---------------------------------------------------------------------------
POSSIBLE_CONTINUATION_OF = ont_uri("possibleContinuationOf")
ds.add((POSSIBLE_CONTINUATION_OF, RDF.type, OWL.ObjectProperty))
ds.add((POSSIBLE_CONTINUATION_OF, RDFS.label, Literal("possible continuation of")))
ds.add((POSSIBLE_CONTINUATION_OF, RDFS.comment, Literal(
    "Hinted by multiple in-game details but explicitly left unconfirmed by the game's own "
    "text. Deliberately weaker than owl:sameAs — asserts a suggested narrative continuity, "
    "not a confirmed identity.")))
ds.add((POSSIBLE_CONTINUATION_OF, RDFS.subPropertyOf, ont_uri("narrativeRelation")))
default_g_align.add((ent_uri("Dusa"), POSSIBLE_CONTINUATION_OF, WIKIDATA["Q160730"]))  # Medusa

# ---------------------------------------------------------------------------
# 10. PROVENANCE DATA PROPERTIES
# ---------------------------------------------------------------------------
HAS_SOURCE_URL = ont_uri("hasSourceURL")
HAS_DESCRIPTION = ont_uri("hasDescription")
for p in [HAS_SOURCE_URL, HAS_DESCRIPTION]:
    ds.add((p, RDF.type, OWL.DatatypeProperty))
ds.add((HAS_SOURCE_URL, RDFS.label, Literal("has source URL")))
ds.add((HAS_DESCRIPTION, RDFS.label, Literal("has description")))

default_g_prov = ds.default_context
for name, type_str in char_type.items():
    if type_str.strip():
        default_g_prov.add((ent_uri(name), HAS_DESCRIPTION, Literal(type_str)))
    wiki_slug = name.replace(" ", "_")
    # xsd:string, not xsd:anyURI — HermiT rejects anyURI literals containing
    # non-ASCII characters (e.g. the "ë" in Melinoë's URL) unless percent-encoded.
    default_g_prov.add((ent_uri(name), HAS_SOURCE_URL,
                         Literal(f"https://hades.fandom.com/wiki/{wiki_slug}", datatype=XSD.string)))

# ---------------------------------------------------------------------------
# 11. SERIALIZE
# ---------------------------------------------------------------------------
ds.serialize(destination="hades2_ontology_fixed.trig", format="trig")

merged = Graph()
merged.bind("ont", ONT)
merged.bind("ent", ENT)
for g in ds.graphs():
    for t in g:
        merged.add(t)
merged.serialize(destination="hades2_ontology_fixed.ttl", format="turtle")
print("Source files rebuilt. Triples in merged fixed.ttl:", len(merged))

# Materialize the reasoner's inferences into a flat file, so the ontology can
# be queried with SPARQL engines that don't run a live reasoner (e.g. Protégé's
# default "SPARQL Query" tab).
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(merged)

# owlrl's sameAs-reflexivity rule can produce triples where a plain string
# literal ends up as a subject or predicate, which isn't legal RDF — filter
# those out before saving, or strict parsers (e.g. Protégé's RDF4J) will
# refuse to load the file.
bad = [(s, p, o) for s, p, o in merged if isinstance(s, Literal) or isinstance(p, Literal)]
for t in bad:
    merged.remove(t)
merged.serialize(destination="hades2_ontology_materialized.ttl", format="turtle")
print("Materialized + cleaned. Final triples:", len(merged), "| removed illegal:", len(bad))
