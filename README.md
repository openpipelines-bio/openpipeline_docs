# openpipeline_docs

Source of the documentation site for the **OpenPipelines** ecosystem, published
at <https://openpipelines.bio>. It covers single-cell (`openpipeline`) and
spatial (`openpipeline_spatial`), plus the cross-cutting `openpipeline_qc`,
`openpipeline_rapids`, and `openpipeline_composed` packages.

Every push to `main` is rendered with Quarto and deployed to GitHub Pages by
`.github/workflows/publish.yml`. This site replaces the previous website
([`openpipelines-bio/website`](https://github.com/openpipelines-bio/website),
now archived).

## Why a rebuild

The previous docs mixed a single guided path with dev-facing detail, the narrative
had drifted from the code (broken component links, renamed workflows), and the
reference was one flat 150-row table. This site reorganizes around the
[Diátaxis](https://diataxis.fr) model and unifies all five packages into one
information architecture, with the package surfaced as a **facet** rather than a
separate silo.

## Structure

```
_quarto.yml          site config: navbar, per-package reference sidebar
theme.scss           palette derived from the logo green (#70d287)
index.qmd            landing page (single-cell + spatial flows)
get-started/         tutorial: guided first run (Local / Seqera / Viash Hub)
guides/              task-oriented how-tos
concepts/            explanation: MuData, Viash, param_list, pipeline model
reference/           AUTO-GENERATED per package (see below), do not hand-edit
  openpipeline/
  openpipeline_spatial/
  openpipeline_qc/
  openpipeline_rapids/
  openpipeline_composed/
contributing/        how to add components / pipelines / tests
data/packages.yaml   package registry read by the generation scripts
scripts/             reference post-processing and other site tooling
```

## Building locally

Requires [Quarto](https://quarto.org).

```bash
quarto preview      # live preview on http://localhost:4200
quarto render       # build to _site/
```

## Reference generation

The `reference/<package>/<version>/` folders are **generated, not written by
hand**. `.github/workflows/generate-reference.yml` runs every Monday and can be
started manually (`workflow_dispatch`). For each package in `data/packages.yaml`
it looks up the latest release tag on Viash Hub. If that version is not in
`reference/` yet, it:

1. clones the package at that tag and runs
   `viash-io/viash-actions/pro/generate-documentation-qmd` on its built `target/`,
2. post-processes the pages with the scripts in `scripts/`, and
3. opens a PR ("Add reference for new package versions") with the new version
   folder.

Older versions stay in place, so the reference pages can switch between
versions. This keeps the reference from drifting from the package configs.
