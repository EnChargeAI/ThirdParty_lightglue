# Explicit metadata so that old setuptools (<61, e.g. Ubuntu 22.04's apt 59.6.0
# used by pip 22.0.2 build isolation) does not fall back to name "UNKNOWN".
# Keep in sync with pyproject.toml.
from pathlib import Path

from setuptools import setup

here = Path(__file__).parent
setup(
    name="lightglue",
    version="0.0",
    packages=["lightglue"],
    install_requires=[
        line.strip()
        for line in (here / "requirements.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")
    ],
)
