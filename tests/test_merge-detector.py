import pytest
from unittest.mock import patch, MagicMock, PropertyMock
import merge_detector


@pytest.fixture
def mock_subprocess_run():
    """Fixture to mock subprocess.run return value for git commands."""
    mock_process = MagicMock()
    mock_process.returncode = 0
    mock_process.stdout = "a1b2c3\nb4d5e6\n"
    mock_process.stderr = ""
    return mock_process


@pytest.fixture
def sample_branches():
    """Fixture providing sample branch data for topology checks."""
    return {
        "main": ["a1b2c3", "b4d5e6"],
        "feature-x": ["a1b2c3", "c7d8e9"],
        "feature-y": ["a1b2c3", "f0g1h2"]
    }


@pytest.fixture
def mock_repo_path():
    """Fixture for a valid repository path."""
    return "/tmp/test-repo"


class TestIdentifyMergeCommits:
    """Tests for the identify_merge_commits function."""

    @patch('merge_detector.subprocess.run')
    def test_happy_path_returns_merge_hashes(self, mock_run, mock_repo_path, mock_subprocess_run):
        mock_run.return_value = mock_subprocess_run
        result = merge_detector.identify_merge_commits(mock_repo_path)
        assert result == ["a1b2c3", "b4d5e6"]
        mock_run.assert_called_once()

    @patch('merge_detector.subprocess.run')
    def test_invalid_path_raises_value_error(self, mock_run, mock_repo_path):
        # Simulate subprocess returning non-zero exit code for invalid path
        mock_process = MagicMock()
        mock_process.returncode = 1
        mock_run.return_value = mock_process
        
        with pytest.raises(ValueError, match="Invalid repository path"):
            merge_detector.identify_merge_commits("/non-existent/path")

    @patch('merge_detector.subprocess.run')
    def