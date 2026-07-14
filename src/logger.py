"""
src/logger.py

This module contains output capturing and warning suppression utility helpers.
It implements stdout/stderr redirection to dual targets (terminal screen and file logs)
via a custom Tee stream redirector.
"""

import sys
import logging
from typing import Generator
from contextlib import contextmanager

def suppress_warnings() -> None:
    """
    Suppresses root/framework level warning logs (such as CrewAI warnings regarding missing
    agent/task YAML configuration files on class initialization) by setting the root level
    logger to ERROR, and filters library rename RuntimeWarnings.
    """
    logging.getLogger().setLevel(logging.ERROR)
    import warnings
    warnings.filterwarnings("ignore", message="This package.*has been renamed to ddgs")

class Tee(object):
    """
    A file-like object that duplicates writes to multiple files or streams.
    """
    def __init__(self, *files) -> None:
        """
        Initializes the Tee object with a set of files/streams.

        Args:
            *files: Any file-like objects with a write() method (e.g. sys.stdout, log files).
        """
        self.files = files
        import re
        self.ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

    def write(self, obj: str) -> None:
        """
        Writes data to all active files and flushes them, safely ignoring closed-file errors.
        For non-standard out/err streams (i.e. file logs), ANSI escape sequences are stripped.

        Args:
            obj (str): The string object to write.
        """
        for f in self.files:
            if hasattr(f, "closed") and f.closed:
                continue
            try:
                # If stream is standard out/err, write verbatim, otherwise strip ANSI codes
                if getattr(f, "name", "") in ("<stdout>", "<stderr>"):
                    f.write(obj)
                else:
                    clean_obj = self.ansi_escape.sub('', obj)
                    f.write(clean_obj)
                f.flush()
            except ValueError:
                pass

    def flush(self) -> None:
        """
        Flushes buffers of all active files, safely ignoring closed-file errors.
        """
        for f in self.files:
            if hasattr(f, "closed") and f.closed:
                continue
            try:
                f.flush()
            except ValueError:
                pass

@contextmanager
def redirect_stdout_to_file(file_path: str) -> Generator[None, None, None]:
    """
    Context manager to capture stdout and stderr to both the terminal and a log file.

    Args:
        file_path (str): Path to the log file where output should be written.

    Yields:
        None: Yields control back to the enclosed block.
    """
    with open(file_path, "w", encoding="utf-8") as log_file:
        original_stdout = sys.stdout
        original_stderr = sys.stderr
        try:
            sys.stdout = Tee(original_stdout, log_file)
            sys.stderr = Tee(original_stderr, log_file)
            yield
        finally:
            sys.stdout = original_stdout
            sys.stderr = original_stderr
