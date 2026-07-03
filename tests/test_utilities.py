import pytest
import os
import tempfile
from modules.utilities import (
    has_image_extension, is_image, is_video, 
    normalize_output_path, get_temp_directory_path,
    create_temp, clean_temp, get_temp_output_path
)


class TestUtilities:
    def test_has_image_extension(self):
        assert has_image_extension("image.png") is True
        assert has_image_extension("image.jpg") is True
        assert has_image_extension("image.jpeg") is True
        assert has_image_extension("video.mp4") is False
        assert has_image_extension("document.pdf") is False

    def test_is_image(self):
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            f.write(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9c\xed\xc1\x01\r\x00\x00\x00\xc2\xa0\xf7\xf4\x05\x00\x01\x00\x00\x05\x00\x01\r\x9b\xf2\x0f\x00\x00\x00\x00IEND\xaeB`\x82")
            temp_path = f.name
        
        try:
            assert is_image(temp_path) is True
            assert is_image("/non/existent/path.png") is False
            assert is_image(temp_path.replace(".png", ".mp4")) is False
        finally:
            os.unlink(temp_path)

    def test_is_video(self):
        with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as f:
            f.write(b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp42isom\x00\x00\x00\x08free\x00\x00\x00\x00")
            temp_path = f.name
        
        try:
            assert is_video(temp_path) is True
            assert is_video("/non/existent/path.mp4") is False
            assert is_video(temp_path.replace(".mp4", ".png")) is False
        finally:
            os.unlink(temp_path)

    def test_normalize_output_path(self):
        assert normalize_output_path(None, None, None) is None
        assert normalize_output_path("/source.jpg", "/target.mp4", "/output.mp4") == "/output.mp4"
        
        output_dir = tempfile.mkdtemp()
        result = normalize_output_path("/source.jpg", "/target.mp4", output_dir)
        assert result.startswith(output_dir)
        assert "source" in result
        assert "target" in result
        assert result.endswith(".mp4")
        os.rmdir(output_dir)

    def test_temp_directory_operations(self):
        with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as f:
            f.write(b"test")
            target_path = f.name
        
        try:
            temp_dir = get_temp_directory_path(target_path)
            temp_output = get_temp_output_path(target_path)
            
            assert "temp" in temp_dir
            assert temp_output.endswith("temp.mp4")
            
            create_temp(target_path)
            assert os.path.exists(temp_dir)
            
            clean_temp(target_path)
            assert not os.path.exists(temp_dir)
        finally:
            if os.path.exists(target_path):
                os.unlink(target_path)
            temp_dir = get_temp_directory_path(target_path)
            if os.path.exists(temp_dir):
                import shutil
                shutil.rmtree(temp_dir, ignore_errors=True)
