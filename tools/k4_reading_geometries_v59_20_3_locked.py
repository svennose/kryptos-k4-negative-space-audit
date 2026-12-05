"""
K4 reading geometries — v59.20.3 LOCKED

Purpose:
    Library-only generation of validated 97-index reading permutations.
    This module does not run K4 experiments or score candidates.

Current guardrail:
    Pipeline LOCKED; E856 BLOCKED; no experiments without explicit user approval.
"""

import numpy as np

def diag_read_grid(grid_2d, anti_diag=False, snake=False):
    R, C = grid_2d.shape
    out = []
    for s in range(R + C - 1):
        diag = []
        for r in range(R):
            c = (s - r) if not anti_diag else (C - 1 - (s - r))
            if 0 <= c < C:
                diag.append(int(grid_2d[r, c]))
        if snake and (s % 2 == 1):
            diag.reverse()
        out.extend(diag)
    return out

def get_all_reading_geometries_97():
    """
    Universelle handwerkliche Lese-Geometrien (L=97 exakt, reguläres W49 = Index 48):
    - Physische 4+31+31+31 Platte (Direct, H-Mirror, V-Flip, Boustrophedon, Treppen NW->SO & NO->SW)
    - 48 | W49 | 48 Gegenlauf-Spiegelungen
    - 48 in zwei 24er-Blöcke kippen (2x24 Tilt, Flip-Tilt, 90°-Drehung 6x8 & 8x6)
    - Treppen/Diagonalen auf 6x8-Hälften
    - Vier 24er-Viertel (Q1, Q2, Q3, Q4) zerschneiden, kreuzen & verzahnen
    JEDE Basis-Geometrie wird sowohl VORWÄRTS (_FWD) als auch RÜCKWÄRTS (_REV) geliefert!
    """
    base = {}
    r0 = list(range(0, 4))
    r1 = list(range(4, 35))
    r2 = list(range(35, 66))
    r3 = list(range(66, 97))

    base["PLATE_DIRECT"] = list(range(97))
    base["PLATE_H_MIRROR"] = list(reversed(r0)) + list(reversed(r1)) + list(reversed(r2)) + list(reversed(r3))
    base["PLATE_V_FLIP"] = r3 + r2 + r1 + r0
    base["PLATE_BOUSTRO"] = r0 + list(reversed(r1)) + r2 + list(reversed(r3))

    # Spaltenweise 4+31+31+31 (rechtsbündige 4er-Kopfzeile)
    col_tb = []
    for c in range(31):
        if c >= 27:
            col_tb.append(r0[c - 27])
        col_tb.extend((r1[c], r2[c], r3[c]))
    base["PLATE_COL_TB"] = col_tb

    # Treppen / Diagonalen auf der physischen 4+31+31+31-Platte
    coord = {}
    for x in range(4):
        coord[(0, 27 + x)] = x
    for r, row in enumerate((r1, r2, r3), start=1):
        for x in range(31):
            coord[(r, x)] = row[x]
    stair_nw_se, stair_ne_sw = [], []
    for s in range(35):
        for r in range(4):
            c1 = s - r
            if (r, c1) in coord:
                stair_nw_se.append(coord[(r, c1)])
            c2 = 30 - (s - r)
            if (r, c2) in coord:
                stair_ne_sw.append(coord[(r, c2)])
    base["PLATE_STAIR_NW_SE"] = stair_nw_se
    base["PLATE_STAIR_NE_SW"] = stair_ne_sw

    # 48 | W49 | 48 Halbseiten-Geometrien (W49 = Index 48)
    L48 = np.arange(0, 48, dtype=np.int32)
    R48 = np.arange(49, 97, dtype=np.int32)
    Q1, Q2 = list(range(0, 24)), list(range(24, 48))
    Q3, Q4 = list(range(49, 73)), list(range(73, 97))

    base["SPLIT48_L_FWD_R_REV"] = list(range(0, 48)) + [48] + list(range(96, 48, -1))
    base["SPLIT48_L_REV_R_FWD"] = list(range(47, -1, -1)) + [48] + list(range(49, 97))

    # 48 in zwei 24er-Blöcke übereinander kippen
    tilt_l = np.vstack((L48[:24], L48[24:])).T.flatten().tolist()
    tilt_r = np.vstack((R48[:24], R48[24:])).T.flatten().tolist()
    base["TILT_2x24_COL_READ"] = tilt_l + [48] + tilt_r

    flip_tilt_l = np.vstack((L48[:24], L48[24:][::-1])).T.flatten().tolist()
    flip_tilt_r = np.vstack((R48[:24], R48[24:][::-1])).T.flatten().tolist()
    base["FLIP_TILT_2x24_COL_READ"] = flip_tilt_l + [48] + flip_tilt_r

    # 90°-Kippen jeder 48er-Hälfte als 6x8 und 8x6
    base["ROT90_6x8_HALVES"] = np.rot90(L48.reshape(6, 8), -1).flatten().tolist() + [48] + np.rot90(R48.reshape(6, 8), -1).flatten().tolist()
    base["ROT90_8x6_HALVES"] = np.rot90(L48.reshape(8, 6), -1).flatten().tolist() + [48] + np.rot90(R48.reshape(8, 6), -1).flatten().tolist()

    # Treppen in beiden 6x8-Hälften
    base["STAIR_6x8_HALVES_DIAG"] = diag_read_grid(L48.reshape(6, 8), False, False) + [48] + diag_read_grid(R48.reshape(6, 8), False, False)
    base["STAIR_6x8_HALVES_SNAKE"] = diag_read_grid(L48.reshape(6, 8), False, True) + [48] + diag_read_grid(R48.reshape(6, 8), True, True)

    # 48 zerschneiden in vier 24er-Streifen (Q1, Q2, Q3, Q4)
    base["CUT24_CROSS_Q1_Q4_Q2_Q3"] = Q1 + Q4 + [48] + Q2 + Q3
    base["CUT24_CROSS_Q2_Q3_Q1_Q4"] = Q2 + Q3 + [48] + Q1 + Q4
    base["CUT24_ZIP_Q1Q3_Q2Q4"] = [x for pair in zip(Q1, Q3) for x in pair] + [48] + [x for pair in zip(Q2, Q4) for x in pair]
    base["CUT24_ZIP_COUNTER_Q1Q3R_Q2Q4R"] = [x for pair in zip(Q1, reversed(Q3)) for x in pair] + [48] + [x for pair in zip(Q2, reversed(Q4)) for x in pair]

    all_geoms = {}
    for gname, seq in base.items():
        p_fwd = np.array(seq, dtype=np.int32)
        p_rev = p_fwd[::-1].copy()
        assert len(p_fwd) == 97 and len(set(p_fwd.tolist())) == 97, f"Invalid {gname}"
        all_geoms[f"{gname}_FWD"] = p_fwd
        all_geoms[f"{gname}_REV"] = p_rev

    return all_geoms


if __name__ == "__main__":
    # Structural self-test only: validates permutation shape; no K4 search/scoring.
    perms = get_all_reading_geometries_97()
    assert all(len(v) == 97 and sorted(v) == list(range(97)) for v in perms.values())
    print({"status": "SELFTEST_OK", "geometry_count": len(perms), "pipeline_status": "LOCKED", "E856": "BLOCKED"})
