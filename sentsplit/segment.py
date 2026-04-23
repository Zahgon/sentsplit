from __future__ import annotations

import math
import pprint
from copy import deepcopy
from pathlib import Path
from typing import Any, Union

import pycrfsuite
import regex as re
from loguru import logger

from sentsplit import config, regexes
from sentsplit.regexes import Regex
from sentsplit.train import _PUNCTUATIONS, _sample_to_features
from sentsplit.utils import split_keep_multiple_separators


class SentSplit:
    """Sentence segmentation using CRF models with configurable rules.

    Supports multiple languages with built-in models or custom trained models
    for unsupported languages.
    """

    def __init__(self, lang: str, **kwargs: Any) -> None:
        """Initialize SentSplit for a given language.

        :param lang: ISO language code (e.g., 'en', 'fr', 'ko') or custom language
        :param kwargs: Configuration overrides including 'model' path for custom models

        :raises FileNotFoundError: If model file does not exist
        :raises ValueError: If required parameters are missing
        """
        self.lang = lang

        # Get appropriate config and is_builtin_model
        try:
            default_config = deepcopy(getattr(config, f"{self.lang}_config"))
            is_builtin_model = True
        except AttributeError:
            default_config = deepcopy(getattr(config, "base_config"))
            is_builtin_model = False

        # Extract model path if explicitly provided
        model_path = None
        if "model" in kwargs:
            model_path = Path(str(kwargs.pop("model")))
        elif "model" in default_config and default_config["model"]:
            model_path = Path(str(default_config["model"]))
        else:
            raise ValueError("Model path is required. For unsupported languages, provide 'model' parameter. ")

        # Override config arguments (excluding model since we handled it above)
        for k, v in kwargs.items():
            if k not in default_config and k != "model":
                logger.warning(f"`{k}` not in config, skipped")
                continue
            default_config[k] = v

        self.config = default_config

        # Validate model path
        if is_builtin_model:
            # Built-in model - resolve relative to package directory
            package_root = Path(__file__).parent
            model_path = package_root / model_path

            if model_path.is_file():
                self.config["model"] = str(model_path)  # Convert it to str if it is Path object
            else:
                raise FileNotFoundError(f"Built-in model not found: {model_path}")
        else:
            if model_path.is_file():
                self.config["model"] = str(model_path)
                logger.info(f"Using custom model: {model_path}")
            else:
                raise FileNotFoundError(f"Model file not found: {model_path}")

        # Load tagger
        self.tagger = self._load_model(self.config["model"])

        # Fill regexes
        self._fill_regexes()

        config_string = pprint.pformat(self.config, indent=2)
        logger.info(f"SentSplit for {self.lang.upper()} loaded:\n{config_string}")

    def __enter__(self):
        return self

    def __exit__(self, exception_type, exception_value, traceback):
        self.close()

    @staticmethod
    def _load_model(model_path: str) -> pycrfsuite.Tagger:
        pass

    def _fill_regexes(self) -> None:
        """
        Retrieve actual regexes from `regexes.py` by their `name`s if not given
        """
        pass

    def segment(self, string: Union[str, list[str]], strip_spaces: bool | None = None) -> list[str]:
        pass

    def _segment(self, original_string: str, strip_spaces: bool) -> list[str]:
        """This method deals with a single string"""
        pass

    @staticmethod
    def _substitute_multiple_spaces(line: str) -> tuple[str, list[tuple[int, int]]]:
        """
        Substitute multiple spaces with a single space and record their indices so that they can be restored later
        multiple_spaces_positions: [(start_ind, end_ind), ..]
        """
        pass

    @staticmethod
    def _adjust_tags_for_multiple_spaces(
        y_tags_strings: list[list[str]],
        multiple_spaces_positions_strings: list[list[tuple[int, int]]],
    ) -> list[list[str]]:
        """
        So far y_tags_strings contains labels (tags) for the multiple-space-substituted strings
        This method adds back (`len_matched_spaces` - 1) 'O' tags after the substituted single space to restore original strings
        Note that `start_char_ind` and `end_char_ind` are character-level indices of the original strings
        Example:
            Input:
                (original) string: 'It is good.   Ha'
                preprocessed_string: 'It is good. Ha'  (after _substitute_multiple_spaces)
                y_tags_string: ['O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'EOS', 'O', 'O','O']
            Returns:
                (Restores the three spaces after '~ good.'
                y_tags_string: ['O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'EOS', 'O', 'O', 'O', 'O','O']
        """
        pass

    @staticmethod
    def _tag_segment_regexes(
        y_tags_strings: list[list[str]], strings: list[str], segment_regexes: list[Regex]
    ) -> list[list[str]]:
        """
        Label either the start or end indices of the matched regex patterns with 'EOS'
        @param segment_regexes: [{'regex': '<pattern>', 'at': <'end' or 'start'>}, ..]
        """
        pass

    @staticmethod
    def _tag_prevent_regexes(
        y_tags_strings: list[list[str]],
        strings: list[str],
        prevent_regexes: list[Regex],
        maxcut: int,
        prevent_word_split: bool,
    ) -> list[list[str]]:
        """
        Remove 'EOS' label for characters that are matched by prevent_regexes
        and prevent these characters from being cut due to maxcut
        @param prevent_regexes: [{'regex': '<pattern>'}, ..]
        """
        pass

    @staticmethod
    def _segment_by_char_tag(
        chars_strings: list[list[str]],
        y_tags_strings: list[list[str]],
        strip_spaces: bool,
        maxcut: int,
        mincut: int,
    ) -> list[str]:
        """
        Loop through character-level tags and segment when 'EOS' and other conditions are met
        :param chars_strings: list of lines where each line consists of characters
        :param y_tags_strings: list of lines where each line consists of tags which are either 'O' or 'EOS'
        """
        pass

    def close(self):
        pass
