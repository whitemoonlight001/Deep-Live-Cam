from __future__ import annotations

import platform
import sys
from abc import ABC, abstractmethod
from typing import List, Tuple, Optional


class CameraProvider(ABC):
    @abstractmethod
    def get_available_cameras(self) -> Tuple[List[int], List[str]]:
        pass


class WindowsCameraProvider(CameraProvider):
    def get_available_cameras(self) -> Tuple[List[int], List[str]]:
        try:
            from pygrabber.dshow_graph import FilterGraph
            graph = FilterGraph()
            devices = graph.get_input_devices()
            if devices:
                return list(range(len(devices))), devices
            return [], ["No cameras found"]
        except Exception as exc:
            from modules.logger import log_error
            log_error(f"Error detecting cameras on Windows: {exc}", "PLATFORM")
            return [], ["No cameras found"]


class MacCameraProvider(CameraProvider):
    def get_available_cameras(self) -> Tuple[List[int], List[str]]:
        return [0, 1], ["Camera 0", "Camera 1"]


class LinuxCameraProvider(CameraProvider):
    def get_available_cameras(self) -> Tuple[List[int], List[str]]:
        import cv2
        indices: List[int] = []
        names: List[str] = []
        for i in range(10):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                indices.append(i)
                names.append(f"Camera {i}")
                cap.release()
        return (indices, names) if names else ([], ["No cameras found"])


class PlatformAdapter:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        self._os_name = platform.system().lower()
        self._machine = platform.machine().lower()
        
        if self._os_name == 'windows':
            self._camera_provider = WindowsCameraProvider()
        elif self._os_name == 'darwin':
            self._camera_provider = MacCameraProvider()
        else:
            self._camera_provider = LinuxCameraProvider()
    
    @property
    def os_name(self) -> str:
        return self._os_name
    
    @property
    def is_windows(self) -> bool:
        return self._os_name == 'windows'
    
    @property
    def is_mac(self) -> bool:
        return self._os_name == 'darwin'
    
    @property
    def is_linux(self) -> bool:
        return self._os_name == 'linux'
    
    @property
    def is_apple_silicon(self) -> bool:
        return self.is_mac and self._machine == 'arm64'
    
    @property
    def is_windows_x64(self) -> bool:
        return self.is_windows and self._machine == 'x86_64'
    
    def get_available_cameras(self) -> Tuple[List[int], List[str]]:
        return self._camera_provider.get_available_cameras()
    
    def get_default_execution_provider(self) -> str:
        available = self.get_available_execution_providers()
        for pref in ('cuda', 'rocm', 'coreml', 'dml'):
            if pref in available:
                return pref
        return 'cpu'
    
    def get_available_execution_providers(self) -> List[str]:
        try:
            import onnxruntime
            providers = onnxruntime.get_available_providers()
            return [p.replace('ExecutionProvider', '').lower() for p in providers]
        except ImportError:
            return ['cpu']
    
    def suggest_max_memory(self) -> int:
        if self.is_mac:
            return 4
        return 16
    
    def suggest_execution_threads(self) -> int:
        import os
        cpu_count = os.cpu_count() or 4
        
        providers = self.get_available_execution_providers()
        if 'dml' in providers:
            return 1
        if 'rocm' in providers:
            return 1
        if 'cuda' in providers:
            return 2
        
        return max(4, min(cpu_count - 2, 16))


platform_adapter = PlatformAdapter()


def get_platform() -> PlatformAdapter:
    return platform_adapter


def get_available_cameras() -> Tuple[List[int], List[str]]:
    return platform_adapter.get_available_cameras()


def is_apple_silicon() -> bool:
    return platform_adapter.is_apple_silicon


def is_windows() -> bool:
    return platform_adapter.is_windows


def is_mac() -> bool:
    return platform_adapter.is_mac


def is_linux() -> bool:
    return platform_adapter.is_linux
