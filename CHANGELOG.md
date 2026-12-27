# Changelog

## Unreleased

- Add executable direct-comparison routes: identified point sets, actual Rips
  results and aligned finite simplex filtrations, with explicit unit/source
  declarations, independent PH/matching replay and scalar-consumer checks.
- Add direct symmetric Euclidean Hausdorff comparison for nonempty point sets
  and owned sample-distance matrices preserving ordered IDs, with shared work
  budgets, cancellation, stable norms and no persistence prerequisite.

- Extend the optional persistent spectral reproduction with actual Rust
  two-scale spectra and 160-column feature/mask exports. Run external forests
  on those exports with independent matrix checks and matched PH, ordinary
  spectrum, mask and domain-size controls; keep learning outside the crate.
  Bound compressed and expanded NPZ inputs and validate NPY headers, shapes
  and dtypes before loading arrays in the external model consumer.

- Add a bounded optional supplied-graph/stage exporter and separate scikit-learn
  route checks with complete sample/stage joins, independent signed-incidence and
  GUDHI source checks, retained provenance and an isolated learning-only reference
  job. The external consumer protocol uses `--manifest` instead of `--fixture`.

- Add bounded, runnable graph-sheaf and application-owned filtration-feedback
  investigations, independent hand/GUDHI checks, and an F2 stage-transport
  regression against separate ordinary persistence. These examples add no
  generalized-sheaf, autodiff or global projection-optimization API.

- Hide real path operator factors behind action/read-only mathematical coordinates.
  Add a self-contained rational/SVD oracle, corruption check and CI artifacts,
  plus an explicitly dispatched matched-output path performance study.

- Direct path H0/H1 computation returns the shared PersistenceResult, keeping
  relation generators and traversal diagnostics private. Add a matched-output
  native comparison protocol for generic and direct ordinary H0/H1 diagrams.

- Keep minimum-basis search diagnostics private; expose exact cycles and costs.
  Projection/cohomology coordinates use the same read-only mathematical views.

- Default directed path persistence returns the shared PersistenceResult. Request
  compatible-chain data explicitly with the certificate terminal; stage setup
  constructs Omega without computing unused static homology representatives.

- Refine the draft path API: sparse coordinates are read-only mathematical views,
  without exposing a BTreeMap representation or promising elimination/basis choices.

- Add bounded real path Omega chains and factorized static/persistent Laplacian
  action in the Hodge domain. Recompute over f64 with orthonormal metrics,
  tolerance/residual metadata, ambiguity rejection and cooperative controls;
  do not lift modular bases or expose a production path eigensolver.

- Add direct regular/full path H0/H1 boundary presentations, without general
  Omega2 kernel construction. Reuse ordinary reduction and canonical results;
  dependent generators do not define a computed H2 or an arboricity guarantee.

- Add endpoint-block Omega construction, exact linear duals, checked algebraic
  projections/chain homotopies and bounded global minimum F2 path H1 bases with
  checked integer support costs. These carry neither real metric meaning nor
  polynomial-time or performance guarantees.

- Add compatible-basis directed path persistence through the existing ordinary
  boundary reducer and canonical diagram/context assembly. Path source context
  records the regular/full model with unspecified geometric units. The exhaustive
  `FiltrationKind` enum gains `RegularDirectedPaths` and `NonRegularDirectedPaths`;
  downstream exhaustive matches must handle these Unreleased source variants.

- Add exact field-bound Omega chains and non-reduced path homology through a
  requested degree, with owned path identities and cycle representatives. Use
  the existing complete u32 prime-field arithmetic and cooperative work controls;
  modular Omega boundaries are not integer filtered-cell incidence.

- Add directed allowed-path sources with preserved reverse edges, endpoint-closed
  explicit complexes, finite graph truncation metadata and regular/full ambient
  integer boundaries. Graph enumeration has cooperative execution controls;
  forbidden boundary faces remain visible and do not imply an Omega computation.

- Reuse incremental adjacent column bases in exact F2 family/history queries;
  retain independent raw-boundary validation and document
  eager stage storage. Extend seeded properties, integer epsilon coverage and
  nullity boundary tests, and isolate CI checkout credentials from reference code.

- Synchronize bounded integer geometry queries with homology-operator main at
  `a11bf50`: exact class minima with boundary witnesses, costed minimum fillings,
  family-bound historical features, one-simplex provenance, birth-pair H1 unit
  cycles and finite H1/H2 optimal/stable volumes. Searches share execution
  controls and return errors on interruption; selected-P readouts are unchanged.

- Keep the unreleased Dirac API under `cocycle::dirac`, separate from persistent
  Laplacians. Partial results expose `is_index_coverage_certified() == false`.

- Add matrix-free Dirac `boundary_spectrum`: selected nonzero singular modes of
  retained B[j] reconstruct signed eigenpairs of the same truncated operator.
  Share block LOBPCG and the small Ritz solver with Hodge; verify full sparse
  residuals, chirality and multiplicity. Kernel/rank and global spectrum coverage
  are not certified; normal maps square conditioning.
- Keep the unreleased persistent Laplacian API under `cocycle::persistent_laplacian`.
  Coupled near-zero reverse pivots use a checked direct Schur fallback under the
  same execution budget; results report `used_direct_fallback()`.
- Mark residual-based partial Hodge results explicitly with
  `is_index_coverage_certified() == false`, including after successful convergence.

- Add matrix-free Hodge `smallest_eigenpairs` using bounded block LOBPCG and
  the shared small Jacobi Ritz solver. Preserve numerical residuals and owned
  coordinates without retaining a dense operator matrix. Iterative convergence
  does not certify extremal index coverage or harmonic nullity; weighted and
  normalized operators remain future work.

- Add standard real single-scale Hodge Laplacians from supplied complexes or
  stages: sparse full/lower/upper action, explicit row-major matrices and bounded
  dense selected eigenpairs with measured residuals and orthogonality, and
  borrowed numerical kernel-column reads. Integer
  chain validation is independent of prime-field persistence. General SPD Grams,
  complex coefficients remain outside the Hodge domain. Persistent Laplacians
  use their separate domain.
- Bound explicit Hodge matrices to 1,048,576 entries (8 MiB of f64) by default
  before dense allocation. `matrix_with_limit` and `SpectrumOptions::max_dense_entries`
  allow explicit per-buffer limits; sparse action remains independent. Spectrum
  callers using full option literals must supply the new field or use `..Default::default()`.

These entries describe Unreleased source changes and documentation, not a
published version. See the [version status](docs/README.md#version-and-capability-status)
for the integration provenance and separate future capability contracts.

- Add `dirac::DiracOperator` for standard real, nonaugmented signed chains:
  owned graded bases, integer chain validation, sparse action and explicitly
  bounded matrix export, including degree truncation and execution controls.
  Degree intervals are capped at `dirac::MAX_DIRAC_DEGREES` (4096)
  before offset allocation or source access, including empty inputs.
  Nonstandard Gram, complex and persistent Dirac remain outside this API.
- Add hand-matrix and resource/error regressions, a runnable `dirac` example,
  an independent NumPy fixture checker with optional fixed TopoNetX/GUDHI
  probes, and the corresponding mathematical/usage contracts.
- Add bounded real `persistent_laplacian::PersistentLaplacian` for same-source stages:
  generalized Schur construction, owned matrix/action and numerical spectrum,
  plus explicitly selected fixed-endpoint reverse elimination. Standard inner
  products only; storage limits, numeric residuals and execution controls are
  explicit. Includes an independent rational/NumPy reproduction tool.
  Independent upper/lower constructors share the owned result type and expose
  separate matrix/action/spectrum requests. `LaplacianComponent` tags results
  and spectra; lower-only computation needs no endpoint or q+1 skeleton.
  Spectrum struct literals must now supply the new `component` field.
  PSD acceptance and suggested near-zero thresholds retain the original Gram
  scale through Schur cancellation; raw eigenvalues are not clipped.

- Add a Sphinx/MyST/Furo documentation website with task-based navigation,
  installation, a released-crate quickstart and a diagram-distance guide.
  Check PR builds and publish main documentation through GitHub Pages Actions.
- Document the Hodge, Dirac and persistent Laplacian interfaces with worked
  examples, coordinate/result ownership and numerical resource limits. Add the
  external spectral-feature reproduction and schema; distinguish Unreleased
  source capabilities from released APIs.
- Separate source preparation from shared ordinary interval assembly while
  preserving existing public paths, kernels, result ownership and execution controls.
- Consolidate stage usage, the six-responsibility architecture and Phase-4
  priorities. Label historical reports, retain input/result contract owners and
  add route Rust doctests and packaged-document checks to CI.
- Record future spectral, Dirac, F2 projection, non-diagram comparison and learning
  handoffs. These are interface proposals and finite examples, not new solvers.
- Add borrowed `SimplicialStage` sublevel access and checked same-source
  inclusions for supplied and certified explicit simplicial filtrations. Stage
  persistence retains original context, coverage and skeleton sufficiency.
- Add the opt-in F2 `optimization::CriticalSetWorkspace` for Big Steps on
  frozen simplicial complexes: sparse primal R/V, lazy dual reduction,
  dimension-specific V transposes and bounded partial U rows. Endpoint proposals
  combine by maximum absolute displacement with first-proposal ties. Includes
  a lower-star simplification example; updates and differentiation remain caller-owned.
- Add native F2 feasible homology operators on validated ordered chain windows,
  positive integer class costs, checked query identities and finite coordinate
  transport. Preserve existing persistence interfaces and Rust 1.91 support.
  Feasibility and selected mass do not certify globally optimal representatives.
- Connect feasible operators to borrowed simplicial stages with checked same-owner
  inclusions, one extraction/solve budget, run-bound query transport and replayable
  boundary preimages. Negative/repeated scales and owned-result lifetimes persist.
- Synchronize the feasible F2 core with merged homology-operator PR #93: adaptive
  sparse/packed rows, reusable coordinate solves, packed factor actions,
  incremental stretch readout and adjacent transport composition. Independent
  legality checks and complete noncycle action remain required.

- Retain specialized F2 H0/H1 for exact diagram-only Rips and supplied flag
  requests computing H2+, with complete ordinary/emergent/virtual death-triangle
  clearing passed to the generic continuation. Preserve full generic fallback
  for indexing overflow, odd primes, representatives and blocked approximation.

## 0.1.1

Maintenance release for documentation discovery and release tooling.

- Point the package documentation URL to the generated API reference on docs.rs
  and link it from the README and documentation index alongside the usage guides.
- Document version selection and the reviewed release procedure; package CI now
  reads the package name and version from Cargo instead of assuming `0.1.0`.

No changes to public APIs, algorithms, mathematical semantics or dependencies.
Rust 1.91 remains the minimum supported version. No migration is required from
0.1.0; the initial release's capabilities and limitations still apply.

## 0.1.0

Initial release of Cocycle, a pure Rust topological data analysis library. The
crate is named `cocycle`; the source repository is `Aequiludium/cocycle-rs`.
Requires **Rust 1.91 or newer**, uses edition 2024, and is **MIT licensed**.
There are no runtime dependencies, foreign TDA backends or unsafe Rust.

### Analysis workflow

- Borrow Euclidean point clouds or lower-triangular, upper-triangular and square
  dissimilarity matrices; construct exact threshold graphs from points, matrices
  or distance callbacks. Supplied weighted graphs define flag filtrations.
- Use `RipsBuilder` to configure a filtration, then `.persistence().compute()` to
  compute ordinary persistent homology over a validated prime field. F2 is the
  default; specialized H0/H1 computation and dimension-generic implicit
  cohomology are selected internally.
- Use `build_complex` when explicit topology is needed. Frozen simplicial
  complexes support simplex lookup, oriented boundaries and cofacet queries.
  Construction dimension, analysis dimension and scale coverage remain distinct.
- Analyze supplied simplicial or filtered-cell complexes through
  `PersistenceBuilder::from_complex`. The four-method `FilteredComplex` contract
  supports signed filtration values and unequal vertex births without imposing
  Rips edge rules on other algorithms.
- Construct deterministic sparse Rips approximations with explicit metric
  hypotheses, insertion-radius provenance, modified edges and higher-simplex
  blockers. Both direct persistence and explicit construction are available.
- Request persistent cycle bases and query-scale dual cocycles on simplicial
  sources. Representatives retain original vertex IDs and interval identities.

### Diagrams and analysis

- Owned diagrams retain interval multiplicity and distinguish finite deaths,
  essential classes and right-censored intervals. Rips scales are edge lengths;
  surviving a cutoff does not imply an essential class.
- Explicit computed-dimension sets distinguish computed-empty dimensions from
  uncomputed dimensions, including gaps. Queries and consumers validate the
  selected dimension rather than inferring membership from the maximum.
- Derive finite lifetime summaries, persistence entropy in nats and Betti curves.
- Compare complete diagrams with exact bottleneck distance using L-infinity
  costs, W1 using L-infinity costs, or W2 using Euclidean costs. Matching preserves
  essential multiplicity. Context-aware operations validate fields and declared
  scale conventions; callers still establish common units and normalization.
- Use cooperative execution limits and cancellation on Builder operations and
  controlled distance entry points. Distance `_with` variants share one budget
  across preparation, matching and accumulation. Existing uncontrolled calls
  remain available; limits are not hard process-memory or wall-clock caps.

### Documentation and verification

- Runnable examples cover point clouds, threshold graphs, supplied complexes,
  higher-dimensional Rips, prime fields, representatives, sparse approximation,
  diagram descriptors and matching distances.
- Contributor walkthroughs separate complex construction, persistence reduction
  and diagram analysis so that new algorithms can reuse appropriate data and
  validation without adopting unrelated algorithms' internal representations.
- Mathematical tests include analytic fixtures, independent boundary/rank and
  matching oracles, interval multiplicity, coverage and resource-failure checks.
  Native comparison suites use GUDHI and upstream Ripser C++, not Python wrappers.
- Performance reports bind results to measured commits and protocols. They are
  evidence for those revisions and workloads, not a speed claim for every 0.1.0
  workflow. Raw measurements, reference-source downloads and logs are excluded
  from the repository and crate payload.

### Limits and next steps

This release supports a Rust workflow from point clouds or supplied complexes to
persistence diagrams, summaries and diagram distances. It does **not** claim full
GUDHI feature parity. Alpha and cubical constructors, mutable simplex-tree
editing, reduced homology, zigzag and multiparameter persistence, non-prime
coefficient rings, language bindings and dataframe integration are not included.
The lower-star construction example is a contributor tutorial, not a production
constructor API.

Exact point-cloud graph construction scans point pairs without a spatial index.
Explicit simplex expansion can grow exponentially; implicit computation still
faces combinatorial enumeration and reduction fill-in. Requested representatives
need additional computation and storage. Sparse approximation requires its stated
metric hypotheses. Diagram distances currently require complete coverage and
reject censored inputs. Numerical results use finite `f64` filtration values,
not exact real arithmetic. See the [mathematical specification](docs/reference/mathematics.md)
for precise contracts and the [roadmap](docs/design/roadmap.md) for future work.

### Moving from development Git revisions

There is no earlier crates.io release to migrate from. Users of older Git
snapshots should note the pre-publication API changes:

- Prefer `RipsBuilder` and `.persistence().compute()` for new code. Legacy Rips
  functions remain supported in 0.1.0; their documented execution scope and
  dimension limits still apply.
- `PersistenceDiagram::intervals()` yields values in canonical logical order.
  Replace slice-based access with `len`, `is_empty`, `interval(index)` and
  `dimension(k)?.iter()`, or explicitly collect an owned buffer. Storage layout
  and input-buffer reuse are not public contracts.
- `max_dimension()` is only the greatest computed dimension. Use
  `computed_dimensions()` or `dimension(k)` for membership. Default builders
  continue to compute every dimension through the requested maximum.
- Common diagram/context data lives in `PersistenceData`. Context-aware distance
  functions accept compatible wrappers through `AsRef<PersistenceData>`;
  explicit function-item types may need updating. Representative indices resolve
  through `diagram.interval(rep.interval_index())`.

Future breaking API changes will use a new minor version while the crate remains
below 1.0. Version-specific release notes will describe the migration.
