#!/usr/bin/env python3
"""Build Frogbot 0.12c variants and run them, bots only, on a QuakeWorld server.

Usage, from the project root:

    python3 -I workflow/tools/engine_trial.py MAPDIR BSPDIR WORKDIR [--seconds 57] [--runs 8]

MAPDIR holds the unpacked frogbotmaps.zip and BSPDIR the unpacked frogmaps.lha
(both in the Quake Bot Archive). WORKDIR is a new scratch directory. Needs the
programs fteqcc and mvdsv (Ubuntu packages) and no id Software data.

Every variant is a copy of workflow/code/0.12c/src, which is never changed,
built with #define QUAKEWORLD plus logging lines. Two bots at skill 100 are
restored by the bot's own LoadFrogbot from localinfo values, so no player joins.

    base      Field's code
    mega      goal_health2 returns twice the desire
    newmap    the published files for ztndm1 and ztndm5 added
    shifted   newmap, with one more entity queued before the map's own
    plain     Field's code on ztndm5, which it does not support

Prints one line per run and one per group. Standard library only.
"""
import argparse
import collections
import os
import pathlib
import re
import shutil
import subprocess
import time

SRC = pathlib.Path(__file__).resolve().parents[1] / "code" / "0.12c" / "src"
CFG = """maxclients 8
deathmatch 1
samelevel 0
teamplay 0
localinfo temp1 101
localinfo 1 1
localinfo 10 6553602
localinfo 19 6553602
localinfo 28 1
sv_progtype 0
"""
LOG = """float msg_level;
void(float l, string a, string b, string c, string d, string e, string f, string g) lg7 = #23;
void(string tag, float a, float b, float c) lg3 =
{ lg7(3, tag, ftos(a), "|", ftos(b), "|", ftos(c), "|\\n"); };
"""


def build(work, name, mega=False, maps=(), shifted=False):
    tree = work / name / "src"
    shutil.copytree(SRC, tree)

    def sub(file, old, new):
        path = tree / file
        text = path.read_bytes().decode("latin-1").replace("\r\n", "\n")
        assert text.count(old) == 1, (file, old, text.count(old))
        path.write_bytes(text.replace(old, new).encode("latin-1"))

    sub("defs.qc", "#define QUAKE\n//#define QUAKEWORLD", "//#define QUAKE\n#define QUAKEWORLD")
    sub("defs.qc", "float msg_level;\n", LOG)
    sub("marker.qc", "\titem_marker_index = marker_index;",
        '\titem_marker_index = marker_index; lg3("COUNT|", item_marker_index, 0, 0);')
    sub("botai.qc", "\t\tif (goal_time < lookahead_time_)\n\t\t{\n\t\t\tgoal_score =",
        '\t\tif (goal_entity.healamount == 100) { lg3("WHO|", self.score_pos, self.health,'
        ' self.armorvalue); lg3("DESIRE|", goal_desire, goal_time, time); }\n'
        "\t\tif (goal_time < lookahead_time_)\n\t\t{\n\t\t\tgoal_score =")
    sub("botai.qc", "\t\tgoalentity_ = self.goalentity = best_goal2;",
        "\t\tgoalentity_ = self.goalentity = best_goal2;"
        ' lg7(3, "GOAL|", best_goal2.classname, "|", ftos(best_goal2.healamount), "|",'
        ' ftos(best_goal2.touch_marker.index), "|\\n");')
    if mega:
        sub("items.qc", "\tgoal_desire = self.desire_health2;",
            "\tgoal_desire = self.desire_health2 * 2;")
    for m in maps:
        text = (work / "maps" / f"map_{m}.qc").read_bytes().decode("latin-1")
        lines = [x for x in text.replace("\r\n", "\n").split("\n") if not x.lstrip().startswith("#")]
        (tree / f"map_{m}.qc").write_bytes("\n".join(lines).encode("latin-1"))
        sub("marker.qc", "void() map_ztndm3;", f"void() map_{m};\nvoid() map_ztndm3;")
        sub("marker.qc", '\telse if (mapname == "ztndm3")\n',
            f'\telse if (mapname == "{m}")\n\t\tmap_{m}();\n\telse if (mapname == "ztndm3")\n')
        sub("preprogs.src", "map_ztndm3.qc", f"map_{m}.qc\nmap_ztndm3.qc")
    if shifted:
        sub("world.qc", "void() worldspawn =", "void() AddToQue;\nvoid() worldspawn =")
        sub("world.qc", "\tdropper.think = InitFrogbots;",
            "\tdropper.think = InitFrogbots;\n\tself = spawn(); AddToQue();")
    out = subprocess.run(["fteqcc", "-src", ".", "-srcfile", "preprogs.src"], cwd=tree,
                         capture_output=True, text=True)
    assert (tree / "qwprogs.dat").exists() or (tree / "progs.dat").exists(), out.stdout[-800:]


def start(work, bsp, name, level, port):
    root = work / f"run_{port}"
    for d in ("fb", "qw", "id1"):
        (root / d).mkdir(parents=True)
    os.symlink(bsp, root / "id1" / "maps")
    (root / "fb" / "server.cfg").write_text(CFG)
    src = work / name / "src"
    dat = src / "qwprogs.dat"
    shutil.copy(dat if dat.exists() else src / "progs.dat", root / "fb" / "qwprogs.dat")
    log = open(root / "log.txt", "w")
    mvdsv = shutil.which("mvdsv") or "/usr/games/mvdsv"
    return subprocess.Popen([mvdsv, "-basedir", str(root), "-game", "fb", "-port", str(port),
                             "+map", level], stdin=subprocess.PIPE, stdout=log,
                            stderr=subprocess.STDOUT, text=True), root / "log.txt"


def read(path):
    text = [re.sub(r"^\[[^\]]*\] ?", "", x).strip() for x in path.read_text(errors="replace").splitlines()]
    goals = [x.split("|") for x in text if x.startswith("GOAL|")]
    who, desires = None, []
    for x in text:
        if x.startswith("WHO|"):
            who = [float(v) for v in x.split("|")[1:4]]
        elif x.startswith("DESIRE|") and who and who[1] == 100 and who[2] == 0:
            desires.append(float(x.split("|")[1]))
    count = [x.split("|")[1] for x in text if x.startswith("COUNT|")]
    errors = [x for x in text if "NULL function" in x or "SV_Error" in x]
    where = [x for x in text if x.startswith("./") and " : " in x][:1] if errors else []
    return count, goals, desires, where + errors


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("mapdir", type=pathlib.Path)
    ap.add_argument("bspdir", type=pathlib.Path)
    ap.add_argument("workdir", type=pathlib.Path)
    ap.add_argument("--seconds", type=int, default=57)
    ap.add_argument("--runs", type=int, default=8)
    a = ap.parse_args()
    work = a.workdir.resolve()
    work.mkdir(parents=True)
    os.symlink(a.mapdir.resolve(), work / "maps")
    new = ("ztndm1", "ztndm5")
    build(work, "base")
    build(work, "mega", mega=True)
    build(work, "newmap", maps=new)
    build(work, "shifted", maps=new, shifted=True)
    jobs = [("base", "ztndm3")] * a.runs + [("mega", "ztndm3")] * a.runs
    jobs += [("newmap", m) for m in new] * 2 + [("shifted", m) for m in new] + [("base", "ztndm5")]
    live = [(n, m, *start(work, a.bspdir.resolve(), n, m, 27700 + i)) for i, (n, m) in enumerate(jobs)]
    time.sleep(a.seconds)
    total = collections.defaultdict(lambda: [0, 0, 0, collections.Counter()])
    for name, level, proc, log in live:
        ended = proc.poll() is not None
        if not ended:
            proc.terminate()
        proc.wait()
        count, goals, desires, errors = read(log)
        mega = sum(g[1] == "item_health" and g[2] == "100" for g in goals)
        print(name, level, "counted", *count, "goals", len(goals), "megahealth", mega,
              "distinct", len({g[3] for g in goals}), "stopped" if ended else "running", *errors)
        t = total[name + " " + level]
        t[0] += 1
        t[1] += len(goals)
        t[2] += mega
        t[3].update(desires)
    for key, (n, goals, mega, desires) in total.items():
        print("==", key, "runs", n, "goal choices", goals, "megahealth", mega,
              "desire at 100 health, no armor", dict(desires))


if __name__ == "__main__":
    main()
