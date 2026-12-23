"""Application-specific exceptions."""


class FuzzyError(Exception):
    """Base exception for FUZZY."""


class TargetValidationError(FuzzyError):
    """Raised when a target is outside the permitted lab scope."""


class WordlistError(FuzzyError):
    """Raised when a wordlist cannot be processed."""


class ConfigurationError(FuzzyError):
    """Raised when configuration is invalid."""
