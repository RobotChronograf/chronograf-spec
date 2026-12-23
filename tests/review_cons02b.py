"""Reproduce the dated public comparison. No provider, wire format or authority."""
from itertools import combinations_with_replacement, product
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/reconciliation/CHR-CONS-02B"
CORE = Path(os.environ.get("CORE_ROOT", ROOT / ".owners/core")).resolve()
LEGACY = Path(os.environ.get("LEGACY_ROOT", ROOT / ".owners/legacy")).resolve()
D = CORE / "contracts/temporal-memory/v0.1.0"
SPEC = ROOT / "spec/chronograf"


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def read(path):
    # Only for the pinned files. Preserve quoted strings, including comment markers.
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".rcg":
        text = re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/',
                      lambda m: m[1] or " ", text, flags=re.S)
    return json.loads(text, object_pairs_hook=unique)


def check_inputs():
    pins = read(DOC / "SOURCES.json")
    inputs = pins["inputs"]
    groups = {"base": 4, "architecture": 5, "grammar": 6, "core": 21, "legacy": 2}
    if set(inputs) != set(groups):
        raise ValueError("input set changed")
    for key, count in groups.items():
        root = {"core": CORE, "legacy": LEGACY}.get(key, ROOT)
        blobs = inputs[key]["blobs"]
        if len(blobs) != count:
            raise ValueError(f"missing sources in {key}")
        for path, digest in blobs.items():
            file = (root / path).resolve()
            if not file.is_relative_to(root):
                raise ValueError(path)
            actual = subprocess.check_output(["git", "hash-object", "--no-filters", file],
                                             text=True).strip()
            if actual != digest:
                raise ValueError(f"source drift in {key} {path}")
        print(f"{key} {count} blobs match {inputs[key]['commit']}", flush=True)
    return pins


class SourceReview(unittest.TestCase):
    def test_candidate_boundaries(self):
        architecture = read(ROOT / "docs/rfc/CHR-0.3A/STATUS.json")
        grammar = read(ROOT / "docs/rfc/CHR-STD-00/STATUS.json")
        self.assertEqual(grammar["architecture_candidate"], PINS["inputs"]["architecture"]["commit"])
        self.assertEqual(architecture["source_base"], grammar["source_base"])
        for item in (architecture, grammar, PINS, read(D / "STATUS.json")):
            for field in ("accepted", "normative", "runtime_implemented"):
                self.assertIs(item[field], False)
        self.assertIs(grammar["conformance_executed"], False)
        self.assertIs(PINS["qualified_time"], False)
        self.assertIs(PINS["actuation_authority"], False)

    def test_review_coverage(self):
        review = (DOC / "README.md").read_text(encoding="utf-8")
        for group, count in (("A", 11), ("T", 20)):
            ids = re.findall(r"^\| (" + group + r"\d\d) \| ", review, re.M)
            self.assertEqual(ids, [f"{group}{i:02}" for i in range(1, count + 1)])

    def test_channel_identity_and_priority(self):
        old = read(LEGACY / "spec/chronograf/layers/time_channels.rcg")["channels_list"]
        prior = {r["channel_id_hex_str"]: r["code_str"] for r in old}
        current = {r["channel_id_hex_str"]: r["channel_code_str"] for r in CHANNELS}
        self.assertEqual((len(old), len(prior)), (21, 21))
        self.assertEqual((len(CHANNELS), len(current), len(set(current.values()))), (23, 23, 23))
        self.assertLessEqual(prior.items(), current.items())
        self.assertEqual(current.items() - prior.items(),
                         {("0x3301", "AIO_RHYTHM_SYS"), ("0x3302", "AIO_MAINT_WINDOW")})
        self.assertEqual(current["0x1201"], "CHR_EVOLUTION")
        self.assertEqual(current["0xF000"], "ESC_PAN_REQUEST")
        self.assertEqual(current, MANIFEST["fast_lookup_group"]["channel_id_to_code_map"])
        self.assertEqual(len(current), MANIFEST["bounds_group"]["total_defined_channels_int"])
        buckets = MANIFEST["channels_priority_group"]["priority_buckets_list"]
        priorities = [(c, b["priority_level_int"]) for b in buckets for c in b["channel_codes_list"]]
        self.assertCountEqual(priorities, [(r["channel_code_str"], r["suggested_priority_level_int"])
                                           for r in CHANNELS])

    def test_manifest_is_an_incomplete_projection(self):
        files = MANIFEST["sources_group"]
        self.assertEqual(set(files), {"time_kernel_file", "time_channels_file", "time_topology_file"})
        for value in files.values():
            self.assertEqual(value["expected_sha256_hex_str"], "__TO_BE_FILLED_BY_BUILD_TOOL__")
        self.assertEqual(MANIFEST["bounds_group"]["total_defined_loops_int"], 4)
        schedule = MANIFEST["loop_schedule_group"]
        self.assertEqual(TOPOLOGY["loop_dependencies_adj_list"], schedule["loop_dependencies_adj_list"])
        self.assertEqual(len(TOPOLOGY["loops_list"]), 4)
        self.assertEqual(len(schedule["ordered_loops_list"]), 4)
        for actual, source in zip(schedule["ordered_loops_list"], TOPOLOGY["loops_list"]):
            self.assertEqual(actual, {k: source[k] for k in actual})

    def test_only_reviewed_domain_conflict(self):
        lookup = MANIFEST["fast_lookup_group"]["channel_primary_domain_map"].copy()
        self.assertEqual(lookup.pop("DEFAULT"), "META_CROSS")
        self.assertEqual(set(lookup), set(DOMAINS))
        mismatches = [(k, v, lookup[k]) for k, v in DOMAINS.items() if lookup[k] != v]
        self.assertEqual(mismatches, [("KAI_ONEIRIC", "D05_EVOLUTION", "D03_AGENCY")])
        print("CHANGE primary domain", mismatches)

    def test_agent_profile_and_unresolved_loop(self):
        profile = CORE / "contracts/agent/v0.1.0/contracts/00_TEMPORAL_CHRONON_PROFILE.md"
        section = profile.read_text(encoding="utf-8").split("## 10.")[1].split("## 11.")[0]
        rows = [line.strip("|").split("|") for line in section.splitlines()
                if line.startswith("| ") and not line.startswith("| Embodied")]
        self.assertEqual(len(rows), 10)
        loops = {r["loop_id_str"] for r in TOPOLOGY["loops_list"]}
        unresolved = []
        for row in rows:
            _, channel, loop, domain, _ = map(str.strip, row)
            self.assertEqual(DOMAINS[channel], domain)
            if loop not in loops:
                unresolved.append((channel, loop))
        self.assertIn("loop_aion_social", loops)
        self.assertEqual(unresolved, [("AIO_INTERACTION", "loop_aion_interaction")])
        print("CHANGE unresolved loop", unresolved)


class OwnerBoundary(unittest.TestCase):
    def test_exact_handle_and_measurement_widths(self):
        record = owner.POS["import_anchor"]
        for n in (1, 2**53 + 1, 2**64 - 1):
            anchor = dict(record, anchor_handle_uint64_dec=str(n))
            self.assertEqual(owner.validate(anchor)["anchor_handle_uint64_dec"], str(n))
        for value in ("0", "01", 1, str(2**64)):
            with self.assertRaises(owner.ContractError):
                owner.validate(dict(record, anchor_handle_uint64_dec=value))
        owner.validate(dict(record, measured_at_ms=2**53 - 1))
        with self.assertRaises(owner.ContractError):
            owner.validate(dict(record, measured_at_ms=2**53))

    def test_valid_shape_does_not_resolve_a_swapped_anchor(self):
        clock = owner.FakeChronograf()
        claim = owner.POS["historical_time_assertion"]
        anchor = clock.import_anchor(claim)
        clock.verify(anchor, claim)
        for key, value in (("anchor_namespace_id", "fixture:other"),
                           ("measured_clock_domain_ref", "fixture:other"),
                           ("time_atom_sha256_hex", "f" * 64),
                           ("historical_assertion_ref", "fixture:other")):
            changed = dict(anchor, **{key: value})
            owner.validate(changed)
            with self.assertRaisesRegex(owner.LabError, "UNVERIFIED_ANCHOR"):
                clock.verify(changed, claim)

    def test_issuance_requires_strict_separation(self):
        # Exhaustive witnesses on a common, already qualified synthetic tick grid.
        intervals = list(combinations_with_replacement(range(-2, 3), 2))
        for (a, b), (c, d) in product(intervals, repeat=2):
            outcomes = {i < j for i in range(a, b + 1) for j in range(c, d + 1)}
            self.assertEqual(b < c, outcomes == {True}, (a, b, c, d))
        self.assertEqual(len(intervals) ** 2, 225)

    def test_receipt_is_insufficient_for_pre_observation_issuance(self):
        # Same issue, receipt and sequence, opposite possible actual capture order.
        issue, receipt = 20, 40
        self.assertLess(issue, receipt)
        self.assertEqual({issue < capture for capture in (10, 30) if capture <= receipt},
                         {True, False})

    def test_local_ticks_from_different_boots_supply_no_order(self):
        # Both boots report 5 ticks. Either offset, or a tie, fits those labels.
        self.assertEqual({(5 + delta < 5, 5 + delta > 5) for delta in (-10, 0, 10)},
                         {(True, False), (False, False), (False, True)})


if __name__ == "__main__":
    PINS = check_inputs()
    CHANNELS = read(SPEC / "layers/time_channels.rcg")["channels_list"]
    DOMAINS = {r["channel_code_str"]: r["primary_domain_enum_str"] for r in CHANNELS}
    TOPOLOGY = read(SPEC / "layers/time_topology.rcg")
    MANIFEST = read(SPEC / "manifest/chronograf_manifest.rcg")
    sys.path.insert(0, str(D))
    import conformance as owner

    if Path(owner.__file__).resolve() != D / "conformance.py":
        raise RuntimeError("unexpected Core-D module")
    suite = unittest.defaultTestLoader.loadTestsFromModule(owner)
    if suite.countTestCases() != 67 or len(owner.POS) != 12 or len(owner.NEG) != 28:
        raise RuntimeError("Core-D fixture inventory changed")
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        sys.exit(1)
    unittest.main(verbosity=2)
