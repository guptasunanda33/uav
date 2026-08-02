"""Custom exceptions for the simulation project."""

from __future__ import annotations


class SimulationError(Exception):
    """Base exception for simulation errors."""


class ConfigurationError(SimulationError):
    """Raised when configuration is invalid."""


class ValidationError(SimulationError):
    """Raised when a message fails validation."""
