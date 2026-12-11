"""Provider errors and request limits; all Groq calls are mocked."""
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
import httpx
from fastapi import HTTPException
from app.services import assistant
from app.services import runtime_state


class AssistantProviderTests(unittest.TestCase):
    def setUp(self):
        temporary=tempfile.TemporaryDirectory(prefix='tradeloop_ai_limits_test_')
        self.addCleanup(temporary.cleanup)
        state_patch=patch.object(runtime_state,'STATE_PATH',Path(temporary.name)/'runtime.sqlite3')
        state_patch.start();self.addCleanup(state_patch.stop)
    def test_provider_errors_are_sanitized(self):
        for status, expected in [(401,503),(403,503),(429,429),(500,502),(400,502)]:
            with self.subTest(status=status):
                transport = httpx.MockTransport(lambda request: httpx.Response(status, json={"detail":"secret-provider-body"}))
                with httpx.Client(transport=transport) as client, self.assertRaises(HTTPException) as error:
                    assistant.groq_completion(client, [{"role":"user","content":"hello"}])
                self.assertEqual(error.exception.status_code, expected)
                self.assertNotIn("secret-provider-body", error.exception.detail)
        for data in [{}, {"choices":[]}, {"choices":[{"message":"wrong type"}]}]:
            with httpx.Client(transport=httpx.MockTransport(lambda request: httpx.Response(200,json=data))) as client, self.assertRaises(HTTPException) as error:
                assistant.groq_completion(client, [])
            self.assertEqual(error.exception.status_code,502)

    def test_timeout_and_valid_provider_request(self):
        def timeout(request):
            raise httpx.ReadTimeout("private transport details")
        with httpx.Client(transport=httpx.MockTransport(timeout)) as client, self.assertRaises(HTTPException) as error:
            assistant.groq_completion(client, [])
        self.assertEqual(error.exception.status_code,504)
        def success(request):
            import json
            body=json.loads(request.content)
            self.assertEqual(body["model"],assistant.settings.GROQ_MODEL)
            self.assertIn("tools",body)
            self.assertEqual(request.url.host,"api.groq.com")
            return httpx.Response(200,json={"choices":[{"message":{"content":"Hello"}}]})
        with httpx.Client(transport=httpx.MockTransport(success)) as client:
            self.assertEqual(assistant.groq_completion(client,[])["content"],"Hello")

    def test_unavailable_model_has_specific_error(self):
        for status,code in [(404,'model_not_found'),(400,'model_decommissioned')]:
            with httpx.Client(transport=httpx.MockTransport(lambda request:httpx.Response(status,json={'error':{'code':code,'message':'provider-private-details'}}))) as client, self.assertRaises(HTTPException) as error:
                assistant.groq_completion(client,[])
            self.assertEqual(error.exception.status_code,503)
            self.assertEqual(error.exception.detail,'assistant_model_error')

    def test_chat_limit_and_slot_release(self):
        uid=987654321
        with patch.object(runtime_state.time,"time",return_value=1000):
            with assistant.chat_slot(uid):
                with self.assertRaises(HTTPException) as error:
                    with assistant.chat_slot(uid):pass
                self.assertEqual(error.exception.status_code,429)
            for _ in range(7):
                with assistant.chat_slot(uid):pass
            with self.assertRaises(HTTPException):
                with assistant.chat_slot(uid):pass
        with patch.object(runtime_state.time,"time",return_value=1061):
            with assistant.chat_slot(uid):pass
