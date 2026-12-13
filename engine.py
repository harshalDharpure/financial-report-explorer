from decimal import Decimal, ROUND_HALF_UP

REPORTS = {"2024": {"revenue": 1200, "page": 12, "document": "FICTIONAL-2024"}, "2025": {"revenue": 1500, "page": 14, "document": "FICTIONAL-2025"}}

def compare(reports, earlier, later):
    if earlier not in reports or later not in reports:
        return {"status": "insufficient evidence", "missing_periods": [year for year in (earlier,later) if year not in reports]}
    old, new = reports[earlier], reports[later]
    if old["revenue"] <= 0:
        return {"status": "calculation unavailable", "reason": "Baseline must be positive"}
    growth = (Decimal(new["revenue"] - old["revenue"]) / Decimal(old["revenue"]) * Decimal(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return {"status": "calculated", "earlier": old["revenue"], "later": new["revenue"], "change": new["revenue"]-old["revenue"], "growth_percent": str(growth), "unit": "fictional credits", "evidence": [{"document": old["document"], "page": old["page"]}, {"document": new["document"], "page": new["page"]}]}

def run(case):
    if case == "growth": return compare(REPORTS, "2024", "2025")
    if case == "missing": return compare(REPORTS, "2023", "2025")
    raise ValueError("Unknown scenario")
