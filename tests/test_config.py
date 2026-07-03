import pytest
from modules.config import (
    config, AppConfig, PathsConfig, ProcessingOptions, 
    FaceMappingData, FaceProcessorUI, SystemConfig
)


class TestConfig:
    def test_config_initialization(self):
        assert config.paths.source_path is None
        assert config.paths.target_path is None
        assert config.paths.output_path is None
        
        assert config.processing.keep_fps is True
        assert config.processing.keep_audio is True
        assert config.processing.keep_frames is False
        assert config.processing.many_faces is False
        assert config.processing.map_faces is False
        
        assert config.system.log_level == "error"
        assert config.system.lang == "en"
        
        assert config.fp_ui.face_enhancer is False
        assert config.fp_ui.face_enhancer_gpen256 is False
        assert config.fp_ui.face_enhancer_gpen512 is False

    def test_config_to_dict(self):
        config.paths.source_path = "/test/source.jpg"
        config.paths.target_path = "/test/target.mp4"
        config.processing.keep_fps = False
        
        data = config.to_dict()
        
        assert data["source_path"] == "/test/source.jpg"
        assert data["target_path"] == "/test/target.mp4"
        assert data["keep_fps"] is False

    def test_config_load_from_dict(self):
        test_data = {
            "source_path": "/new/source.png",
            "target_path": "/new/target.mp4",
            "keep_fps": True,
            "many_faces": True,
            "log_level": "debug",
            "fp_ui": {
                "face_enhancer": True,
                "face_enhancer_gpen256": False,
                "face_enhancer_gpen512": True,
            },
        }
        
        config.load_from_dict(test_data)
        
        assert config.paths.source_path == "/new/source.png"
        assert config.paths.target_path == "/new/target.mp4"
        assert config.processing.keep_fps is True
        assert config.processing.many_faces is True
        assert config.system.log_level == "debug"
        assert config.fp_ui.face_enhancer is True
        assert config.fp_ui.face_enhancer_gpen512 is True

    def test_face_mapping_data(self):
        mapping = FaceMappingData()
        assert mapping.source_target_map == []
        assert mapping.simple_map == {}
        
        mapping.source_target_map = [{"id": 0}]
        mapping.simple_map = {"source_faces": [], "target_embeddings": []}
        
        assert len(mapping.source_target_map) == 1
        assert "source_faces" in mapping.simple_map

    def test_paths_config(self):
        paths = PathsConfig()
        assert paths.source_path is None
        assert paths.target_path is None
        assert paths.output_path is None
        
        paths.source_path = "/path/source.jpg"
        assert paths.source_path == "/path/source.jpg"

    def test_processing_options(self):
        processing = ProcessingOptions()
        assert processing.keep_fps is True
        assert processing.poisson_blend is False
        assert processing.frame_processors == []
        
        processing.frame_processors = ["face_swapper", "face_enhancer"]
        processing.poisson_blend = True
        assert len(processing.frame_processors) == 2
        assert processing.poisson_blend is True

    def test_system_config(self):
        system = SystemConfig()
        assert system.max_memory is None
        assert system.execution_threads is None
        assert system.execution_providers == []
        
        system.max_memory = 16
        system.execution_threads = 8
        system.execution_providers = ["CUDAExecutionProvider"]
        
        assert system.max_memory == 16
        assert system.execution_threads == 8
        assert len(system.execution_providers) == 1
