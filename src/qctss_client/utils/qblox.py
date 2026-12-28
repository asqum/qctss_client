"""Qblox package checks for QCTSS Client (:mod:`qctss_client.utils.qblox`)"""

import re
import warnings
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as pkg_version

from ..exceptions import InvalidPackageInfo

QBLOX_MIN_VERSIONS: dict[str, str] = {
    "qblox-instruments": "1.4.1",
    "qblox-scheduler": "1.0.0",
}
"""Minimum versions of the Qblox packages that support the port setting"""

_VERSION_PATTERN = re.compile(r"v?(\d+(?:\.\d+)*)([-_.]?(?:a|b|c|rc|alpha|beta|pre|dev))?", re.I)


def _is_at_least(installed: str, minimum: str) -> bool:
    """Compare two versions by number; a pre-release is older than its final release.

    Args:
        installed (str): The installed version, such as ``1.10.0`` or ``1.0.0b8``.
        minimum (str): The minimum version, which must be a final release.

    Returns:
        Whether the installed version is new enough; False when it cannot be parsed.
    """
    match = _VERSION_PATTERN.match(installed)
    if match is None:
        return False
    release = [int(part) for part in match.group(1).split(".")]
    required = [int(part) for part in minimum.split(".")]
    # Pad with zeros so that 1.4 equals 1.4.0
    length = max(len(release), len(required))
    release += [0] * (length - len(release))
    required += [0] * (length - len(required))
    if release == required:
        return match.group(2) is None
    return release > required


def find_qblox_package_problems() -> list[str]:
    """Compare the installed Qblox packages with :const:`QBLOX_MIN_VERSIONS`.

    Returns:
        One description for each package that is missing or too old;
        empty when every package is compatible.
    """
    problems = []
    for package, minimum in QBLOX_MIN_VERSIONS.items():
        try:
            installed = pkg_version(package)
        except PackageNotFoundError:
            problems.append(f"'{package}' is not installed (requires >= {minimum})")
            continue
        if not _is_at_least(installed, minimum):
            problems.append(f"'{package}' is {installed} (requires >= {minimum})")
    return problems


def warn_incompatible_qblox_packages(stacklevel: int = 2) -> None:
    """Warn when the installed Qblox packages do not support the port setting.

    Args:
        stacklevel (int): The stack level of the warning, relative to this function,
            as in :func:`warnings.warn`.
    """
    problems = find_qblox_package_problems()
    if not problems:
        return

    requirements = " ".join(f'"{name}>={minimum}"' for name, minimum in QBLOX_MIN_VERSIONS.items())
    warnings.warn(
        "This job runs on a Qblox machine, but the installed Qblox packages are not "
        f"compatible with the port setting: {'; '.join(problems)}. "
        f"Please update them with: pip install -U {requirements}",
        InvalidPackageInfo,
        stacklevel=stacklevel,
    )
