"""Accounting outages must not change provider responses or request transactions."""
import unittest
from unittest.mock import Mock, patch
import httpx
from sqlalchemy.exc import OperationalError
from app.services import ai_usage


class AIAccountingTests(unittest.TestCase):
    def test_failed_accounting_preserves_response_and_hides_exception(self):
        request_db=Mock()
        error=OperationalError('private-SQL',{},Exception('private-password'))
        with patch.object(ai_usage,'Session') as sessions:
            sessions.return_value.__enter__.return_value.commit.side_effect=error
            with ai_usage.usage_context(request_db,1,'search'), self.assertLogs(ai_usage.logger,level='WARNING') as logs:
                with httpx.Client(transport=httpx.MockTransport(lambda req:httpx.Response(200,json={'usage':{'prompt_tokens':20,'completion_tokens':5}}))) as client:
                    result=ai_usage.recorded_post(client,'https://example.test/',{'model':'test-model'})
        self.assertEqual(result.status_code,200)
        self.assertNotIn('private-', ' '.join(logs.output))
        request_db.commit.assert_not_called();request_db.rollback.assert_not_called()

    def test_failed_accounting_does_not_mask_provider_timeout(self):
        def timeout(request):raise httpx.ReadTimeout('provider timeout')
        with patch.object(ai_usage,'Session',side_effect=RuntimeError('private-details')):
            with ai_usage.usage_context(Mock(),1,'search'), self.assertLogs(ai_usage.logger,level='WARNING'):
                with httpx.Client(transport=httpx.MockTransport(timeout)) as client:
                    with self.assertRaises(httpx.ReadTimeout):
                        ai_usage.recorded_post(client,'https://example.test/',{'model':'test-model'})
