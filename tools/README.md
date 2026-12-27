# Developer tools

## Direct external learning acceptance (#92)

The optional [external-learning controller](check_external_learning.py) runs two
real routes: supplied graph to scikit-learn, and three inclusive filtration stages
to scikit-learn. The [Rust exporter](reference/learning_handoff.rs) borrows existing
`SimplicialComplex`/`SimplicialStage` APIs and signed boundaries. It neither calls
PH nor builds a clique complex. No Cargo dependency or production API is added.
This bounded application example consumes raw graph/coordinate inputs;
[#111](https://github.com/Aequiludium/cocycle-rs/issues/111) retains ownership of
persistent spectral features and their learning connection.

Use Rust 1.91+ and Python 3.10+. The learning interpreter requires
`numpy==2.2.6 scipy==1.15.3 scikit-learn==1.7.2 threadpoolctl==3.6.0 joblib==1.6.0`.
Only the independent original-data oracle/controller requires `gudhi==3.12.0`.
The following combined environment is convenient for the complete acceptance run:

```sh
python3 -m pip install numpy==2.2.6 scipy==1.15.3 scikit-learn==1.7.2 threadpoolctl==3.6.0 joblib==1.6.0 gudhi==3.12.0
cargo build --locked --release
rustc --edition 2024 -D warnings -C opt-level=3 tools/reference/learning_handoff.rs --extern cocycle=target/release/libcocycle.rlib -L dependency=target/release/deps -o target/learning-handoff
python3 tools/check_external_learning.py --worker target/learning-handoff --output target/external-learning-001
COCYCLE_LEARNING_WORKER="$PWD/target/learning-handoff" python3 -m unittest discover -s tools -p 'test_check_external_learning.py'
```

On Windows append `.exe` to the worker and use
`$env:COCYCLE_LEARNING_WORKER = (Resolve-Path target/learning-handoff.exe).Path`
before the unit-test command. `--python PATH` selects the separate consumer
interpreter, which needs only the five learning packages. Standard-library test
discovery skips optional real-process cases without their packages/worker. The
`External learning routes` reference job also runs the Rust worker's colocated error
tests and uses a separate learning-only environment with GUDHI absent.

The external runtime accepts only `records.jsonl` and `manifest.json`. The manifest
contains sample IDs/order, source snapshots, a shared ascending vertex-ID universe,
the stage grid, labels and split keys, without per-cell births or coordinate
values. Each exported record declares its own ordered 0/1-cell bases, signed
incidence boundary and supplied vertex coordinates. The consumer validates that
record shape, incidence and identities, then encodes only its declared values.
Original data remains in `fixture.json` for `validate_export` and GUDHI to
independently check the source truth; the model process never opens that file or
calls the oracle.
For a standalone replay in the learning-only environment:

```sh
python3 tools/check_external_learning.py --consume target/external-learning-001/records.jsonl --manifest target/external-learning-001/manifest.json --result target/external-learning-001/replayed-predictions.json
```

This replaces the example's previous `--fixture` consumer argument with
`--manifest`; it is a tooling-protocol change, not a Rust public API change.

The fixed seed is 92. Thirty-two synthetic graphs use six nonconsecutive original
vertex IDs and two supplied coordinate channels. Twenty-four sample IDs train
and eight are held out; all selections of one sample stay together. Labels mean
presence of edge `(10,35)`, so prediction is a deliberately simple execution
check, not a generalization or TDL accuracy result. The coordinate nuisance
values and other edges do not define the label. Vertex 90 is isolated and born
at 1; stages `[-2,0,1]` include an empty stage and tied edge insertions.

The UTF-8 JSONL exchange retains sample order, source snapshot, original ordered
vertex/edge bases, signed integer incidence, explicit shapes (including `[0,2]`
features and `[0,0]` incidence), feature meaning/units and selection coverage.
This is an example protocol, not a public serializer. The model uses an explicit
fixed vertex universe: six presence bits, twelve supplied coordinates, and
fifteen upper-triangle adjacency entries. Missing vertices have zero coordinate
slots with a separate presence mask. These give 33 columns for the graph and
99 for the ordered three stages. Filtration values, labels, IDs, and snapshots
are not numeric model inputs. Stage encoding does not require spectral or PH
features, and introduces no new library feature algorithm.

The external Python process fits `StandardScaler` on training samples only and
`LogisticRegression(C=1, solver=lbfgs, max_iter=200)` with one numerical thread.
Labels and returned predictions deliberately use different wire orders. Complete
key joins reject missing, duplicate, or foreign samples/stages; source, feature
row order, incidence signs, degree availability, shapes, nonfinite values and
returned input hashes are checked. A complete basis permutation is legal when
its coordinates and incidence follow it. Predictions and reported accuracy are
checked again by scalar float64 forward replay and a held-out key join, with
absolute tolerance `1e-12` for this bounded 33/99-column calculation. Independent
training-only mean/variance checks exclude test-set normalization leakage.
GUDHI checks the supplied topology and each sublevel set, without computing PH.

The output directory must be new. `fixture.json`, `manifest.json`, `input.txt`, `records.jsonl`,
`predictions.json` and `report.json` retain source/base SHA, dirty state, source
and binary hashes, input/output hashes, package/toolchain versions, commands,
counts, dimensions and results. Each process retains stdout, stderr, exit code,
timeout and wall time. Windows additionally records absolute process peak
working set (runtime, parsing and output included); other platforms report null.
Fit/predict times are separate from process startup and export. A single serial
smoke measurement is a cost snapshot, not a speedup or scaling comparison.
Failures retain a failure report and logs, never a success marker; timeouts kill
the direct child. Python import/setup failures and interrupted hosts can still
prevent a complete report. This tool does not manage arbitrary process trees.
The trusted Rust fixture worker additionally rejects input above 1 MiB or 128
samples in total (besides 64 vertices, 2016 edges and 16 scales per sample).
Oversized or invalid input can leave partial stdout, but a nonzero exit always
rejects the export. The concrete stage carries its own source owner, and export
returns an error for missing/nonfinite features or missing boundary coordinates.

Scope is bounded to small unweighted undirected graphs with supplied coordinates
and a shared ordered vertex universe/grid. It does not deliver a general tensor
binding, TopoModelX integration, persistent-spectrum handoff, full-dataset
training, automatic feedback, deployment, or a stability/generalization claim.
CI, review, merge and release remain separate from local route acceptance.

## Spectral validation tools

The maintained resource snapshots for [persistent Laplacians](../benches/reports/persistent-laplacian-resources.md),
[Dirac](../benches/reports/dirac-resources.md), [Hodge](../benches/reports/hodge-resources.md) and
[spectral features](../benches/reports/spectral-feature-resources.md) record
measured revisions, limits and adverse cases.

The optional [spectral resource controller](benchmark_spectral_resources.py)
runs at least ten fresh serial Windows processes per declared cell, retains one
discarded warmup and a seeded cell order, and records solve/preparation times,
whole-process wall time, absolute peak working set, failures and immutable source
identities. Commit measured code first. Supply a JSON list of explicit fixture
descriptions, commands, independent expected values and tolerances through
`--specification PATH --output NEW_DIRECTORY`. Specifications and raw outputs stay
under ignored `target/benchmarks/commit-<sha12>/spectral-resources/run-<NNN>/`.
See the [performance reporting rules](../benches/reporting.md): these resource
snapshots do not establish native cross-library rankings or general speedups.

These tools are outside the Rust library and crate package. See
[contribution rules](../CONTRIBUTING.md) and [benchmark navigation](../benches/README.md).

## Ordinary HeCS reproduction

`reproduce_hecs.py` implements the bounded ordinary q=1 upper-Hodge experiment
from [Issue #150](https://github.com/Aequiludium/cocycle-rs/issues/150).
It is experiment infrastructure; the bounded library terminal is documented in
the [Hodge guide](../docs/guides/hodge-laplacian.md#bounded-ordinary-triangular-hecs-solve).
Persistent/eigensolver integration is separate. The mathematical source is Savostianov,
Tudisco and Guglielmi, [arXiv:2401.15492v1](https://arxiv.org/abs/2401.15492v1),
PDF Algorithms 5.1/6.1 (physical pages 10/15), Sections 6.2, 7.1 and 7.3.
The PDF SHA-256 is
`20f7fa2ba91d308a97b1ad98f9d688a4a6ae00ce630bd457dd9e71f1e6c6d537`.

Keep downloaded sources and generated evidence under ignored `target/`:

```sh
python3 -m venv target/hecs-venv
target/hecs-venv/bin/python -m pip install numpy==2.2.6 scipy==1.15.3 gudhi==3.11.0
git clone https://github.com/COMPiLELab/HeCS target/hecs-author
git -C target/hecs-author checkout cd4d23e5d53900ece219fc0cdafc5c5e1eb81bf3
curl -L https://arxiv.org/pdf/2401.15492v1 -o target/hecs-paper.pdf
target/hecs-venv/bin/python tools/reproduce_hecs.py --output target/hecs-round1 --author-source target/hecs-author --paper target/hecs-paper.pdf --julia /path/to/julia
```

On Windows the venv interpreter is `Scripts/python.exe`; the tested author
runtime is Julia 1.10.10. The adapter uses only its LinearAlgebra, SparseArrays
and SHA standard libraries with one BLAS thread. It checks source hashes and
includes the unchanged pinned files; it does not run the plotting/large loops
or install their unrelated packages. No author source is redistributed; a
top-level license was not verified. Rust and Python implement the mathematics
independently. `--fixtures PATH` replays saved JSON and `--case NAME` restricts a
diagnostic run. Every output directory must be new.

Both direct heavy selection and Section 6.2's preliminary 2-core peeling are
exercised. The complete original vertex/edge skeleton stays in each fixture.
Weight-descending order uses original triangle ID to resolve ties. Python/Rust
choose the smallest free edge, while Julia's Set may choose another valid one;
each certificate is replayed independently from vertex containment. Save every
trial, rejection, selected triangle, collapse, permutation and factor. With
`B=boundary_2`, weights mean `U=B diag(w) B^T`, never `B diag(w^2) B^T`.

The compact factor is `C=(B[:,T] diag(sqrt(w[T])))[edge_order,:]`, shape m by r,
with a nonsingular lower triangular r by r leading minor. Its weighted Gram
identity and selected rank are checked independently. For the weighted shell
`w=[1,2,4,8]`, faces 1,2,3 (zero-based IDs) are retained; `B0=B1-B2+B3` also gives
an independent analytic active-matrix check. The ambient m by m upper Hodge is
singular: only the r by r matrix `C+ U_permuted C+^T` is solved. A dense SVD oracle
checks both the original equation and the lifted minimum-norm HeCS solution.
GUDHI corroborates supported topology and simplex counts, never real spectra.

The real-projective-plane control has rational rank 10, but heavy selection has
rank 9. It must return `rank_loss`, rather than solve an incomplete active space.
The Rust worker certifies image coverage by checked i128 unit-triangular solves
and exact reconstruction of every original boundary column in every edge row.
Overflow rejects the certificate. Its dense active Gram solve rejects ambiguous
pivots; it adds no ridge and performs no fallback to the ambient inverse.

CGLS starts at zero. Identity, diagonal and HeCS use the same compatible original
RHS and fresh `||Ux-b||2 / max(1,||b||2) <= 1e-9` stopping target, with at most 4000
iterations. The diagonal scale is `1/sqrt(Uii)` for positive entries, identity
for zero entries. It may produce a different kernel component; compare its
solution modulo ker(U). HeCS uses the Moore-Penrose lift. Traces retain iterates,
alpha/beta/gamma and original/normal/recursive residuals. Zero RHS, breakdown,
iteration limit and nonfinite arithmetic have explicit outcomes. The author's
zero-RHS nonfinite result and empty-collapse exception are retained as source
limitations. The adapter separately records that the README's `Perm` orientation
and acceptance-order triangle lookup need not yield a triangular factor; the
paper's explicit row/column indexing is the parity target.

After Round 1 passes, compile the independent Rust worker and replay those bytes:

```sh
rustc --edition 2024 -D warnings --test tools/reference/hecs.rs -o target/hecs-tests
target/hecs-tests
rustc --edition 2024 -D warnings -C opt-level=3 tools/reference/hecs.rs -o target/hecs
target/hecs-venv/bin/python tools/reproduce_hecs.py --parity-from target/hecs-round1 --rust-worker target/hecs --output target/hecs-round2
```

For Round-2 library parity, build the public example and replay the SAME saved
inputs with `--native-worker` (the standalone worker can also be supplied):

```sh
cargo build --locked --release --example hecs
target/hecs-venv/bin/python tools/reproduce_hecs.py --parity-from target/hecs-round1 --native-worker target/release/examples/hecs --output target/hecs-native-parity
target/hecs-venv/bin/python tools/reproduce_hecs.py --check-native --native-worker target/release/examples/hecs --output target/hecs-native-controls
```

`--check-native` regenerates the independent rational/analytic/SVD/GUDHI
controls for CI and saves them with actual dependency/source identities. It
does not execute Julia or claim a new author-program replay. Native rank loss
is an explicit library error, while successful factors, active matrices,
solutions and original residuals are compared with the independent oracle.

Worker stdin is whitespace-separated: `n m t peel`, m increasing vertex pairs,
t increasing vertex triples followed by positive finite weights, and m finite
RHS entries. Vertex IDs are in `0..n`; duplicate simplices, missing lower edges,
trailing input and limits n>256, m>512, t>1024 are rejected. `peel` is 0 or 1.
The standalone reference does not expose library execution controls. The native
terminal adds checked shared execution budgets and per-buffer entry caps;
neither route provides an aggregate memory quota. Existing Hodge/Dirac spectral
wrappers retain their behavior.

The only Round-3 candidate is `--adjacency` on the worker: dynamic adjacency sets
replace rescanning for free edges. Round-2 parity checks both paths against the
same certificates/factors/active matrices/statuses and original residuals. For
a measured comparison, commit the worker/controller first, then run:

```sh
target/hecs-venv/bin/python tools/reproduce_hecs.py --compare-from target/hecs-round1 --rust-worker target/hecs --samples 10 --output target/hecs-collapse-comparison
```

The paired serial experiment retains one warmup and ten fresh-process samples
per route on nine regenerated enriched triangulations and both peeling modes.
Seed 150 fixes points, deleted/added edges, triangle weights and sample order;
all arrays are exported. These are smaller Section 7.3-style inputs, not the
authors' original data. Incomplete Cholesky is not run, so the comparison is
narrower than the paper. Phase timings, factor nnz and failures are retained;
process startup, I/O and final JSON export are outside worker timings. Dense
reference costs and diagnostic trace construction are included. Peak process
memory, amortized reuse and persistent inner/outer adaptation are unmeasured.
No general speedup, sparse-scaling, production adoption or persistent guarantee
follows from this experiment. Run source/document checks, the Python tool tests,
standalone rustfmt/rustc tests and Rust MSRV checks for changes to this path.

## Point-set Hausdorff reference checks

Build actual Rust fixtures, then verify the exported coordinates and results:

```sh
cargo run --locked --release --example hausdorff -- --fixtures > target/hausdorff.jsonl
python tools/check_hausdorff.py target/hausdorff.jsonl --references
```

The checker requires all 90 pair records (five hand cases, 80 seeded ordinary
cases, five numerical stress cases) and the identified sample matrix. Exact
rational squared distances and 120-digit Decimal roots supply independent
expectations. All 85 non-stress cases, including the five hand cases, also require
SciPy directed Hausdorff and GUDHI k=1, eps=0 cKDTree checks. The latter reuses
SciPy; it is not an independent library core. The five stress cases are excluded
from those external checks and are checked only against the high-precision
expectation, retaining explicit overflow/underflow limits. There is no absolute
tolerance that could hide tiny nonzero distances. The checker reports versions,
fixture/source hashes and exclusions. The reference workflow pins NumPy 2.2.6, SciPy 1.15.3 and
GUDHI 3.12.0. Without `--references`, all standard-library checks still run.
Missing requested dependencies or any mismatch fail the command.

`cargo run --locked --release --example hausdorff -- --measure` emits exploratory
pair/matrix timings and retained numeric/ID byte counts. It excludes input
generation and view validation, includes matrix ID copying/allocation, and does
not claim comparative speedups. Record source fingerprints and dirty state;
whole-process memory additionally includes input, runtime and executable costs.

## Comparison-route replay

```sh
cargo run --locked --release --example comparison_routes > target/comparison-routes.jsonl
python tools/check_comparison_routes.py target/comparison-routes.jsonl --references
```

Three required records preserve operand IDs, source snapshots, units and declared
alignment. Independent rational Hausdorff and tiny matching enumeration check the
sample matrix, six matching values, conversions and scalar consumers. GUDHI
recomputes all four actual PH diagrams from the exported points/cells; essential
endpoints and multiplicity are retained. The fixed-key filtration sup value is
checked independently of source-local ID order. Missing routes, changed identities,
wrong units/domains, altered conversions and scalar outputs fail the checker.

The native diagram-distance reference job additionally passes `--topp PATH --topp-build
PATH` to replay the six matching values with its freshly built pinned Topp
worker in baseline mode. The checker requires the recorded binary SHA256 and
revision before invocation and retains each worker output. This reuses the
existing native build; it does not introduce another matcher or runtime dependency.
Ripser cannot consume the supplied triangle filtration, so GUDHI and the existing
separate Rips regression job retain their respective supported scopes.

The existing Hodge checker also accepts `--path-convergence`: it records
independent SciPy identity, inverse-diagonal and shifted-tridiagonal-inverse
controls on the 1024-node path against its complete analytic spectrum, using the
same SplitMix64 starting span. Warnings and incomplete lookahead convergence
remain explicit; these controls are numerical diagnosis, not native timing.

## Spectral reference CI

The `Real Hodge reference comparisons` CI job requires `--iterative
--toponetx PATH --perslap PATH --gudhi` on fresh Rust example output. It checks
matrices, actions, dense eigenpairs and matrix-free Ritz pairs against independent
NumPy/rational expectations, unchanged pinned TopoNetX and perslap functions on
their supported subsets, and GUDHI field-101 topology. Unsupported reference
degrees and the RP2 real/F2 distinction remain explicit.

The job uses Python 3.12 with NumPy 2.2.6, SciPy 1.15.3 and GUDHI 3.12.0.
The `Persistent spectral feature reproduction` CI job additionally runs the
focused numerical tests and complete pinned-author reproduction: 160 worked pair
comparisons, independent SVD/exact ranks, GUDHI topology, the original feature
loop, the Rust persistent-spectral worker and both group-held-out random-forest
experiments. It also uses scikit-learn 1.7.2 and threadpoolctl 3.6.0. Full datasets
and new-family generalization remain outside this reproduction.

The `Real persistent Laplacian reference comparisons` CI job requires
`--components --gudhi --reference-python PATH` on a freshly built release worker.
It checks all 1,114 stage pairs against independent rational/NumPy Schur and
restricted-boundary SVD expectations, including upper/lower actions, spectra,
orthogonality and fixed-endpoint results. The pinned author's Schur function
runs on its supported subset; GUDHI supplies the declared finite-field topology
checks, including the explicit RP2 field counterexample. The larger optional
MATLAB author-data replay and performance experiments remain separate.

The `Real Dirac reference comparisons` CI job requires `--pairs --toponetx
PATH --gudhi` on every push and pull request. It builds a fresh release worker,
checks all fourteen fixtures with NumPy, executes the fixed TopoNetX methods on
their supported subset and corroborates complete torsion-free kernels with
GUDHI F3. Empty/truncated reference exclusions remain explicit in the report.

The job uses Python 3.12 with NumPy 2.2.6, SciPy 1.15.3 and GUDHI 3.12.0.
External sources are checked out at the exact revisions linked in the relevant
oracle documentation; no runtime dependency is added. Explicitly requested
missing packages or comparisons fail the job.

The artifacts named `dirac-reference-<sha>-<attempt>`, `hodge-reference-<sha>-<attempt>`,
`persistent-laplacian-reference-<sha>-<attempt>` and
`persistent-spectral-reference-<sha>-<attempt>` retain the actual
checkout SHA, event/run identity, reference commits and source hashes, dependency
versions, Rust outputs and comparison results/logs, including failure evidence.
Artifacts are uploaded even when a comparison fails and expire after 14 days.
These are numerical correctness checks; finite-field corroboration, supported
external function subsets and bounded learning controls do not establish exact
real topology, whole-package compatibility or performance rankings.

## Real persistent Laplacian reproduction

[compare_persistent_laplacians.py](compare_persistent_laplacians.py) compares the
release [example worker](../examples/persistent_laplacian.rs) with independently
assembled signed boundaries, NumPy Schur and SVD nullspace computations, exact
rational restricted-domain matrices and real persistent ranks. NumPy is required;
`--gudhi` adds finite-field corroboration on declared torsion-free examples only.
These dependencies remain outside the Rust runtime.

The local reproduction used Python 3.10.11, NumPy 2.2.6, SciPy 1.15.3 and
GUDHI 3.12.0. Create an isolated oracle environment for the same package versions:

```sh
python3 -m venv target/persistent-oracle-venv
target/persistent-oracle-venv/bin/python -m pip install numpy==2.2.6 scipy==1.15.3 gudhi==3.12.0
cargo build --locked --release --example persistent_laplacian
target/persistent-oracle-venv/bin/python tools/compare_persistent_laplacians.py --worker target/release/examples/persistent_laplacian --output target/persistent-run-001 --gudhi --benchmark
```

On Windows use `target/persistent-oracle-venv/Scripts/python.exe` and append
`.exe` to the worker path. Outputs must be new. Fixtures, raw worker results,
matrix/spectral errors and adverse timings remain under the output directory.
`--reference-python PATH` evaluates only the fixed external Python
`schur_complement` function, without importing its application dependencies.
The optional benchmark measures matrix construction for identical start/target
pairs, excluding source preparation and spectrum computation. Process elapsed
time and Windows peak working set are recorded separately; the latter includes
the process baseline and is not allocation peak. Linux peak measurement needs
an isolated resource harness. No timing threshold is an ordinary unit test.

Add `--components` to verify the independent upper/lower matrices, actions and
spectra, as well as fixed-endpoint upper results. The oracle checks U+D against
the full operator, UD=DU=0, and the nonzero spectral union with zero multiplicity
determined by independent exact rational ranks. It does not substitute numerical
threshold ranks for these exact fixture ranks. The recorded `component_pairs`
and per-pair component errors distinguish this coverage from full-only replay.

`--reference-matlab DIR` verifies the Git blobs of the author's fixed
`ebff6e3ad6f5eb90eb8058e4f5567755b62f0c3e` sources, 35-point input and
precomputed q=2 boundaries. It recovers the original 580 oriented K-triangle
labels, matches Rust coordinates, replays the least-norm Schur formula with
SciPy, compares both routes and eigenvalues, and checks the rebuilt skeleton
with GUDHI. It needs SciPy/GUDHI and an explicit worker storage override already
present in the example. This is author-data/formula replay, not execution of
MATLAB or Dionysus. Original `.m`, `Point.txt` and `.mat` files stay under ignored
artifact storage; no dependency or reference code enters the Rust runtime.

To prepare the optional author-data replay, keep a pinned reference checkout
under `target/`. Its root must contain `SchurComp.m`, `persistLap.m`,
`boundary.py`, `VR_persistLap.m`, `Point.txt`, `q1Boundary.mat` and `qBoundary.mat`;
the controller rejects any of these files whose Git blob identity differs.

```sh
git clone https://github.com/ndag/Persistent-Laplacian.git target/persistent-matlab-reference
git -C target/persistent-matlab-reference checkout --detach ebff6e3ad6f5eb90eb8058e4f5567755b62f0c3e
target/persistent-oracle-venv/bin/python tools/compare_persistent_laplacians.py --worker target/release/examples/persistent_laplacian --output target/persistent-author-run-001 --gudhi --reference-matlab target/persistent-matlab-reference
```

The optional Python subset can be downloaded from the
[fixed MIT reference](https://github.com/tomogwen/persistentlaplaciandatascience/blob/b36b080f739653d84284f3f7ca9ccea5fad286ae/src/perslap.py)
to `target/persistent-python-reference.py`, then supplied with
`--reference-python target/persistent-python-reference.py`. This runs only
`schur_complement`; it does not validate the reference application's pair,
feature or learning pipeline. Outputs also freeze the actual worker and controller,
preserving the worker's POSIX executable permissions, and record the worker hash;
preserve these together with the result JSON. The reference CI job runs a POSIX
regression that launches the frozen worker and checks retained failure output.

## Native cross-library benchmarks

Use [benchmark_native.py](benchmark_native.py) for Cocycle, GUDHI C++ and upstream
Ripser C++. Python's standard library orchestrates separate native executables;
no Python TDA binding is imported into the measured computation. Source setup,
commands and artifacts are documented in the [native guide](../benches/native/README.md),
with execution rules in the [H0/H1 protocol](../benches/protocol.md). The separate
[Rips pipeline suite](#rips-workflow-resources) measures broader public workflows.
These suites and the [distance suite](#diagram-distance-correctness-and-ablations)
follow the shared [reporting rules](../benches/reporting.md).

[build_native.py](build_native.py) verifies pinned sources and compiles workers.
[benchmark_inputs.py](benchmark_inputs.py) owns deterministic fixture generation,
shared with historical controllers without sharing their Python worker path.

## Critical-set performance and persistence context

[benchmark_critical_sets.py](benchmark_critical_sets.py) runs native sparse,
pinned dense and Oineus critical-set queries on Linux/WSL. It also measures
concrete/generic persistence, requested cycles, the internal reference reducer,
and the implicit flag path on compatible inputs. Different requested outputs
remain separate comparison scopes. The [critical-set guide](../benches/optimization/README.md)
owns baseline availability, setup, deterministic fixtures, timing and validation.

## Diagram-distance correctness and ablations

[compare_distances.py](compare_distances.py) checks bottleneck/L-infinity,
W1/L-infinity and W2/Euclidean against independent rational small-diagram
matching, pinned Topp, repaired native GUDHI bottleneck and isolated GUDHI/POT
weighted workers. The default supported suite is full; `--quick` selects a
smaller CI check, and `--suite stress` retains numerical reference disagreements.

[benchmark_distances.py](benchmark_distances.py) compares native Rust/Topp
single-pair calls and controlled memory/search variants on Linux.
[distance_common.py](distance_common.py) owns their f64 transport, pins/builds,
independent oracle and process protocol. The Rust worker compiles private
instrumentation with `--cfg cocycle_distance_bench`; its public-library reference
uses the separately built ordinary crate. No experiment feature is added to the
public API. The [distance guide](../benches/distances/README.md) owns setup,
commands, measurement boundaries, exclusions and artifact interpretation.

## Native Rips correctness checks

[compare_rips.py](compare_rips.py) compiles the workers under `tools/reference/`
and compares exact threshold edges and prime-field interval multisets through H4. GUDHI
also checks complete expanded simplex/value sets against Rust and independent
subset enumeration; Ripser contributes implicit persistence, not explicit complex
export. Dense Rust fixtures compare matrix, sparse and explicit paths. All Rust
fixtures also check that representative-enabled computation preserves the diagram.
Inputs cover
matrices, supplied graphs, isolates, zero edges, ties, cutoffs and random nonmetric
weights. Rust dense/threshold paths are also compared with each other. No Python
TDA wrapper is used.

```sh
python3 tools/compare_rips.py --output target/rips-reference
```

Supply `--boost-include target/native-sources/boost/usr/include` for the local Boost
setup. Output must be new. This shares [source pins](../benches/native/sources.json)
and verification/output instrumentation helpers with native benchmarks, but is a
correctness suite, not timing evidence. Artifacts include fixtures, source and
consumed-header hashes, binary hashes, build logs, outputs and a completion summary.
Failed comparisons leave their outputs in `results.json` and return nonzero.
Ripser's tiny-input adapter exclusions and float64-only fixtures are explicit.
Ripser is built with `USE_COEFFICIENTS`; its pinned 8-bit coefficient storage
supports primes through 251. GUDHI's pinned `Field_Zp` caps primes at 46337.
Larger-field cases record per-reference exclusions and are not counted as native
agreement. Rust still validates those fixtures against their structural contracts.
Field-sensitive fixtures include the flag subdivision of RP2. Representative
closure/basis checks live in Rust tests, not in these C++ output adapters.

The text header is `mode n max_homology_dimension cutoff count characteristic`;
readers accept older five-field headers as F2. Field values are never narrowed
silently. Actual executable protocol checks reject invalid/composite/overflowing
moduli, verify five-field compatibility and exercise reference limits before
comparing mathematical fixtures. Outputs and fixture records include the actual
characteristic; `environment.json` retains the protocol-check outcomes.
Its raw unpaired endpoints are compared along with separately checked Rust coverage.

## Real Dirac correctness checks

[check_dirac.py](check_dirac.py) compares the fixed public-API Rust fixtures
with independently assembled signed matrices, analytic spectra and boundary
SVD using NumPy. Optional fixed TopoNetX methods and GUDHI F3 Betti checks
retain their source identity and shape/field exclusions. See the
[Dirac guide](../docs/guides/dirac.md#independent-reproduction-and-observed-results)
for the standalone worker and commands. Keep output and external sources under
ignored `target/`; this is a correctness check, not a timing benchmark.

## Documentation and tool verification

[check_algorithm.py](check_algorithm.py) provides focused `diagram-analysis`,
`diagram-distances`, `complex-construction` and `persistence-reduction` checks for
algorithm contributors. See the
[command and scope](../CONTRIBUTING.md#focused-algorithm-checks) and
[walkthroughs](../docs/development/algorithm-contributions.md). It uses the local Rust
toolchain and Python standard library, stops on failure, and does not invoke
native comparisons. These developer tools are available in source checkouts;
crate packages include the tutorial and runnable Rust example, not `tools/`.

```sh
python3 tools/check_source.py
python3 tools/check_artifacts.py
python3 tools/check_docs.py
python3 -m unittest discover -s tools -p 'test_*.py'
rustfmt --edition 2024 --check tools/diagram_dump.rs tools/benchmark_driver.rs benches/native/cocycle.rs tools/reference/rips_cocycle.rs tools/reference/sparse_cocycle.rs benches/pipeline/cocycle.rs benches/distances/cocycle.rs tools/reference/dirac_cocycle.rs
```

Run the artifact check after staging. It rejects generated paths and log/archive/
binary files in the Git index, including historical or forcibly added outputs.

Source checks cover maintained text encoding/whitespace and parse Python without
importing tools. They exclude raw evidence, downloaded sources, and build output.
Documentation checks recurse through `docs/`, benchmark reports, and native setup
pages while excluding raw results. They validate inline and reference local links
and headings, flag duplicate/missing explicit reference labels, and scan for CJK
text. External URLs and English prose quality need manual review. Supported
Markdown conventions are in the [code conventions](../docs/development/conventions.md#tests-and-documentation).
Tool unit tests need only the Python standard
library. Native compilation and diagram comparisons require the C++ prerequisites
listed in the native guide. No tests assert machine-dependent speed thresholds.

## Algorithm diagnostics

[profile_rips.py](profile_rips.py) invokes private H1 optimization stages and
checks each against the independent explicit reducer. It varies single/two-pass
initialization independently of virtual apparent-pair reconstruction; the
[testing guide](../docs/development/testing.md#independent-invariants-and-properties)
lists the stages. Use it to inspect algorithm work, not to rank public API
performance.

[profile_scaling.py](profile_scaling.py) reads the historical scaling artifact
schema and requires matching source hashes and validated diagrams. It is not an
adapter for `cocycle-native-v1` results. Its counts are entries and operations,
not allocated bytes. Detailed commands and counter definitions are retained in
[diagnostic instructions](legacy-benchmarks.md#private-h1-optimization-profiling).

## Optional wrapper tools

The optional [persistent spectral reproduction](reproduce_persistent_spectral_features.py)
implements ICML 2023's smallest-eigenvalue truncation, zero padding and flattening
on real, unweighted pair spectra. It retains sample/source identities, bases,
scale pairs, numerical origin, full/partial coverage and a padding mask. Its tiny
Python Schur oracle, independent nullspace/rational-rank checks and GUDHI cases
are research tools. The [Rust worker](reference/persistent_spectral_baseline.rs)
now consumes owned `cocycle::persistent_laplacian::PersistentLaplacian` and
`LaplacianSpectrum` results, exports the actual two-scale spectra and computes
the 160-column truncation/padding and validity mask in Rust. Its original mode
still calls existing Betti/lifetime descriptors. A separate scikit-learn process
fits and predicts from the exported arrays, without source filtrations or oracle
access. No dependency is added to Cargo and no general feature API is introduced.

Use Python 3.10+ and an optional environment with the tested versions
`numpy==2.2.6 scipy==1.15.3 gudhi==3.12.0 scikit-learn==1.7.2 threadpoolctl==3.6.0`.
Save the unmodified [pinned author source](https://github.com/tomogwen/persistentlaplaciandatascience/blob/b36b080f739653d84284f3f7ca9ccea5fad286ae/src/perslap.py)
as `target/persistent-spectral-reference/perslap.py` (create that directory first).
The command checks its Git blob before executing only the original matrix-level
functions with explicit boundary/prefix adapters, plus the unchanged feature
loop with trace callbacks. It does not run the author's image constructor or
full MNIST pipeline. Rust 1.91+ is needed for the descriptor/spectral worker.
The small vertex-cubical fixture checks matrix conventions; the complete cubical
image-processing pipeline and the paper's MNIST/MoleculeNet experiments have
not been reproduced here.

```sh
cargo build --locked --lib
rustc --edition 2024 -D warnings tools/reference/persistent_spectral_baseline.rs --extern cocycle=target/debug/libcocycle.rlib -L dependency=target/debug/deps -o target/spectral-worker
SPECTRAL_WORKER="$PWD/target/spectral-worker" python3 -m unittest discover -s tools -p 'test_reproduce_persistent_spectral_features.py'
python3 tools/reproduce_persistent_spectral_features.py --author-source target/persistent-spectral-reference/perslap.py --output target/persistent-spectral-run-001
```

On Windows append `.exe` to the worker and set `$env:SPECTRAL_WORKER` to its
absolute path. Without this variable the four real-worker tests skip. The reference workflow sets it.
The reproduction always builds its own library/worker and executes the two
colocated Rust error/empty-source tests before using it.

The default inclusive grid is `[0, 1/3, 2/3, 1]`, with degrees zero and one and
eight retained eigenvalues per pair. Columns follow
`(degree, start_index, end_index, eigenvalue_rank)`, including diagonal pairs;
four points give 160 columns. Each spectrum is sorted ascending and truncated;
only a known exhausted domain is padded. The separate mask distinguishes actual
zero eigenvalues from padding. This uniform grid is an explicit convention:
the pinned author's four-point loop uses `[0, 0.25, 0.5, 1]`.

Outputs include 160-column Rust spectral features, padding masks, raw spectra and
matrices, column definitions, group-held-out predictions, dependency/source
identities and file hashes. The output directory must be new. Tree controls add
BFS distance, grounded-solve effective resistance and degree-zero/one ablations.
The `higher-order/` experiment uses graph-isomorphic filtrations with one-face
versus three-face cycle fillings and matched disjoint nuisance trees. Its
degree-one persistent spectra distinguish pairs with equal PH, ordinary spectra
and degree-zero persistent spectra. These constructed examples establish
additional information; they do not reproduce MNIST accuracy or establish
general predictive improvement. The author feature loop is audited with trace
callbacks, with its sampling and aggregate failure retained separately.
Hash-verified `SOURCE_SNAPSHOT.json` also supports offline review-bundle replay
without a Git checkout. See the [paper](https://proceedings.mlr.press/v202/davies23c.html)
and [Issue #111](https://github.com/Aequiludium/cocycle-rs/issues/111) for scope.
The `rust-spectral/` records retain every worker request/output, inclusive pair
indices, complete K/L bases, K births, full matrices, raw signed eigenvalues,
residuals and the producer's suggested threshold. Source IDs are application
identities for the complete supplied complexes, not cross-source certificates.
The worker accepts four finite strictly increasing scales, ASCII IDs of at most
128 characters, at most 256 supplied vertices/edges/triangles and 64 KiB input.
Each dense buffer is capped at 4,096 f64 entries and each construction and solve
has a separate 20-million-unit work limit. The controller caps each child at
30 seconds; non-timeout requests and raw stdout/stderr are retained before
validation, and timeouts retain their combined output in a timeout record. Empty
domains are computed empty spectra; worker missing, failed or partial responses are
errors and never become feature rows. Smallest-prefix partial blocks declared with
`coverage == "smallest"` remain supported by the vectorizer.
It checks basis-aligned matrices against the independent restricted-boundary
nullspace oracle at absolute tolerance `1e-9`, then compares full spectra,
feature values and masks. Per-scale ordinary Hodge spectra remain a baseline.

`model-input.npz` contains feature arrays, sample IDs, group IDs, labels and
explicit train/test row indices. `feature_schema.json` retains sample/source IDs,
bases, units, pair/column order and origin. `model-output.json` binds predictions
to test sample IDs and the input SHA-256. Re-run only the external consumer with:

```sh
python3 tools/reproduce_persistent_spectral_features.py --fit-exported target/persistent-spectral-run-001/model-input.npz target/model-replay.json
```

The consumer requires finite owned matrices, unique sample IDs, exhaustive
disjoint row partitions and disjoint groups. Before loading any array it caps
the checked archive snapshot at 4 MiB, members at 23, each uncompressed member
at 2 MiB and their uncompressed sum at 16 MiB. Members use stored/DEFLATE ZIP
compression and must be uniquely named flat NPY v1/v2 arrays with headers of at
most 4,096 bytes. Header checks
reject unsupported/object/structured dtypes, excessive shapes and disagreement
between shape/dtype byte counts and the member's payload size. Numeric items
use at most eight bytes; Unicode IDs/branch names use at most 128 characters
per item. The same checked bytes are loaded and hashed, with no path reopening.
These are input-array budgets, not a bound on NumPy/scikit-learn process memory.
Samples remain capped at 256, branches at 16 and columns per branch at 512.
Model failure/timeout or
an invalid prediction/identity readback fails the controller. Process wall time,
model CPU and Windows peak working set (including process baseline) are retained;
peak working set is null on other platforms. Parent CPU excludes children and
tracemalloc excludes native allocations, so neither is a process-tree quota.
Rust child times include startup, computation and serialization. There is no
performance comparison or speedup claim.

Default standard-library tool tests skip the optional numerical checks if their
packages are absent; the reproduction command requires them and fails visibly.

The fixed seed is `20261012`. Each experiment has 64 matched pairs and splits
by whole pair groups into 96 training and 32 test rows. The forest uses 100
estimators, maximum depth four and `n_jobs=1`; sample identities and labels are
excluded from feature columns. Values-only, values-plus-mask, mask-only and
domain-size-only branches use the same split. A Python-oracle feature control
also uses that split. The tree labels are defined by early-vertex distance, so shortest path
and effective resistance supply the same separating information as the
degree-zero persistent spectrum. In the disk control, the one-face and
three-face fillings give degree-one spectra `{3,3,3}` and `{1,3,3}`, while
degree-zero persistent spectra and positive-length PH agree. The shared disk
motif occurs in both splits, so the experiment does not test new motif families.

Representation limits of this reproduction remain explicit:

- Sorting retains eigenvalue multiplicities and removes dependence on input
  spectrum order. Repeated eigenvalues are not deduplicated. For symmetric
  matrices of the same size, ordered eigenvalues satisfy Weyl's perturbation
  bound; sorting alone is not a reason to claim instability. Truncation still
  discards the remaining spectrum, including all positive values if the nullity
  reaches the retained length.
- Fixed feature width does not make different complex sizes equivalent.
  Domain sizes, coverage and bases are exported; only the separately named
  domain-size control consumes sizes. Neither spectra nor their traces are
  automatically size-normalized.
- The mask separates padding from computed entries after numerical thresholding.
  It does not distinguish exact zero eigenvalues from small values mapped to zero
  by `zero_tolerance`. Raw floating-point spectra and the threshold are retained;
  exact-rank checks certify nullity only for the worked oracle cases.
- Values-only, values-plus-mask, mask-only and domain-size controls run on the
  same grouped splits, including varying complex sizes. No robustness guarantee under
  filtration perturbations has been established; threshold crossings, changes in
  sampled stages, domain dimension and retained coverage require separate checks.

The adoption decision is to keep this bounded file-exchange route as a maintained
tool/CI consumer of the existing Rust results. It closes the real-feature/model
integration gap without a new public API or a training runtime in the crate.
General datasets, cubical Rust spectra, sparse scalability, weighted products,
general chain maps and a stable PLD/PLI representation remain deferred. CI,
independent review, merge and release remain separate delivery states.

For subsequent representation work, see Jung, Kang and Park,
[Stable Vectorization of Persistent Laplacians via Spectral Descriptors](https://arxiv.org/abs/2512.05463v2)
(v2, 11 August 2026). It constructs scalar-signature persistent Laplacian
diagrams (PLDs) and smoothed persistent Laplacian images (PLIs), and reports
trace-based improvements in its MNIST/QM7 experiments. Its stability statement
is at the PLD Wasserstein-distance level under signature admissibility conditions.
Before adoption, check the data-class/size bounds, how the matching metric
controls descriptor-amplitude changes, and the link from input/filtration
perturbations to that metric. This is not a stability guarantee for this tool.
Trace requires the full operator diagonal or full spectrum; the sum of a
truncated smallest-eigenvalue prefix is not the trace. Size normalization, empty
domains and partial-coverage policies need explicit definitions and validation.
These descriptor/PLI experiments are follow-up work; the present algorithm and
reported model inputs remain the ICML 2023 reproduction baseline.

Validation combines hand-derived matrices, restricted-boundary SVD nullspaces,
exact rational incidence ranks and GUDHI F2 corroboration on torsion-free
examples. The main run checks 160 pair matrices; the focused tests add 400
seeded pair comparisons. Schur `rcond=1e-12`, zero tolerance `1e-10` and absolute
matrix tolerance `1e-9` apply to these small unweighted examples. The oracle
computes spectra only in degrees zero and one; the tetrahedron boundary checks
H2 topology without computing its degree-two spectrum. Production spectral
integration remains separate under issues #124 and #109; this tool does not
complete all #111 engineering acceptance criteria.

Recorded timings describe a single traced workflow. Spectrum-generation timers
exclude vectorization; Rust baseline time includes compilation, GUDHI interval
export and worker processes. Parent CPU excludes child CPU, and Python
`tracemalloc` peak is not process-tree peak RSS. The pre-import BLAS inventory
may be empty and does not establish numerical single-thread execution; only
the forest's `n_jobs=1` setting is certain. Treat these measurements as bounded
workflow observations, not kernel speedups or production scaling evidence.

The [legacy tools guide](legacy-benchmarks.md) documents `compare_ripser.py`,
`benchmark_gudhi.py`, `benchmark_scaling.py`, their pinned Python environments,
and optional correctness checks. Generate fresh inputs under `target/`; historical
outputs are not shipped. Current native tools include `benchmark_native.py`, `compare_rips.py`,
`compare_sparse_rips.py` and `benchmark_rips_pipeline.py`, with separate
correctness and timing responsibilities. Do not mix old wrapper samples into
native rankings.

## Native sparse Rips checks

```sh
python3 tools/compare_sparse_rips.py --output target/sparse-rips-reference
```

Uses the same pinned GUDHI source checkout and optional `--boost-include` argument
as exact comparisons. The output directory must be new. No Python TDA package is
used: Python builds processes, writes metric fixtures and checks their outputs.

The adapter generates a copy of the pinned sparse header under the output build
directory, replacing exactly one constructor sampling call. A separate exhaustive
C++ sampler fixes the start and smallest-ID tie policy without reading Rust
outputs. On unique positive-radius choices it also checks the unmodified upstream
metric sampler. GUDHI sparse edges, higher-simplex blockers and persistent
cohomology remain unchanged. For explicit dimension zero the adapter prunes the
initial graph to vertices to match Cocycle's documented expansion contract.

The suite compares full simplex/value sets and interval multisets over shared
fields, as well as deterministic sampling and an independent subset enumeration.
It retains fixture, source, dependency/header, compiler and binary hashes, plus
instrumentation details. `environment.json`, `results.json`, `summary.json` and
`build/build.log` are correctness artifacts, not timing/memory measurements.
Upstream Ripser is explicitly excluded because it lacks this sparse approximation
constructor; feeding only the modified graph to its flag engine would omit the
higher-simplex blockers. Continue running the exact native suite separately.

## Rips workflow resources

`benchmark_rips_pipeline.py` measures validation/conversion, construction,
expansion, public computation and export separately, plus end-to-end time and
per-process peak RSS. See the [pipeline protocol](../benches/pipeline/README.md)
for the full scopes, native comparability limits, failure retention and commands.
The existing H0/H1 timing protocol remains separate. Generated results and logs
are stored outside Git under the shared reporting policy.
