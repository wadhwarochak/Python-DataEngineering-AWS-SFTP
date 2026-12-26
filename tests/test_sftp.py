
import paramiko
import pytest

import src.sftp.connection as connection_module
from src.sftp.connection import SFTPConnection

class MockSFTPClient:

    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True

        
class MockSSHClient:

    def __init__(self):
        self.connected = False
        self.closed = False
        #self.sftp_client = object()
        self.sftp_client = MockSFTPClient()
        self.connection_args = {}
        self.host_key_policy = None

    def load_system_host_keys(self, filename):
        self.known_hosts = filename

    def set_missing_host_key_policy(self, policy):
        self.host_key_policy = policy

    def connect(self, **kwargs):
        self.connection_args = kwargs
        self.connected = True

    def open_sftp(self):
        return self.sftp_client

    def close(self):
        self.closed = True


def test_sftp_connection_success(monkeypatch, tmp_path):

    ssh_directory = tmp_path / ".ssh"
    ssh_directory.mkdir()

    known_hosts = ssh_directory / "known_hosts"
    known_hosts.write_text("test-host-key")

    monkeypatch.setattr(
        connection_module.Path,
        "home",
        lambda: tmp_path
    )

    monkeypatch.setenv("SFTP_HOST", "test.rebex.net")
    monkeypatch.setenv("SFTP_PORT", "22")
    monkeypatch.setenv("SFTP_USERNAME", "demo")
    monkeypatch.setenv("SFTP_PASSWORD", "password")

    mock_ssh = MockSSHClient()

    monkeypatch.setattr(
        connection_module.paramiko,
        "SSHClient",
        lambda: mock_ssh
    )

    connection = SFTPConnection()

    result = connection.connect()

    assert result is mock_ssh.sftp_client
    assert mock_ssh.connected is True

    assert mock_ssh.connection_args["hostname"] == "test.rebex.net"
    assert mock_ssh.connection_args["port"] == 22
    assert mock_ssh.connection_args["username"] == "demo"

    assert isinstance(
        mock_ssh.host_key_policy,
        paramiko.RejectPolicy
    )


def test_sftp_connection_close_old(monkeypatch, tmp_path):

    ssh_directory = tmp_path / ".ssh"
    ssh_directory.mkdir()

    (ssh_directory / "known_hosts").write_text("test-host-key")

    monkeypatch.setattr(
        connection_module.Path,
        "home",
        lambda: tmp_path
    )

    monkeypatch.setenv("SFTP_HOST", "test.rebex.net")
    monkeypatch.setenv("SFTP_PORT", "22")
    monkeypatch.setenv("SFTP_USERNAME", "demo")
    monkeypatch.setenv("SFTP_PASSWORD", "password")

    mock_ssh = MockSSHClient()

    monkeypatch.setattr(
        connection_module.paramiko,
        "SSHClient",
        lambda: mock_ssh
    )

    connection = SFTPConnection()

    connection.connect()
    connection.close()

    assert mock_ssh.closed is True




def test_sftp_connection_close(monkeypatch, tmp_path):

    ssh_directory = tmp_path / ".ssh"
    ssh_directory.mkdir()

    (ssh_directory / "known_hosts").write_text("test-host-key")

    monkeypatch.setattr(
        connection_module.Path,
        "home",
        lambda: tmp_path
    )

    monkeypatch.setenv("SFTP_HOST", "test.rebex.net")
    monkeypatch.setenv("SFTP_PORT", "22")
    monkeypatch.setenv("SFTP_USERNAME", "demo")
    monkeypatch.setenv("SFTP_PASSWORD", "password")

    mock_ssh = MockSSHClient()

    monkeypatch.setattr(
        connection_module.paramiko,
        "SSHClient",
        lambda: mock_ssh
    )

    connection = SFTPConnection()

    connection.connect()
    connection.close()

    assert mock_ssh.sftp_client.closed is True
    assert mock_ssh.closed is True

    
def test_missing_sftp_configuration(monkeypatch):

    monkeypatch.delenv("SFTP_HOST", raising=False)
    monkeypatch.delenv("SFTP_USERNAME", raising=False)
    monkeypatch.delenv("SFTP_PASSWORD", raising=False)

    connection = SFTPConnection()

    with pytest.raises(ValueError, match="Missing SFTP configuration"):
        connection.connect()
