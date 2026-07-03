import logging
import sys
from typing import Optional
from datetime import datetime


class Logger:
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self, level: str = "INFO", log_file: Optional[str] = None):
        if hasattr(self, '_initialized') and self._initialized:
            return
        
        self._initialized = True
        self._logger = logging.getLogger("DeepLiveCam")
        self._logger.setLevel(self._get_log_level(level))
        self._logger.propagate = False
        
        self._formatters = {
            "simple": logging.Formatter("%(message)s"),
            "detailed": logging.Formatter(
                "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            ),
            "debug": logging.Formatter(
                "%(asctime)s [%(levelname)s] %(name)s:%(lineno)d - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            ),
        }
        
        self._setup_handlers(log_file)
    
    def _get_log_level(self, level: str) -> int:
        level_map = {
            "DEBUG": logging.DEBUG,
            "INFO": logging.INFO,
            "WARNING": logging.WARNING,
            "ERROR": logging.ERROR,
            "CRITICAL": logging.CRITICAL,
        }
        return level_map.get(level.upper(), logging.INFO)
    
    def _setup_handlers(self, log_file: Optional[str]) -> None:
        self._logger.handlers.clear()
        
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setLevel(logging.DEBUG)
        stream_handler.setFormatter(self._formatters["simple"])
        self._logger.addHandler(stream_handler)
        
        if log_file:
            file_handler = logging.FileHandler(log_file, encoding="utf-8")
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(self._formatters["detailed"])
            self._logger.addHandler(file_handler)
    
    def set_level(self, level: str) -> None:
        self._logger.setLevel(self._get_log_level(level))
    
    def debug(self, message: str, scope: str = "") -> None:
        if scope:
            message = f"[{scope}] {message}"
        self._logger.debug(message)
    
    def info(self, message: str, scope: str = "") -> None:
        if scope:
            message = f"[{scope}] {message}"
        self._logger.info(message)
    
    def warning(self, message: str, scope: str = "") -> None:
        if scope:
            message = f"[{scope}] {message}"
        self._logger.warning(message)
    
    def error(self, message: str, scope: str = "", exc_info: bool = False) -> None:
        if scope:
            message = f"[{scope}] {message}"
        self._logger.error(message, exc_info=exc_info)
    
    def critical(self, message: str, scope: str = "", exc_info: bool = False) -> None:
        if scope:
            message = f"[{scope}] {message}"
        self._logger.critical(message, exc_info=exc_info)
    
    def exception(self, message: str, scope: str = "") -> None:
        if scope:
            message = f"[{scope}] {message}"
        self._logger.exception(message)


logger = Logger()


def get_logger() -> Logger:
    return logger


def log_debug(message: str, scope: str = "") -> None:
    logger.debug(message, scope)


def log_info(message: str, scope: str = "") -> None:
    logger.info(message, scope)


def log_warning(message: str, scope: str = "") -> None:
    logger.warning(message, scope)


def log_error(message: str, scope: str = "", exc_info: bool = False) -> None:
    logger.error(message, scope, exc_info)


def log_critical(message: str, scope: str = "", exc_info: bool = False) -> None:
    logger.critical(message, scope, exc_info)


def log_exception(message: str, scope: str = "") -> None:
    logger.exception(message, scope)
