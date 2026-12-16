"""Build and validate the candidate using only the Python standard library."""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "business-analysis-documentation"
PACKAGE = ROOT / "ba-documentation-claude-upload.zip"
WORD = {"UD", "BRD", "FRD", "SRS", "PRD", "SoW"}
EXCEL = {"API_Data_Mapping", "Ballpark_WBS", "Gap_Analysis", "RFP_Queries", "RTM", "UAT"}
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def build():
    with zipfile.ZipFile(PACKAGE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in sorted(SKILL.rglob("*")):
            if p.is_file():
                info = zipfile.ZipInfo(p.relative_to(ROOT).as_posix(), (2026, 12, 16, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                z.writestr(info, p.read_bytes())

def validate():
    skill = (SKILL / "SKILL.md").read_text()
    require(skill.startswith("---\nname: business-analysis-documentation\n"), "Invalid skill name")
    fm = skill.split("---\n", 2)[1]
    require('version: "1.1.0"' in fm and "author: Rachit Goyal" in fm, "Metadata mismatch")
    desc = re.search(r"^description: (.+)$", fm, re.M)
    require(desc and len(desc[1]) <= 1024, "Invalid description")
    links = 0
    for p in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", p.read_text()):
            if target.startswith(("https://", "http://", "#", "mailto:")):
                continue
            dest = (p.parent / target.split("#")[0]).resolve()
            require(dest.is_relative_to(ROOT) and dest.exists(), f"Broken local link: {p.name}: {target}")
            links += 1
    domains = list((SKILL / "references/domains").glob("*.md"))
    require(len(domains) == 9, "Expected eight guides plus index")
    print(f"PASS: metadata, {links} local links, eight domain guides")
    for ext, expected, sub in [("docx", WORD, "word"), ("xlsx", EXCEL, "excel")]:
        files = list((SKILL / "assets" / sub).glob(f"*.{ext}"))
        require({p.stem for p in files} == expected, f"Incorrect {ext} inventory")
        for p in files:
            with zipfile.ZipFile(p) as z:
                require(z.testzip() is None, f"Corrupt {p.name}")
                require("[Content_Types].xml" in z.namelist(), f"Invalid package {p.name}")
                if ext == "docx":
                    doc = ET.fromstring(z.read("word/document.xml"))
                    require(len(doc.findall(".//" + W + "tbl")) == 2, f"Missing editable tables: {p.name}")
                    require("Status: Draft" in "".join(doc.itertext()), f"Missing draft label: {p.name}")
                else:
                    sheet = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
                    tables = [n for n in z.namelist() if re.fullmatch(r"xl/tables/table\d+.xml", n)]
                    require(len(tables) == 1, f"Missing table: {p.name}")
                    table = ET.fromstring(z.read(tables[0]))
                    names = [e.attrib["name"] for e in table.iter(S+"tableColumn")]
                    require(len(names) >= 8 and len(names) == len(set(names)), f"Invalid columns: {p.name}")
                    require(sheet.find(".//"+S+"pane") is not None, f"No frozen header: {p.name}")
                    dvs = list(sheet.iter(S+"dataValidation"))
                    require(len(dvs) == (1 if p.stem == "UAT" else 0), f"Unexpected dropdowns: {p.name}")
                    if p.stem == "UAT":
                        require(names[4] == "Priority" and dvs[0].attrib["sqref"] == "F7:F24", "UAT dropdown misplaced")
                        require({"Actual result", "Execution status"}.issubset(names), "Missing UAT tracking fields")
                    if p.stem == "Ballpark_WBS":
                        require({"Estimate", "Estimate unit"}.issubset(names), "Missing estimate fields")
                    for cell in sheet.iter(S+"c"):
                        row = int(re.search(r"\d+$", cell.attrib["r"])[0])
                        if row >= 7:
                            require(not any(e.tag in {S+"v", S+"is", S+"f"} and (e.text or len(e)) for e in cell), f"Prefilled data: {p.name} {cell.attrib['r']}")
    print("PASS: 6 DOCX and 6 XLSX, editable tables, blank entries and dropdown rules")
    cases = list((ROOT / "examples").glob("*/case-study.md"))
    require(len(cases) == 3 and all("synthetic" in p.read_text().lower() for p in cases), "Synthetic case inventory")
    ev = json.loads((ROOT / "evaluations/scenarios.json").read_text())
    require(len(ev) == 50 and len({x["id"] for x in ev}) == 50, "Evaluation inventory")
    require(all(x["prompt"].strip() and x["expected"].strip() and x["category"].strip() and x["status"] in {"not_run", "pass", "fail"} for x in ev), "Invalid scenario")
    print("PASS: three synthetic cases, 50 unique evaluation definitions; live outcomes not assessed")
    with zipfile.ZipFile(PACKAGE) as z:
        expected = {p.relative_to(ROOT).as_posix(): p for p in SKILL.rglob("*") if p.is_file()}
        require(z.testzip() is None and set(z.namelist()) == set(expected) and len(z.namelist()) == len(expected), "ZIP inventory mismatch")
        require(all(z.read(n) == p.read_bytes() for n,p in expected.items()), "ZIP content mismatch")
    print(f"PASS: ZIP integrity and byte equality for {len(expected)} packaged files")
    print("Structural validation passed. Behavioral tests require a Claude environment.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", action="store_true")
    args = parser.parse_args()
    if args.build:
        build()
    validate()
