
import stat

from types import SimpleNamespace

from src.sftp.file_discovery import scan_directory


class MockSFTP:

    def __init__(self, directories):
        self.directories = directories

    def listdir_attr(self, path):
        return self.directories.get(path, [])


def create_file(name, size=100):
    return SimpleNamespace(
        filename=name,
        st_mode=stat.S_IFREG | 0o644,
        st_size=size,
        st_mtime=1766500000
    )


def create_directory(name):
    return SimpleNamespace(
        filename=name,
        st_mode=stat.S_IFDIR | 0o755,
        st_size=0,
        st_mtime=1766500000
    )


def test_csv_file_discovery():

    directories = {
        "/": [
            create_file("customers.csv"),
            create_file("readme.txt")
        ]
    }

    sftp = MockSFTP(directories)

    results = []

    scan_directory(sftp, "/", results)

    assert len(results) == 1
    assert results[0]["filename"] == "customers.csv"


def test_recursive_directory_discovery():

    directories = {
        "/": [
            create_directory("data")
        ],

        "/data": [
            create_file("orders.csv")
        ]
    }

    sftp = MockSFTP(directories)

    results = []

    scan_directory(sftp, "/", results)

    assert len(results) == 1
    assert results[0]["filename"] == "orders.csv"
    assert results[0]["remote_path"] == "/data/orders.csv"


def test_ignore_non_csv_files():

    directories = {
        "/": [
            create_file("readme.txt"),
            create_file("report.md"),
            create_file("orders.csv")
        ]
    }

    sftp = MockSFTP(directories)

    results = []

    scan_directory(sftp, "/", results)

    assert len(results) == 1
    assert results[0]["filename"] == "orders.csv"


def test_empty_directory():

    directories = {
        "/": []
    }

    sftp = MockSFTP(directories)

    results = []

    scan_directory(sftp, "/", results)

    assert results == []


def test_file_metadata():

    directories = {
        "/": [
            create_file("customers.csv", 500)
        ]
    }

    sftp = MockSFTP(directories)

    results = []

    scan_directory(sftp, "/", results)

    assert results[0]["size"] == 500
    assert results[0]["modified_time"] == 1766500000
