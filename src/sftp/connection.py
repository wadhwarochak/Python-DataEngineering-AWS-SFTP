
import os
from pathlib import Path

import paramiko
from dotenv import load_dotenv


load_dotenv()


class SFTPConnection:

    def __init__(self):
        self.host = os.getenv("SFTP_HOST")
        self.port = int(os.getenv("SFTP_PORT", "22"))
        self.username = os.getenv("SFTP_USERNAME")
        self.password = os.getenv("SFTP_PASSWORD")

        self.ssh_client = None
        self.sftp_client = None

    def connect(self):
        """Establish a secure SFTP connection."""

        if not all([self.host, self.username, self.password]):
            raise ValueError("Missing SFTP configuration")

        known_hosts = Path.home() / ".ssh" / "known_hosts"

        if not known_hosts.exists():
            raise FileNotFoundError("SSH known_hosts file not found")

        self.ssh_client = paramiko.SSHClient()

        # Load previously accepted server host keys.
        self.ssh_client.load_system_host_keys(str(known_hosts))

        # Reject unknown or changed host keys.
        self.ssh_client.set_missing_host_key_policy(
            paramiko.RejectPolicy()
        )

        self.ssh_client.connect(
            hostname=self.host,
            port=self.port,
            username=self.username,
            password=self.password,
            timeout=20,
            banner_timeout=20,
            auth_timeout=20
        )

        self.sftp_client = self.ssh_client.open_sftp()

        print("SFTP connection established successfully!")

        return self.sftp_client

    def close(self):
        """Close SFTP and SSH connections."""

        if self.sftp_client:
            self.sftp_client.close()

        if self.ssh_client:
            self.ssh_client.close()

        print("SFTP connection closed.")
