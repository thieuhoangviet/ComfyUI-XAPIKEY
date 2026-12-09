"""
ComfyUI-XAPIKEY — Unified ComfyUI Custom Nodes for X-APIKEY (https://x-apikey.com).

Provides 4 production custom nodes with one self-serve Pay-As-You-Go API key:
- XApiKeyChatLLM: OpenAI-compatible LLM Prompt Generator & Enhancer
- XApiKeyImage4K: Native 4K & Standard Image Generator -> ComfyUI IMAGE tensor
- XApiKeyXVoiceTTS: XVoice Studio Text-to-Speech -> MP3 audio file for talking-head/video workflows
- XApiKeyLiveCatalogInfo: Real-time Models, VND/USD Exchange Rates & Capabilities Inspector
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

try:
    from .nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS
except ImportError:
    _nodes_path = Path(__file__).resolve().parent / "nodes.py"
    _spec = importlib.util.spec_from_file_location("comfyui_xapikey_nodes", _nodes_path)
    if _spec is None or _spec.loader is None:
        raise ImportError(f"Unable to load ComfyUI-XAPIKEY nodes from {_nodes_path}")
    _mod = importlib.util.module_from_spec(_spec)
    sys.modules[_spec.name] = _mod
    _spec.loader.exec_module(_mod)
    NODE_CLASS_MAPPINGS = _mod.NODE_CLASS_MAPPINGS
    NODE_DISPLAY_NAME_MAPPINGS = _mod.NODE_DISPLAY_NAME_MAPPINGS

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
