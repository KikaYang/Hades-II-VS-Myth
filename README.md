# Two Lineages — Hades II vs. Greek Mythology

A knowledge graph comparing character relationships in *Hades II* against the classical Greek mythology it's based on. DHDK project (Knowledge Representation & Extraction).

**[→ View the live site](https://kikayang.github.io/Hades-II-VS-Myth/)**

---

## What this actually is

I recorded every character relationship in the game — who's related to who, who's allied with who, who's dating who — twice: once as the game states it, once as the classical myths state it. Then I compared the two versions to see systematically where and how the game rewrites its sources, instead of just noticing a few interesting differences here and there.

791 relationships, 49 characters, converted into an OWL ontology so I could actually query the differences instead of eyeballing them.

## What's in this repo

```
index.html                    the site itself
hades2_graph.html             interactive network graph (embedded in the site)
Hades2.xlsx                   the raw dataset — characters + relationships
hades2_ontology_fixed.ttl     the ontology, source version (edit this one in Protégé)
hades2_ontology_fixed.trig    same thing, with game/myth as separate named graphs
hades2_ontology_materialized.ttl   query-ready version with reasoning pre-computed
Hades2_Report.docx            the full write-up — methodology, findings, everything
add_reification.py            the Python script that builds the ontology from the spreadsheet
portraits/                    character images used on the site
divergence_typology.md        just the findings section, if you don't need the rest
```

## The short version of what I found

Nine recurring patterns in how the game diverges from myth — things like swapping out a parent for a different figure (Persephone's father goes from Zeus to an unnamed mortal farmer), merging two separate myth figures into one character (the game's Chronos is Cronus the Titan *and* Chronos the personification of time, mashed together), or just picking one side of a disagreement the myths already had among themselves (which god actually fathered Nyx depends on which ancient source you read — the game picks one and doesn't say so).

Full breakdown is on the site or in the report.

## How I built it

Manual data collection from the Hades Fandom Wiki → spreadsheet → converted to OWL with Python (rdflib) → modeled and reasoned over in Protégé (HermiT) → queried with SPARQL to cross-check what I'd found by hand → aligned to Wikidata.

It broke a bunch of times along the way (wrong inverse property declarations, a reasoner that generated invalid RDF, a SPARQL plugin that silently ignores inference) — that's all documented honestly in the report rather than pretended away.

## Author

Tianchi Yang

## Course

DHDK, University of Bologna — Knowledge Representation & Extraction, 2025/26.
