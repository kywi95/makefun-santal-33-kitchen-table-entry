from pathlib import Path

ENTRY = """Kitchen-table Santal 33 homage, 100 g total. Weigh: perfumer's alcohol 78 g, Iso E Super 8 g, Javanol 3 g, Sandalore 3 g, Polysantol 2 g, Ambroxan 1.5 g, cedarwood Virginia 1.5 g, cardamom CO2 0.8 g, violet leaf absolute 0.2 g, iris butter 0.5 g, papyrus oil 0.5 g, leather accord 1 g. Method: dissolve solids in the alcohol, add woods, then green and spice; seal and rest dark two weeks, shaking daily the first week; chill-filter if cloudy. Smell: creamy sandalwood, dry cedar, cardamom sparkle, violet-leaf green, suede drydown. Safety: patch test, keep from flame, check IFRA limits and allergens for each material and use; avoid broken skin."""

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
