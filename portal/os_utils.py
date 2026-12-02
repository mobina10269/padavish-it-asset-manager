import re
import unicodedata


def normalize_os_name(value):
    """Normalize OS labels to their type, ignoring edition/build/version details."""
    text = unicodedata.normalize("NFKC", str(value or "")).strip()
    text = text.replace("\u200f", "").replace("\u200e", "")
    text = re.sub(r"\s+", " ", text)
    if not text:
        return ""
    low = text.casefold()

    # Server OS versions remain distinct, but Edition/Build suffixes do not.
    if re.search(r"windows\s*server|server\s*windows", low):
        match = re.search(r"(2003|2008|2012|2016|2019|2022|2025|2028)(?:\s*(r2))?", low)
        if match:
            year = match.group(1)
            r2 = " R2" if match.group(2) else ""
            return f"Windows Server {year}{r2}"
        return "Windows Server"

    # Windows client editions and build strings are reduced to the release family.
    for release in ("11", "10", "8.1", "8", "7", "vista", "xp"):
        if re.search(rf"windows\s*{re.escape(release)}\b", low):
            label = release.title() if release in ("vista", "xp") else release
            return f"Windows {label}"
    if re.search(r"\bversion\s*(1803|2009)\b", low) or re.fullmatch(r"version\s+\d{4}.*", low):
        # Version 1803/2009 are Windows 10 feature-release labels in the source data.
        return "Windows 10"
    if "windows" in low:
        return "Windows"

    # Keep Linux distribution/type but discard release numbers and editions.
    distro_patterns = [
        (r"\bubuntu\b", "Ubuntu"), (r"\bdebian\b", "Debian"),
        (r"\bcentos\b", "CentOS"), (r"\bred\s*hat\b|\brhel\b", "Red Hat"),
        (r"\brocky\s*linux\b|\brockylinux\b", "Rocky Linux"),
        (r"\balma\s*linux\b|\balmalinux\b", "AlmaLinux"),
        (r"\boracle\s*linux\b", "Oracle Linux"), (r"\bfedora\b", "Fedora"),
        (r"\bsuse\b|\bsles\b", "SUSE"), (r"\barch\s*linux\b", "Arch Linux"),
    ]
    for pattern, label in distro_patterns:
        if re.search(pattern, low):
            return label
    if "linux" in low:
        return "Linux"
    if re.search(r"mac\s*os|macos|darwin", low):
        return "macOS"
    return text
