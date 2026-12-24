
import os
import stat

from src.sftp.connection import SFTPConnection


def discover_files(remote_directory="/incoming"):

    connection = SFTPConnection()

    try:
        sftp = connection.connect()

        files = sftp.listdir_attr(remote_directory)

        discovered_files = []

        for file in files:

            if not stat.S_ISREG(file.st_mode):
                continue

            if not file.filename.lower().endswith(".csv"):
                continue

            discovered_files.append({
                "filename": file.filename,
                "size": file.st_size,
                "modified_time": file.st_mtime
            })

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
        print(file)

    print(f"\nTotal CSV files: {len(results)}")
