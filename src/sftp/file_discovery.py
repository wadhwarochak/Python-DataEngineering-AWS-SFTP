
import os
import stat
import posixpath

from src.sftp.connection import SFTPConnection


def scan_directory(sftp, remote_directory, discovered_files):
    """
    Recursively scan an SFTP directory for CSV files.
    """

    entries = sftp.listdir_attr(remote_directory)

    for entry in entries:

        remote_path = posixpath.join(
            remote_directory, entry.filename
        )

        # Recursively scan subdirectories
        if stat.S_ISDIR(entry.st_mode):

            print(f"Scanning directory: {remote_path}")

            scan_directory(
                sftp,
                remote_path,
                discovered_files
            )

        # Identify CSV files
        elif stat.S_ISREG(entry.st_mode):

            if entry.filename.lower().endswith(".csv"):

                discovered_files.append({
                    "filename": entry.filename,
                    "remote_path": remote_path,
                    "size": entry.st_size,
                    "modified_time": entry.st_mtime
                })


def discover_files(remote_directory="/"):
    """
    Discover CSV files recursively from SFTP.
    """

    connection = SFTPConnection()

    discovered_files = []

    try:
        sftp = connection.connect()

        print(f"\nScanning remote directory: {remote_directory}")

        scan_directory(
            sftp,
            remote_directory,
            discovered_files
        )

        return discovered_files

    finally:
        connection.close()


if __name__ == "__main__":

    remote_directory = os.getenv(
        "SFTP_REMOTE_DIRECTORY", "/"
    )

    results = discover_files(remote_directory)

    print("\nDiscovered CSV Files:")

    for file in results:
        print(
            f"Filename: {file['filename']} | "
            f"Path: {file['remote_path']} | "
            f"Size: {file['size']} bytes"
        )

    print(f"\nTotal CSV files: {len(results)}")
