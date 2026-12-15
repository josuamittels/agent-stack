import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { parse } from "yaml";

test("prose workflows invoke Write directly and ship it as a dependency", () => {
  const { skills } = parse(fs.readFileSync("src/catalog.yaml", "utf8"));
  // The router selects a workflow. Questions and numeric conversions have no document to draft.
  const exceptions = new Set(["skill-issue", "ask-user-question", "convert-colour", "write"]);
  for (const [name, entry] of Object.entries(skills)) {
    if (exceptions.has(name)) continue;
    const source = fs.readFileSync(`src/skills/${name}/SKILL.md.tmpl`, "utf8");
    if (/^status: "draft"$/m.test(source)) continue;
    assert.ok(entry.required.includes("write"), name);
    assert.match(source, /\]\(\.\.\/write\/SKILL\.md\.tmpl\)/, name);
  }
});
