import csv
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "schedule"))
import cpm  # noqa: E402


def net(rows):
    return {tid: {"name": tid, "duration": d, "links": [cpm.parse_link(x) for x in deps]} for tid, d, deps in rows}


class LaunchNetwork(unittest.TestCase):
    def setUp(self):
        self.tasks = cpm.load()
        self.sched, self.end = cpm.schedule(self.tasks)

    def test_launch_lands_on_day_164(self):
        self.assertEqual(self.end, 164)

    def test_critical_chain(self):
        critical = [t for t, s in self.sched.items() if s["float"] == 0]
        self.assertEqual(critical, ["design", "prototype", "factory", "production", "rollout"])

    def test_team_chain_stops_at_day_134_without_the_rollout_block(self):
        tasks = {k: v for k, v in self.tasks.items() if k != "rollout"}
        self.assertEqual(cpm.schedule(tasks)[1], 134)

    def test_charter_runs_beside_design(self):
        self.assertEqual(self.sched["charter"]["float"], 72)

    def test_certification_float_depends_on_one_unwritten_link(self):
        self.assertEqual(self.sched["certifications"]["float"], 9)
        gated_at_launch, _ = cpm.schedule(cpm.with_gate(self.tasks, "rollout"))
        self.assertEqual(gated_at_launch["certifications"]["float"], 49)

    def test_six_day_hold_does_not_move_launch(self):
        self.assertEqual(cpm.launch_day_after_hold(self.tasks, "certifications", 6), 164)
        self.assertEqual(cpm.launch_day_after_hold(self.tasks, "certifications", 10), 165)

    def test_spi_looks_healthy_while_buffer_drains(self):
        self.assertAlmostEqual(cpm.spi(self.tasks, 60, {"certifications": 6}), 0.97, places=2)


class RefusesBrokenNetworks(unittest.TestCase):
    def test_self_dependency(self):
        with self.assertRaises(cpm.NetworkError):
            cpm.validate(net([("a", 5, ["a"])]))

    def test_appendix_row_numbers_one_off(self):
        # The plan appendix numbered rows one lower than the schedule export,
        # so read literally, seven rows named themselves as their own predecessor.
        with self.assertRaises(cpm.NetworkError):
            cpm.validate(net([("9", 30, []), ("10", 36, ["10"])]))

    def test_missing_predecessor(self):
        with self.assertRaises(cpm.NetworkError):
            cpm.validate(net([("a", 5, ["ghost"])]))

    def test_cycle(self):
        with self.assertRaises(cpm.NetworkError):
            cpm.validate(net([("a", 5, ["b"]), ("b", 5, ["a"])]))

    def test_bad_link_type(self):
        with self.assertRaises(cpm.NetworkError):
            cpm.parse_link("a:FF:0")

    def test_summing_durations_is_not_the_schedule(self):
        total = sum(t["duration"] for t in cpm.load().values())
        self.assertGreater(total, cpm.schedule(cpm.load())[1])


class ComplexityScores(unittest.TestCase):
    def setUp(self):
        with open(ROOT / "complexity" / "scores.csv", newline="") as f:
            self.rows = list(csv.DictReader(f))

    def test_overall(self):
        scores = [int(r["score"]) for r in self.rows]
        self.assertEqual(len(scores), 25)
        self.assertAlmostEqual(sum(scores) / 25, 3.48)
        self.assertEqual(sum(s >= 3 for s in scores), 23)

    def test_category_means(self):
        def mean(cat):
            s = [int(r["score"]) for r in self.rows if r["category"] == cat]
            return round(sum(s) / len(s), 2)
        self.assertEqual(mean("socio-political"), 3.55)
        self.assertEqual(mean("emergent"), 3.5)
        self.assertEqual(mean("structural"), 3.38)


if __name__ == "__main__":
    unittest.main()
