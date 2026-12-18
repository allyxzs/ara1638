"""Core computations for ARA 1638 (standard library only)."""
def compute(d):
    age_mya = float(d.get("age_mya", 150))
    depth_m = float(d.get("depth_m", 25))
    completeness_pct = float(d.get("completeness_pct", 68))
    sediment_mm_year = float(d.get("sediment_mm_year", 0.4))
    if not (0 <= age_mya <= 4000) or not (0 <= depth_m <= 300) or not (0 <= completeness_pct <= 100) or not (0.01 <= sediment_mm_year <= 10):
        raise ValueError("input out of range")
    preservation_score = (completeness_pct * 0.7 + depth_m * 0.2)
    burial_time_kyr = (depth_m / sediment_mm_year)
    dating_uncertainty_myr = (age_mya * 0.02)
    phanerozoic_position_pct = (age_mya / 541.0 * 100.0)
    fossil_density_proxy = (completeness_pct / (depth_m + 5.0))
    return {"preservation_score": round(preservation_score, 4), "burial_time_kyr": round(burial_time_kyr, 4), "dating_uncertainty_myr": round(dating_uncertainty_myr, 4), "phanerozoic_position_pct": round(phanerozoic_position_pct, 4), "fossil_density_proxy": round(fossil_density_proxy, 4)}

DEMO_INPUT = {"age_mya": 150, "depth_m": 25, "completeness_pct": 68, "sediment_mm_year": 0.4}
def demo():
    return {"input": DEMO_INPUT, "result": compute(DEMO_INPUT)}
