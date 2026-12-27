# Route integration and compatibility acceptance

[Documentation](../README.md) / Research / [#86](https://github.com/Aequiludium/cocycle-rs/issues/86)

**Dated integration candidate and future handoffs.** Baseline hashes, original
PR dispositions and acceptance counts below remain historical evidence. The
[version status](../README.md#version-and-capability-status) and
[architecture](../development/architecture.md#six-responsibilities-and-data-routes)
own the unified checkout scope. This report composes the
[input](input-contracts.md) and [result](result-contracts.md) proposals; its
handoff tables are route requirements, not additional authoritative APIs.

The 2026-10-11 baseline separated interface preparation from later algorithm
integration. Its hand calculations are not algorithm executions. The current
finite F2 workflow and bounded research experiments are identified in the
#90/#93 sections and coverage table below; historical stack states remain dated.

On 2026-10-12, main `c85ef24853fb19d510602e7339f82065a3dafdba` already contains
#102-#107 and #112 through [PR #122](https://github.com/Aequiludium/cocycle-rs/pull/122).
Its [post-merge CI](https://github.com/Aequiludium/cocycle-rs/actions/runs/38151978060)
passed all eight jobs. PR #100 is synchronized with that main through ordinary
merge history but remains unmerged. Relative to the synchronized stage branch,
this integration layer adds only the signed-stage consumer regression below,
this report and its documentation index entry. Adopted legacy migration and
the remaining stage candidate have separate acceptance boundaries; the original
2026-10-11 hashes and counts below remain dated evidence. Later stack entries
prepare future contracts, without delivering their algorithms or a release.

## Integrated existing pipeline: #87 and #94

The frozen pre-migration baseline for closed #87 is main
`a7ee9e911dcdeaea137b682bf383f7c2e1d090d5`. The integrated input commit is
`177790cdb123be07e2192f68700b45077d812e99`, on a new feature branch. It contains
the following original PR commits through ordinary merges; their branches and
review gates remain intact. This is a reviewable integrated candidate, not an
assertion that those PRs have merged into main.

| PR / issue | Fixed original head | Actual disposition in this version |
| --- | --- | --- |
| #104 / #72 | `ade7ff83b7e043a8eed072cc6d6e9653aaca0810` | Source-owned Rips/simplicial adapters and one ordinary interval assembly owner; unchanged sealed public paths and mathematical kernels. |
| #105 / #79 | `f7bdf0b4ada8dccb55b3db3a02a2a32fee67edf3` | Retain the established result/read owners; exercise witness-preserving moves and reads after releasing sources. |
| #107 / #82 | `466609721ffd1acde4a792b8df22e4ed54ae95f2` | Retain concrete diagram preparation/solvers and callers; preserve both result and distance disposition tables. |
| #106 / #85 | `0f1e270fdc59e0d5128b85d5c129c88b3f104ea3` | Retain descriptors; include cutoff/multiplicity regression and existing consumer examples. |
| #100 / #69 | `991e867f6897aaa79163c283a2e23551d066ed6a` | Same-owner borrowed stages/inclusions, with the two stage hooks routed to #104's relocated adapters. |
| #102 / #65 | `0cff0f0bbd2daf58d7391f31fe17bef5fdfc6963` | Source/basis construction example; no new topology container. |
| #103 / #71 | `913b4d7c438a113788bdd9694f08a6e51612225a` | Retain the migration map and current-versus-future scope correction. |
| #112 / #73-#76 stage A | `cc1cddeb8175032a4ccca9ae06788dadb54a627a` | Retain proposed family contracts; no spectral, Dirac, projection or generalized solver. |

Shared index and report conflicts preserve all relevant sections. The integrated
version does not adopt #26/#49's pending preparation API, #56's experimental
dispatch, non-diagram comparisons or a learning runtime. Final file contents,
rather than superseded intermediate commits, define the candidate's scope.

### Identity, errors and consumers

`tests/filtered_complex.rs` includes
`staged_results_keep_witnesses_and_consumers_after_source_release`: a signed
triangle with gapped vertex labels, births -2, edges at 0 and filling at 2.
Same-owner inclusions preserve integer incidence. Over F3, analyzing the original
source through stage 0 yields censored H1; explicitly importing that stage as a
supplied ring yields an essential class. Comparing the censored diagram fails.
At stage 2 the owned result has H1 [0,2), and both cycle/cocycle witnesses still
address its ordinal after every input owner and request is released. The cycle's
edge boundary is independently expanded modulo 3 using original vertex labels.
The moved result supports Betti [0,1,1,0], finite mass 2, raw self-distance
0 and comparison to computed-empty H1: bottleneck 1, W1-L-infinity 1,
W2-Euclidean sqrt(2). These are hand-derived expectations.

The complete existing suite also protects implicit point/matrix Rips and flag,
external cells, signed/unequal births, prime fields, H2+ fallback, sparse blockers,
duplicate ordinals, computed-empty/missing dimensions, source coverage and
per-terminal cancellation/budget retry. A failed terminal returns an error,
never a partial diagram/scalar. Reusing `Execution` starts a fresh budget on each
terminal. Context-aware comparison checks field/declared scale; physical units
and truthful dataset declarations remain caller responsibilities. In particular,
contextual self-comparison of this supplied signed source fails because it has
no declared edge-length convention. Explicit raw comparison is a caller choice;
equal operands do not bypass the contextual premise.

### Cost and exit boundaries

The adapter and assembly moves retain call, validation, reservation/clone,
checkpoint and workspace-lifetime order. Their source-normalized bodies match
the frozen baseline; source-specific readers still distinguish trusted frozen
owners from externally validated cells. Already conforming result, distance and
descriptor owners are retained, with no duplicate implementation. The new test
and this report add no runtime allocation, dispatch or dependency to the crate.

Stage selection remains O(log n) time and constant space; same-owner inclusion
validation is constant-time and traversal is O(selected cells), without allocation.
Requested dense exports, matching point buffers, descriptor outputs and opt-in
representative skeleton/transformation storage retain their respective costs.
This is a source-level cost audit, not a new timing/RSS baseline or speedup.
Future changes to actual allocation/routing/workspaces require matched measurements.

Local checks, exact-head hosted native comparisons, review, main integration and
release are separate facts. #94's implementation acceptance is reviewable on this
combined version; its final main exit happens only after approved integration.
Closing #94 does not close the future algorithms in #88-#93, reopen #95-#97 or
certify a release. #57's eventual exit record must retain these boundaries.

### Executed candidate checks

On the integrated candidate plus the new regression, Rust 1.98.1 debug/release
and Rust 1.91 tests each pass 224 tests/doctests, with four opt-in diagnostics
ignored. All-target MSRV, Clippy with warnings denied, crate and standalone
formatting, strict rustdoc, all ten examples, construction/critical-set example
tests in debug/release/MSRV, and all eleven maintained Markdown doctest pages
pass. Package construction and the 188-file package list pass. Source, Markdown,
local collaboration and diff checks pass. The same tree's Linux tool suite
passes all 98 tests. Exact-head hosted/native acceptance is recorded in the PR,
separately from these local checks.

Two initial harness failures are retained in local evidence: the first new test
incorrectly expected contextual distance on unspecified supplied scales, and
the first Linux invocation mishandled its successful test process's exit code.
The test now protects the actual rejection contract; direct WSL execution
returns success. Neither failure required a production-code change.

Reproduce with [CONTRIBUTING's verification commands](../../CONTRIBUTING.md#verification)
on the PR's exact head. The integration-specific command is
`cargo test --locked --test filtered_complex staged_results_keep_witnesses_and_consumers_after_source_release`.
Generated command logs remain under ignored `target/p4-c-spr/`; no raw artifacts
enter the crate or PR. Later stack entries add only interface documentation and
finite hand checks, with their own evidence and no algorithm acceptance claim.

## Single-scale spectral and Dirac handoff: #88

Historical Stage A context: at this stack entry the real Laplacian/Dirac
producers remain #73/#74 and new result readers remain #109; the bounded
operators and readers were subsequently integrated through #134 (see the
current coverage table below). No numerical solver, manufactured spectral
result or mandatory persistence call is introduced at this interface stage. Existing
`SimplicialComplex`, `SimplicialStage`, signed incidence and `FilteredComplex`
stay in their original owners. The runnable
[stage extraction](../guides/interface-contracts.md#read-a-signed-stage-for-a-matrix-consumer)
and construction example exercise the available source-to-basis part.

| Handoff field | Existing read / caller declaration | Future validation and consumer |
| --- | --- | --- |
| Snapshot and selection | Borrow one owner; select all stored topology or an inclusive `stage(scale)`; retain source coverage/skeleton facts | Owned output retains source/selection descriptions; counts or equal `SimplexId` indices do not authenticate another owner. |
| Ordered bases | Restrict source traversal by degree; keep position-to-original-cell keys | A columns and D rows use exactly the same current basis. Empty bases retain 0-by-n/n-by-0 shapes. |
| Domain and incidence | Read integer boundary signs; explicitly choose real/complex coefficients | Check AD=0 in that domain. PH's F2 check does not certify a naive real lift. Complex adjoints conjugate. |
| Inner products and weights | Explicit positive-definite degree Grams, including the choice G=I | Validate shape/finiteness/positivity, units and adjoints. Filtration values and F2 costs are different quantities. |
| Operation and output | Degree, full/lower/upper Hodge choice; Dirac degree range/offsets; numeric policy and requested eigenpairs/vectors | Preserve operator/eigenproblem identity, multiplicity, value/vector pairing and actual residual/orthogonality evidence. Partial eigenpairs do not certify nullity. |
| Costs and ownership | Borrow incidence/bases during extraction; materialize only a requested owned layout | Dense export costs mn+np entries, with independent shapes; sparse consumers can traverse incidence. No source clone, explicit Rips expansion or PH rerun is required by this contract. |

The [family proposals](input-contracts.md#laplacian-input-and-operation-proposal)
define `L=A_adjoint A + D D_adjoint`, weighted adjoints and descriptive calls;
the [Dirac proposal](input-contracts.md#dirac-input-grading-and-truncation-proposal)
defines the graded `K=d+d_adjoint`. Result readers use the
[spectral contract](result-contracts.md#spectral-values-and-vectors), rather than
importing a diagram or treating small residual as a complete eigensystem.

For the guide's signed triangle, the unfilled edge window has
A=[[1,1,0],[-1,0,1],[0,-1,-1]], D:3-by-0. Under standard real Grams its
edge Hodge expectation has eigenvalues (0,3,3), with kernel (1,-1,1).
Adding the face D=(1,-1,1)^T gives 3I and no H1 kernel. An ordinary edge Dirac,
in basis (v0,v1,e01), squares to the ordinary H0/H1 blocks; restricting to C1
instead gives zero Dirac, not the full L1=[2]. These are hand expectations.

The following exact integer checks reproduce the chain/kernel and Dirac-square
claims without constructing a spectral result or invoking an eigensolver:

```python
# Hand contract #88; standard real Grams, ordinary nonaugmented degrees.
a = [[1, 1, 0], [-1, 0, 1], [0, -1, -1]]
z = [1, -1, 1]
lower = [[sum(row[i] * row[j] for row in a) for j in range(3)]
         for i in range(3)]
assert [sum(x * y for x, y in zip(row, z)) for row in a] == [0, 0, 0]
assert [sum(x * y for x, y in zip(row, z)) for row in lower] == [0, 0, 0]
assert [[lower[i][j] + z[i] * z[j] for j in range(3)] for i in range(3)] == [
    [3, 0, 0], [0, 3, 0], [0, 0, 3]]
assert sum(lower[i][i] for i in range(3)) == 6
assert [[sum(lower[i][k] * lower[k][j] for k in range(3))
         for j in range(3)] for i in range(3)] == [
             [3 * x for x in row] for row in lower]
k = [[0, 0, -1], [0, 0, 1], [-1, 1, 0]]
assert [[sum(k[i][r] * k[r][j] for r in range(3)) for j in range(3)]
        for i in range(3)] == [[1, -1, 0], [-1, 1, 0], [0, 0, 2]]
assert k[2][2] == 0  # C1-only Dirac loses the adjacent-degree contribution.
print("#88 signed chain/kernel and Dirac-square hand contracts passed")
```

A computed empty degree uses explicit zero shapes and a valid zero-size Gram;
an omitted required degree is missing input. Nonfinite scales/coefficients,
unidentified basis changes, singular/indefinite Grams and unsupported complex
arithmetic must fail, not yield empty or zero spectra. Unknown source completion
cannot be promoted by a matrix export. Weighted generalized and normalized
operators retain their separate definitions; an ordinary Euclidean solver is
not valid for an arbitrary G-self-adjoint coordinate matrix.

Historical Stage B follow-up: the actual #73/#74/#109 producers have since been
integrated through #134, including direct input-to-operator-to-reader workflows,
independent eigenpair/nullity/Dirac checks and extraction versus solving
evidence; remaining general/scalable extensions are tracked in the coverage
table below. Current doctests and integer checks establish
only the source/interface contract. The existing implicit PH fast path and its
performance gates are untouched.

## Persistent spectral handoff: #89

Use #69's existing finite same-owner stages and identity inclusions as the
available input, together with #73's spectral conventions. A list of ordinary
stage spectra does not implement the pair's persistent spectrum. The bounded
`PersistentLaplacian`/`LaplacianSpectrum` reader consumes both stage identities
and the actual persistent operator definition.

The selected first mathematical contract is the real, ordinary nonaugmented
persistent Laplacian for a weighted simplicial inclusion, following Mémoli,
Wan and Wang, [arXiv:2012.02808v3](https://arxiv.org/html/2012.02808v3),
section 2.2 equation (4), section 2.3 Theorem 2.7 and section 5.1. We read these
definitions, including the requirement that source weights restrict from the
target; this is theoretical reading, not execution of their algorithms.
For K contained in L, use the subspace of target (q+1)-chains whose boundaries
land in Cq(K), with the induced target inner product. If E is the restricted
boundary and A is K's degree-q boundary, the operator on Cq(K) is
`E E_adjoint + A_adjoint A`. Its nullity is the real persistent Betti number.
The same-stage case reduces to ordinary Hodge. Independent stage nullities,
row-deleting a target boundary, and F2 Betti numbers do not replace this contract.

| Handoff | Requirement and current boundary |
| --- | --- |
| Pair identity | One owner/snapshot, inclusive scales s<=t, source coverage/skeleton and retained stage-to-owner keys; `inclusion_into` rejects different owners, including equal clones. |
| Degree bases/maps | Ordered source/target bases and signed inclusion in every required adjacent degree; verify both chain-map squares. An ordinary barcode does not supply these maps. |
| Domain/inner product | Explicit real coefficients; positive target degree inner products restrict to source. The restricted upper-domain basis needs its induced Gram, even when original simplex Grams are identity. Arbitrary incompatible Grams are outside the first contract. |
| Operator/result | Degree q, pair (s,t), source basis, restricted domain and adjoints, normalization, arithmetic, requested eigenpairs/vectors and numerical evidence; no single-stage identity substituted. |
| Ownership/cost | Stage/inclusion reads borrow the owner without allocation; finding the restricted subspace and its basis/Gram is new producer work. Its cost is distinct from eigen-solving or copying requested output. |

This executable source check uses only the existing stage API. K has two
vertices; L connects them by a new middle vertex and two edges. No PH or spectral
terminal is called:

```rust
use cocycle::complex::{Simplex, SimplicialComplex};
let source = SimplicialComplex::new(vec![
    Simplex::new(vec![0], 0.)?, Simplex::new(vec![2], 0.)?,
    Simplex::new(vec![1], 1.)?, Simplex::new(vec![0, 1], 1.)?,
    Simplex::new(vec![1, 2], 1.)?,
])?;
let early = source.stage(0.)?;
let later = source.stage(1.)?;
assert_eq!((early.len(), later.len()), (2, 5));
assert_eq!(early.simplices().iter().map(|s| s.vertices()).collect::<Vec<_>>(),
           [vec![2], vec![0]]); // The source's tie order is retained, not resorted.
assert_eq!(early.inclusion_into(&later)?.len(), 2);
assert!(early.inclusion_into(&later)?.all(|(a, b)| a == b));
# Ok::<(), cocycle::Error>(())
```

For the hand calculation, explicitly reorder target vertices as (0,1,2) and
edges as (01,12), with standard Grams. The middle boundary row forces c01=c12.
The upper-domain basis (1,1) has Gram 2, restricted boundary (-1,1), and
persistent L0 is one half of [[1,-1],[-1,1]], with eigenvalues (0,1), nullity 1.
Ordinary K has a zero 2-by-2 Laplacian and nullity 2; ordinary L has spectrum
(0,1,3) on three vertices. Deleting the middle row gives I2, wrongly nullity 0.
The following rational checks verify this example, including its induced Gram;
they do not construct a production persistent Laplacian:

```python
# Hand contract #89; explicitly declared coordinate order and standard Grams.
from fractions import Fraction as F
b = [[-1, 0], [1, -1], [0, 1]]
upper_basis = [1, 1]
assert sum(x * y for x, y in zip(b[1], upper_basis)) == 0
restricted = [sum(x * y for x, y in zip(b[r], upper_basis)) for r in (0, 2)]
gram = sum(x * x for x in upper_basis)
assert restricted == [-1, 1] and gram == 2
persistent = [[F(x * y, gram) for y in restricted] for x in restricted]
assert persistent == [[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]]
assert [sum(row) for row in persistent] == [0, 0]
assert [row[0] - row[1] for row in persistent] == [1, -1]
naive = [[sum(b[i][k] * b[j][k] for k in range(2)) for j in (0, 2)]
         for i in (0, 2)]
assert naive == [[1, 0], [0, 1]] and naive != persistent
print("#89 restricted-domain Gram and persistent-nullity hand contract passed")
```

Empty source degree is a valid zero-size operator; absent required target degree
is missing input unless the selected finite source explicitly has no such cells.
Unknown coverage, changed weights, reverse scales, cross-owner IDs and incompatible
maps must fail rather than silently compare equal shapes. The same-source
integer inclusion can be reduced to F2, but a real spectral nullity concerns
real homology; torsion may make a prime-field PH result different.

The bounded real restricted-domain producer and `LaplacianSpectrum` reader now
implement this handoff. Their tests and the optional spectral-feature
reproduction compare the constructed operators and spectra against independent
rational/nullspace and restricted-boundary controls, including the same-stage
Hodge limit, singular blocks, eigenpair residuals and source extraction/subspace
costs. The hand example above remains a contract check; scalable sparse persistent
spectra and arbitrary weighted Grams remain outside this bounded dense route.

## F2 class and transport handoff: #90

The existing source producer is #69's same-owner stage/incidence access;
#75's window/legality/query contract defines the projection producer. The
[F2 family proposal](input-contracts.md#f2-window-legality-and-query-proposal)
and [result readouts](result-contracts.md#f2-projections-actions-and-query-records)
own those definitions. This route integrates their identities and maps, not a
second solver, reference snapshot schema or a CriticalSetWorkspace projection.

| Field or transition | Required meaning |
| --- | --- |
| Degree-k window | A:m-by-n, D:n-by-p over F2, AD=0, three ordered degree bases with source/stage keys and explicit empty dimensions. Sum signed integer incidence before reducing modulo 2. |
| Positive costs | Exactly n positive costs with units/arithmetic and a basis-aligned identity; the initial bounded proposal uses checked integers. Costs are not filtration values or real Grams. |
| Stage map | Jprev/Jcur/Jnext with `A_t Jcur=Jprev A_s` and `D_t Jnext=Jcur D_s` over F2; same-owner inclusion supplies coordinate injections, not arbitrary chain maps. |
| Query/result | A usable legal P, same source/basis/cost description, operation/solver evidence and availability; class queries require cycles. `Computed(0)` is a value; unavailable optimality is not zero. |
| Transport | For a source class representative z, `P_t Jcur z` is its chosen target representative. Validate class preservation with a target-boundary preimage; do not demand that arbitrary representative complements commute as matrices. |
| Borrow/move/cost | Borrow stages/incidence while extracting a requested window; an owned result must own enough basis/source descriptions to outlive the source. Window extraction, legality verification, solving, action and boundary-preimage checking have distinct future charges/costs. |

Legality checks all four conditions: P squared equals P, AP=0, PD=0, and
(I+P)z is in image(D) for every cycle z. P=0 passes the first three on a ring
but fails the fourth. Feasible, independently verified legal, and globally
optimal are separate claims. Preserve an independent cycle/boundary-rank check;
do not promote selected mass to minimum-class mass or ordinary PH representatives
to a validated projection family.

The first declared sample is the triangle ring at s=1 and filling at t=2 from
the interface guide. In its edge order (20,30),(10,30),(10,20), the F2 cycle is
z=(1,1,1). Ring D:3-by-0; target D=z. Choose the hand projection P_s whose
first column is z and other columns are zero; choose P_t=0. Jcur and Jprev are
identity, while Jnext maps the zero source face space into the new face space.
The two chain squares hold. Transport sends z to zero, with target preimage 1
because D_t*1=z. Thus the class dies; this is not a transport failure. Costs
(2,3,5) give source selected mass 10 and target selected mass 0. Although both
matrices are legal, `P_t Jcur` does not equal `Jcur P_s`; legal projections choose
complements, not a mandatory commuting matrix family.

This exhaustive eight-chain check validates only the declared hand matrices,
their class preservation and transport witness, without solving for a P:

```python
# Hand contract #90; declared F2 triangle ring/fill, not a solver invocation.
from itertools import product
a = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
z = (1, 1, 1)
ps = [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
pt = [[0, 0, 0] for _ in range(3)]
def action(matrix, x):
    return tuple(sum(b * c for b, c in zip(row, x)) % 2 for row in matrix)
zero = (0, 0, 0)
cycles = [x for x in product((0, 1), repeat=3) if action(a, x) == zero]
assert cycles == [zero, z]
for p, boundaries in ((ps, (zero,)), (pt, (zero, z))):
    for x in product((0, 1), repeat=3):
        assert action(p, action(p, x)) == action(p, x)
        assert action(a, action(p, x)) == zero
    assert all(action(p, b) == zero for b in boundaries)
    assert all(tuple(b ^ c for b, c in zip(x, action(p, x))) in boundaries
               for x in cycles)
assert action(ps, z) == z and action(pt, z) == zero
assert tuple(b ^ c for b, c in zip(z, action(pt, z))) == z  # D_t * 1.
costs = (2, 3, 5)
assert sum(c * x for c, x in zip(costs, action(ps, z))) == 10
assert sum(c * x for c, x in zip(costs, action(pt, z))) == 0
assert z not in (zero,)  # False zero-P on the ring fails homology preservation.
print("#90 F2 legality, class death and boundary transport hand contracts passed")
```

Wrong order/shape/domain, a noncycle class query, nonpositive costs, stale cost
identity, cross-owner stages or an invalid chain square must fail. Explicit
empty current degree n=0 permits a zero-size window and no costs; missing a
required degree is a different state. Topology-equivalent or equal-sized
windows do not identify their coordinates. An explicit basis permutation must
transform A/D, all three maps, costs, actions and query keys consistently.

The [native feasible producer](../guides/homology-operators.md) supplies the
bounded-integer, same-owner inclusion subset of stage B in this checkout.
`OperatorFamily::from_stages` checks the real source/certificate association
and shares one extraction/validation/solve budget. `track_query` rejects foreign
runs; `boundary_preimage` returns next-basis coefficients for independent replay
against target D. The triangle example executes class death and its filling,
while tests also cover empty/repeated scales, source-drop lifetimes and costs.
Global optimization, arbitrary linear maps and unobserved continuation remain
future work. The fixed reference is an external oracle, not a runtime dependency;
frozen public-workflow timings do not measure this new composed stage terminal.
Main merge, hosted acceptance and release remain separate from local validation.

The bounded #75/#90 route is implemented on main through #123/#134. The public
`homology_operators` example executes both single-scale readout and finite
transport. The separate-PH integration test uses three disjoint rings, two
different finite deaths, terminal survival and a repeated observed scale. It
checks the family against ordinary PH and replays every source cycle-basis
representative's target-boundary witness. Owner/run mixing, cost changes,
noncycles, overflow, cancellation and retries remain covered by existing tests.
Accepting this finite coordinate-inclusion route does not adopt global minimum
stretch or arbitrary chain maps. Those extensions need their own selected
definitions and consumers; they are not hidden functionality of this API.

## Direct comparison and consumption handoff: #91

The Unreleased [point-set comparison](../guides/interface-contracts.md#compare-point-sets-and-retain-sample-identities)
supplies #110's selected Euclidean Hausdorff route and identified sample matrix.
The [comparison routes](../guides/interface-contracts.md#compose-direct-comparison-routes)
now exercise direct geometry, actual PH results and a bounded aligned-filtration
recipe. They reuse the existing producers/matchers rather than adding a facade.

Use #81's [existing comparison contract](result-contracts.md#existing-distance-boundaries-and-migration-decision-on-main-a7ee9e9).
Concrete raw/contextual diagram metrics and the selected Hausdorff comparison
are callable. The fixed-domain filtration example is application-owned;
arbitrary spectral and projection comparisons still need a separate definition.
This route layer adds no generic distance entry, pairwise-matrix scheduler,
invented numeric value or second matcher.

| Comparable object | Information at the boundary | Current availability / future decision |
| --- | --- | --- |
| Geometry | Point/set/matrix interpretation, sample IDs/order, ambient metric, coordinate dimension, units, normalization and missing/empty policy | Nonempty Euclidean Hausdorff sets and identified matrices; the example validates declared metadata and consumes the nearest-sample scalar. |
| Filtered topology | Source snapshot, stage/scale or whole filtration, ordered keys/maps, field, coverage, units and topology interpretation | Complete same-key assignments use the example's finite sup recipe and independent PH bound; arbitrary unlabeled/relabelled complexes remain unsupported. |
| Ordinary diagrams | Requested computed degree, multiplicity, complete coverage, endpoint semantics; field and declared scale for contextual calls | Existing bottleneck-L-infinity, W1-L-infinity and W2-Euclidean calls. Raw calls leave context/physical-unit checks to the caller. |
| Spectrum / projection | Actual producer identity and result availability, degree/basis/Gram/domain, eigenproblem or legal P/cost/certificate; meaningful coordinate identification if needed | Contract information only. Do not compare arrays solely by size or require an arbitrary choice of eigenvector signs/repeated-eigenspace bases. |
| Scalar-to-analysis | Operand/sample association, operation/metric/order, units, finite/infinity success versus error | Existing application code can consume successful scalars directly. Scalars retain none of those associations by themselves. |

The following runnable route compares supplied logical diagrams and consumes
the scalar without constructing geometry, calling PH or requiring a new analysis
algorithm. Application keys remain attached outside the borrowed diagram calls:

```rust
use cocycle::diagram::{ComputedDimensions, Coverage, IntervalEnd,
                       PersistenceDiagram, PersistenceInterval};
use cocycle::diagram_distances::{bottleneck_distance, bottleneck_distance_with,
                               wasserstein_1_infinity, wasserstein_2_euclidean};
use cocycle::execution::Execution;
let bar = PersistenceInterval::new(1, -2., IntervalEnd::Finite(0.))?;
let first = PersistenceDiagram::with_dimensions(
    ComputedDimensions::new(vec![1, 3])?, Coverage::Complete, vec![bar, bar])?;
let second = PersistenceDiagram::with_dimensions(
    ComputedDimensions::new(vec![1, 3])?, Coverage::Complete, vec![])?;
let distance = bottleneck_distance(&first, &second, 1)?;
let associated_value = ("sample-a", "sample-b", "bottleneck/L-infinity/H1", distance);
assert_eq!(associated_value.3, 1.);
assert!(associated_value.3 <= 1.); // Direct application consumption.
assert_eq!(wasserstein_1_infinity(&first, &second, 1)?, 2.);
assert!((wasserstein_2_euclidean(&first, &second, 1)? - 2.).abs() < 1e-14);
assert_eq!(bottleneck_distance(&first, &second, 3)?, 0.); // Computed empty.
assert!(bottleneck_distance(&first, &second, 2).is_err()); // Missing degree.
assert!(bottleneck_distance_with(&first, &second, 1,
    &Execution::default().max_work(0)).is_err());
# Ok::<(), cocycle::Error>(())
```

Every requested operand is validated; an invalid second operand is not hidden
by a valid first one. Unknown fields/units/bases, a missing producer, an
unsupported operation or mathematically undefined similarity must remain
explicitly unavailable or erroneous in the eventual concrete interface, never
silently zero/NaN. No new error variant is proposed here. Existing matching
rejects censored/incomplete input and missing degrees; unequal essential counts
give mathematical positive infinity. Overflow, cancellation and budget
exhaustion are errors. A computed-empty complete degree can validly give zero.

Borrowed diagram calls retain their existing point-buffer/matching costs and
fresh terminal budgets. Direct analysis of the successful scalar does not rerun
PH. Exporting a requested representation can allocate and discard provenance;
that loss must be named. Existing result/descriptor implementations and pending
#26/#49 preparation stay in their original owners.

Stage B now has a bounded executable route in `examples/comparison_routes.rs`:
data-to-Hausdorff-to-nearest-sample, computed-Rips-result-to-matching-to-threshold,
and fixed-key-filtration-sup-to-computed-PH-bound. The six example tests reject
unknown/mismatched declarations, wrong domains, context/coverage/degree errors,
numeric overflow and controlled failures while preserving owned results.
Independent rational/tiny matching expectations, four GUDHI PH recomputations
and six native Topp checks replay exported actual inputs/results. Preparation,
PH, conversion, comparison and analysis costs have explicit scopes. These are
finite integration examples, not a universal comparison API, generic kernel
proof, cross-library speedup, merge or release claim.

## External learning data handoff: #92

The two planned routes are topology-to-external-tool and
filtration-stage-to-external-tool. Neither requires PH, a diagram or distance.
#84's [analysis/learning report](analysis-learning.md) supplies the existing
descriptor and export boundaries. The bounded #111 reproduction now supplies
actual Rust two-scale persistent spectra, exported feature/mask arrays and a
separate scikit-learn consumer; a general external trainer, binding or new
feature algorithm remains outside that file-exchange route.

| Information | Direct topology route | Stage route / integrity check |
| --- | --- | --- |
| Sample identity/order | Application-owned sample key, dataset snapshot and ordered sample position | Same sample identity plus stage index and finite signed inclusive scale; sample order and scale order are different. |
| Source/topology | Explicit selected topology, original cell keys, dimensions, signed incidence and source coverage | Present cells and stage-to-owner association; sampling/skeleton/approximation facts survive export. An absent required degree is not computed empty. |
| Coordinates/features | Declared feature meaning, units/domain, shape, degree-specific ordered row keys and supplied values | State whether features vary by stage; permute feature rows with the corresponding basis. No silent default feature or zero padding. |
| Coefficients/weights | Integer signs or explicitly converted field; filtration, cost and Gram quantities are separately labeled | Do not turn a filtration value into a conductance, training label or class cost implicitly. |
| Ownership/failure | Borrow source/values during an explicit export; serialize/copy only the requested arrays | External bytes own their keys and interpretation. Nonfinite values, duplicate keys, shape/order mismatch, write/process failure and output-key mismatch fail visibly. |
| Returned output | External tool/version/configuration, sample keys and requested output meaning/shape | Every returned row joins by its declared sample/stage keys; reordering is explicit. Missing, duplicate or foreign keys are errors, not padding or success. |

For a first simple consumer, propose UTF-8 JSON Lines: one independently shaped
record per sample/selection, signed integer boundary terms, original cell keys,
and explicit feature row keys. This is a **contract sample**, not a public
serializer/schema API or an executed exchange with a trainer. A compact binary
layout can be chosen later if an actual consumer needs its cost; the logical
fields and shapes must survive that choice. JSON objects' key ordering is not
the mathematical basis order; arrays carry the declared order.

The following tiny one-edge sample uses an explicitly chosen external basis
(10),(20),(10,20), with caller-supplied vertex coordinates -3 and 5. This basis
can differ from source tie order only with a corresponding boundary/feature
permutation. Two records keep sample order fixed while changing selection:

```python
# Hand contract #92; local JSON roundtrip, no file export or external call.
import json
record = {
    "format": "cocycle-chain-handoff-v1-contract",
    "sample_key": "edge-a", "sample_order": 0, "snapshot": "fixture-1",
    "selection": {"kind": "supplied-topology", "scale": None},
    "domain": "signed-integer", "coverage": "complete-supplied-source",
    "bases": {"0": [[10], [20]], "1": [[10, 20]], "2": []},
    "boundaries": {
        "1": {"shape": [2, 1], "terms": [[0, 0, -1], [1, 0, 1]]},
        "2": {"shape": [1, 0], "terms": []}},
    "features": {"degree": 0, "shape": [2, 1], "row_keys": [[10], [20]],
                 "values": [[-3.0], [5.0]], "meaning": "supplied-coordinate",
                 "units": "dimensionless"}}
stage = json.loads(json.dumps(record, allow_nan=False))
stage["selection"] = {"kind": "stage", "index": 1, "scale": 1.0}
stage["coverage"] = "selected-sublevel-of-fixture-1"
records = [record, stage]
wire = "\n".join(json.dumps(r, allow_nan=False) for r in records)
restored = [json.loads(line) for line in wire.splitlines()]
assert restored == records
for r in restored:
    f = r["features"]
    assert f["row_keys"] == r["bases"][str(f["degree"])]
    assert f["shape"] == [len(f["values"]), len(f["values"][0])]
    assert r["boundaries"]["2"]["shape"] == [1, 0]
assert restored[0]["sample_key"] == restored[1]["sample_key"]
assert restored[1]["selection"]["scale"] != restored[1]["features"]["values"][0][0]
permuted_keys = list(reversed(record["features"]["row_keys"]))
assert permuted_keys != record["bases"]["0"]  # A row-order mismatch is detectable.
try:
    json.dumps({"feature": float("nan")}, allow_nan=False)
except ValueError:
    pass
else:
    raise AssertionError("nonfinite JSON features were silently accepted")
print("#92 sample/shape/empty-boundary JSON handoff contract passed")
```

Empty datasets and zero-size degrees preserve requested shapes and availability;
ragged features need a separately declared layout. Vertex-coordinate dimension
is distinct from chain degree or number of cells. Serialized `SimplexId` indices
cannot authenticate another owner; this first simplicial sample uses original
vertex tuples and an explicit snapshot declaration. Truth of dataset declarations
and train/test splitting remain application responsibilities. Metadata must not
be stripped merely to satisfy an external tensor's shape.

Source reads are borrowed; selected basis/feature buffers and serialization
allocate or copy explicitly. Process setup, serialization, external execution
and output validation are distinct cost/error boundaries. No Rust mathematical
core dependency on an ML runtime is introduced.

The local roundtrip above remains interface evidence. The bounded graph/stage
implementation added on 2026-10-23 uses the existing supplied-complex and stage
readers with a separate scikit-learn fit/predict process; see the
[replay commands and acceptance contract](https://github.com/Aequiludium/cocycle-rs/blob/main/tools/README.md#direct-external-learning-acceptance-92).
It verifies both actual exports, independent signed incidence and GUDHI sublevel
sets, complete sample/stage and label joins, failure propagation, and scalar
replay of returned predictions. Source/base SHA, dirty state, source/binary/input
hashes, pinned dependencies and process costs accompany each run. Empty stages,
isolates and nonconsecutive original vertex IDs are exercised explicitly.
The external consumer receives exported records plus a sample/layout/label
manifest. The manifest contains sample keys/order, source snapshots, the shared
ascending vertex-ID universe, stage grid, labels and split keys, without per-cell
births or coordinate values. Each exported record declares its own ordered 0/1-cell
bases, signed incidence boundary and supplied vertex coordinates, so the consumer
can encode declared values without opening the source fixture. Original fixture
data and GUDHI sublevel checks remain in the independent oracle only; GUDHI is
not a learning runtime dependency. The fixture exporter rejects total input above
1 MiB or 128 samples.

The optional bounded #111 reproduction now executes the selected Rust export and
a separate scikit-learn consumer, with independent matrix/spectrum checks,
complete sample/pair/column identity joins, retained failure records and fixed
source/dependency/input identities. Export success remains distinct from external
execution and training quality; the local JSON roundtrip above is interface
evidence, not a general trainer or binding claim.

This selects the original graph route without requiring new spectral features;
the bounded #111 path is separate. No ordinary graph encoding is presented as a
persistent spectral result. Thirty-two synthetic graphs and a simple edge-presence
label establish execution and data integrity, not broad learning quality,
TopoModelX support, a production binding, or hosted CI/review/merge/release
acceptance. The earlier table and JSON sketch describe the interface-stage
contribution; they did not execute these routes.

## Optional feedback and invalidation decision: #93

Current decision: adopt an explicit application-owned update/recompute experiment
on a stated differentiable region; defer a general automatic-gradient or training
API. Ties can change topology, pairing and result ordinals. This completes #93's
bounded research/decision scope, not all differentiable TDA or external-learning
integration. It does not block #94.

| Update | Applicable invalidation and ownership |
| --- | --- |
| Coordinates, topology or sampling/model choice | New source snapshot/owner; rebuild affected construction, stage maps, bases and all downstream results. Old borrowed IDs cannot identify the new owner even if numeric indices coincide. |
| Filtration values/cutoff | Revalidate face monotonicity and source coverage; stages, ordering, pairings and witness ordinals can change. Discard cache entries depending on those selections. Do not silently reinterpret old owned results. |
| Field, degree range or representative request | New mathematical request/result domain or witnesses; check actual context and availability. Reuse only proven compatible source preparation. |
| Grams, projection costs or normalization | New operator/cost meaning and corresponding result/queries. Unchanged topology does not keep old spectral values, selected masses or certificates valid. |
| Solver/numerical policy | New method/evidence identity; a changed tolerance is not a stronger theorem or optimality certificate. |
| Execution/cancellation limits | Fresh terminal controls, not a mathematical update or cumulative counter. Retry may reproduce the same result but must report its actual success/failure. |
| Labels, sample selection or loss | Application-owned experimental record and data partition; cached predictions/loss must join by the new declared sample/source keys. The Rust mathematical core does not own training state. |

No global cache/identity service is required. The application owns any feedback
loop and its dependency-aware invalidation. Frozen sources and owned results
retain their prior meaning; a recomputation produces a new result. New values
must not overwrite old experiment evidence. `CriticalSetWorkspace` remains an
opt-in endpoint-proposal operation with its own source/algorithm assumptions,
not a gradient runtime, learning controller or homology projection.

A minimal actual PH fixture detects a nonsmooth point without a trainer. Take
two vertices at 0 and one edge at `max(0,theta)`, over F2. Ordinary persistence
has one essential H0 bar; for theta>0 it also has [0,theta), while at theta<=0
the zero-lifetime pair is omitted. Total finite persistence is max(0,theta).
This example computes existing PH and its existing descriptor, not gradients:

```rust
use cocycle::complex::{Simplex, SimplicialComplex};
use cocycle::descriptors::finite_lifetime_summary;
use cocycle::persistence::PersistenceExt;
for (theta, expected_mass, expected_finite) in [(-1., 0., 0), (0., 0., 0), (1., 1., 1)] {
    let edge_birth = f64::max(0., theta);
    let source = SimplicialComplex::new(vec![
        Simplex::new(vec![0], 0.)?, Simplex::new(vec![1], 0.)?,
        Simplex::new(vec![0, 1], edge_birth)?,
    ])?;
    let result = source.persistence().max_homology_dimension(0).compute()?;
    let summary = finite_lifetime_summary(result.diagram(), 0)?;
    assert_eq!(summary.total_persistence(), expected_mass);
    assert_eq!(summary.finite_count(), expected_finite);
}
# Ok::<(), cocycle::Error>(())
```

The exact one-sided slopes at theta=0 differ. At theta=1 the same toy loss has
slope 1 from either side for perturbations staying positive:

```python
# Hand contract #93; scalar loss from the declared two-vertex fixture only.
from fractions import Fraction as F
def loss(theta):
    return max(F(0), theta)
for h in (F(1, 2), F(1, 4), F(1, 8)):
    assert (loss(h) - loss(0)) / h == 1
    assert (loss(0) - loss(-h)) / h == 0
    assert (loss(1 + h) - loss(1)) / h == 1
    assert (loss(1) - loss(1 - h)) / h == 1
print("#93 tie nondifferentiability and fixed-region slope contract passed")
```

This bounded counterexample rules out an unconditional smooth-gradient promise
for the chosen loss at the tie. It does not establish derivatives of arbitrary
filtrations, diagrams, spectral degeneracies, matching optima or F2 projections.
Cache invalidation cannot be replaced by a finite-difference number. Persist
selected parameters/source IDs and the actual mathematical question with each
run; errors or missing outputs must not feed a fabricated loss.

The runnable [`filtration_feedback`](../../examples/filtration_feedback.rs)
now closes the small experiment. Define `J(theta)=(m(theta)-1)^2/2`, where
`m(theta)=max(0,theta)` is the actually recomputed finite H0 persistence above.
On `theta>0`, `J'=theta-1`. Starting at 2 with step 1/2 gives
`theta_k=1+2^-k` and `J_k=4^-k/2`, so all nine recorded samples stay in that
region. Three dyadic finite-difference scales independently check the derivative
in tests. Every iteration rebuilds the source and result with a distinct sample
key; an old owned diagram still has mass 2 after updates. These keys describe
application samples, not authenticated dataset identity or reusable cell IDs.

At zero the left/right loss slopes tend to 0/-1, and the negative half-line is
flat with loss 1/2. The example rejects its gradient request outside the positive
region. Thus neither smoothness at ties nor global optimization from arbitrary
starts is asserted. [CCGIKU21](../reference/bibliography.md#ccgiku21), section 3.2,
motivates fixed-order differentiability and section 4.2 gives total persistence;
the scalar contraction here is derived directly rather than attributed to its
more general stochastic theorem. The independent research checker replays all
12 PH outputs with GUDHI and checks exact contraction/tie expectations.

This is an actual application feedback loop without new library gradient,
cache or trainer APIs. A general extension still needs a selected loss and
parameter map, tie/subgradient semantics and independent derivative evidence.
Fresh result construction, source validation and process overhead are included
in the retained example-process duration; there is no comparative timing claim.

## Current route coverage and later running goals

| Issue | Current delivered evidence in this stack | Later running gate |
| --- | --- | --- |
| #87 | Closed fixed-main baseline, reused inputs/expectations and consumer/cost boundaries | Each migration's own review; not a future algorithm prerequisite. |
| #88 | Real Hodge/Dirac action and owned numerical results integrated through #134; direct examples and independent references | General Grams, full Dirac spectra and numerical index certification remain separate. |
| #89 | Bounded real persistent operators integrated through #134, with actual same-source pairs, spectra and independent exact/numerical controls | Scalable sparse persistent spectra remain outside the bounded dense route. |
| #90 | Actual #75 class queries, finite transport, barcode and raw-D witnesses; separate-PH integration regression | Bounded coordinate-inclusion route accepted; no global stretch or arbitrary-map claim. |
| #91 | Existing diagram comparison/scalar-consumer doctest and direct-object comparability table; #139/#110 selected Euclidean Hausdorff and identified point-set direct-comparison routes with independent references | Further non-diagram comparison families and production integration remain separate. |
| #92 | Ordered exchange contract; bounded #111 Rust spectral export, optional graph/stage exporter and separate scikit-learn execution with complete key joins | Scheduled replay of both routes using the pinned optional tool environment; general external trainer/binding, graph/stage production integration and scalable spectral work remain separate. |
| #93 | Explicit application update/recompute loop, analytic contraction, finite differences and GUDHI PH; tie counterexample | Research decision complete; general gradient/training APIs deferred with stated conditions. |
| #109 | Owned actual spectral/F2 results and independent direct example consumers integrated through #134; bounded #111 Rust persistent-spectral export and external consumer reproduction | Unified serialization and production external-training integration remain separate. |
| #94 | Fixed combined source disposition/cost audit; owned-stage/F3/witness/consumer regression and full local checks | Approved main integration and exact-head hosted/native acceptance; no release claim. |

The table covers the planned direct edges: topology-to-single-scale computation,
stage-pair-to-persistent computation, class-to-transport, data/result-to-comparison,
comparison-to-analysis, topology/stage-to-external learning and optional feedback
to model/filtration/compute parameters. Existing PH-to-diagram-to-comparison or
analysis is independently runnable. No route is forced through PH or distance.
Unknown/new algorithms remain explicitly unimplemented; interface completion
does not mark their long-term issues closed or revive the retired #95-#97 tasks.

Reproduce this report's three Rust blocks with:

```sh
cargo build --locked
rustdoc --edition 2024 -D warnings --test docs/research/route-integration.md --extern cocycle=target/debug/libcocycle.rlib -L dependency=target/debug/deps
```

Each Python block is standalone and uses only the standard library; save a block
under a fresh ignored `target/` path and run it with Python 3.10+. All five exact
hand blocks and all three existing-API Rust blocks pass on the final stack tree.
These route checks add interface evidence to the root's full runtime validation;
they do not run any future producer, external trainer or performance benchmark.
