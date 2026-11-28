#!/usr/bin/env python3
"""Small, offline fixtures for the utility and consolidation pressures."""
import unittest
from unittest.mock import patch
import swarm


def line(name, threads=1, status="open", needs=None, owner=""):
    return dict(id=name, path=f"lines/{name}.md", title=name, status=status, priority=3,
                needs=needs or [], needs_owner=owner, anchors=[], passes=[("2026-11-28", "human", "reading")],
                threads=threads, sources=[], problems=[])


def state(*lines, journal=None, holds=None):
    return dict(lines={x["id"]: x for x in lines}, journal=journal or [], holds=holds or {},
                sources={}, incidents=[], strays=[], article_anchors=[], prompt_anchors={},
                limits=dict(max_live_holds=10, min_open=2, max_open=20, max_open_threads=10, threads_per_line=8))


def entry(name, target, flag=None, addresses=None, utility=None):
    return dict(name=name, line=target, flag=flag, addresses=addresses or [], utility=utility,
                utility_reason="specific reason", problems=[], length=8)


class PressureTests(unittest.TestCase):
    def test_explicit_flag_and_resolution(self):
        flag = entry("a.md", "other", ("one", "merge", "duplicate question"), utility=1)
        s = state(line("one"), line("other"), journal=[flag])
        self.assertTrue(any(p["kind"] == "consolidate" and p["subject"] == "one" and p["take"]
                            for p in swarm.sense(s)))
        s["journal"].append(entry("b.md", "other", addresses=["a.md"]))
        self.assertIn("one", swarm.utility_feedback(s)[1])
        s["journal"].append(entry("c.md", "one", addresses=["a.md"]))
        self.assertNotIn("one", swarm.utility_feedback(s)[1])

    def test_sprawl_and_growth(self):
        s = state(line("large", 12), line("seed", 0, "seed"))
        p = swarm.sense(s)
        self.assertTrue(any(x["kind"] == "consolidate" and x["subject"] == "large" for x in p))
        self.assertFalse(any(x["kind"] == "thin" for x in p))
        with patch.object(swarm.random, "random", return_value=0):
            self.assertIn("(consolidate)", swarm.suggest(s, p, None))
        s["lines"]["large"]["status"] = "resting"
        self.assertEqual(swarm.growth_state(s)[0], 0)
        self.assertTrue(any(x["kind"] == "thin" for x in swarm.sense(s)))

    def test_held_and_owner_blocked_not_drawn(self):
        s = state(line("held", 12), line("blocked", 12, owner="decision"), line("closed", 12, "closed"),
                  holds={"held": dict(id="held", live=True, problems=[])})
        self.assertFalse(any(p["take"] for p in swarm.sense(s)))

    def test_missing_scores_not_zero_and_no_score_only_flag(self):
        s = state(line("one"), journal=[entry("a.md", "one"), entry("b.md", "one", utility=0)])
        scores, flags = swarm.utility_feedback(s)
        self.assertEqual(len(scores["one"]), 1)
        self.assertFalse(flags)
        self.assertIn("0: 1", swarm.utility_overview(s)[1])

    def test_flagged_seed_is_takeable_but_capability_respected(self):
        s = state(line("seed", 0, "seed", needs=["math"]),
                  journal=[entry("a.md", "other", ("seed", "focus", "overlap"))])
        p = swarm.sense(s)
        self.assertTrue(any(x["kind"] == "consolidate" and x["take"] for x in p))
        self.assertNotIn("(consolidate)", swarm.suggest(s, p, {"web"}))

    def test_retained_obligations_and_new_flag(self):
        ln = line("one", 12)
        ln["thread_signature"] = "0123456789ab"
        receipt = entry("a.md", "one")
        receipt["retain"] = ln["thread_signature"]
        s = state(ln, journal=[receipt])
        self.assertFalse(any(p["kind"] == "consolidate" for p in swarm.sense(s)))
        ln["thread_signature"] = "123456789abc"
        self.assertTrue(any(p["kind"] == "consolidate" for p in swarm.sense(s)))
        ln["thread_signature"] = receipt["retain"]
        s["journal"].append(entry("b.md", "other", ("one", "focus", "new evidence")))
        self.assertTrue(any(p["kind"] == "consolidate" for p in swarm.sense(s)))

    def test_only_live_thread_section_counts(self):
        body = "## Question\ntext\n## Threads\n- [ ] live\n- [x] done\n## Passes\n- [ ] historical\n"
        self.assertEqual(swarm.open_threads(body), ["live"])
        self.assertNotEqual(swarm.thread_signature(["a"]), swarm.thread_signature(["b"]))

    def test_independent_calibration(self):
        first = entry("a.md", "one", utility=3)
        second = entry("b.md", "one", utility=2)
        second["calibration"] = ("a.md", 1, "only peripheral")
        s = state(line("one"), journal=[first, second])
        self.assertTrue(any("3 → 1/3" in x for x in swarm.utility_overview(s)))

    def test_settle_is_work_and_rest_is_not_default_reading(self):
        s = state(line("one", 0), line("rest", 10, "resting"))
        s["lines"]["rest"]["passes"] = [("2026-11-28", "human", "pass")]
        p = swarm.sense(s)
        self.assertTrue(any(x["kind"] == "settle" and x["take"] for x in p))
        self.assertFalse(any(x["subject"] == "rest" and x["take"] for x in p))


if __name__ == "__main__":
    unittest.main()
