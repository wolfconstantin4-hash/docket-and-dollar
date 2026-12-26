"""Stock tickers of listed parent companies, keyed by the holding name used in decisions_raw.py.
Checked Dec 24, 2026. Leave out city-owned, member-owned and privately held owners.
Recent changes: ALLETE taken private Dec 15, 2025; AES taken private 2026; Black Hills and NorthWestern
merged into Bright Horizon Energy (HZN) in 2026. Pending, still listed: TXNM (Blackstone), Dominion (NextEra), Essential (American Water).
Value: (ticker as shown, extra search words)."""
TICKERS = {
    "Algonquin Power & Utilities": ("AQN", ""), "Alliant Energy": ("LNT", ""), "AltaGas": ("TSX: ALA", "ALA"), "WGL Holdings": ("TSX: ALA", "ALA AltaGas"),
    "Ameren": ("AEE", ""), "American Electric Power": ("AEP", ""), "American States Water": ("AWR", ""), "Atmos Energy": ("ATO", ""),
    "Avangrid": ("BME: IBE", "IBE Iberdrola"), "Avangrid (Iberdrola)": ("BME: IBE", "IBE Iberdrola"), "Avista Corp.": ("AVA", ""),
    "Berkshire Hathaway Energy": ("BRK.B", "BRK Berkshire"), "PacifiCorp (Berkshire Hathaway Energy)": ("BRK.B", "BRK Berkshire"),
    "Black Hills Corp.": ("HZN", "Bright Horizon Energy BKH"), "NorthWestern Energy Group": ("HZN", "Bright Horizon Energy NWE"), "Bright Horizon Energy": ("HZN", "Black Hills NorthWestern BKH NWE"),
    "CMS Energy": ("CMS", ""), "CenterPoint Energy": ("CNP", ""), "Chesapeake Utilities": ("CPK", ""), "Consolidated Edison": ("ED", "Con Edison"),
    "DTE Energy": ("DTE", ""), "Dominion Energy": ("D", ""), "Duke Energy": ("DUK", ""), "Edison International": ("EIX", ""), "Emera": ("TSX: EMA", "EMA"),
    "Enbridge": ("ENB", ""), "Entergy": ("ETR", ""), "Essential Utilities": ("WTRG", ""), "Evergy": ("EVRG", ""), "Eversource Energy": ("ES", ""),
    "Exelon": ("EXC", ""), "FirstEnergy": ("FE", ""), "Fortis": ("FTS", ""), "Hawaiian Electric Industries": ("HE", ""), "IDACORP": ("IDA", ""),
    "MDU Resources": ("MDU", ""), "MGE Energy": ("MGEE", ""), "NW Natural Holding": ("NWN", ""), "NW Natural Holdings": ("NWN", ""),
    "National Fuel Gas": ("NFG", ""), "National Grid": ("LSE: NG", "NG NGG"), "New Jersey Resources": ("NJR", ""), "NextEra Energy": ("NEE", ""),
    "NiSource": ("NI", ""), "OGE Energy": ("OGE", ""), "ONE Gas": ("OGS", ""), "Otter Tail Corp.": ("OTTR", ""), "PG&E Corp.": ("PCG", ""),
    "PPL": ("PPL", ""), "PPL Corp.": ("PPL", ""), "PSEG": ("PEG", ""), "Pinnacle West Capital": ("PNW", ""), "Portland General Electric": ("POR", ""),
    "RGC Resources": ("RGCO", ""), "Sempra": ("SRE", ""), "Sempra (50%)": ("SRE", ""), "Southern Company": ("SO", ""), "Southern Company Gas": ("SO", "Southern Company"),
    "Southwest Gas Holdings": ("SWX", ""), "Spire Inc.": ("SR", ""), "TXNM Energy": ("TXNM", "PNM"), "PNM Resources": ("TXNM", "TXNM Energy"),
    "UGI Corp.": ("UGI", ""), "Unitil": ("UTL", ""), "Unitil Corp.": ("UTL", ""), "WEC Energy Group": ("WEC", ""), "Xcel Energy": ("XEL", ""),
}
TICKERS["AEP / Berkshire Hathaway Energy"] = ("AEP, BRK.B", "AEP BRK.B BRK American Electric Power Berkshire")
TICKERS["Delta Utilities (Bernhard Capital)"] = None  # private
del TICKERS["Delta Utilities (Bernhard Capital)"]

# Current owner where a utility was sold after its latest decision in our data. Shown on cards and
# utility pages (with its ticker); the owner in each decision row stays as it was at the time.
CURRENT = {
    "gulf-power": "NextEra Energy",                     # merged into Florida Power & Light, Jan 1, 2021
    "florida-city-gas": "Chesapeake Utilities",         # bought from NextEra, closed Nov 2023 (CPK 8-K)
    "centerpoint-energy-entex": "Delta Utilities (Bernhard Capital)",   # CenterPoint LA and MS gas sold Apr 1, 2025
    "centerpoint-energy-arkla": "Delta Utilities (Bernhard Capital)",
    "centerpoint-energy": "Delta Utilities (Bernhard Capital)",
    "centerpoint-energy-ohio": "National Fuel Gas",     # sale closed 2026 (CenterPoint 8-K)
}
