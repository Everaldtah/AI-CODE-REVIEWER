"""Tests for AI Code Reviewer"""

import pytest
from unittest.mock import patch, MagicMock
from codereview.config import Config


class TestConfig:
    """Test configuration"""
    
    def test_default_config(self):
        """Test default configuration values"""
        config = Config()
        assert config.get("provider") == "openai"
        assert config.get("review_depth") == "detailed"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])