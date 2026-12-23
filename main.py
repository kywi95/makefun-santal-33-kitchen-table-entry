from pathlib import Path

ENTRY = """Kitchen-table Santal 33 homage, 100 g: perfumer's alcohol 80 g, Iso E Super 8 g, Javanol 3 g, Sandalore 3 g, Polysantol 2 g, Ambroxan 1.5 g, cedarwood 1.5 g, cardamom 0.8 g, violet leaf 0.2 g. Dissolve, rest two weeks dark, patch test, check IFRA limits."""

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
