#!/usr/bin/env python3
"""Lineage diff of the stored Frogbot source against id Software's QuakeC.

Standard library only. Usage from the project root:

    python3 workflow/tools/lineage.py \
        --q106 DIR_WITH_ID_QUAKEC_1_06 \
        --q101 DIR_WITH_ID_QUAKEC_1_01 \
        --qw workflow/code/id_qw \
        --out workflow/research/lineage.json

What it does, in order:

1. Resolves the preqcc directives (#define, #ifdef, #endif) of the stored
   0.12c source for each shipped build, QUAKE and QUAKEWORLD, with MANUAL
   undefined. Excluded lines are blanked, so line numbers stay those of the
   stored files.
2. Parses every QuakeC function definition (type(args) name = [frame]? {...})
   in the resolved Frogbot files and in each id base. Builtin declarations
   (= #n) are recorded as builtins, not functions.
3. Tokenizes each definition after removing comments and whitespace, so
   layout and comment changes never count as code changes.
4. Matches each Frogbot function to the id function of the same name and
   compares token sequences with difflib.SequenceMatcher (autojunk off).
   A function with no same-named id function is also compared with every id
   function, to catch renamed copies.
5. Classifies each function and each file and writes JSON.

Classes for a function in one build:
  unchanged    token-identical to the id function of the same name
  modified     same-named id function exists and similarity >= 0.5, or a
               renamed copy (no same-named id function, but the body has
               similarity >= 0.7 to an id function body, both >= 40 tokens)
  replaced     same-named id function exists but similarity < 0.5
  new          no id counterpart (includes Field's builtin wrappers)
  third-party  in KasCam, hook, observer or CTF code by the inventory's
               third-party flag (file headers and Field's // CTF -> markers)
               and no id function of the same name with similarity >= 0.5
Matching order: the same name in the build's own id base; the same name in
the other id base (flag from-other-id-base); a stem after removing the
suffix _apply, _create or _ when similarity >= 0.5 or at least half of
the id function's tokens survive in order (class replaced when the
similarity is below 0.5; flag renamed-from); any id body with
similarity >= 0.7 when both have >= 40 tokens (flag renamed-from). A
function replaced by name whose body has similarity >= 0.7 to another id
function body (both >= 40 tokens) is modified, flag moved-from.
A modified function whose only differences are calls to Field's builtin
wrappers (remove, sound, sprint, bprint, stuffcmd, centerprint) carries the
flag "wrapper_only".
"""
import argparse
import difflib
import json
import os
import re
import sys

WRAPPERS = {"remove", "sound", "sprint", "bprint", "stuffcmd", "centerprint"}
THIRD = {"KasCam", "hook", "observer", "CTF"}
MODIFIED_MIN = 0.5
RENAME_MIN = 0.7
RENAME_TOKENS = 40


def read(path):
    with open(path, encoding="latin-1") as f:
        return f.read().replace("\r", "")


def preprocess(text, defines):
    """Resolve preqcc #ifdef blocks; blank excluded and directive lines."""
    out, stack = [], []
    for line in text.split("\n"):
        s = line.strip()
        m = re.match(r"#(ifdef|ifndef)\s+(\w+)", s)
        if m:
            on = (m.group(2) in defines) == (m.group(1) == "ifdef")
            stack.append(on)
            out.append("")
            continue
        if s.startswith("#endif"):
            stack.pop()
            out.append("")
            continue
        if s.startswith("#else"):
            stack[-1] = not stack[-1]
            out.append("")
            continue
        if s.startswith("#define"):
            out.append("")
            continue
        out.append(line if all(stack) else "")
    if stack:
        raise ValueError("unbalanced #ifdef")
    return "\n".join(out)


TOKEN = re.compile(
    r'"(?:\\.|[^"\\\n])*"|\$\w+|[A-Za-z_]\w*|\d+\.\d*|\.\d+|\d+'
    r"|==|!=|<=|>=|&&|\|\||\S")


def lex(text):
    """Tokens with line numbers, comments removed."""
    toks, i, n, line = [], 0, len(text), 1
    while i < n:
        c = text[i]
        if c == "\n":
            line += 1
            i += 1
            continue
        if c.isspace():
            i += 1
            continue
        if text.startswith("//", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            line += text.count("\n", i, j)
            i = j
            continue
        m = TOKEN.match(text, i)
        toks.append((m.group(0), line))
        i = m.end()
    return toks


TYPES = {"void", "float", "entity", "vector", "string"}


def parse(text):
    """Return functions and builtins defined in one resolved file."""
    toks = lex(text)
    funcs, builtins = [], set()
    i, n = 0, len(toks)
    while i < n:
        t = toks[i][0]
        if t in TYPES and i + 1 < n and toks[i + 1][0] == "(":
            depth, j = 0, i + 1
            while j < n:
                if toks[j][0] == "(":
                    depth += 1
                elif toks[j][0] == ")":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            if j + 2 < n and re.match(r"[A-Za-z_]\w*$", toks[j + 1][0]):
                name = toks[j + 1][0]
                k = j + 2
                if toks[k][0] == "=":
                    k += 1
                    if toks[k][0] == "#":
                        builtins.add(name)
                        i = k + 1
                        continue
                    if toks[k][0] == "[":
                        while toks[k][0] != "]":
                            k += 1
                        k += 1
                    if toks[k][0] == "{":
                        depth = 0
                        m = k
                        while m < n:
                            if toks[m][0] == "{":
                                depth += 1
                            elif toks[m][0] == "}":
                                depth -= 1
                                if depth == 0:
                                    break
                            m += 1
                        funcs.append({
                            "name": name,
                            "start": toks[i][1],
                            "end": toks[m][1],
                            "tokens": [x[0] for x in toks[i:m + 1]],
                            "lines": [x[1] for x in toks[i:m + 1]],
                        })
                        i = m + 1
                        continue
                i = k
                continue
        i += 1
    return funcs, builtins


def src_list(path):
    files, on = [], False
    for line in read(path).split("\n"):
        s = line.split("//")[0].strip()
        if not s:
            continue
        if s.startswith("#includelist"):
            on = True
            continue
        if s.startswith("#endlist"):
            break
        if s.startswith("#pragma"):
            continue
        if s.endswith(".qc"):
            files.append(s)
    return files


def load_base(d):
    files = [f for f in src_list(os.path.join(d, "progs.src"))]
    if not files:
        # id progs.src: first non-empty line is the output name
        lines = [x.split("//")[0].strip() for x in
                 read(os.path.join(d, "progs.src")).split("\n")]
        files = [x for x in lines if x.endswith(".qc")]
    funcs, builtins, by_file = {}, set(), {}
    for f in files:
        fs, bs = parse(read(os.path.join(d, f)))
        builtins |= bs
        by_file[f] = fs
        for x in fs:
            x["file"] = f
            funcs.setdefault(x["name"], x)
    return {"files": files, "funcs": funcs, "builtins": builtins,
            "by_file": by_file}


def strip_wrapper_args(tokens):
    out, i = [], 0
    while i < len(tokens):
        t = tokens[i]
        if t in WRAPPERS and i + 1 < len(tokens) and tokens[i + 1] == "(":
            depth, j = 0, i + 1
            while j < len(tokens):
                depth += tokens[j] == "("
                depth -= tokens[j] == ")"
                if depth == 0:
                    break
                j += 1
            out.append(t + "()")
            i = j + 1
            continue
        out.append(t)
        i += 1
    return out


def compare(a, b):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    kept = sum(bl.size for bl in sm.get_matching_blocks())
    return sm.ratio(), kept


def body(tokens):
    """Tokens after the function name, so a renamed copy can match."""
    k = tokens.index("=")
    return tokens[k + 1:]


def classify(fn, base, other, third):
    a = fn["tokens"]
    res = {"base_name": None, "base_file": None, "base": None,
           "similarity": 0.0, "id_tokens_kept": 0, "tokens": len(a),
           "flags": []}

    def take(o, which, cls=None):
        r, kept = compare(a, o["tokens"])
        res.update(base_name=o["name"], base_file=o["file"], base=which,
                   similarity=round(r, 3), id_tokens_kept=kept)
        if cls:
            res["class"] = cls
        elif a == o["tokens"]:
            res["class"] = "unchanged"
        elif r >= MODIFIED_MIN:
            res["class"] = "modified"
            if strip_wrapper_args(a) == strip_wrapper_args(o["tokens"]):
                res["flags"].append("wrapper_only")
        else:
            res["class"] = "replaced"
        return r

    if fn["name"] in base["builtins"]:
        res["class"] = "new"
        res["flags"].append("builtin-wrapper")
        return res
    if third:
        res["flags"].append(third)
    own = base["funcs"].get(fn["name"])
    if own:
        r = take(own, "own")
        if third in THIRD and r < MODIFIED_MIN:
            res["class"] = "third-party"
        return res
    # same name only in the other id base (for example a QuakeWorld
    # function compiled into the QUAKE build)
    o = other["funcs"].get(fn["name"])
    if o and compare(a, o["tokens"])[0] >= MODIFIED_MIN:
        take(o, "other")
        res["flags"].append("from-other-id-base")
        return res
    if third in THIRD:
        res["class"] = "third-party"
        return res
    # renamed copies: first by suffix, then by body similarity
    for suffix in ("_apply", "_create", "_"):
        if fn["name"].endswith(suffix):
            stem = fn["name"][:-len(suffix)]
            for which, b in (("own", base), ("other", other)):
                o = b["funcs"].get(stem)
                if not o:
                    continue
                r, kept = compare(a, o["tokens"])
                if r >= MODIFIED_MIN or kept >= 0.5 * len(o["tokens"]):
                    take(o, which)
                    res["flags"].append("renamed-from:" + stem)
                    return res
    best = None
    ba = body(a)
    if len(ba) >= RENAME_TOKENS:
        for which, b in (("own", base), ("other", other)):
            for name, o in b["funcs"].items():
                bb = body(o["tokens"])
                if len(bb) < RENAME_TOKENS:
                    continue
                sm = difflib.SequenceMatcher(None, ba, bb, autojunk=False)
                if sm.real_quick_ratio() < RENAME_MIN or \
                        sm.quick_ratio() < RENAME_MIN:
                    continue
                r = sm.ratio()
                if r >= RENAME_MIN and (best is None or r > best[0]):
                    best = (r, o, which)
    if best:
        take(best[1], best[2])
        if res["class"] == "replaced":
            res["class"] = "modified"
        res["flags"].append("renamed-from:" + best[1]["name"])
        return res
    res["class"] = "new"
    return res


def resembles(fn, bases, floor=RENAME_MIN):
    """Best id function body (any name) for a replaced or new function."""
    ba = body(fn["tokens"])
    best = None
    if len(ba) < RENAME_TOKENS:
        return None
    for which, b in bases:
        for name, o in b["funcs"].items():
            if name == fn["name"]:
                continue
            bb = body(o["tokens"])
            if len(bb) < RENAME_TOKENS:
                continue
            sm = difflib.SequenceMatcher(None, ba, bb, autojunk=False)
            if sm.real_quick_ratio() < floor or sm.quick_ratio() < floor:
                continue
            r = sm.ratio()
            if r >= floor and (best is None or r > best[0]):
                kept = sum(x.size for x in sm.get_matching_blocks())
                best = (r, name, o["file"], which, kept)
    if not best:
        return None
    r, name, f, which, kept = best
    return {"name": name, "file": f, "base": which,
            "similarity": round(r, 3), "id_tokens_kept": kept}


def marked_lines(text):
    """Lines inside Field's // CTF -> ... // CTF <- and KasCam markers."""
    out, on = set(), None
    for n, line in enumerate(text.split("\n"), 1):
        if re.search(r"//\s*(CTF|KasCam)\s*->", line):
            on = True
            continue
        if re.search(r"//\s*((CTF|KasCam)\s*<-|<-\s*(CTF|KasCam))", line):
            on = None
            continue
        if on:
            out.add(n)
    return out


def file_tokens(text):
    return [t for t, _ in lex(text)]


def nearest(fn, b1, b2):
    """Similarity of a function to its same-named function in two bases."""
    out = []
    for b in (b1, b2):
        o = b["funcs"].get(fn["name"])
        out.append(round(compare(fn["tokens"], o["tokens"])[0], 4)
                   if o else None)
    return out


# Field's bot code that sits inside a // CTF -> block: goal_rune sets
# goal_desire, a global that only Field's bot AI reads (botai.qc).
FIELD_IN_MARKED = {"goal_rune"}
THIRD_FILES = {"kascam.qc": "KasCam", "hook.qc": "hook (Zoid)",
               "observ.qc": "observer (from CTF)", "teamplay.qc": "CTF (Zoid)"}
CLASSES = ("unchanged", "modified", "replaced", "new", "third-party")


def attribution(rows):
    tot = {"functions": len(rows), "tokens": 0, "lines": 0,
           "id_tokens": 0, "third_party_tokens": 0, "field_tokens": 0,
           "id_tokens_in_unchanged_or_modified": 0,
           "by_class": {c: {"functions": 0, "tokens": 0, "lines": 0}
                        for c in CLASSES}}
    for r in rows:
        t = r["tokens"]
        tot["tokens"] += t
        tot["lines"] += r["lines"]
        bc = tot["by_class"][r["class"]]
        bc["functions"] += 1
        bc["tokens"] += t
        bc["lines"] += r["lines"]
        if r["class"] == "third-party":
            third, ident = t, 0
        else:
            ident = r["id_tokens_kept"]
            if "resembles" in r:
                ident = max(ident, r["resembles"]["id_tokens_kept"])
            third = min(r["marked_tokens"], t - ident)
        tot["id_tokens"] += ident
        if r["class"] in ("unchanged", "modified"):
            tot["id_tokens_in_unchanged_or_modified"] += ident
        tot["third_party_tokens"] += third
        tot["field_tokens"] += t - ident - third
    for k in ("id_tokens", "third_party_tokens", "field_tokens"):
        tot[k.replace("tokens", "share")] = round(
            tot[k] / max(1, tot["tokens"]), 3)
    return tot


def file_class(f, entry, rows):
    if f in THIRD_FILES:
        return "third-party"
    if "base" not in entry:
        return "new"
    if entry["identical"]:
        return "unchanged"
    return "modified" if entry["id_share"] >= 0.5 else "replaced"


def summarize(out):
    summ = {}
    for build, v in out["builds"].items():
        rows = v["functions"]
        frame = [r for r in rows if r["path"].startswith("F")]
        pref = {"own": 0, "other": 0, "equal": 0}
        for r in rows:
            a, b = r["sim_own_base"], r["sim_other_base"]
            if a is None or b is None or r["class"] == "third-party":
                continue
            pref["own" if a > b else "other" if b > a else "equal"] += 1
        pref_f = {"own": 0, "other": 0, "equal": 0}
        for r in frame:
            a, b = r["sim_own_base"], r["sim_other_base"]
            if a is None or b is None or r["class"] == "third-party":
                continue
            pref_f["own" if a > b else "other" if b > a else "equal"] += 1
        s = {"frame_path": attribution(frame),
             "all_compiled": attribution(rows),
             "closer_to_base_all": pref, "closer_to_base_frame": pref_f}
        if build == "QUAKE":
            v101 = {"1.06": [], "1.01": [], "equal": []}
            for r in rows:
                if "sim_101" in r:
                    k = ("1.06" if r["sim_106"] > r["sim_101"] else
                         "1.01" if r["sim_101"] > r["sim_106"] else "equal")
                    v101[k].append(r["function"])
            s["v106_vs_v101"] = v101
        s["files"] = {e["file"]: file_class(e["file"], e, rows)
                      for e in v["files"]}
        summ[build] = s
    return summ


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="workflow/code/0.12c/src")
    ap.add_argument("--inventory",
                    default="workflow/research/code_inventory.json")
    ap.add_argument("--q106", required=True)
    ap.add_argument("--q101", required=True)
    ap.add_argument("--qw", default="workflow/code/id_qw")
    ap.add_argument("--out", default="workflow/research/lineage.json")
    args = ap.parse_args()

    inv = json.load(open(args.inventory))
    rows = inv["functions"]
    files = src_list(os.path.join(args.src, "preprogs.src"))
    bases = {"QUAKE": load_base(args.q106), "QUAKEWORLD": load_base(args.qw)}
    q101 = load_base(args.q101)

    out = {"tool": "workflow/tools/lineage.py",
           "thresholds": {"modified_min_similarity": MODIFIED_MIN,
                          "renamed_min_similarity": RENAME_MIN,
                          "renamed_min_tokens": RENAME_TOKENS},
           "builds": {}}
    for build, defines in (("QUAKE", {"QUAKE"}),
                           ("QUAKEWORLD", {"QUAKEWORLD"})):
        base = bases[build]
        other = bases["QUAKEWORLD" if build == "QUAKE" else "QUAKE"]
        parsed, marked, ftoks = {}, {}, {}
        for f in files:
            text = preprocess(read(os.path.join(args.src, f)), defines)
            marked[f] = marked_lines(read(os.path.join(args.src, f)))
            ftoks[f] = file_tokens(text)
            fs, _ = parse(text)
            parsed[f] = {}
            for x in fs:
                parsed[f].setdefault(x["name"], []).append(x)
        funcs, missing = [], []
        pathkey = "path_" + build
        for r in rows:
            if r["build"] not in ("both", build):
                continue
            cand = parsed.get(r["file"], {}).get(r["function"], [])
            cand = [c for c in cand if c["start"] <= r["end"]
                    and c["end"] >= r["start"]] or cand
            if not cand:
                missing.append(r["file"] + ":" + r["function"])
                continue
            fn = cand[0]
            tp = r["third_party"]
            third = tp if tp in THIRD else (
                "contains CTF lines" if "CTF" in tp else
                "contains KasCam lines" if "KasCam" in tp else "")
            if r["function"] in FIELD_IN_MARKED:
                third = ""
            c = classify(fn, base, other, third)
            own_class = c["class"]
            sims = nearest(fn, base, other)
            if sims[1] is not None and (sims[0] is None or
                                        sims[1] > sims[0]):
                alt = classify(fn, other, base, third)
                if alt["similarity"] > c["similarity"]:
                    alt["base"] = "other" if alt["base"] == "own" else "own"
                    alt["flags"].append("closer-to-other-id-base")
                    c = alt
            c["class_vs_own_base_only"] = own_class
            if r["function"] in FIELD_IN_MARKED:
                c["flags"].append("field-code-in-CTF-block")
            row = {"file": r["file"], "function": r["function"],
                   "start": r["start"], "end": r["end"],
                   "path": r[pathkey], "build_flag": r["build"]}
            row.update(c)
            row["lines"] = fn["end"] - fn["start"] + 1
            row["marked_tokens"] = 0 if r["function"] in FIELD_IN_MARKED \
                else sum(1 for ln in fn["lines"] if ln in marked[r["file"]])
            row["sim_own_base"], row["sim_other_base"] = sims
            if c["class"] in ("replaced", "new") and \
                    "builtin-wrapper" not in c["flags"]:
                rz = resembles(fn, (("own", base), ("other", other)))
                if rz:
                    row["resembles"] = rz
                    if row["class"] == "replaced":
                        row["class"] = "modified"
                        row["flags"].append("moved-from:" + rz["name"])
            if build == "QUAKE":
                o1 = q101["funcs"].get(fn["name"])
                o6 = base["funcs"].get(fn["name"])
                if o1 and o6 and o1["tokens"] != o6["tokens"]:
                    row["sim_101"] = round(
                        compare(fn["tokens"], o1["tokens"])[0], 4)
                    row["sim_106"] = row["sim_own_base"]
            funcs.append(row)
        used = {x["base_name"] for x in funcs if x["base_name"]}
        dropped = sorted(
            f["file"] + ":" + f["name"] for f in base["funcs"].values()
            if f["name"] not in used)
        files_out = []
        for f in files:
            bt, which = None, None
            own_dir = args.q106 if build == "QUAKE" else args.qw
            oth_dir = args.qw if build == "QUAKE" else args.q106
            if f in base["files"]:
                bt, which = file_tokens(read(os.path.join(own_dir, f))), "own"
            elif f in other["files"]:
                bt, which = file_tokens(read(os.path.join(oth_dir, f))), \
                    "other"
            a = ftoks[f]
            entry = {"file": f, "tokens": len(a)}
            if bt is not None:
                r, kept = compare(a, bt)
                entry.update(base=which, base_tokens=len(bt),
                             similarity=round(r, 3),
                             id_tokens_kept=kept,
                             id_share=round(kept / max(1, len(a)), 3),
                             identical=a == bt)
            files_out.append(entry)
        out["builds"][build] = {"functions": funcs, "files": files_out,
                                "unmatched_inventory_rows": missing,
                                "base_files": base["files"],
                                "base_functions": len(base["funcs"]),
                                "base_functions_not_reused": dropped}
    out["summary"] = summarize(out)
    with open(args.out, "w") as fh:
        fh.write("{\n")
        fh.write('"tool": %s,\n' % json.dumps(out["tool"]))
        fh.write('"thresholds": %s,\n' % json.dumps(out["thresholds"]))
        fh.write('"summary": %s,\n' % json.dumps(out["summary"], indent=1))
        fh.write('"builds": {\n')
        for n, (build, v) in enumerate(out["builds"].items()):
            fh.write('%s: {\n' % json.dumps(build))
            for key in ("unmatched_inventory_rows", "base_files",
                        "base_functions", "base_functions_not_reused",
                        "files"):
                fh.write('%s: %s,\n' % (json.dumps(key), json.dumps(v[key])))
            fh.write('"functions": [\n')
            fh.write(",\n".join(json.dumps(r) for r in v["functions"]))
            fh.write("\n]}%s\n" % ("," if n == 0 else ""))
        fh.write("}}\n")
    print("wrote", args.out)


if __name__ == "__main__":
    sys.exit(main())
