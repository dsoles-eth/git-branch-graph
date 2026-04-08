import pytest
from unittest.mock import patch, MagicMock, call
from pathlib import Path
import repo_scan
import os
import subprocess


@pytest.fixture
def mock_os_path():
    """Fixture to mock os.path functions for file system operations."""
    with patch('repo_scan.os.path.exists') as mock_exists, \
         patch('repo_scan.os.path.isdir') as mock_isdir, \
         patch('repo_scan.os.listdir') as mock_listdir, \
         patch('repo_scan.os.walk') as mock_walk:
        yield mock_exists, mock_isdir, mock_listdir, mock_walk


@pytest.fixture
def mock_subprocess():
    """Fixture to mock subprocess calls for git commands."""
    with patch('repo_scan.subprocess.run') as mock_run:
        mock_run.return_value = MagicMock(returncode=0, stdout=b"master", stderr=b"")
        yield mock_run


class TestIsValidGitRepo:
    """Test cases for the is_valid_git_repo function."""

    @patch('repo_scan.os.path.exists')
    @patch('repo_scan.os.path.isdir')
    def test_is_valid_git_repo_found(self, mock_isdir, mock_exists):
        """Happy path: .git directory exists."""
        mock_exists.return_value = True
        mock_isdir.return_value = True
        result = repo_scan