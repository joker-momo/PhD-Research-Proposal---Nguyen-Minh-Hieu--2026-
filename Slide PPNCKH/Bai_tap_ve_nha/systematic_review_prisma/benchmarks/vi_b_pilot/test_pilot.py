import unittest

import pilot


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.trace = [pilot.Request(1, 1960, 55), pilot.Request(2, 2010, 55)]

    def test_exact_results_and_deadlines(self):
        for fault in ("planned_departure", "link_interruption", "worker_loss"):
            with self.subTest(fault=fault):
                adaptive = pilot.simulate(self.trace, fault, "adaptive")
                self.assertEqual(adaptive, {1: 2075, 2: 2150})
                metrics = pilot.run_metrics(pilot.request_rows(self.trace, adaptive))
                self.assertEqual(metrics["pending_at_onset_first_output_ms_since_onset"], 75)
                self.assertEqual(metrics["arrived_after_onset_first_output_ms_since_onset"], 150)
                self.assertEqual(metrics["affected_on_time"], 2)

    def test_fixed_waits_for_restoration_and_keeps_original_deadlines(self):
        fixed = pilot.simulate(self.trace, "link_interruption", "fixed")
        self.assertEqual(fixed, {1: 2775, 2: 2850})
        metrics = pilot.run_metrics(pilot.request_rows(self.trace, fixed))
        self.assertEqual(metrics["affected_on_time"], 0)
        self.assertEqual(metrics["affected_no_output"], 0)

    def test_permanent_loss_keeps_both_requests_in_denominator(self):
        fixed = pilot.simulate(self.trace, "worker_loss", "fixed")
        metrics = pilot.run_metrics(pilot.request_rows(self.trace, fixed))
        self.assertEqual(metrics["affected_arrivals"], 2)
        self.assertEqual(metrics["affected_on_time"], 0)
        self.assertEqual(metrics["affected_no_output"], 2)
        for cohort in pilot.COHORTS:
            self.assertEqual(metrics[f"{cohort}_arrivals"], 1)
            self.assertIsNone(metrics[f"{cohort}_first_output_ms_since_onset"])

    def test_inclusive_cutoff_and_original_deadline(self):
        trace = [pilot.Request(1, 5415, 55), pilot.Request(2, 5416, 55)]
        self.assertEqual(pilot.simulate(trace, "no_fault", "fixed"), {1: 5500})
        rows = pilot.request_rows(self.trace, {1: self.trace[0].deadline_ms})
        self.assertEqual(rows[0]["on_time"], 1)

    def test_no_fault_outputs_match(self):
        fixed = pilot.simulate(self.trace, "no_fault", "fixed")
        self.assertEqual(fixed, {1: 2045, 2: 2120})
        self.assertEqual(pilot.simulate(self.trace, "no_fault", "adaptive"), fixed)


if __name__ == "__main__":
    unittest.main()
