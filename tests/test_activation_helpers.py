import asyncio
import re
import unittest

from licensechain.client import LicenseChainClient
from licensechain.services import LicenseService


class FakeSyncApi:
    def __init__(self):
        self.calls = []

    def post(self, endpoint, data=None):
        self.calls.append((endpoint, data))
        return {"ok": True}


class ActivationHelpersTest(unittest.TestCase):
    def test_sync_service_request_bodies(self):
        api = FakeSyncApi()
        service = LicenseService(api)
        service.activate("KEY-1", " device-1 ", " Laptop ")
        service.activate("KEY-1")
        service.deactivate("KEY-1", "lca_token", "device-1")
        service.deactivate("KEY-1", "lca_token")
        with self.assertRaises(Exception):
            service.deactivate("KEY-1", " ")

        self.assertEqual(api.calls[0], ("/licenses/activate", {"key": "KEY-1", "hwuid": "device-1", "label": "Laptop"}))
        self.assertEqual(api.calls[1][0], "/licenses/activate")
        self.assertIsNotNone(re.fullmatch(r"[a-f0-9]{64}", api.calls[1][1]["hwuid"]))
        self.assertEqual(api.calls[2], ("/licenses/deactivate", {"key": "KEY-1", "activationToken": "lca_token", "hwuid": "device-1"}))
        self.assertEqual(api.calls[3], ("/licenses/deactivate", {"key": "KEY-1", "activationToken": "lca_token"}))

    def test_async_client_request_bodies(self):
        client = LicenseChainClient("test-key")
        calls = []

        async def fake_post(path, payload=None):
            calls.append((path, payload))
            return {"ok": True}

        client._post = fake_post
        asyncio.run(client.activate_device("KEY-1", "device-1", "Laptop"))
        asyncio.run(client.deactivate_device("KEY-1", "lca_token"))
        self.assertEqual(calls[0], ("/licenses/activate", {"key": "KEY-1", "hwuid": "device-1", "label": "Laptop"}))
        self.assertEqual(calls[1], ("/licenses/deactivate", {"key": "KEY-1", "activationToken": "lca_token"}))


if __name__ == "__main__":
    unittest.main()
