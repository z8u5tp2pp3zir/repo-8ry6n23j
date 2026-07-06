"""Comprehensive tests for file_utils module."""

import json
import os
import tempfile

import pytest

from src.file_utils import (
    read_text_file,
    write_text_file,
    read_json_file,
    write_json_file,
    ensure_directory,
    list_files,
    get_file_size,
    file_exists,
    get_file_extension,
    merge_json_files,
)


@pytest.fixture
def tmp_dir():
    """Create a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadWriteTextFile:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text_file(path, "hello world")
        assert read_text_file(path) == "hello world"

    def test_write_overwrites(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text_file(path, "first")
        write_text_file(path, "second")
        assert read_text_file(path) == "second"

    def test_read_nonexistent_raises(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_text_file(os.path.join(tmp_dir, "nonexistent.txt"))

    def test_unicode_content(self, tmp_dir):
        path = os.path.join(tmp_dir, "unicode.txt")
        content = "Hello 世界 🌍"
        write_text_file(path, content)
        assert read_text_file(path) == content


class TestReadWriteJsonFile:
    def test_write_and_read_dict(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        data = {"key": "value", "number": 42}
        write_json_file(path, data)
        assert read_json_file(path) == data

    def test_write_and_read_list(self, tmp_dir):
        path = os.path.join(tmp_dir, "list.json")
        data = [1, 2, 3, "four"]
        write_json_file(path, data)
        assert read_json_file(path) == data

    def test_custom_indent(self, tmp_dir):
        path = os.path.join(tmp_dir, "indent.json")
        write_json_file(path, {"a": 1}, indent=4)
        content = read_text_file(path)
        assert "    " in content

    def test_read_invalid_json_raises(self, tmp_dir):
        path = os.path.join(tmp_dir, "invalid.json")
        write_text_file(path, "not json")
        with pytest.raises(json.JSONDecodeError):
            read_json_file(path)


class TestEnsureDirectory:
    def test_creates_directory(self, tmp_dir):
        new_dir = os.path.join(tmp_dir, "new_dir")
        ensure_directory(new_dir)
        assert os.path.isdir(new_dir)

    def test_creates_nested_directories(self, tmp_dir):
        nested = os.path.join(tmp_dir, "a", "b", "c")
        ensure_directory(nested)
        assert os.path.isdir(nested)

    def test_existing_directory_no_error(self, tmp_dir):
        ensure_directory(tmp_dir)
        assert os.path.isdir(tmp_dir)


class TestListFiles:
    def test_list_all_files(self, tmp_dir):
        write_text_file(os.path.join(tmp_dir, "a.txt"), "")
        write_text_file(os.path.join(tmp_dir, "b.py"), "")
        files = list_files(tmp_dir)
        assert len(files) == 2

    def test_filter_by_extension(self, tmp_dir):
        write_text_file(os.path.join(tmp_dir, "a.txt"), "")
        write_text_file(os.path.join(tmp_dir, "b.py"), "")
        write_text_file(os.path.join(tmp_dir, "c.txt"), "")
        files = list_files(tmp_dir, extension=".txt")
        assert len(files) == 2
        assert all(f.endswith(".txt") for f in files)

    def test_recursive(self, tmp_dir):
        sub_dir = os.path.join(tmp_dir, "sub")
        os.makedirs(sub_dir)
        write_text_file(os.path.join(tmp_dir, "a.txt"), "")
        write_text_file(os.path.join(sub_dir, "b.txt"), "")
        files = list_files(tmp_dir, recursive=True)
        assert len(files) == 2

    def test_nonexistent_directory_raises(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent/path")


class TestGetFileSize:
    def test_file_size(self, tmp_dir):
        path = os.path.join(tmp_dir, "sized.txt")
        write_text_file(path, "12345")
        assert get_file_size(path) == 5

    def test_empty_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "empty.txt")
        write_text_file(path, "")
        assert get_file_size(path) == 0


class TestFileExists:
    def test_existing_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "exists.txt")
        write_text_file(path, "data")
        assert file_exists(path) is True

    def test_nonexistent_file(self, tmp_dir):
        assert file_exists(os.path.join(tmp_dir, "nope.txt")) is False

    def test_directory_returns_false(self, tmp_dir):
        assert file_exists(tmp_dir) is False


class TestGetFileExtension:
    def test_common_extensions(self):
        assert get_file_extension("file.txt") == ".txt"
        assert get_file_extension("script.py") == ".py"
        assert get_file_extension("archive.tar.gz") == ".gz"

    def test_no_extension(self):
        assert get_file_extension("Makefile") == ""

    def test_hidden_file(self):
        assert get_file_extension(".gitignore") == ""


class TestMergeJsonFiles:
    def test_merge_two_files(self, tmp_dir):
        path1 = os.path.join(tmp_dir, "a.json")
        path2 = os.path.join(tmp_dir, "b.json")
        write_json_file(path1, {"a": 1})
        write_json_file(path2, {"b": 2})
        result = merge_json_files([path1, path2])
        assert result == {"a": 1, "b": 2}

    def test_merge_overlapping_keys(self, tmp_dir):
        path1 = os.path.join(tmp_dir, "a.json")
        path2 = os.path.join(tmp_dir, "b.json")
        write_json_file(path1, {"x": 1})
        write_json_file(path2, {"x": 2})
        result = merge_json_files([path1, path2])
        assert result == {"x": 2}

    def test_merge_non_dict_raises(self, tmp_dir):
        path = os.path.join(tmp_dir, "list.json")
        write_json_file(path, [1, 2, 3])
        with pytest.raises(TypeError, match="Expected dict"):
            merge_json_files([path])
