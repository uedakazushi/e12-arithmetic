#!/usr/bin/env python3
"""Check the current TeX roots and their final latexmk outputs.

Run from the repository root after building the selected documents. With no
arguments, check all six roots and the ownership of all section files. Only
the standard library is needed. This checks editorial consistency, not proofs.
"""
from collections import Counter
from pathlib import Path
import re
import sys

PAPERS = Path("papers")
ROOTS = ("e12-arithmetic", "e12-research-volume", "mirror-map-integrality",
         "arithmetic-hms", "categorical-modular-forms", "integral-orthogonal-forms")
INPUT = re.compile(r"\\input\{(sections/[^}]+)\}")
VOLUME = re.compile(r"\\ifdefined\\ResearchVolume\n(.*?)\\fi\n", re.S)


def require(ok, message):
    if not ok:
        raise SystemExit(str(message))


def expanded_source(name):
    inputs = set()

    def read(path, stack):
        require(path not in stack, (name, "cyclic input", path))
        def expand(match):
            child = PAPERS / (match[1] + ".tex")
            inputs.add(child)
            return read(child, stack + (path,))
        return INPUT.sub(expand, path.read_text())

    source = read(PAPERS / (name + ".tex"), ())
    # Current shared sections have a single level of these conditionals.
    side = 0 if name == "e12-research-volume" else 2
    source = VOLUME.sub(lambda m: m[1].partition("\\else\n")[side], source)
    require(r"\ifdefined\ResearchVolume" not in source, "Unparsed conditional")
    require(not INPUT.search(source), "Unexpanded input")
    return source, inputs


def check(name):
    source, inputs = expanded_source(name)
    build = Path("build") / name
    log = build.with_suffix(".log").read_text()
    aux = build.with_suffix(".aux").read_text()
    for suffix in (".pdf", ".synctex.gz"):
        require(build.with_suffix(suffix).stat().st_size, (name, suffix))
    issue = re.search(r"^.*(?:Warning|Overfull|Underfull|Missing character|^!).*$", log, re.M)
    require(not issue, (name, issue[0] if issue else ""))
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    refs = re.findall(r"\\(?:eqref|ref|pageref|autoref)\{([^}]+)\}", source)
    bib = re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", source)
    cites = [key.strip() for group in
             re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", source)
             for key in group.split(",")]
    for definitions, uses in ((labels, refs), (bib, cites)):
        repeated = [key for key, count in Counter(definitions).items() if count > 1]
        missing = set(uses) - set(definitions)
        require(not repeated and not missing, (name, repeated, missing))
    numbers = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux))
    require(set(labels) <= numbers.keys(), (name, "labels missing from aux"))
    require(set(bib) == set(re.findall(r"\\bibcite\{([^}]+)\}", aux)), (name, "bibliography"))
    if name == "e12-arithmetic":
        require(set(cites) == set(bib), (name, "unused bibliography entries"))
        for key in ("thm:publication-main", "thm:marked-twelve-morita-full-faithfulness",
                    "lem:marked-linear-surjection", "thm:marked-global-minimal-normal-form",
                    "thm:marked-k3-open-immersion", "thm:marked-k3-geometric-surjectivity",
                    "prop:ams-arbitrary-arrows", "thm:ams-arbitrary-marked"):
            print(numbers[key], key)
    print(name, len(inputs), "inputs,", len(labels), "labels,", len(bib), "bibliography keys")
    return inputs


def main():
    selected = tuple(sys.argv[1:]) or ROOTS
    require(set(selected) <= set(ROOTS), ("Unknown root", selected))
    for name in selected:
        check(name)
    # Source ownership is inexpensive and is checked even for a partial build.
    roots = {name: expanded_source(name)[1] for name in ROOTS}
    sections = set((PAPERS / "sections").glob("*.tex"))
    require(set.union(*roots.values()) == sections, "Unaccounted section files")
    for path in sorted(sections):
        first = path.read_text().splitlines()[0]
        root = re.fullmatch(r"% !TeX root = \.\./([^/]+)\.tex", first)
        require(root and path in roots.get(root[1], set()), (path, first))
    print("PASS: labels, references, bibliography, root paths and build logs")


if __name__ == "__main__":
    main()
