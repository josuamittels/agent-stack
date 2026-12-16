import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

const template = readFileSync("src/skills/record-evidence/templates/SITEMAP.md", "utf8");
const captures = [...template.matchAll(/!\[(\S+) (\w+) — [^\]]+\]\(([^)]+)\)/g)];

test("the page and same-page step examples each include all three sizes", () => {
  for (const id of ["P001", "F01-S02"]) {
    const views = captures.filter(match => match[1] === id).map(match => match[2]);
    assert.deepEqual(views.sort(), ["desktop", "mobile", "tablet"]);
  }
});

test("each example screenshot has its own page, step and view path", () => {
  const paths = captures.map(match => match[3]);
  assert.equal(new Set(paths).size, paths.length);
  for (const [, id, view, path] of captures) {
    const prefix = id === "P001" ? id : "P001-" + id;
    assert.equal(path, `sources/${prefix}-${view}.png`);
  }
});
