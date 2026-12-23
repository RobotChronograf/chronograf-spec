# CHR-CONS-02B · Temporal specification and owner review

24 December 2026 · Candidate source comparison · **ACCEPT for joint review · CHANGE before binding · HOLD for release**

Use [CHR-0.3A](../../rfc/CHR-0.3A/README.md) for the architecture and [CHR-STD-00](../../rfc/CHR-STD-00/README.md) for how to write and review it. The grammar proposal explicitly references the architecture revision. They can be reviewed together. Historical status files describe their original proposals. This review grants no owner approval or runtime capability.

[O06 and owner decisions](O06.md) · [Exact source inventory](SOURCES.json) · [Reproduction](#reproduction)

## Source selection

| Source | Reading at this checkpoint |
| --- | --- |
| [Spec main](https://github.com/RobotChronograf/chronograf-spec/tree/f7511c86e181de119443bc5ef15fd78a5ab284aa) | Preserve its existing content, including the contextual research link. The four time source and manifest files remain byte-identical. |
| [#1](https://github.com/RobotChronograf/chronograf-spec/tree/21a262f6688f89db571fac42a1071995e57ba85f/docs/rfc/CHR-0.3A) | All five original blobs from `21a262f6688f89db571fac42a1071995e57ba85f`. |
| [#2](https://github.com/RobotChronograf/chronograf-spec/tree/dd9135e85729ff8aebf4288162a56df03073baf3/docs/rfc/CHR-STD-00) | All six original blobs from `dd9135e85729ff8aebf4288162a56df03073baf3`. |
| [Legacy SDK](https://github.com/RobotChronograf/chronograf/tree/80dc9cc3dd0cf16a94a0c6b08ce4c8c5a37ae6b5) | Read the v0.1.0 channel file and [manifest updater](https://github.com/RobotChronograf/chronograf/blob/80dc9cc3dd0cf16a94a0c6b08ce4c8c5a37ae6b5/src/robotchronograf/sync.py). The updater writes hashes and a generation label. It cannot qualify a clock or resolve an anchor. |
| [OpenRGD](https://github.com/OpenRGD/openrgd/tree/f658019b4c2a31b56303629ac1ae46762e68553c) | The [master grammar](https://github.com/OpenRGD/openrgd/blob/f658019b4c2a31b56303629ac1ae46762e68553c/spec/rgd_schema.jsonc), [Agent profile](https://github.com/OpenRGD/openrgd/blob/f658019b4c2a31b56303629ac1ae46762e68553c/contracts/agent/v0.1.0/contracts/00_TEMPORAL_CHRONON_PROFILE.md) and [Core-D schema](https://github.com/OpenRGD/openrgd/blob/f658019b4c2a31b56303629ac1ae46762e68553c/contracts/temporal-memory/v0.1.0/schemas/temporal-memory.schema.json) still match the three corresponding blob IDs in [the compatibility review](../../rfc/CHR-STD-00/COMPATIBILITY.md). Their owners retain version and adoption control. |

Both drafts started at `423c5d7a5b0ba645de6703c5789646eeb9186002`. Each has one commit outside the selected main and lacks its two later commits. The eleven paths are disjoint. Review this combined tree before making any separate decision about their branches. Keep both historical proposals available.

## Differences that affect a consumer

1. **CHANGE · Oneiric lookup.** All 23 code/ID pairs and priority assignments match. Only 22 primary domains match. For `KAI_ONEIRIC` (`0x2301`), [channels](../../../spec/chronograf/layers/time_channels.rcg#L131-L136) and [Agent §10](https://github.com/OpenRGD/openrgd/blob/f658019b4c2a31b56303629ac1ae46762e68553c/contracts/agent/v0.1.0/contracts/00_TEMPORAL_CHRONON_PROFILE.md#L219-L234) agree on `D05_EVOLUTION`. The [manifest lookup](../../../spec/chronograf/manifest/chronograf_manifest.rcg#L302-L312) gives `D03_AGENCY`. The loop updates both domains. That does not select a primary one. Propose deriving the lookup from the channel owner’s D05 assignment after review with Agent and Cognition. Until then withhold automatic binding and preserve the original label on every historical record.
2. **CHANGE · Unresolved loop.** All ten Agent §10 event rows reference existing channels and agree with their primary domains. Nine reference declared loops. Human semantic observation uses `AIO_INTERACTION` with `loop_aion_interaction`. [Topology](../../../spec/chronograf/layers/time_topology.rcg#L76) and manifest list `loop_aion_social`. Request a versioned Agent correction or a distinct reviewed topology entry. No implicit alias. Agent’s `ESC_GRACE` assignment describes an application event. Preserve its graceful-shutdown meaning and the separate `ESC_PAN_REQUEST` at `0xF000`. No stop or safety effect follows from either label.
3. **HOLD · Build provenance.** The four schedule rows and dependency lists agree on shared fields. All three [source hashes](../../../spec/chronograf/manifest/chronograf_manifest.rcg#L55-L69) remain placeholders. The SDK updater expects a different layout. Require a reviewed generator, exact original paths and bytes, deterministic outputs and rejection of missing or changed inputs. The comparison inventory here identifies Git blobs only. No generated manifest or time certificate is supplied.
4. **CHANGE · Legacy time.** [Agent §11](https://github.com/OpenRGD/openrgd/blob/f658019b4c2a31b56303629ac1ae46762e68553c/contracts/agent/v0.1.0/contracts/00_TEMPORAL_CHRONON_PROFILE.md#L238) risks backdating the measurement. Support [D-TIME-01](https://github.com/OpenRGD/openrgd/blob/f658019b4c2a31b56303629ac1ae46762e68553c/contracts/temporal-memory/v0.1.0/TEMPORAL_DELTA.md) as a joint versioned correction. Preserve the old assertion, measure actual import separately and require a distinct authenticated History receipt. See [owner decisions](O06.md).
5. **HOLD · Publication.** Resolve the README’s `LICENSE_SPEC` reference and the kernel’s embedded MIT declaration with the rights owner. Neither `LICENSE_SPEC` nor `LICENSE_SPEC.md` resolved at the selected root. No license selection, redistribution grant, stable version or normative claim follows from this review.

### Compatibility policy

Retain all nine [compatibility dispositions](../../rfc/CHR-STD-00/COMPATIBILITY.md). Keep `_enum` and `_enum_str` within their versions. Do the same for `_group`, `_obj`, `_map`, `_arr` and `_list`. Preserve Agent’s `action_intent` and `hyperaion_ref`, and the compact Core-D ABI. Accept identifier or URN syntax only under its owning profile. A three-part version hint cannot decide prerelease syntax. A whole-second ISO hint cannot decide fractional UTC or TimeAtom encoding. Preserve signs, units, range and original bytes. Core’s tree digest supplies no TimeAtom canonicalization. Require versioned rules and negative vectors for conflicting aliases, rounding, ranges, scale conversion and exact preimages before any migration.

## Architecture register

The dispositions below apply to [A01–A11](../../rfc/CHR-0.3A/README.md). ACCEPT means the design direction is coherent for review. CHANGE identifies a needed delta. HOLD reserves an unresolved capability for its owners.

| ID | Decision | Scope and remaining owner action |
| --- | --- | --- |
| A01 | ACCEPT | Keep a neutral temporal core. OpenRGD owns its application profile and existing barcode requirements. |
| A02 | ACCEPT | Keep domain, timescale, epoch, boot, origin, role and assurance distinct. Require applicable mappings for comparisons. |
| A03 | CHANGE | Preserve TimeAtom v1. A nominal tick or default uncertainty cannot justify an observed bound. Specify exact encoding, conversions and uncertainty semantics. |
| A04 | ACCEPT | Preserve all 21 legacy assignments and both additions, five semantic layers and 23 unique v0.2 IDs. Hold the disputed bindings above. |
| A05 | ACCEPT | TTG configures possible paths. TPG would record actual typed edges. No inference of usage from availability or of causation from order. |
| A06 | HOLD | Keep scoped opaque references. Issuance, resolution, verification, custody and independent attestation still require real evidence. |
| A07 | ACCEPT | A hard expiry survives a high quality score. Safety, operation and fallback remain with their owners. |
| A08 | ACCEPT | Physics owns Chronon semantics. Core-D and History retain the writer and query boundary. Preserve one canonical history per verified Life. |
| A09 | CHANGE | Resolve §11 via D-TIME-01. Preserve original assertions, separate import, commit, availability and later interpretation. |
| A10 | ACCEPT | Distinguish hypotheses, observations, counterexamples, analytical and formal results, independent review and conformance. No score grants authority. |
| A11 | CHANGE | Repair derived lookup and build provenance after review. Keep one channel source and the shared grammar under its owner. |

## Counterexample coverage

These are the [original proposed gates](../../rfc/CHR-0.3A/REVIEW_GATES.md). A partial result covers only the stated comparison. Every full gate remains open for its intended profile.

| ID | Evidence here | Missing for closure |
| --- | --- | --- |
| T01 | Review only | Exact scale conversion, leap and unsupported cases |
| T02 | Partial · exact decimal handle and distinct Core-D millisecond range | Signed TimeAtom round trips and independent codec |
| T03 | Partial · equal ticks across two boots admit opposite orders | Qualified continuity or mapping |
| T04 | Review only | Correlated relative error evidence |
| T05 | Partial · 225 pairs of closed integer intervals, including touching endpoints | Mapping validity, expiry and uncertainty propagation |
| T06 | Review only | Jump, disconnect, holdover and rollback evidence |
| T07 | Review only | Branch, pause and reverse simulation vectors |
| T08 | Design only · R06 | Paired end-to-end age and downstream caps |
| T09 | Design only · hard limits | Enforced violation despite high quality |
| T10 | Partial · receipt alone admits opposite capture orders | Complete transform ancestry and original age |
| T11 | Review only | Two independently evidenced invocation edges |
| T12 | Partial · Core-D historical assertion and separate fake import anchor | Real import measurement and authorized commit |
| T13 | Partial · zero, overflow and swapped namespace, domain, hash or assertion | Real resolver and authenticated scope |
| T14 | Partial · valid shape can fail fake verification | Independent trust, signer, clock and completeness |
| T15 | Review only | Append-only witness linked to a prior commitment |
| T16 | Partial · fake writer disconnected | Working offline provider with explicit assurance limits |
| T17 | Source comparison · 23 unique IDs, full lookup and priorities | Resolve primary-domain and loop discrepancies before binding |
| T18 | Negative finding · three missing source digests | Rebuild, format and mutation checks |
| T19 | Partial · Core-D denies authority from synthetic records | Real independent Life, writer and effect gates |
| T20 | Review only | Neutral implementation without OpenRGD dependencies |

## Reproduction

Use an isolated Python environment with `jsonschema==4.26.0`. Set `CORE_ROOT` and `LEGACY_ROOT` to checkouts of OpenRGD and the SDK at the commits in [SOURCES.json](SOURCES.json). Run from the Spec root.

```sh
python -B tests/review_cons02b.py
python -B -O tests/review_cons02b.py
```

The [workflow](../../../.github/workflows/chr-cons-02b.yml) checks out the public revisions and verifies the inventory. The [review](../../../tests/review_cons02b.py) checks 38 input blobs before importing the unchanged Core-D candidate suite. Its 67 methods already include the 12 positive and 28 negative fixtures. Eleven additional methods compare source, contracts and synthetic examples. The 225 interval pairs are subcases. A green run reproduces the **known discrepancies**. Any change to that snapshot needs fresh review. Production qualification, scientific validation and operating authority remain outside this check.
