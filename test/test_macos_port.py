import os
import tempfile
import unittest
from unittest import mock

import gamegenerator
import util


class LoggerStub:
    WARNING = 1
    ERROR = 2
    INFO = 3

    def __init__(self):
        self.messages = []

    def log(self, message, *args):
        self.messages.append(message)


class MacOSPortTests(unittest.TestCase):
    def test_opens_utf8_dos_batch(self):
        with tempfile.NamedTemporaryFile() as batch:
            batch.write('echo città\n'.encode('utf-8'))
            batch.flush()
            with gamegenerator.openDosBatch(batch.name) as decoded:
                self.assertEqual(decoded.read(), 'echo città\n')

    def test_opens_cp1252_dos_batch(self):
        with tempfile.NamedTemporaryFile() as batch:
            batch.write('echo città €\n'.encode('cp1252'))
            batch.flush()
            with gamegenerator.openDosBatch(batch.name) as decoded:
                self.assertEqual(decoded.read(), 'echo città €\n')

    @mock.patch('util.requests.get')
    def test_tls_verification_is_enabled_by_default(self, get):
        get.return_value.status_code = 503
        get.return_value.reason = 'test'
        logger = LoggerStub()

        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertFalse(util.downloadZip('game.zip', '/tmp/game.zip', logger))

        self.assertTrue(get.call_args.kwargs['verify'])

    @mock.patch('util.requests.get')
    def test_insecure_tls_requires_explicit_opt_in(self, get):
        get.return_value.status_code = 503
        get.return_value.reason = 'test'
        logger = LoggerStub()

        with mock.patch.dict(os.environ, {'EXODOS_ALLOW_INSECURE_TLS': '1'}, clear=True):
            self.assertFalse(util.downloadZip('game.zip', '/tmp/game.zip', logger))

        self.assertFalse(get.call_args.kwargs['verify'])
        self.assertTrue(any('TLS certificate verification disabled' in message
                            for message in logger.messages))


if __name__ == '__main__':
    unittest.main()
