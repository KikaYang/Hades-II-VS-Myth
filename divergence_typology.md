# Divergence Typology: Hades II and Its Mythological Sources

Comparative analysis of the project's relations dataset (791 relations, tagged by game/myth context), cross-referenced against the Hades Fandom Wiki and classical sources. Eight recurring patterns emerge in how Supergiant's adaptation departs from — or occasionally just chooses between — the mythological tradition, plus a ninth, an open case found while doing Linked Data alignment. A control group of characters whose game portrayal stayed close to the sources closes out the main typology, since the absence of change is as informative as its presence.

---

## 1. Blood Replacement

The game keeps a kinship role (father, mother) intact but assigns it to a different figure than the classical sources do.

| Character | Myth parent | Game parent | Notes |
|---|---|---|---|
| Zagreus | Zeus (Orphic tradition) | Hades | The game's "Hymn to Zagreus" track directly references the Orphic rebirth myth it's rewriting |
| Melinoë | Zeus, disguised as Hades (an obscure myth tradition) | Hades directly, disguise removed | Same underlying myth-figure, one narrative device stripped out |
| Persephone | Zeus (Homeric Hymn version) | An unnamed mortal farmer | Wiki confirms explicit quarter-mortal status; this relation was initially missing from the game-context data and has since been added (`Persephone daughter_of Mortal_Farmer`) |
| Demeter, Hestia, Hera | Cronus & Rhea | Hyperion & Theia (Titans) | Confirmed independently across all three characters' wiki pages — a deliberate rewrite of a full generation, not isolated tweaks |

This is the largest and most systematic category in the dataset. It reads less like scattered character tweaks and more like a coordinated redesign of two branches of the family tree, keeping the four protagonists' household emotionally tight while pushing Demeter, Hestia, and Hera onto a separate lineage entirely.

---

## 2. Genealogical Compression

Two generations in the myth collapse into one in the game.

| Case | Myth structure | Game structure |
|---|---|---|
| Chaos → Titans | Chaos begets Gaia/Tartarus/Erebus/Nyx; Gaia and Uranus then beget the Titans (two generations) | Chaos is directly "parent of the Titans" (one generation) |

Distinct from blood replacement — no one's parent was swapped here, a whole generation was deleted for narrative economy.

---

## 3. Rank and Seniority Reversal

The relative status or birth order between related figures is inverted, while the family itself stays the same.

| Case | Myth status | Game status |
|---|---|---|
| Moros and the Fates | Some traditions place Moros as elder to, or leading, the Fates | The Fates raise him; he's their subordinate |
| Hypnos and Thanatos | Hesiod lists them among Nyx's earliest children | They're among her youngest in-game, having never even met Chaos |

Subtler than a parentage swap — the identity of the family unit doesn't change, only who has authority within it.

---

## 4. Relationship-Type Change

Same two parties, but the nature of the bond is upgraded, downgraded, or invented outright.

| Pair | Myth relationship | Game relationship |
|---|---|---|
| Nyx and Erebus | Siblings and consorts (parents of Aether and Hemera) | Siblings only — de-sexualized |
| Hermes and Charon | Professional psychopomp colleagues (per Lucian) | "Best Friends," with romantic subtext the wiki itself flags as fan-favored but non-canonical |
| Artemis and Nemesis | No documented relationship | Confirmed in-game as "Former Lover" |

A useful category if the analysis wants a section on how the adaptation reshapes intimacy rather than just kinship.

---

## 5. Narrative Softening

A dark or violent episode from the myth is minimized, omitted, or reframed sympathetically.

| Character | Myth episode | Game treatment |
|---|---|---|
| Medea | Kills her and Jason's children in an act of revenge | Unreferenced; portrayed as an intense but sympathetic ally |
| Callisto | Assaulted by Zeus, then transformed into a bear as punishment | Reduced to "Hunting Partner" |
| Polyphemus | Violent man-eater in the Odyssey, blinded in retaliation | Kept largely intact, but reframed with a sympathetic beat (Hestia's guilt over the blinding) |

Three different degrees of softening are already represented here — omission, replacement, and partial reframing — which makes this a reasonable candidate for its own subsection if the paper touches on adaptation for a broader audience.

---

## 6. Entity Conflation

Two distinct mythological figures merged into a single game character.

| Game character | Myth figures merged |
|---|---|
| Chronos | Cronus (Titan, father of the Olympians) and Chronos (Orphic personification of time) — the wiki itself describes this as "an amalgamation of two deities" |

Structurally unique among these categories: everything else preserves a one-to-one mapping between a game entity and a myth entity. This is the one genuine many-to-one case, and it's a real modeling problem for the ontology, not just a narrative one.

---

## 7. Agency Transfer

The event stays the same; the actor responsible for it changes.

| Event | Myth agent | Game agent |
|---|---|---|
| Persephone's abduction | Hades | Zeus, who stages it and delivers her as a "gift" |
| Polyphemus's false paternity | N/A (genuine myth paternity, Poseidon) | Poseidon pranks him into believing it rather than it being true |
| Theseus's paternity | Contested even within myth (Poseidon or Aegeus) | Downgraded in-game to "a rumor started by Zeus" |

---

## 8. Mythological Plurality

The subtlest category, and arguably the most interesting methodologically: here the "divergence" isn't Supergiant rewriting a single settled myth, but the classical tradition already disagreeing with itself, with the game simply adopting one version without acknowledging the other.

| Case | Competing traditions | Game's choice |
|---|---|---|
| Nyx's parentage | Hesiod: Chaos begets Nyx directly, alongside Gaia, Tartarus, and Erebus. Orphic cosmogony: Chronos (the personification, not Cronus) fathers Nyx along with Aether, Erebus, and Hemera | Hesiodic version only |
| Aphrodite's origin | Hesiod: born from Uranus's severed genitals, cast into the sea. Homer: daughter of Zeus and Dione | Neither stated outright, but dialogue implying she predates the Olympians leans Hesiodic |

This distinction matters for the analysis: not every mismatch between the game and "the myth" is Supergiant's invention — some of it is the game picking a side in a disagreement that predates it by two and a half thousand years. The DIFFERENCE column in the characters sheet should ideally separate these two cases, since they carry different implications for an adaptation-studies argument.

One case that came up during the automated check has since been resolved: **Telegonus**, whose mother Circe appears in myth but was initially absent from a `father_of` relation duplicated across both game and myth context, sourced from background trivia on Odysseus's wiki page describing the classical Telegony myth rather than any game-original beat. The redundant game-context triple has been removed; Telegonus now appears only in the myth-context data, where he belongs.

---

## Control group: characters the adaptation left largely intact

| Character | What stayed faithful |
|---|---|
| Nyx | Her primordial genealogy (Chaos → Gaia/Tartarus/Erebus/Nyx as siblings) matches Hesiod closely |
| Achilles | Trojan War background, the fatal heel, and the relationship with Patroclus all preserved |
| Hermes | Parentage (Zeus and Maia) unchanged |
| Artemis | Grandparents on Leto's side (the Titans Coeus and Phoebe) correctly preserved |
| Athena | Born from Zeus's head with Metis as the swallowed mother — the game keeps the full myth rather than simplifying it |

Not everything was rewritten, and this comparison baseline matters as much as the divergences themselves for any argument about how much and what kind of adaptation occurred.

---

## Verifying the parentage-related cases against the data directly

The dataset was converted into an OWL ontology (Protégé, HermiT reasoner), with each triple additionally represented as a small reified record (subject, object, relation name, category, context) so that game-context and myth-context parentage claims can be pulled and compared for every character directly, rather than re-reading the wiki case by case.

```sparql
PREFIX ont: <http://hades2-ontology.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?child
  (GROUP_CONCAT(DISTINCT ?gameParent; separator=",") AS ?gameParents)
  (GROUP_CONCAT(DISTINCT ?mythParent; separator=",") AS ?mythParents)
WHERE {
  ?r1 ont:hasObject ?child ;
      ont:hasCategory "family"^^xsd:string ;
      ont:hasContext "game"^^xsd:string ;
      ont:hasSubject ?gameParent ;
      ont:hasRelationName ?rel1 .
  FILTER(?rel1 = "father_of"^^xsd:string || ?rel1 = "mother_of"^^xsd:string || ?rel1 = "parent_of"^^xsd:string)

  ?r2 ont:hasObject ?child ;
      ont:hasCategory "family"^^xsd:string ;
      ont:hasContext "myth"^^xsd:string ;
      ont:hasSubject ?mythParent ;
      ont:hasRelationName ?rel2 .
  FILTER(?rel2 = "father_of"^^xsd:string || ?rel2 = "mother_of"^^xsd:string || ?rel2 = "parent_of"^^xsd:string)
}
GROUP BY ?child
```

Rows where the two parent-sets differ are candidate divergences. Run against the full dataset, this surfaced the parentage cases already catalogued above — the Chronos/Cronus split, Persephone, and the Nyx case in section 8 — plus the Telegonus boundary case, and in the process caught one genuine gap in the data (Persephone's game-context father was simply absent until this check, not just differently recorded).

The method has a real limitation worth stating plainly: it only catches divergences where both a game-context and a myth-context claim exist for the same relation type. Where the game is simply silent on a mythological detail rather than actively rewriting it, the query won't flag anything — silence and contradiction look the same to a triple store. The typology above still depends on someone having actually read the source material.

The same reification pattern extends naturally to sibling, spousal, or mentorship relations, and could be run again as the dataset grows to check whether manual reading missed further cases.

---

## A ninth pattern: unconfirmed continuity

Aligning the dataset against Wikidata surfaced one more case, different from the eight above: **unconfirmed continuity**. Dusa, the gorgon who serves as Chief Custodian of the House of Hades, is a gorgon born from Medusa's blood according to the game's own codex. Several details hint that she may be more than that: she was killed by decapitation, she talks about gorgons being made "from your own blood", she says a past version of her feels like a different person, and she assumed everyone could petrify with a look. Taken together they suggest she may be a continuation of Medusa's soul or memory in a new form.

And yet the game stops short of confirming it. An in-game background check on Dusa states plainly that it "could not verify any connection" to the surface gorgon sisters. The identity is raised through accumulated detail and then deliberately left unconfirmed, not asserted and not denied. Unlike the entity-conflation case (Chronos, Type 6), where two myth figures are merged into one identity, nothing here is merged. The ontology models it with a property called `possibleContinuationOf` rather than `owl:sameAs`: strong enough to register that the game is doing more than a costume reference, but short of claiming an identity the text itself won't confirm.

---

## Where this leaves the project

The class hierarchy and property hierarchy are built and implemented in OWL, with inverse and symmetric properties formally declared, and the automated query above is validated against the manually-derived typology rather than standing apart from it. Wikidata alignment is now done for all 49 characters in the dataset — 46 with a direct `owl:sameAs` link, Melinoë with two (the classical myth figure and Wikidata's separate item for the Hades II protagonist), Dusa with a `possibleContinuationOf` link to Medusa (not `owl:sameAs`, for the reason given above), and the game's Chronos left unlinked directly since it maps to two separate myth figures already covered under the Type 6 entity-conflation case. Two things remain open: extending the automated divergence check beyond parentage to see if further cases turn up, and writing a short methods note on the wiki's own inconsistencies as a data source. The pages I relied on for Athena, Ares, and Dionysus all stated at the time I read them that the characters weren't in the game — all three are, and have been for a while (Athena and Dionysus since early in Hades II's development, Ares since a mid-2025 content update), so those pages were simply out of date, not describing some unsettled or early-access-specific state. That, together with the Demeter/Hestia/Hera family-tree template lag and the Telegonus mislabeling, belongs in the same methods paragraph as a genuine, citable limitation of relying on a fan wiki rather than as isolated footnotes. Provenance data properties (which wiki page each triple came from) have a basic version in place — every character now carries a `hasSourceURL` pointing to its Fandom wiki page — but per-triple sourcing (which specific relation came from which page section) hasn't been done.
