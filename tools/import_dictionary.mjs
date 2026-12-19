// SPDX-License-Identifier: Apache-2.0
// Import fuzzydocs' Enterprise Business Dictionary into canon/glossary/enterprise-business-dictionary.json, unchanged in
// content, in named fields:
//
//     node tools/import_dictionary.mjs <path to a fuzzydocs checkout>
//
// The dictionary lives in fuzzydocs as code (src/page/interface/terms/enterprise.js, one data file per subject area);
// this writes the same terms as data. Then record the commit in PROVENANCE.md and the new checksums in
// canon/CHECKSUMS.sha256 (docs/adr/0001).
import { writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const from = process.argv[2];
if (!from) {
  console.error("usage: node tools/import_dictionary.mjs <path to a fuzzydocs checkout>");
  process.exit(2);
}
const m = await import(pathToFileURL(resolve(from, "src/page/interface/terms/enterprise.js")).href);
const list = (s) => (s ? s.split(/;\s*/).filter(Boolean) : []);
const terms = [];
for (const [part, areas] of m.ENTERPRISE_PARTS) {
  for (const [area, subjects] of areas) {
    for (const [subject, entries] of subjects) {
      for (const [name, korean, synonyms, definition, formula, references, note, ko] of entries) {
        const term = { part, area, subject, term: name, korean, synonyms: list(synonyms), definition };
        if (formula) term.formula = formula;
        if (references) term.references = list(references);
        if (note) term.note = note;
        if (ko) {
          term.ko = { definition: ko.about, note: ko.note || undefined, sources: ko.sources || [] };
          if (ko.std) term.commonStandard = { term: ko.std.term, abbreviation: ko.std.abbr, domain: ko.std.domain || undefined, basis: ko.std.basis };
        }
        terms.push(term);
      }
    }
  }
}
if (terms.length !== m.ENTERPRISE_COUNT) throw new Error(`${terms.length} terms read, the dictionary counts ${m.ENTERPRISE_COUNT}`);
const out = {
  name: "Enterprise Business Dictionary",
  about: "One English and Korean dictionary of a company's business, its finance and risk, and an insurer's business, " +
    "in three parts, subject area › subject › term. Definitions follow ISO/IEC 11179-4 and ISO 704; Korean names are " +
    "the official ones where there is one; commonStandard maps a term to the Korean 공공데이터 공통표준. One concept, one " +
    "term: no name, Korean name or synonym belongs to two terms.",
  count: terms.length,
  terms,
};
const path = new URL("../canon/glossary/enterprise-business-dictionary.json", import.meta.url);
writeFileSync(path, JSON.stringify(out, null, 1) + "\n");
console.log(`${terms.length} terms written`);
