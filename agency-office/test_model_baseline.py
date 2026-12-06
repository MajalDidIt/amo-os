import unittest


class ModelBaselineTests(unittest.TestCase):
    def test_missing_model_never_calls_generation(self):
        from model_baseline import compare
        requested="qwen3.5:9b-q4_K_M"
        def request(path,payload=None,**_):
            self.assertTrue(path.endswith("/api/tags"))
            return {"models":[{"name":"qwen3.5:4b-q4_K_M","size":3324173934}]}
        with self.assertRaisesRegex(ValueError,"not installed"):
            list(compare([requested],request))

    def test_results_distinguish_quality_and_provider_usage(self):
        from model_baseline import Case, run_case
        case=Case("counts","Report 17 open items.",{"open_items":17})
        def respond(path,payload=None,**_):
            self.assertEqual(payload["options"]["num_ctx"],4096)
            self.assertEqual(payload["format"]["properties"],{"open_items":{"type":"integer"}})
            return {"message":{"content":'{"open_items":true}'},
                    "done_reason":"stop","total_duration":2000000000,"load_duration":700000000,
                    "prompt_eval_count":43,"eval_count":11}
        result=run_case("qwen3.5:4b-q4_K_M",case,respond,0)
        self.assertFalse(result["passed"])
        self.assertEqual((result["prompt_tokens"],result["output_tokens"],result["load_seconds"]),(43,11,.7))
