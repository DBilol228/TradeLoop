import tempfile
import unittest
from email import policy
from email.parser import BytesParser
from pathlib import Path
from unittest.mock import patch
from fastapi import HTTPException
from app.core.config import settings
from app.services import account_email, account_tokens
from app.services import runtime_state


class AccountEmailTests(unittest.TestCase):
    def setUp(self):
        temporary=tempfile.TemporaryDirectory(prefix='tradeloop_limits_test_')
        self.addCleanup(temporary.cleanup)
        state_patch=patch.object(runtime_state,'STATE_PATH',Path(temporary.name)/'runtime.sqlite3')
        state_patch.start();self.addCleanup(state_patch.stop)
    def test_local_mail_is_private_and_contains_a_fragment_link(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(settings,'EMAIL_DELIVERY','local'), patch.object(account_email,'OUTBOX_DIR',Path(temp)):
            raw='A'*43
            account_email.send_account_email('recipient@example.com','reset',raw,'ru')
            files=list(Path(temp).glob('*.eml'))
            self.assertEqual(len(files),1)
            message=BytesParser(policy=policy.default).parsebytes(files[0].read_bytes())
            self.assertEqual(message['To'],'recipient@example.com')
            self.assertIn('/#/reset-password?token='+raw,message.get_content())
            self.assertNotIn('/media/',message.get_content())

    def test_smtp_uses_tls_and_delivery_errors_hide_secrets(self):
        with patch.object(settings,'EMAIL_DELIVERY','smtp'), patch.object(settings,'SMTP_HOST','smtp.example.com'), patch.object(settings,'SMTP_SECURITY','starttls'), patch.object(settings,'SMTP_USER',''), patch.object(account_email.smtplib,'SMTP') as smtp:
            account_email.send_account_email('recipient@example.com','verify','A'*43,'en')
            server=smtp.return_value.__enter__.return_value
            server.starttls.assert_called_once()
            server.send_message.assert_called_once()
        with patch.object(account_email,'send_account_email',side_effect=RuntimeError('private-token-or-password')), self.assertLogs(account_email.logger,level='WARNING') as logs:
            account_email.deliver_account_email('recipient@example.com','verify','A'*43,'en')
        self.assertNotIn('private-token-or-password',' '.join(logs.output))
        with patch.object(settings,'EMAIL_DELIVERY','smtp'), patch.object(settings,'SMTP_HOST',''):
            with self.assertRaises(HTTPException) as error:account_email.check_delivery()
            self.assertEqual(error.exception.status_code,503)

    def test_email_request_cooldown_and_limit(self):
        with patch.object(runtime_state.time,'time',return_value=1000):
            account_tokens.limit_account_action('test','test-ip','person@example.com')
            with self.assertRaises(HTTPException):account_tokens.limit_account_action('test','test-ip','PERSON@example.com')
        for moment in (1061,1122):
            with patch.object(runtime_state.time,'time',return_value=moment):account_tokens.limit_account_action('test','test-ip','person@example.com')
        with patch.object(runtime_state.time,'time',return_value=1183):
            with self.assertRaises(HTTPException):account_tokens.limit_account_action('test','test-ip','person@example.com')
