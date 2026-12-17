"""Test that the async client classes are reachable from the package root."""

import unittest


class PackageExportsTest(unittest.TestCase):
    """The async twins must be importable the same way as the sync ones."""

    def test_async_classes_are_importable_from_package_root(self):
        """Async classes are exported, not only reachable by private path."""
        from influxdb_client import (
            DeleteApiAsync,
            InfluxDBClientAsync,
            QueryApiAsync,
            WriteApiAsync,
        )

        self.assertEqual('InfluxDBClientAsync', InfluxDBClientAsync.__name__)
        self.assertEqual('QueryApiAsync', QueryApiAsync.__name__)
        self.assertEqual('WriteApiAsync', WriteApiAsync.__name__)
        self.assertEqual('DeleteApiAsync', DeleteApiAsync.__name__)

    def test_unknown_attribute_still_raises(self):
        """The module __getattr__ must not swallow genuine typos."""
        import influxdb_client

        with self.assertRaises(AttributeError):
            influxdb_client.NoSuchThing


if __name__ == '__main__':
    unittest.main()
