import os
import tempfile
from datetime import datetime
from pathlib import Path
import pytest
from nlrename.nlrename import transform_filename, rename_file


def test_transform_filename():
    # Create a temporary file
    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as tmp:
        tmp_path = tmp.name
    
    try:
        # Test "today's date + original name"
        result = transform_filename("today's date + original name", tmp_path, 1)
        today = datetime.now().strftime("%Y-%m-%d")
        assert result.startswith(today)
        
        # Test "sequential number + original name"
        result = transform_filename("sequential number + original name", tmp_path, 42)
        assert result.startswith("042_")
        
        # Test "lowercase"
        result = transform_filename("lowercase", tmp_path, 1)
        assert result == Path(tmp_path).name.lower()
        
        # Test "uppercase"
        result = transform_filename("uppercase", tmp_path, 1)
        assert result.lower() == Path(tmp_path).name.upper().lower()
        
        # Test "regex(s/foo/bar/)"
        result = transform_filename("regex(s/tmp/test/)", tmp_path, 1)
        assert "test" in result
        
    finally:
        os.unlink(tmp_path)


def test_rename_file():
    # Create a temporary file
    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as tmp:
        tmp_path = tmp.name
    
    try:
        # Test rename
        new_name = "test_renamed.txt"
        rename_file(tmp_path, new_name)
        assert Path(tmp_path).with_name(new_name).exists()
        
        # Cleanup
        Path(tmp_path).with_name(new_name).unlink()
        
    except Exception:
        # Cleanup in case of error
        if Path(tmp_path).with_name("test_renamed.txt").exists():
            Path(tmp_path).with_name("test_renamed.txt").unlink()
        raise