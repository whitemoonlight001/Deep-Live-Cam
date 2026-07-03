import pytest
import io
import logging
from modules.logger import Logger, logger, get_logger, log_debug, log_info, log_warning, log_error


class TestLogger:
    def test_singleton(self):
        logger1 = Logger()
        logger2 = Logger()
        assert logger1 is logger2
        assert get_logger() is logger1

    def test_log_levels(self):
        captured_output = io.StringIO()
        handler = logging.StreamHandler(captured_output)
        handler.setLevel(logging.DEBUG)
        handler.setFormatter(logging.Formatter("%(levelname)s - %(message)s"))
        
        test_logger = Logger()
        test_logger._logger.addHandler(handler)
        test_logger.set_level("DEBUG")
        
        test_logger.debug("debug message", "TEST")
        test_logger.info("info message", "TEST")
        test_logger.warning("warning message", "TEST")
        test_logger.error("error message", "TEST")
        
        log_output = captured_output.getvalue()
        assert "DEBUG" in log_output
        assert "INFO" in log_output
        assert "WARNING" in log_output
        assert "ERROR" in log_output
        
        test_logger._logger.removeHandler(handler)

    def test_scope_formatting(self):
        captured_output = io.StringIO()
        handler = logging.StreamHandler(captured_output)
        handler.setLevel(logging.DEBUG)
        handler.setFormatter(logging.Formatter("%(message)s"))
        
        test_logger = Logger()
        test_logger._logger.addHandler(handler)
        
        test_logger.info("test message", "MY_SCOPE")
        
        log_output = captured_output.getvalue()
        assert "[MY_SCOPE]" in log_output
        assert "test message" in log_output
        
        test_logger._logger.removeHandler(handler)

    def test_set_level(self):
        test_logger = Logger()
        test_logger.set_level("DEBUG")
        assert test_logger._logger.level == logging.DEBUG
        
        test_logger.set_level("ERROR")
        assert test_logger._logger.level == logging.ERROR
        
        test_logger.set_level("INVALID")
        assert test_logger._logger.level == logging.INFO

    def test_log_functions(self):
        captured_output = io.StringIO()
        handler = logging.StreamHandler(captured_output)
        handler.setLevel(logging.DEBUG)
        handler.setFormatter(logging.Formatter("%(levelname)s - %(message)s"))
        
        test_logger = Logger()
        test_logger._logger.addHandler(handler)
        test_logger.set_level("DEBUG")
        
        log_debug("debug func", "FUNC")
        log_info("info func", "FUNC")
        log_warning("warning func", "FUNC")
        log_error("error func", "FUNC")
        
        log_output = captured_output.getvalue()
        assert "DEBUG" in log_output
        assert "INFO" in log_output
        assert "WARNING" in log_output
        assert "ERROR" in log_output
        
        test_logger._logger.removeHandler(handler)

    def test_exception_logging(self):
        captured_output = io.StringIO()
        handler = logging.StreamHandler(captured_output)
        handler.setLevel(logging.DEBUG)
        handler.setFormatter(logging.Formatter("%(message)s"))
        
        test_logger = Logger()
        test_logger._logger.addHandler(handler)
        
        try:
            raise ValueError("test exception")
        except ValueError:
            test_logger.exception("exception occurred", "EXCEPTION_TEST")
        
        log_output = captured_output.getvalue()
        assert "exception occurred" in log_output
        assert "ValueError" in log_output
        assert "test exception" in log_output
        
        test_logger._logger.removeHandler(handler)
