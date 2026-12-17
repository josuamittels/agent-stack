# Art direction and production

Keep a review directory beside the project, outside the pack. Reuse existing project records. For one correction, retain only the applicable decisions and evidence.

## Establish visual authority

Apply the latest explicit feedback within its scope, then approved examples, the project direction, effective pack references and general defaults. Resolve conflicts with renderer constraints before editing. A favorite example can intentionally diverge from the original pack.

Before bulk work, record a short direction with atmosphere, fidelity and permitted departures. Sample neutral, material, interactive and warning ramps. Set light direction, value range, highlight and outline thickness, raised and recessed edges, corner construction, pixel scale, detail density, quiet space and exclusions. Describe observable differences. For example, reserve the brightest edge for enabled controls and remove ornamental fittings from neutral storage.

Freeze accepted sources, decoded component crops, rendered views and hashes. Track dependencies from each component to every consumer. Append decisions as records with ID, scope, source, rationale, protected properties, allowed variation, status and superseded decision. Apply a local correction locally. When a repeated construction caused the fault, update that shared rule and inspect every affected layout. Recompare regenerated approvals with their frozen predecessors. Preserve unaffected approved files byte for byte. Never infer approval from production progress.

## Plan before multiplying

Create one row per distinct design with purpose, nearest accepted example, fixed components, safe space, material, principal feature, supporting mechanism, optional accent and risk. Group states and genuine layout variants under their parent. Work within spec dependency order. Start with common components, then a representative and a difficult case per family before scaling.

Give each prominent mark a job. A press can show a basket with interlocking wicker bands and a juice channel. A cutting table can use angular crystal facets beside a scoring wheel. Glazed ceramic catches a narrow rim highlight. Parchment needs quiet fibers under writing. Remove a fitting that explains nothing or a decoration that resembles an available item. Keep storage neutral. For alternatives change the concept, such as a tool bench versus a measured drafting surface.

Automate exact placement and repeated construction. Draw the defining clusters individually. After each family, compare each composition with its closest reference and the strongest peer, then scan across families. Hide common frames and inventories when looking for duplicated silhouettes or patterns. Similarity flags prompt inspection. Retain justified repetitions. Rework the least convincing identity, distracting accent or weakest material read and repeat affected checks. Do not require per-batch approval unless requested.

## Review and gallery

Reopen actual exports. Record reviewed resource, binding, state, revision, scale, evidence type, observed issue and disposition. Count distinct designs reviewed separately from exported PNGs. Keep style conformity and artistic judgment outside numerical evaluation.

For substantial work create a local JSON array with one row per comparison or state. Run `python3 scripts/build_gallery.py review/gallery.json review/index.html` from the skill folder. Image paths are relative to the manifest. The HTML embeds local PNGs. Keep third-party references private unless cleared for distribution.

```json
[{"path":"mod/textures/gui/press.png","family":"kitchen","purpose":"extract juice","state":"populated (simulation)","size":[256,256],"status":"changed, runtime open","decision":"basket clear of the lower inputs","images":{"Default":"default.png","Effective":"effective.png","Previous":"previous.png","Current":"current.png"}}]
```

Include the actual resource ID and mod, raw sheet and useful crops, previous version for revisions, applicable views, limitations, review notes and approval source. Label missing references and inherited assets. Add a difference image for changed approvals. Search by space-separated terms and compare at whole-number zoom. Keep the manifest and fixture generation inputs for revisions.

## Preserve archive entries

Before direct editing, back up the original. Run `python3 scripts/check_archive.py working.zip > before.json` for the whole-file SHA-256 and per-entry payload hashes. Compare with the repository baseline if present. Separate inherited files, reference-only files, local edits and requested entries. Resolve overlapping edits before replacement.

Build a sibling candidate from the working archive. Prepare a JSON plan with `baseline` equal to the original archive SHA-256 and `changes` mapping only intended changed entry names to SHA-256 hashes of independently staged payloads or null for explicit deletions. Include directory entries if changed. Run `python3 scripts/check_archive.py working.zip staged.zip plan.json`. A mismatch, unsafe entry or duplicate blocks replacement. Reopen and verify changed images, paths, companions and active providers. Recheck the working hash immediately before atomic replacement. Keep the backup until verification finishes.

For authorized Git delivery, build a separate candidate from the intended Git baseline with only reviewed changes. Check against that baseline and independently inspect the committed blob. Preserve local-only edits in the working copy. A binary diff alone cannot establish scope.
