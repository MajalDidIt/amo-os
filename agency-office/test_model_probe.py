import unittest


class ModelProbeTests(unittest.TestCase):
    def test_listing_does_not_count_as_generation(self):
        from work_model_probe import Probe
        probe=Probe()
        self.assertEqual(probe.last()["state"],"untested")
        observed=probe.run(lambda *_:("wrong reply",5))
        self.assertEqual(observed["state"],"unexpected_output")
        self.assertEqual(probe.last(),observed)

    def test_exact_local_reply_and_timeout_have_distinct_status(self):
        from seat_runner import ModelFailure
        from work_model_probe import Probe
        probe=Probe()
        good=probe.run(lambda messages,schema,limits,alive:("AMO_OK",6))
        self.assertEqual(good["state"],"verified")
        self.assertEqual(good["model"],"qwen3.5:4b-q4_K_M")
        def timeout(*_):raise ModelFailure("timeout")
        self.assertEqual(probe.run(timeout)["state"],"timeout")
