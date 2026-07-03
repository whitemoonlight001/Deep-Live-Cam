from __future__ import annotations

import os
import threading
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKFLOW_DIR = os.path.join(ROOT_DIR, "workflow")


@dataclass
class FaceMappingData:
    source_target_map: List[Dict[str, Any]] = field(default_factory=list)
    simple_map: Dict[str, Any] = field(default_factory=dict)


@dataclass
class PathsConfig:
    source_path: Optional[str] = None
    target_path: Optional[str] = None
    output_path: Optional[str] = None


@dataclass
class ProcessingOptions:
    frame_processors: List[str] = field(default_factory=list)
    keep_fps: bool = True
    keep_audio: bool = True
    keep_frames: bool = False
    many_faces: bool = False
    map_faces: bool = False
    poisson_blend: bool = False
    color_correction: bool = False
    nsfw_filter: bool = False


@dataclass
class VideoOutputOptions:
    video_encoder: Optional[str] = None
    video_quality: Optional[int] = None


@dataclass
class LiveModeOptions:
    live_mirror: bool = False
    live_resizable: bool = True
    camera_input_combobox: Any = None
    webcam_preview_running: bool = False
    show_fps: bool = False


@dataclass
class SystemConfig:
    max_memory: Optional[int] = None
    execution_providers: List[str] = field(default_factory=list)
    execution_threads: Optional[int] = None
    headless: Optional[bool] = None
    log_level: str = "error"
    lang: str = "en"


@dataclass
class FaceProcessorUI:
    face_enhancer: bool = False
    face_enhancer_gpen256: bool = False
    face_enhancer_gpen512: bool = False


@dataclass
class FaceSwapperOptions:
    face_swapper_enabled: bool = True
    opacity: float = 1.0
    sharpness: float = 0.0


@dataclass
class MouthMaskOptions:
    mouth_mask: bool = False
    show_mouth_mask_box: bool = False
    mask_feather_ratio: int = 12
    mask_down_size: float = 0.1
    mask_size: float = 1.0
    mouth_mask_size: float = 0.0


@dataclass
class FrameInterpolationOptions:
    enable_interpolation: bool = True
    interpolation_weight: float = 0.0


@dataclass
class AppConfig:
    face_mapping: FaceMappingData = field(default_factory=FaceMappingData)
    paths: PathsConfig = field(default_factory=PathsConfig)
    processing: ProcessingOptions = field(default_factory=ProcessingOptions)
    video_output: VideoOutputOptions = field(default_factory=VideoOutputOptions)
    live_mode: LiveModeOptions = field(default_factory=LiveModeOptions)
    system: SystemConfig = field(default_factory=SystemConfig)
    fp_ui: FaceProcessorUI = field(default_factory=FaceProcessorUI)
    face_swapper: FaceSwapperOptions = field(default_factory=FaceSwapperOptions)
    mouth_mask: MouthMaskOptions = field(default_factory=MouthMaskOptions)
    interpolation: FrameInterpolationOptions = field(default_factory=FrameInterpolationOptions)
    
    _lock: threading.RLock = field(default_factory=threading.RLock, init=False)

    def load_from_dict(self, data: Dict[str, Any]) -> None:
        with self._lock:
            if "source_target_map" in data:
                self.face_mapping.source_target_map = data["source_target_map"]
            if "simple_map" in data:
                self.face_mapping.simple_map = data["simple_map"]
            
            if "source_path" in data:
                self.paths.source_path = data["source_path"]
            if "target_path" in data:
                self.paths.target_path = data["target_path"]
            if "output_path" in data:
                self.paths.output_path = data["output_path"]
            
            if "frame_processors" in data:
                self.processing.frame_processors = data["frame_processors"]
            if "keep_fps" in data:
                self.processing.keep_fps = data["keep_fps"]
            if "keep_audio" in data:
                self.processing.keep_audio = data["keep_audio"]
            if "keep_frames" in data:
                self.processing.keep_frames = data["keep_frames"]
            if "many_faces" in data:
                self.processing.many_faces = data["many_faces"]
            if "map_faces" in data:
                self.processing.map_faces = data["map_faces"]
            if "poisson_blend" in data:
                self.processing.poisson_blend = data["poisson_blend"]
            if "color_correction" in data:
                self.processing.color_correction = data["color_correction"]
            if "nsfw_filter" in data:
                self.processing.nsfw_filter = data["nsfw_filter"]
            
            if "video_encoder" in data:
                self.video_output.video_encoder = data["video_encoder"]
            if "video_quality" in data:
                self.video_output.video_quality = data["video_quality"]
            
            if "live_mirror" in data:
                self.live_mode.live_mirror = data["live_mirror"]
            if "live_resizable" in data:
                self.live_mode.live_resizable = data["live_resizable"]
            if "show_fps" in data:
                self.live_mode.show_fps = data["show_fps"]
            
            if "max_memory" in data:
                self.system.max_memory = data["max_memory"]
            if "execution_providers" in data:
                self.system.execution_providers = data["execution_providers"]
            if "execution_threads" in data:
                self.system.execution_threads = data["execution_threads"]
            if "headless" in data:
                self.system.headless = data["headless"]
            if "log_level" in data:
                self.system.log_level = data["log_level"]
            if "lang" in data:
                self.system.lang = data["lang"]
            
            if "fp_ui" in data:
                fp_ui_data = data["fp_ui"]
                if isinstance(fp_ui_data, dict):
                    self.fp_ui.face_enhancer = fp_ui_data.get("face_enhancer", False)
                    self.fp_ui.face_enhancer_gpen256 = fp_ui_data.get("face_enhancer_gpen256", False)
                    self.fp_ui.face_enhancer_gpen512 = fp_ui_data.get("face_enhancer_gpen512", False)
            
            if "face_swapper_enabled" in data:
                self.face_swapper.face_swapper_enabled = data["face_swapper_enabled"]
            if "opacity" in data:
                self.face_swapper.opacity = data["opacity"]
            if "sharpness" in data:
                self.face_swapper.sharpness = data["sharpness"]
            
            if "mouth_mask" in data:
                self.mouth_mask.mouth_mask = data["mouth_mask"]
            if "show_mouth_mask_box" in data:
                self.mouth_mask.show_mouth_mask_box = data["show_mouth_mask_box"]
            if "mask_feather_ratio" in data:
                self.mouth_mask.mask_feather_ratio = data["mask_feather_ratio"]
            if "mask_down_size" in data:
                self.mouth_mask.mask_down_size = data["mask_down_size"]
            if "mask_size" in data:
                self.mouth_mask.mask_size = data["mask_size"]
            if "mouth_mask_size" in data:
                self.mouth_mask.mouth_mask_size = data["mouth_mask_size"]
            
            if "enable_interpolation" in data:
                self.interpolation.enable_interpolation = data["enable_interpolation"]
            if "interpolation_weight" in data:
                self.interpolation.interpolation_weight = data["interpolation_weight"]

    def to_dict(self) -> Dict[str, Any]:
        with self._lock:
            result = {}
            result.update(asdict(self.face_mapping))
            result.update(asdict(self.paths))
            result.update(asdict(self.processing))
            result.update(asdict(self.video_output))
            result.update(asdict(self.live_mode))
            result.update(asdict(self.system))
            result.update({"fp_ui": asdict(self.fp_ui)})
            result.update(asdict(self.face_swapper))
            result.update(asdict(self.mouth_mask))
            result.update(asdict(self.interpolation))
            return result


config = AppConfig()


class GlobalsBackwardsCompatibility:
    """Provide backwards compatibility for modules using old globals access pattern."""
    
    def __getattr__(self, name: str) -> Any:
        mapping = {
            "source_target_map": config.face_mapping.source_target_map,
            "simple_map": config.face_mapping.simple_map,
            "source_path": config.paths.source_path,
            "target_path": config.paths.target_path,
            "output_path": config.paths.output_path,
            "frame_processors": config.processing.frame_processors,
            "keep_fps": config.processing.keep_fps,
            "keep_audio": config.processing.keep_audio,
            "keep_frames": config.processing.keep_frames,
            "many_faces": config.processing.many_faces,
            "map_faces": config.processing.map_faces,
            "poisson_blend": config.processing.poisson_blend,
            "color_correction": config.processing.color_correction,
            "nsfw_filter": config.processing.nsfw_filter,
            "video_encoder": config.video_output.video_encoder,
            "video_quality": config.video_output.video_quality,
            "live_mirror": config.live_mode.live_mirror,
            "live_resizable": config.live_mode.live_resizable,
            "camera_input_combobox": config.live_mode.camera_input_combobox,
            "webcam_preview_running": config.live_mode.webcam_preview_running,
            "show_fps": config.live_mode.show_fps,
            "max_memory": config.system.max_memory,
            "execution_providers": config.system.execution_providers,
            "execution_threads": config.system.execution_threads,
            "headless": config.system.headless,
            "log_level": config.system.log_level,
            "lang": config.system.lang,
            "fp_ui": {
                "face_enhancer": config.fp_ui.face_enhancer,
                "face_enhancer_gpen256": config.fp_ui.face_enhancer_gpen256,
                "face_enhancer_gpen512": config.fp_ui.face_enhancer_gpen512,
            },
            "face_swapper_enabled": config.face_swapper.face_swapper_enabled,
            "opacity": config.face_swapper.opacity,
            "sharpness": config.face_swapper.sharpness,
            "mouth_mask": config.mouth_mask.mouth_mask,
            "show_mouth_mask_box": config.mouth_mask.show_mouth_mask_box,
            "mask_feather_ratio": config.mouth_mask.mask_feather_ratio,
            "mask_down_size": config.mouth_mask.mask_down_size,
            "mask_size": config.mouth_mask.mask_size,
            "mouth_mask_size": config.mouth_mask.mouth_mask_size,
            "enable_interpolation": config.interpolation.enable_interpolation,
            "interpolation_weight": config.interpolation.interpolation_weight,
            "dml_lock": _dml_lock,
        }
        
        if name in mapping:
            return mapping[name]
        
        raise AttributeError(f"module 'modules.globals' has no attribute '{name}'")
    
    def __setattr__(self, name: str, value: Any) -> None:
        with config._lock:
            if name == "source_target_map":
                config.face_mapping.source_target_map = value
            elif name == "simple_map":
                config.face_mapping.simple_map = value
            elif name == "source_path":
                config.paths.source_path = value
            elif name == "target_path":
                config.paths.target_path = value
            elif name == "output_path":
                config.paths.output_path = value
            elif name == "frame_processors":
                config.processing.frame_processors = value
            elif name == "keep_fps":
                config.processing.keep_fps = value
            elif name == "keep_audio":
                config.processing.keep_audio = value
            elif name == "keep_frames":
                config.processing.keep_frames = value
            elif name == "many_faces":
                config.processing.many_faces = value
            elif name == "map_faces":
                config.processing.map_faces = value
            elif name == "poisson_blend":
                config.processing.poisson_blend = value
            elif name == "color_correction":
                config.processing.color_correction = value
            elif name == "nsfw_filter":
                config.processing.nsfw_filter = value
            elif name == "video_encoder":
                config.video_output.video_encoder = value
            elif name == "video_quality":
                config.video_output.video_quality = value
            elif name == "live_mirror":
                config.live_mode.live_mirror = value
            elif name == "live_resizable":
                config.live_mode.live_resizable = value
            elif name == "camera_input_combobox":
                config.live_mode.camera_input_combobox = value
            elif name == "webcam_preview_running":
                config.live_mode.webcam_preview_running = value
            elif name == "show_fps":
                config.live_mode.show_fps = value
            elif name == "max_memory":
                config.system.max_memory = value
            elif name == "execution_providers":
                config.system.execution_providers = value
            elif name == "execution_threads":
                config.system.execution_threads = value
            elif name == "headless":
                config.system.headless = value
            elif name == "log_level":
                config.system.log_level = value
            elif name == "lang":
                config.system.lang = value
            elif name == "fp_ui":
                if isinstance(value, dict):
                    config.fp_ui.face_enhancer = value.get("face_enhancer", False)
                    config.fp_ui.face_enhancer_gpen256 = value.get("face_enhancer_gpen256", False)
                    config.fp_ui.face_enhancer_gpen512 = value.get("face_enhancer_gpen512", False)
            elif name == "face_swapper_enabled":
                config.face_swapper.face_swapper_enabled = value
            elif name == "opacity":
                config.face_swapper.opacity = value
            elif name == "sharpness":
                config.face_swapper.sharpness = value
            elif name == "mouth_mask":
                config.mouth_mask.mouth_mask = value
            elif name == "show_mouth_mask_box":
                config.mouth_mask.show_mouth_mask_box = value
            elif name == "mask_feather_ratio":
                config.mouth_mask.mask_feather_ratio = value
            elif name == "mask_down_size":
                config.mouth_mask.mask_down_size = value
            elif name == "mask_size":
                config.mask_mask.mask_size = value
            elif name == "mouth_mask_size":
                config.mouth_mask.mouth_mask_size = value
            elif name == "enable_interpolation":
                config.interpolation.enable_interpolation = value
            elif name == "interpolation_weight":
                config.interpolation.interpolation_weight = value
            else:
                object.__setattr__(self, name, value)


_dml_lock = threading.Lock()
