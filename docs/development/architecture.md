# Current architecture

[Documentation](../README.md) / Development

This page owns the implemented architecture for this checkout, including
Unreleased additions. The [version status](../README.md#version-and-capability-status)
separates that scope from releases and dated research. Proposed type boundaries
belong in the [kernel design](../design/kernel.md) and the input/result reports.

Cocycle is one Rust crate with a small public API. Modules follow mathematical
responsibilities without requiring each computation to construct every possible
intermediate object. The [mathematical specification](../reference/mathematics.md)
defines invariants; rustdoc defines public signatures and error behavior.

Algorithm authors can start with the [contribution paths](algorithm-contributions.md)
for focused descriptor, diagram-distance and explicit-construction workflows. This page owns
the broader dependency map used for kernel integration.

<a id="six-responsibilities-and-data-routes"></a>

Phase 4 connects six responsibilities within these existing owners. `geometry`
and `complex` supply data; `filtration` constructs scale-dependent sources and
exposes stages; `persistence` computes ordinary PH; `diagram` owns results;
`diagram_distances` compares diagrams; `descriptors` supplies analysis. Concrete
results preserve context, coverage and optional witnesses. These responsibilities
do not require six crates or a common source/result registry.

Filtration is optional for single-scale consumers; diagrams and distances are
optional for direct consumers. Signed incidence can already be read without PH,
and supplied diagrams can already be compared/analyzed without a source owner.
The `hodge` domain directly snapshots adjacent signed boundaries from a supplied
complex or stage and provides standard-real action, explicit matrices and bounded
dense eigenpairs. It does not request persistence or expand implicit Rips data.
The [interface guide](../guides/interface-contracts.md) exercises current calls;
the [route report](../research/route-integration.md) records composed handoffs and
future requirements. Proposed producers and output types remain outside the
implemented source tree below.

Real Hodge, Dirac and persistent Laplacian implementations are under review in
separate PRs, outside this source tree. The [operator interface map](../reference/api.md#operator-interfaces-under-review)
and guides document their concrete input/result owners and source revisions.
Their proposed public namespaces are `hodge`, `dirac` and
`persistent_laplacian`; Hodge/Dirac share a private iterative core, while the
persistent Schur/Jacobi policy remains separate. This documentation does not
promote those candidate modules into main or the released crate.

## Production code

```text
src/
  lib.rs                         public domains and Error/Result exports
  error.rs                       shared structured errors
  persistent_laplacian/
    mod.rs                       real stage-pair Schur operators and reverse elimination
    schur.rs                     bounded Jacobi eigensystem and generalized Schur solve
  execution/
    mod.rs                       shared controls and private per-operation budget
  optimization/
    mod.rs                       borrowed-source F2 critical sets; lazy dual and bounded U
  dirac/
    mod.rs                       owned real graded Dirac incidence, sparse action and bounded export
    spectrum.rs                  retained boundary singular modes and verified signed pairs
  eigensolver.rs                 shared real block LOBPCG and small symmetric Ritz solver
  algebra/
    field/mod.rs                 validated PrimeField and modular arithmetic
    column/mod.rs                private ordered sparse coefficient columns
    reduction/boundary.rs        boundary reduction; optional basis transformations
  geometry/
    point_cloud.rs               borrowed coordinate validation
    dissimilarity.rs             existing condensed input contract
    matrix.rs                    borrowed lower/upper/square matrix layouts
    metric.rs                    explicit metric policy and exhaustive triangle checks
    distance.rs                  Hausdorff comparison/sample matrices and checked scalars
    euclidean.rs                 shared pair evaluation and dense conversion
  complex/
    filtered.rs                  public four-method FilteredComplex contract
    graph/
      mod.rs                     owned WeightedGraph, edges and queries
      adjacency.rs               compact sorted adjacency construction
    simplicial/
      mod.rs                     validated SimplicialComplex, incidence, stages and inclusions
      simplex.rs                 canonical vertices, IDs and shared filtration order
      incidence.rs               oriented codimension-one boundary terms
  filtration/
    provenance.rs                construction coverage and source-kind identity
    context.rs                   typed source metadata and declared scale convention
    expansion/mod.rs             source-specific controlled expansion adapters
    simplicial/
      mod.rs                     contextual explicit result and source certificates
      access.rs                  private zero-born coface access for Rips/flag paths
    rips/
      builder.rs                 exact borrowed settings and one-shot callbacks
      exact.rs                   ThresholdRips construction, provenance, cone bound
      expansion.rs               explicit Rips and dimension/scale provenance
      approximation/
        builder.rs               approximate settings and one-shot callbacks
        metadata.rs              owned sampling provenance and conditional bounds
        options.rs               epsilon, sampling and range parameters
        greedy.rs                deterministic farthest-point permutation
        edges.rs                 modified sparse edge values
        blocker.rs               hereditary insertion-radius constraint
        access.rs                original-label blocker-aware cofaces
        expansion.rs             frozen sparse topology and provenance
    flag/
      mod.rs                     supplied FlagFiltration
      access.rs                  private dense/sparse access contract
      dense.rs                   matrix-backed edges and cofacets
      sparse.rs                  sorted neighbor-intersection cofacets
      bitset.rs                  bounded adaptive empty-intersection cache
      index.rs                   checked edge/triangle IDs and decoding
      order.rs                   compact H1 entry comparison adapter
      cliques.rs                 dense/sparse clique enumeration
      expansion.rs               shared explicit clique construction
  hodge/
    mod.rs                       real signed chain windows and sparse Hodge action
    spectrum.rs                  bounded dense Jacobi eigenpairs and measured errors
  eigensolver.rs                 shared real block LOBPCG and small dense Ritz solver
  persistence/
    mod.rs                       public exports and private computation wiring
    assembly.rs                  shared raw intervals and endpoint normalization
    execution.rs                 compatibility control imports
    builder.rs                   borrowed analysis settings and validated execution
    source.rs                    sealed extension wiring to source-owned adapters
    options.rs                   compatibility options and signed-scale validation
    filtered.rs                  external filtered-cell validation and source adaptation
    boundary/
      mod.rs                     ordinary diagrams from selected owned columns
      input.rs                   shared column/ID/dimension/value working input
      tests.rs                   hand-derived pairs and independent transformation checks
    union_find.rs                connectivity shared by specialized H0/H1 paths
    simplicial/
      mod.rs                     frozen source adapters, analysis and certified ranges
      input.rs                   selected boundary columns from frozen incidence
      cohomology.rs              zero-born prime-field coface reduction with clearing
      representatives/
        basis.rs                 shared cycles and interval association
        request.rs               dimension, signed scale and selection
        complex.rs               zero-born implicit skeleton materialization
        dual.rs                  scale-specific dual cocycle basis
    rips/
      mod.rs                     legacy/new Rips entry points, builder adapter and coverage
      options.rs                 compatible RipsOptions
      expanded.rs                explicit incidence computation and dimension checks
      approximation.rs           sparse builder/prepared computation and context assembly
    flag/
      mod.rs                     supplied-graph entry points and context
      dispatch.rs                default exact H0/F2 H1/general algorithm selection
      selection.rs               named empirical matrix access policy
      edges.rs                   shared forward classification and typed positions
      clearing.rs                complete H1 death-triangle handoff to H2
      ordered.rs                 ordered-cursor F2 H1 reduction
      ordered/tests.rs           independent cursor enumeration and R = C V replay
      dispatch/tests.rs          backend selection, entry parity and combined controls
      h0.rs                      independent H0 edge scan
      cohomology/
        mod.rs                   shared dense/sparse implicit F2 H1 reduction
        tests.rs                 optimization/duality tests
        profiling.rs             explicit diagnostic tests
    tests.rs                     independent Rips/graph oracle comparisons
    reference/                   test-only explicit boundary reduction
  diagram/
    interval.rs                  interval validation and endpoint semantics
    persistence_diagram.rs       owned multiset and coverage
    dimensions.rs                normalized nonempty computed dimension sets
    data.rs                      shared owned diagram/context and borrowing
    computation.rs               owned PersistenceResult and source context
    representative.rs            owned chain/cochain terms and local interval IDs
  descriptors/                   diagram-only lifetimes and Betti curves
  homology_operators/             ordered F2 windows, feasible P, integer costs and finite maps
  diagram_distances/              complete-diagram bottleneck, W1 and W2 matching
    bottleneck/                  geometric decisions, matching and capacity flow
    wasserstein.rs               adaptive routing and component solves
    wasserstein/numeric.rs       checked scaling and original-cost reconstruction
    wasserstein/graph.rs         positive-saving candidates, storage and components
    wasserstein/dense.rs         dense SAP and small matching certificates
    wasserstein/sparse.rs        sparse primal-dual matching
    wasserstein/direct.rs        original-cost numerical fallback
```

Each domain has a documenting/exporting `mod.rs`; the tree lists the substantive
files. Public paths are re-exported from domains, not every private directory.

| Module | Responsibility | Dependencies within the crate |
| --- | --- | --- |
| `algebra` | Validated prime fields and private sparse arithmetic/reduction | Error utilities |
| `geometry` | Input validation, distance access and Hausdorff sample comparison | Execution, error utilities |
| `complex` | Checked graphs, simplicial incidence and filtered-cell contract | Geometry scalar validation, execution, error utilities |
| `execution` | Immutable controls and private per-operation budget | Error utilities |
| `persistent_laplacian` | Bounded real persistent Laplacian, action, complete spectrum and fixed-endpoint elimination | Complex signed incidence, filtration stages/provenance, execution, error utilities |
| `filtration` | Construction, source context, coverage and private coface access | Geometry, complex, execution, error utilities |
| `persistence` | Algorithms, options, interval and representative assembly | Algebra, geometry, filtration, diagram, execution |
| `diagram` | Algorithm-independent result ownership and validation | Algebra field identity, filtration provenance, error utilities |
| `descriptors` | Read diagrams without recomputing persistence | Diagram, error utilities |
| `homology_operators` | Validate ordered F2 windows, construct feasible projections, minimize integer chain costs and read finite maps/historical features with simplex pair volumes | Complex/stage access, execution and error utilities; no persistence engine dependency |
| `diagram_distances` | Match complete diagrams with bottleneck/L-infinity, W1/L-infinity or W2/Euclidean costs | Diagram and filtration scale types, execution, error utilities |
| `optimization` | Critical sets and maximum-displacement targets on a frozen simplicial source | Complex, algebra sparse reduction, execution, error utilities |
| `dirac` | Real graded Dirac action, bounded export and signed boundary spectra | Complex signed-cell contract, shared eigensolver, execution, error utilities |

`DiracOperator` freezes supplied signed integer boundaries and ordered degree
bases, checking the retained chain condition before conversion to f64. It does
not call persistence, infer a stage or use modular boundary columns. See the
[Dirac guide](../guides/dirac.md) for source identity, truncation and
numerical/resource limits.

`CriticalSetWorkspace` is opt-in and reuses the serial F2 lazy reducer. It retains
primal R/V, constructs dual R/V only
on demand, transposes V only for queried dimensions and solves bounded U rows
without retaining the inverse. The [usage guide](../guides/critical-sets.md)
defines source identity, update validity and execution boundaries. Parallel
ELZ recovery and general optimizer or differentiation interfaces remain outside
this concrete capability.

Geometry and diagram code do not call persistence. Filtration code does not call
persistence. Descriptors do not inspect source coordinates or algorithm state.
Public graph construction and frozen explicit simplicial expansion are available.
The public `FilteredComplex` contract drives generic boundary reduction. It does
not require simplex vertex lists, construction methods or mutable algorithm keys.
No backend registry or Alpha/cubical construction is implied. See the
[filtered-complex guide](../guides/filtered-complexes.md) for source semantics.

### Integrated computation paths

| Capability | Implemented owner and selection |
| --- | --- |
| Supplied diagrams | Generic filtered cells and general simplicial filtrations share `boundary::diagram` / `reduce_pairs`; zero-born concrete simplices retain the existing shared coface route |
| Implicit flag/Rips | Existing specialized dispatch, including the admitted F2 H0/H1-to-H2+ continuation and generic fallbacks |
| Representatives | Separate requested output; basis transformations are retained only when needed |
| Critical sets | Opt-in sparse `CriticalSetWorkspace` with lazy dual and bounded Partial U |
| Independent F2 reducer | Test/reference benchmark only; no public engine selection |

The generic filtered-cell path is the common boundary-reduction optimization
owner. Existing zero-born concrete requests retain the shared coface kernel,
which also serves implicit flag/Rips continuation and fallback. The
[integration report](https://github.com/Aequiludium/cocycle-rs/blob/main/benches/reports/critical-sets.md) records why both
uniform boundary routing and an H2+-only change were rejected on current main.
The public interfaces, prime fields, coverage and result ownership are preserved.
No dense production critical-set backend, engine option or adaptive size threshold
is introduced; high-dimensional dense ideas remain follow-up work.

Each implemented domain has a directory, even while its implementation is small.
The domain's `mod.rs` documents its scope and exports its public API; named child
files own concrete data invariants or computations. These files are private
implementation modules, so existing public type and function paths stay stable.
`lib.rs` and the shared `error.rs` remain crate-level files.

Here `geometry` includes nonmetric dissimilarities, `filtration` provides ordered
topological access, and `persistence` computes persistent homology using that
access. `diagram` is a mathematical result container, not plotting, and
`descriptors` computes measurements from diagrams. Geometric distance operations
belong to `geometry`; `diagram_distances` compares diagram multisets and does not
recompute persistence or inspect the original point clouds.

Distance counters and forced policies live in private `instrumentation.rs`
modules, compiled under `cfg(test)` or the standalone worker's
`cocycle_distance_bench` cfg. Ordinary library builds use empty private carriers
and the selected adaptive policy. Counter statements and capacity traversals
are removed by conditional compilation, including in debug builds. Binary-search
ablation and the experimental arena layout are excluded from ordinary builds.
The worker links the ordinary public crate for its separate `public` checks.

## Public workflow and ownership

`RipsBuilder` and `ApproximateRipsBuilder` configure borrowed inputs.
`build_complex(max_simplex_dimension)` performs explicit construction and returns
an owned `SimplicialFiltration`; only expanded topology exposes simplex queries.
Alternatively, importing `persistence::PersistenceExt` enables `.persistence()`
and the returned request's `.compute()`. The extension is implemented entirely
in the consumer module, so filtration never calls persistence. Source extension wiring
in `persistence/source.rs` selects private adapters in the existing `rips/` and
`simplicial/` computation owners. Those adapters interpret source range, prepare
input and assemble source-specific context using the terminal's current budget;
the extension module contains no preparation or mathematical computation.
The public free functions retain their existing entry paths and budget scope.

Advanced `prepare()` returns an owned exact/approximate source for reuse. Callback
builders are consumed by preparation or explicit construction; analyses never
replay them. `Execution` is shared configuration, not a shared counter. A new
private budget spans each terminal's preparation and computation. Legacy free
functions retain their existing persistence-only scope and test coverage.

All three raw diagram distances and their context-aware adapters also have
`_with` variants accepting `Execution`; existing entry points use its default.
Each controlled terminal creates one `WorkBudget` and passes it through context
checks, interval extraction, preparation, candidate/graph construction, every
matching route and final accumulation. Batched charges bound algorithm work;
cooperative checks return `Cancelled` or `WorkLimitExceeded`, never a partial
distance. Counts depend on the route and are not timings or bytes. Sorting,
selection, allocation and external callbacks remain indivisible. Neither
workspace/RSS quotas nor thread controls are promised. Test-only cancellation
hooks are absent from ordinary and standalone benchmark builds.
The private budget has a compile-time unlimited mode selected only when both
controls are absent, so default distance kernels omit polling branches. This
specialization shares the same matching code and does not change route policy.

## Computation path

The legacy point API and unrestricted richer point API use a condensed distance
buffer. The richer point API with a finite cutoff streams distances into a
threshold graph. Direct exact point analysis retains edges through the smaller of
the construction and analysis caps, while checking every pair and preserving the
original construction cap in result context. `prepare()` retains the construction
range for reuse. Supplied graphs never require a dense matrix. H0-only requests use
union-find. F2 H0/H1 requests use the specialized implicit Rips path: ordered edges supply H0
merges and candidate H1 births; triangle cofacets are generated during reverse
coboundary reduction. Stored change-of-basis columns and virtual zero-lifetime
apparent pairs supply later eliminations.

Exact F2 diagram-only H2+ requests reuse this specialized H0/H1 work. The owned
intervals and complete death-triangle keys, including omitted virtual pairs,
feed generic cohomology starting at dimension 2. H1-only calls compile out key
collection. The H1 workspace is released before continuation; retained graph
access and complete triangle topology still support higher-level generation.
Odd primes, representatives and blocked approximation retain their existing
routes. Index overflow on a higher-dimensional request keeps full generic fallback.

Both F2 H1 engines call `flag/edges.rs` to classify edges in forward order.
`flag/cohomology/mod.rs` reduces coboundaries in reverse order; `flag/ordered.rs`
merges ordered cursor suffixes. They share edge/column position types and exact
ordering, while retaining their distinct working representations.
`initialize_coboundary` scans each original column once, combining initialization
with the apparent/emergent shortcut decision. If the first equal-valued candidate
cannot take a shortcut, the collected cofacets form the ordinary working column.
`initialize_two_pass` and its selection branch exist only under `cfg(test)` for
independent comparisons.

`pivot_owners` records only stored, non-virtual ownership: it maps triangle
simplex IDs to `ColumnPosition` values in the stored-column array.
`TransformColumn` holds `EdgePosition` values in the forward-ordered edge array.
These private types distinguish the two array positions from each other and from
combinatorial simplex IDs. Zero-lifetime apparent pairs occupy neither structure.
For a pivot without a stored owner, `zero_apparent_facet` checks the mutual
pairing conditions; the reduction loop then reconstructs the paired edge's full
coboundary and adds its position to the active transformation. Only an edge
already processed in reverse order can supply a virtual owner. This preserves
the [reconstruction invariant](../reference/mathematics.md#implicit-reconstruction-invariant).
Explicit reduced-column payloads and replay checks exist only in tests.

Odd-prime implicit Rips/flag requests dispatch to `simplicial/cohomology.rs`,
which classifies H0 edges and advances through dimensions with clearing.
F2 high-dimensional requests retain the selected specialized H0/H1 path and use
`continue_from_h1` only for H2 and above. `flag/clearing.rs` transfers all H1 death
triangles, including omitted zero pairs, to seed H2 clearing. No pivots certify
no triangles and no higher cliques. The tuple-based full generic path remains
available when compact H1 IDs cannot fit usize. These paths share the operation
budget and ordinary output assembly. The generic reducer retains
one ordered simplex dimension, pivot owners and coefficient-bearing transformation
columns; reduced
coboundaries are regenerated on demand. Ordered vertex tuples avoid binomial-ID
overflow in sparse high-dimensional input. `flag/cliques.rs` supplies dense candidates or common neighbors from the shortest
sparse adjacency list through the private `ZeroBornSimplicialAccess` contract.
The compatibility expansion entry points also adapt their zero-born stored
incidence to this contract. Diagram-only explicit simplicial analysis selects
this path when all vertices are born at zero and the cutoff is nonnegative or
absent. Construction caches this invariant from actual vertex values, together
with vertex count and maximum dimension. Zero-born access reads the vertex prefix
without scanning higher-dimensional simplices. Stored cofaces
preserve non-flag topology and delayed higher-simplex values. The specialized H1
path keeps its existing apparent/emergent shortcuts; the generic path currently
uses clearing without those shortcuts. Oriented cofacets use the sign of their
omitted vertex; pivot columns are normalized over the selected field. No claim
of performance parity is made.

Explicit expansion uses unique increasing-vertex extensions and freezes all
stored simplices with lookup and both directions of incidence. Its ordering and
the compact H1 entry order use the comparison authority in `complex/simplicial`.
`SimplicialFiltration` retains construction dimension and scale provenance
separately for exact Rips, approximation and supplied flags. The old expansion
types remain available during migration.
Explicit zero-born computation retains union-find and coface clearing. Other
diagram inputs use `simplicial/input.rs` to convert selected stored boundaries
to field columns; representative requests additionally retain basis transformations. The immutable concrete type supplies face closure, ordered unique IDs
and oriented incidence, so this reader does not recheck them or compute the
boundary square. Its ID map covers only selected simplices, and ordered traversal
stops at the analysis cutoff. It still visits preceding higher-dimensional cells
to select the requested skeleton. External `FilteredComplex` inputs keep the
validating reader in `filtered.rs`; both readers produce `boundary::BoundaryInput`.
This working input carries selected IDs, dimensions, values and columns. Source
coverage and vertex counts stay in the adapters. `boundary::diagram` consumes
the input with field, dimension and established coverage; it does not import a
Builder, source dispatch or a particular complex representation.
Explicit computation rejects insufficient skeletons unless expansion certified
clique exhaustion. Graph construction and expansion do not
invoke persistence, and computation does not mutate stored topology.

H0 and H1 both use `src/persistence/union_find.rs`, with private state.
The component only tracks connectivity; its callers decide when to stop scanning
and how a merge contributes persistence pairs. H1 does not import H0's algorithm.

`resolve_rips_range` selects the cutoff and caller-visible coverage. Both paths
normalize raw intervals in `assemble_diagram`. That step applies requested
dimensions, zero-lifetime removal, and the public coverage/censoring convention.
The internal cone stopping bound must not replace the caller's coverage.
Results own their data and contain no simplex IDs or borrowed work buffers.

Private `DenseFlag` and `SparseFlag` implement `FlagAccess`: forward-ordered
edges, decreasing-ID cofacets and latest-facet lookup. The engine provides a
checkpoint callback so filtration never depends on persistence execution types.
`SimplexEntry` combines a combinatorial ID and value, not an array position.
Sparse cofacets intersect two sorted adjacency lists and retain the dense tie
order. The cone bound applies only to complete pairwise input, not arbitrary
supplied graphs.

`ThresholdRips` certifies coverage against all original pairs. `FlagFiltration`
defines the supplied graph itself, including permanently absent edges. Their
entry points select coverage before calling the shared engine. `PersistenceResult`
adds owned source context without changing the diagram or descriptors. Explicit
CSR-like offsets and neighbors belong to graph storage; pivots and heaps stay
private to each computation.

Requested representatives use `simplicial/representatives`. Implicit sources
materialize the required skeleton and assemble oriented boundaries; explicit
builder sources read frozen incidence through `simplicial/input.rs`. `algebra/reduction` owns
ordinary forward reduction and transformations, independently of filtration and
diagram types. `algebra/column` supplies sparse coefficient operations shared
with implicit cohomology and dual solves. The private test oracle remains separate.
Finite cycles use reduced death columns; unpaired cycles use birth transformations.

`flag/dispatch.rs` owns default exact-flag algorithm selection and applicable
preparation such as dense cone stopping. Its selected algorithms never call back
into dispatch. Explicit and approximate Rips adapters call simplicial cohomology
directly, retaining stored cofaces and approximation blockers. The optional-basis
policy is `simplicial::finish_zero_born`; algorithms with other input or witness
contracts need not use it. Shared mathematical options do not imply a universal
algorithm protocol. The [reduction walkthrough](persistence-reduction.md) traces
the owned-column and implicit-access alternatives.
`representatives/dual.rs` solves scale-specific boundary-annihilation and cycle
pairing constraints. Terms leave the computation as original vertex lists and
canonical coefficients, associated with positions in this result's sorted diagram.
These opt-in entry points return the same diagram as their implicit counterparts.

The numeric choices are `f64` filtration values and validated prime-u32 fields,
with F2 the default.
Generic interval types allow finite signed scales and arbitrary dimensions;
Rips entry points and Betti queries enforce their narrower supported contracts.
This representational flexibility is not a promise of additional algorithms.

## Test reference implementation

`src/persistence/reference/` contains `complex`, `boundary`, `explicit`, `rips`,
`column`, and `reduction`. The entire module is gated by `cfg(test)` and is absent
from production builds. It materializes a small 2-skeleton and performs ordinary
left-to-right sparse boundary reduction, independently of the optimized path.

Its `FilteredBoundary` contract requires finite nondecreasing filtration values,
strictly ordered boundary indices before their column, adjacent dimensions, and
boundary squared equal to zero. Sparse-column storage and reduction strategy are
separate. A hand-built filtered triangle verifies the reducer independently of
Rips construction. This is an internal oracle, not an advertised extension API.

The high-dimensional oracle in `tests/rips_expansion.rs` independently enumerates
vertex subsets by bitmask and reduces the ordinary boundary matrix forward.
It does not reuse production clique access, clearing or implicit reconstruction.

Correctness tests belong beside private invariants or under `tests/` for public
contracts. Diagnostic counters and ignored profiling entry points are test-only;
`tools/profile_*.py` invokes them explicitly. Production timings come from the
public API workers, never instrumented test builds.

## Repository support code

- `examples/`: runnable public-API usage.
- `tests/`: external callers' contracts, hand calculations, and properties.
- `benches/rips.rs`: dependency-free Rust benchmark.
- `benches/native/`: native H0/H1 workers, shared source pins and setup.
- `benches/pipeline/`: native complete-workflow workers and timing boundaries.
- `tools/`: optional external comparisons, benchmark controllers, and diagnostics.
- `docs/`: usage, reference, development, design, and upstream research.
- `benches/reporting.md`: cross-suite report and evidence rules.
- `benches/reports/`: maintained comparisons with measured revisions and evidence status.
- `target/`: ignored local build and experiment output; generated artifacts never
  enter the source repository.

## Extension rules

Keep public paths stable when splitting a file into private submodules. Add a new
public abstraction only when a concrete capability needs it and its validation
contract can be specified. A second filtration need not use a simplex-based
representation: it can share diagrams while owning its own input and algorithm.

General SPD/complex Hodge, general Dirac spectra, scalable persistent spectra
and optimal F2 projections
need actual producers and their [input](../research/input-contracts.md#computation-family-preparation-on-main-a7ee9e9)
and [result contracts](../research/result-contracts.md#computation-family-outputs-and-resources).
Non-diagram similarities need defined coordinates and units; exporters, external
learning and automatic feedback need the [handoff contracts](../research/analysis-learning.md).
None of these algorithms is implemented by the current interfaces.

IDs belong to one owner; ordered bases retain signs and associations. Filtration
values, spectral Grams and F2 class costs are distinct. Ordinary stage spectra
would not establish a persistent Laplacian, and critical-set proposals do not
compute F2 homology projections. Applications own feedback and recomputation.

Current integration has specific limits. `PersistenceExt` is sealed, its Builder
compute hook is private, and column arithmetic and work budgets are crate-internal.
`PersistenceData`, `ComputationContext` and `PersistenceResult` have no public
constructors. These facilities support in-crate
contributions, not a stable external algorithm plugin API. External callers can
construct `PersistenceDiagram` or implement `FilteredComplex` for the generic path.
That trait's `impl Iterator` returns make it a static generic interface, not a
`dyn`-compatible one. This does not prevent downstream types from implementing it.

`PersistenceDiagram` owns a nonempty `ComputedDimensions` set. `new(q, ...)`
records every dimension through q; `with_dimensions` supports H1-only and gapped
domains. `max_dimension()` is only the greatest member. Consumers query membership
through `computed_dimensions()` or `dimension`; an absent dimension
is an error even below the maximum. Current builders still compute contiguous
domains. Representative terms use simplex vertex lists, with persistent-cycle and
dual cocycle guarantees; generic cell computation still rejects representative requests.

Diagram reads expose a canonical logical sequence of `PersistenceInterval` values,
not borrowed physical rows. `dimension(k)` returns a borrowed `DiagramDimension`;
its fields are private and its iterator preserves order and multiplicity. The
current internal AoS vector remains unchanged. Neither diagram nor dimension
iteration allocates an intermediate interval buffer. Representatives address
canonical ordinals resolved by `interval(index)`, independent of storage layout.

`PersistenceResult` composes `PersistenceData` with optional representatives.
The common data owns diagram/context and exposes immutable borrows. Compatible
wrappers implement `AsRef<PersistenceData>` without converting, validating or
reconstructing context. Context-aware distance facades borrow each operand's data
then call a concrete implementation; raw descriptors continue to borrow diagrams.
`into_parts` moves data and witnesses together without reordering interval indices.
Source adapters use common internal result/context constructors; construction
facts and analysis settings remain separate from the computed diagram's domain.
See the [result migration](../design/kernel.md#result-api-migration) for the
pre-release semantic and signature changes.
The [kernel revision](../design/kernel.md#implementation-sequence) records the
implemented sequence and identifies separate future workstreams.
Its [extension policy](../design/kernel.md#extension-boundaries) distinguishes
static adaptation, result import and runtime selection.

Higher-dimensional Rips belongs at the filtration/cohomology boundary. Diagram
distances and landscapes can consume existing diagrams without changing Rips.
Non-prime coefficient rings would require different algebra and reduction
semantics; the implemented prime-field column API does not support them. Mapper need not flow through
persistent homology at all. These are boundaries for future work, not empty
modules to create now. See the [roadmap](../design/roadmap.md).

The [kernel design direction](../design/kernel.md) explains how these boundaries
can grow into a native Rust data analysis kernel. Its future capability plans
remain proposals. The [GUDHI C++ study](../research/gudhi-cpp.md) records the upstream
source evidence behind that direction.

## Sparse approximation boundary

Sparse Rips construction owns its compact graph, insertion radii and blocker.
The graph alone is insufficient to reconstruct its higher topology. Its access
implementation and explicit incidence implement the same `ZeroBornSimplicialAccess`
contract, including zero-born original vertex labels and a compact position map
for union-find. Oriented generic cohomology and representative reduction reuse
this access without approximation-specific algebra. The blocker is hereditary,
so unique-extension enumeration may prune rejected simplices safely.

`filtration/rips/approximation/metadata.rs` owns numerical parameters, full greedy order and radii,
retained IDs, metric evidence and conditional bound targets. This module depends
only on geometry's evidence enum, not on a borrowed distance input or algorithm.
Descriptors still consume ordinary diagrams; a caller choosing to discard result
context also discards approximation provenance. See the [sparse guide](../guides/sparse-rips.md).

## Shared filtered-complex boundary

`complex::SimplicialComplex` is the canonical concrete container;
`FilteredSimplicialComplex` is a compatibility alias. It validates face closure,
unique simplices and filtration monotonicity before freezing. The public
`FilteredComplex` trait exposes only cells, dimensions, values and integer
boundaries. `persistence/filtered.rs` reads this contract without graph or Rips
assumptions. Its diagram-only reducer retains no representative transformations.
Explicit simplicial representatives use the concrete frozen-incidence reader
in `persistence/simplicial/input.rs`, followed by the existing boundary reducer
and basis/dual extraction. Direct Rips engines retain their zero-born coface contract.

`filtration::SimplicialFiltration` is a certificate-bearing construction result,
not a second topology container. It owns `SimplicialComplex` plus source coverage
and dimension evidence. `ComputationContext` reuses `FiltrationContext`, whose
typed source keeps Rips approximation metadata local to the Rips variant. Stored
simplex values determine the maximum filtration value; maximum edge value is not
a generic completeness certificate. Source units are explicit or unspecified.

`SimplicialStage` borrows a source's scale-selected prefix and its optional
construction wrapper, preserving IDs and signed incidence without allocating
stage storage. `complex/filtered.rs` exposes its cells through `FilteredComplex`;
`persistence/source.rs` composes its contextual analysis with the existing
supplied/certified paths, retaining coverage and skeleton checks. Stage inclusion
access only accepts increasing scales of the same owner and certificates.

Supplied signed filtrations and non-simplicial cell adapters are covered by
`tests/filtered_complex.rs`. Alpha geometric predicates and triangulation remain
future geometry work; no empty directories or placeholder constructors exist.
