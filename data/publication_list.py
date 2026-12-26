"""Publications shown on /publications/. Newest first. Each body is a Markdown file in data/publications/<slug>/ with its figures beside it;
the PDF sits in docs/publications/<slug>/<slug>.pdf and is kept as delivered (the build does not make it)."""
PUBS = [
    dict(slug="data-center-primer", title="Data Center Primer", sub="How data centers get their power, and who pays for it",
         date="2026-12-26", kind="Primer", pages=7,
         seo_title="Data Center Primer: How Data Centers Get Power and Who Pays",
         desc="How data centers get their electricity, what a utility builds for them, and how rate cases decide who pays. With charts, a glossary and contract terms.",
         blurb="Five ways data centers get power, how a $100 million substation turns into a bill, and what Indiana, Virginia and Pennsylvania are doing about who pays. With charts, a glossary and the contract terms compared.",
         topic="Data centers and large loads",
         related_states=["Indiana", "Virginia", "Pennsylvania", "Louisiana", "Ohio", "Kentucky", "North Carolina", "Missouri", "Florida", "Colorado"],
         related_utils=["dominion-energy-virginia", "indiana-michigan-power", "ppl-electric-utilities", "ohio-power", "florida-power-light", "kentucky-utilities", "louisville-gas-and-electric", "duke-energy-carolinas", "duke-energy-progress", "evergy-missouri-metro", "public-service-co-of-colorado", "entergy-louisiana"]),
]
