#!/usr/bin/env python3
"""Sum the classification ledger and the lineage data by chapter (Chapter 9).

Usage, from the project root:

    python3 workflow/tools/partition.py            # Markdown tables 9.1 and 9.2
    python3 workflow/tools/partition.py --json     # the same numbers as JSON
    python3 workflow/tools/partition.py --build QUAKE
    python3 workflow/tools/partition.py --with-callbacks   # add homed engine callbacks

Table 9.1 counts the rows of workflow/research/classification.md, one section
per chapter. A row whose rationale cell is exactly "*counted in Chapter N*" repeats an
input already counted there and is skipped. "tuned constant (id's)" counts as a
tuned constant; "general logic over map data" and "general logic over the BSP"
count as general logic and are also reported in their own column. Server
options are counted apart. The script checks its sums against the italic or
bold "Counts" line that closes each section and fails on any difference.

Table 9.2 sums workflow/research/lineage.json over the functions on the frame
path (inventory path label starting with F) of one build, grouped by the home
chapter in workflow/research/chapter_map.md section 4. Token attribution is
the one lineage.py uses: id's tokens are the matched tokens of the id
counterpart (an upper estimate in replaced functions), tokens in CTF-marked
lines that are not id's are third-party, the rest are Field's. The lower
estimate of id's share counts id tokens only in unchanged and modified
functions. Standard library only.
"""
import argparse
import collections
import json
import pathlib
import re
import sys

CLASSES = ("map data", "tuned constant", "derived constant", "skill setting", "general logic")
LABEL = {"unchanged": "id's code", "modified": "id's code as modified by Field",
         "replaced": "Field's code", "new": "Field's code", "third-party": "third-party code"}


def ledger(path):
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^## Chapter (\d+)\n", text, flags=re.M)
    out = {}
    for i in range(1, len(parts), 2):
        chapter, body = int(parts[i]), parts[i + 1].split("\n## ")[0]
        count = collections.Counter()
        for line in body.splitlines():
            if not line.startswith("| ") or line.startswith("| Function"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 5:
                continue
            if re.fullmatch(r"\*counted in Chapter \d+\*", cells[-1]):
                continue
            cls = cells[4]
            if cls.startswith("tuned constant"):
                count["tuned constant"] += 1
            elif cls.startswith("general logic"):
                count["general logic"] += 1
                if cls != "general logic":
                    count["over map data"] += 1
            elif cls in CLASSES or cls == "server option":
                count[cls] += 1
            else:
                raise SystemExit(f"Chapter {chapter}: unknown class {cls!r}")
        stated = re.search(r"Counts[^:]*:\*{0,2}\s*map data (\d+), tuned constant (\d+).*?"
                           r"derived constant (\d+).*?skill setting (\d+), general logic (\d+)",
                           body, flags=re.S)
        if stated:
            want = [int(x) for x in stated.groups()]
            got = [count[c] for c in CLASSES]
            if want != got:
                raise SystemExit(f"Chapter {chapter}: rows give {got}, the section states {want}")
        out[chapter] = count
    return out


# Skill fields whose SetAttribs end points are tuned (Chapter 1, section 1.5).
TUNED_SKILL = (".accuracy", ".mouse_accel", ".stop_turn_speed", ".lookahead_time", ".firing_reflex")


def tuned_skill_rows(path):
    """Count the skill rows of TUNED_SKILL as (formulas in SetAttribs, reads elsewhere)."""
    formulas = reads = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("| ") or len(cells) < 5 or cells[4] != "skill setting":
            continue
        if cells[0] == "`SetAttribs`":
            formulas += cells[2].startswith(tuple(f"`{f} =" for f in TUNED_SKILL))
        else:
            reads += cells[3].strip("`") in TUNED_SKILL
    return formulas, reads


def homes(path):
    text = path.read_text(encoding="utf-8")
    sec = text.split("## 4. Function homes")[1].split("## 5.")[0]
    out = {}
    for line in sec.splitlines():
        if not line.startswith("| ") or line.startswith("| Home"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5:
            out[(cells[1].strip("`"), cells[2].strip("`"))] = cells[0]
    return out


def lineage(path, home, build, callbacks=False):
    data = json.loads(path.read_text(encoding="utf-8"))
    agg = collections.defaultdict(collections.Counter)
    for r in data["builds"][build]["functions"]:
        h = home.get((r["file"], r["function"]))
        if not (r["path"].startswith("F") or (callbacks and r["path"].startswith("E") and h)):
            continue
        if h is None:
            raise SystemExit(f"no home for {r['file']} {r['function']}")
        t = r["tokens"]
        if r["class"] == "third-party":
            third, ident = t, 0
        else:
            ident = r["id_tokens_kept"]
            if "resembles" in r:
                ident = max(ident, r["resembles"]["id_tokens_kept"])
            third = min(r["marked_tokens"], t - ident)
        a = agg[h]
        a["functions"] += 1
        a["tokens"] += t
        a["id"] += ident
        a["id_lower"] += ident if r["class"] in ("unchanged", "modified") else 0
        a["third"] += third
        a["field"] += t - ident - third
        a["fn " + LABEL[r["class"]]] += 1
    summary = data["summary"][build]["frame_path"]
    total = collections.Counter()
    for a in agg.values():
        total.update(a)
    if callbacks:
        return agg, total
    for key, want in (("tokens", summary["tokens"]), ("id", summary["id_tokens"]),
                      ("third", summary["third_party_tokens"]), ("field", summary["field_tokens"])):
        if total[key] != want:
            raise SystemExit(f"lineage {key}: {total[key]} by chapter, {want} in the summary")
    return agg, total


def pct(n, d):
    return f"{100 * n / d:.0f}" if d else "0"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".")
    ap.add_argument("--build", default="QUAKEWORLD", choices=("QUAKE", "QUAKEWORLD"))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--with-callbacks", action="store_true",
                    help="also count engine callbacks (path label E) that have a home chapter")
    args = ap.parse_args()
    root = pathlib.Path(args.root)
    res = root / "workflow" / "research"
    led = ledger(res / "classification.md")
    agg, total = lineage(res / "lineage.json", homes(res / "chapter_map.md"), args.build,
                         args.with_callbacks)
    if args.json:
        json.dump({"ledger": led, "lineage": agg, "lineage_total": total}, sys.stdout, indent=1)
        print()
        return
    print("Table 9.1 rows (default settings)\n")
    print("| Chapter | Map data | Tuned | Derived | Skill | General logic (over map data) | Counted | Hand-chosen % | Server option |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    tot = collections.Counter()
    for ch in sorted(led):
        c = led[ch]
        tot.update(c)
        n = sum(c[k] for k in CLASSES)
        tot["n"] += n
        print(f"| {ch} | {c['map data']} | {c['tuned constant']} | {c['derived constant']} | {c['skill setting']} | "
              f"{c['general logic']} ({c['over map data']}) | {n} | {pct(c['map data'] + c['tuned constant'], n)} | {c['server option']} |")
    n = tot["n"]
    print(f"| Total | {tot['map data']} | {tot['tuned constant']} | {tot['derived constant']} | {tot['skill setting']} | "
          f"{tot['general logic']} ({tot['over map data']}) | {n} | {pct(tot['map data'] + tot['tuned constant'], n)} | {tot['server option']} |")
    print("| Share of counted rows, % | " + " | ".join(f"{100 * tot[k] / n:.1f}" for k in CLASSES) + " | 100 | | |")
    hand = tot["map data"] + tot["tuned constant"]
    formulas, reads = tuned_skill_rows(res / "classification.md")
    print("\nHand-chosen rows if skill rows are added (section 9.2)\n")
    for label, extra in (("none", 0), ("tuned formulas", formulas),
                         ("tuned formulas and their reads", formulas + reads),
                         ("all skill rows", tot["skill setting"])):
        print(f"- {label}: {hand + extra} of {n}, {pct(hand + extra, n)}%")
    print(f"\nTable 9.2 frame-path tokens, {args.build} build\n")
    print("| Home | Functions | Tokens | Field's % | id's % (lower-upper) | CTF-marked % | Field's / modified id / id / third-party functions |")
    print("|---|---:|---:|---:|---:|---:|---|")
    order = sorted(agg, key=lambda h: (not h.startswith("Ch."), h))
    for h in order + ["Total"]:
        a = total if h == "Total" else agg[h]
        t = a["tokens"]
        hi_field = a["field"] + a["id"] - a["id_lower"]
        field = pct(a["field"], t) if a["field"] == hi_field else f"{pct(a['field'], t)}-{pct(hi_field, t)}"
        idr = pct(a["id"], t) if a["id"] == a["id_lower"] else f"{pct(a['id_lower'], t)}-{pct(a['id'], t)}"
        fns = " / ".join(str(a["fn " + k]) for k in ("Field's code", "id's code as modified by Field",
                                                     "id's code", "third-party code"))
        print(f"| {h} | {a['functions']} | {t:,} | {field} | {idr} | {pct(a['third'], t)} | {fns} |")


if __name__ == "__main__":
    main()
