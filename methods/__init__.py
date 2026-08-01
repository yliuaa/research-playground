"""Methodology only. See methods/README.md for the contract this package must satisfy."""

from .base import Method, MethodInput, MethodResult
from .dummy_method import PassThroughMethod

__all__ = ["Method", "MethodInput", "MethodResult", "PassThroughMethod"]
