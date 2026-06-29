"""Tests for file_helpers module."""

import json
import os
import tempfile

import pytest

from src.utils.file_helpers import (
    ensure_directory,
    get_file_extension,
    get_file_name,
    get_file_size,
    human_readable_size,
    list_files,
    read_json,
    write_json,
)


class TestGetFileExtension:
    def test_basic(self):
        assert get_file_extension("file.txt") == ".txt"

    def test_multiple_dots(self):
        assert get_file_extension("archive.tar.gz") == ".gz"

    def test_no_extension(self):
        assert get_file_extension("Makefile") == ""

    def test_hidden_file(self):
        assert get_file_extension(".gitignore") == ""

    def test_path(self):
        assert get_file_extension("/path/to/file.py") == ".py"

    def test_type_error(self):
        with pytest.raises(TypeError):
            get_file_extension(123)


class TestGetFileName:
    def test_with_extension(self):
        assert get_file_name("/path/to/file.txt") == "file.txt"

    def test_without_extension(self):
        assert get_file_name("/path/to/file.txt", with_extension=False) == "file"

    def test_no_path(self):
        assert get_file_name("file.txt") == "file.txt"

    def test_type_error(self):
        with pytest.raises(TypeError):
            get_file_name(None)


class TestEnsureDirectory:
    def test_creates_directory(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            new_dir = os.path.join(tmpdir, "new_subdir")
            assert ensure_directory(new_dir) is True
            assert os.path.isdir(new_dir)

    def test_existing_directory(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            assert ensure_directory(tmpdir) is True

    def test_nested_creation(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            nested = os.path.join(tmpdir, "a", "b", "c")
            assert ensure_directory(nested) is True
            assert os.path.isdir(nested)

    def test_type_error(self):
        with pytest.raises(TypeError):
            ensure_directory(123)


class TestReadJson:
    def test_valid_json(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump({"key": "value"}, f)
            f.flush()
            result = read_json(f.name)
        os.unlink(f.name)
        assert result == {"key": "value"}

    def test_file_not_found(self):
        assert read_json("/nonexistent/path.json") is None

    def test_invalid_json(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("not valid json {{{")
            f.flush()
            result = read_json(f.name)
        os.unlink(f.name)
        assert result is None

    def test_type_error(self):
        with pytest.raises(TypeError):
            read_json(123)


class TestWriteJson:
    def test_basic(self):
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            filepath = f.name
        result = write_json(filepath, {"key": "value"})
        assert result is True
        with open(filepath) as f:
            data = json.load(f)
        os.unlink(filepath)
        assert data == {"key": "value"}

    def test_custom_indent(self):
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            filepath = f.name
        write_json(filepath, {"a": 1}, indent=4)
        with open(filepath) as f:
            content = f.read()
        os.unlink(filepath)
        assert "    " in content

    def test_invalid_path(self):
        result = write_json("/nonexistent/dir/file.json", {"key": "value"})
        assert result is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            write_json(123, {"key": "value"})


class TestListFiles:
    def test_list_all(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            open(os.path.join(tmpdir, "a.txt"), "w").close()
            open(os.path.join(tmpdir, "b.py"), "w").close()
            result = list_files(tmpdir)
            assert len(result) == 2

    def test_filter_extension(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            open(os.path.join(tmpdir, "a.txt"), "w").close()
            open(os.path.join(tmpdir, "b.py"), "w").close()
            result = list_files(tmpdir, extension=".txt")
            assert len(result) == 1
            assert result[0].endswith("a.txt")

    def test_recursive(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            subdir = os.path.join(tmpdir, "sub")
            os.makedirs(subdir)
            open(os.path.join(tmpdir, "a.txt"), "w").close()
            open(os.path.join(subdir, "b.txt"), "w").close()
            result = list_files(tmpdir, recursive=True)
            assert len(result) == 2

    def test_nonexistent_directory(self):
        assert list_files("/nonexistent/path") == []

    def test_type_error(self):
        with pytest.raises(TypeError):
            list_files(123)


class TestGetFileSize:
    def test_existing_file(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as f:
            f.write("hello")
            filepath = f.name
        size = get_file_size(filepath)
        os.unlink(filepath)
        assert size == 5

    def test_nonexistent(self):
        assert get_file_size("/nonexistent/file.txt") is None

    def test_type_error(self):
        with pytest.raises(TypeError):
            get_file_size(123)


class TestHumanReadableSize:
    def test_bytes(self):
        assert human_readable_size(500) == "500 B"

    def test_kilobytes(self):
        assert human_readable_size(1024) == "1 KB"

    def test_megabytes(self):
        assert human_readable_size(1048576) == "1 MB"

    def test_gigabytes(self):
        assert human_readable_size(1073741824) == "1 GB"

    def test_zero(self):
        assert human_readable_size(0) == "0 B"

    def test_fractional(self):
        assert human_readable_size(1500) == "1.5 KB"

    def test_negative(self):
        with pytest.raises(ValueError):
            human_readable_size(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            human_readable_size("1024")
