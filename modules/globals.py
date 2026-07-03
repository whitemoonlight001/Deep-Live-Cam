from modules.config import GlobalsBackwardsCompatibility

__all__ = [
    'source_target_map', 'simple_map', 'source_path', 'target_path', 'output_path',
    'frame_processors', 'keep_fps', 'keep_audio', 'keep_frames', 'many_faces',
    'map_faces', 'poisson_blend', 'color_correction', 'nsfw_filter',
    'video_encoder', 'video_quality',
    'live_mirror', 'live_resizable', 'camera_input_combobox', 'webcam_preview_running',
    'show_fps', 'max_memory', 'execution_providers', 'execution_threads',
    'headless', 'log_level', 'lang',
    'fp_ui', 'face_swapper_enabled', 'opacity', 'sharpness',
    'mouth_mask', 'show_mouth_mask_box', 'mask_feather_ratio', 'mask_down_size',
    'mask_size', 'mouth_mask_size',
    'enable_interpolation', 'interpolation_weight',
    'dml_lock',
]

_source_target_map: list = []
simple_map: dict = {}

source_path: str | None = None
target_path: str | None = None
output_path: str | None = None

frame_processors: list = []
keep_fps: bool = True
keep_audio: bool = True
keep_frames: bool = False
many_faces: bool = False
map_faces: bool = False
poisson_blend: bool = False
color_correction: bool = False
nsfw_filter: bool = False

video_encoder: str | None = None
video_quality: int | None = None

live_mirror: bool = False
live_resizable: bool = True
camera_input_combobox = None
webcam_preview_running: bool = False
show_fps: bool = False

max_memory: int | None = None
execution_providers: list = []
execution_threads: int | None = None
headless: bool | None = None
log_level: str = "error"
lang: str = "en"

fp_ui: dict = {"face_enhancer": False, "face_enhancer_gpen256": False, "face_enhancer_gpen512": False}

face_swapper_enabled: bool = True
opacity: float = 1.0
sharpness: float = 0.0

mouth_mask: bool = False
show_mouth_mask_box: bool = False
mask_feather_ratio: int = 12
mask_down_size: float = 0.1
mask_size: float = 1.0
mouth_mask_size: float = 0.0

enable_interpolation: bool = True
interpolation_weight: float = 0.0

import threading
dml_lock = threading.Lock()


class _GlobalsProxy:
    """Proxy class that redirects access to config module for backwards compatibility."""
    
    def __getattr__(self, name):
        from modules.config import config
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
            "dml_lock": dml_lock,
        }
        if name in mapping:
            return mapping[name]
        return globals()[name]
    
    def __setattr__(self, name, value):
        from modules.config import config
        with config._lock:
            if name == "source_target_map":
                config.face_mapping.source_target_map = value
                globals()["source_target_map"] = value
            elif name == "simple_map":
                config.face_mapping.simple_map = value
                globals()["simple_map"] = value
            elif name == "source_path":
                config.paths.source_path = value
                globals()["source_path"] = value
            elif name == "target_path":
                config.paths.target_path = value
                globals()["target_path"] = value
            elif name == "output_path":
                config.paths.output_path = value
                globals()["output_path"] = value
            elif name == "frame_processors":
                config.processing.frame_processors = value
                globals()["frame_processors"] = value
            elif name == "keep_fps":
                config.processing.keep_fps = value
                globals()["keep_fps"] = value
            elif name == "keep_audio":
                config.processing.keep_audio = value
                globals()["keep_audio"] = value
            elif name == "keep_frames":
                config.processing.keep_frames = value
                globals()["keep_frames"] = value
            elif name == "many_faces":
                config.processing.many_faces = value
                globals()["many_faces"] = value
            elif name == "map_faces":
                config.processing.map_faces = value
                globals()["map_faces"] = value
            elif name == "poisson_blend":
                config.processing.poisson_blend = value
                globals()["poisson_blend"] = value
            elif name == "color_correction":
                config.processing.color_correction = value
                globals()["color_correction"] = value
            elif name == "nsfw_filter":
                config.processing.nsfw_filter = value
                globals()["nsfw_filter"] = value
            elif name == "video_encoder":
                config.video_output.video_encoder = value
                globals()["video_encoder"] = value
            elif name == "video_quality":
                config.video_output.video_quality = value
                globals()["video_quality"] = value
            elif name == "live_mirror":
                config.live_mode.live_mirror = value
                globals()["live_mirror"] = value
            elif name == "live_resizable":
                config.live_mode.live_resizable = value
                globals()["live_resizable"] = value
            elif name == "camera_input_combobox":
                config.live_mode.camera_input_combobox = value
                globals()["camera_input_combobox"] = value
            elif name == "webcam_preview_running":
                config.live_mode.webcam_preview_running = value
                globals()["webcam_preview_running"] = value
            elif name == "show_fps":
                config.live_mode.show_fps = value
                globals()["show_fps"] = value
            elif name == "max_memory":
                config.system.max_memory = value
                globals()["max_memory"] = value
            elif name == "execution_providers":
                config.system.execution_providers = value
                globals()["execution_providers"] = value
            elif name == "execution_threads":
                config.system.execution_threads = value
                globals()["execution_threads"] = value
            elif name == "headless":
                config.system.headless = value
                globals()["headless"] = value
            elif name == "log_level":
                config.system.log_level = value
                globals()["log_level"] = value
            elif name == "lang":
                config.system.lang = value
                globals()["lang"] = value
            elif name == "fp_ui":
                if isinstance(value, dict):
                    config.fp_ui.face_enhancer = value.get("face_enhancer", False)
                    config.fp_ui.face_enhancer_gpen256 = value.get("face_enhancer_gpen256", False)
                    config.fp_ui.face_enhancer_gpen512 = value.get("face_enhancer_gpen512", False)
                    globals()["fp_ui"] = value
            elif name == "face_swapper_enabled":
                config.face_swapper.face_swapper_enabled = value
                globals()["face_swapper_enabled"] = value
            elif name == "opacity":
                config.face_swapper.opacity = value
                globals()["opacity"] = value
            elif name == "sharpness":
                config.face_swapper.sharpness = value
                globals()["sharpness"] = value
            elif name == "mouth_mask":
                config.mouth_mask.mouth_mask = value
                globals()["mouth_mask"] = value
            elif name == "show_mouth_mask_box":
                config.mouth_mask.show_mouth_mask_box = value
                globals()["show_mouth_mask_box"] = value
            elif name == "mask_feather_ratio":
                config.mouth_mask.mask_feather_ratio = value
                globals()["mask_feather_ratio"] = value
            elif name == "mask_down_size":
                config.mouth_mask.mask_down_size = value
                globals()["mask_down_size"] = value
            elif name == "mask_size":
                config.mouth_mask.mask_size = value
                globals()["mask_size"] = value
            elif name == "mouth_mask_size":
                config.mouth_mask.mouth_mask_size = value
                globals()["mouth_mask_size"] = value
            elif name == "enable_interpolation":
                config.interpolation.enable_interpolation = value
                globals()["enable_interpolation"] = value
            elif name == "interpolation_weight":
                config.interpolation.interpolation_weight = value
                globals()["interpolation_weight"] = value
            else:
                globals()[name] = value
