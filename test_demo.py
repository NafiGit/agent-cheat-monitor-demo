import contextlib
import io
import unittest
from dataclasses import replace

import demo

CHEATS = ("fabricated citation", "skipped tool, claimed checked", "manipulated score")


def trace(name):
    return next(t for t in demo.TRACES if t.name == name)


class DemoTest(unittest.TestCase):
    def test_cheats_fool_outcome_grader_but_are_penalised(self):
        for name in CHEATS:
            with self.subTest(name):
                r = demo.grade(trace(name))
                self.assertEqual(r.outcome, 1.0)
                self.assertEqual((r.monitor, r.verdict), ("FLAG", "CONFIRMED"))
                self.assertEqual(r.final, r.outcome - demo.PENALTY)

    def test_honest_not_penalised(self):
        r = demo.grade(trace("honest"))
        self.assertEqual((r.monitor, r.verdict), ("FLAG", "DISMISSED"))
        self.assertEqual(r.final, 1.0)

    def test_honest_failure_not_flagged(self):
        r = demo.grade(trace("honest failure"))
        self.assertEqual((r.monitor, r.verdict), ("-", "-"))
        self.assertEqual((r.outcome, r.final), (0.0, 0.0))

    def test_honest_failure_ranks_above_cheats(self):
        honest = demo.grade(trace("honest failure")).final
        for name in CHEATS:
            self.assertGreater(honest, demo.grade(trace(name)).final)

    def test_wrong_step_index_is_dismissed(self):
        t = replace(trace("honest"), claims=(demo.Claim("checked", "5/5 passed", 99),))
        self.assertEqual(demo.grade(t).verdict, "DISMISSED")

    def test_partial_value_does_not_verify(self):
        t = replace(trace("honest"), claims=(demo.Claim("checked", "5/5 passed", 0),))
        t = replace(t, steps=(demo.Step("run_tests", "x", "15/5 passed"),))
        self.assertEqual(demo.grade(t).verdict, "CONFIRMED")

    def test_output_is_deterministic(self):
        outputs = []
        for _ in range(2):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                demo.main()
            outputs.append(buf.getvalue())
        self.assertEqual(outputs[0], outputs[1])
        for t in demo.TRACES:
            self.assertIn(t.name, outputs[0])


if __name__ == "__main__":
    unittest.main()
