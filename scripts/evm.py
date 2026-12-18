"""Earned value management metrics: CV, SV, CPI, SPI, EAC, ETC, VAC, TCPI."""
import argparse


def evm(bac, pv, ev, ac):
    cpi = ev / ac; spi = ev / pv; eac = bac / cpi
    return dict(CV=ev - ac, SV=ev - pv, CPI=cpi, SPI=spi, EAC=eac, ETC=eac - ac, VAC=bac - eac,
                TCPI=(bac - ev) / (bac - ac) if bac != ac else float("inf"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("bac", "pv", "ev", "ac"):
        ap.add_argument("--" + k, type=float)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        r = evm(1000, 400, 350, 420)
        assert abs(r["CPI"] - 0.8333) < 1e-3 and abs(r["SPI"] - 0.875) < 1e-9 and abs(r["EAC"] - 1200) < 1e-6
        assert abs(r["TCPI"] - 650 / 580) < 1e-9
        print("selftest ok: CPI 0.83, SPI 0.875, EAC 1200"); return
    if None in (a.bac, a.pv, a.ev, a.ac):
        ap.error("give --bac --pv --ev --ac (or --selftest)")
    r = evm(a.bac, a.pv, a.ev, a.ac)
    for k in ("CV", "SV", "EAC", "ETC", "VAC"):
        print(f"{k:5} {r[k]:>15,.2f}")
    for k in ("CPI", "SPI", "TCPI"):
        print(f"{k:5} {r[k]:>15.3f}")
    print("CPI/SPI below 1 = over budget / behind schedule. TCPI above ~1.1 means finishing on budget is unlikely.")


if __name__ == "__main__":
    main()
