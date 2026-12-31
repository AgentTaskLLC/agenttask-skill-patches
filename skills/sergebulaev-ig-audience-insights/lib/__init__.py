"""Shared helpers. AgentTask copy: only the parts that run on this computer.

The original also loaded the posting, image and data services here. They were
removed, so nothing in this package contacts the network.
"""
from .url_parser import parse_instagram_url

__all__ = ["parse_instagram_url"]
