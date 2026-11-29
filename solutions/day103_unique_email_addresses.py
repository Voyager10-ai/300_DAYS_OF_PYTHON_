# Day 103: Unique Email Addresses (LeetCode 929)
#
# Problem:
#   Every valid email consists of a local name and a domain name, separated by '@'.
#   Besides lowercase letters, the email may contain one or more '.' or '+'.
#     - In local name, '.' characters are ignored (forwarded to the same address).
#     - In local name, everything after the first '+' is ignored.
#     - Rules do NOT apply to domain names (dots and pluses remain as-is in domain).
#
#   Given an array of strings emails, return the number of unique canonical email
#   addresses that actually receive mails.
#
# Mathematical / Algorithmic Insight:
#   For each email:
#     1. Split into local and domain at '@'.
#     2. Local transformation: local.split('+', 1)[0].replace('.', '')
#     3. Canonical form = f"{cleaned_local}@{domain}"
#     4. Store in hash set; cardinality of the set is the answer.
#   Time Complexity: O(N * L) where N = len(emails), L = max email length.
#   Space Complexity: O(N * L) to store canonical representations.

import time
import unittest
from typing import List, Dict, Set, Any, Tuple, Optional


# ─── 1. Validation & Core Canonical Email Normalizer (LeetCode 929) ──────────


def _validate_emails_input(emails: List[str]) -> None:
    """Validates that emails is a non-empty list of well-formed email strings."""
    if not isinstance(emails, list):
        raise TypeError(f"emails must be a list, got {type(emails).__name__}")
    if not emails:
        raise ValueError("emails list must not be empty")

    for idx, email in enumerate(emails):
        if not isinstance(email, str):
            raise TypeError(f"emails[{idx}] must be a string, got {type(email).__name__}")
        if "@" not in email:
            raise ValueError(f"emails[{idx}]='{email}' missing '@' separator")
        parts = email.split("@")
        if len(parts) != 2:
            raise ValueError(f"emails[{idx}]='{email}' contains multiple '@' characters")
        local, domain = parts
        if not local:
            raise ValueError(f"emails[{idx}]='{email}' has empty local part")
        if not domain:
            raise ValueError(f"emails[{idx}]='{email}' has empty domain part")


def normalize_email(email: str) -> str:
    """
    Transforms an email into its canonical format according to local name rules.

    Args:
        email: Raw email string with local and domain parts.

    Returns:
        Canonical email string in format 'cleaned_local@domain'.
    """
    local, domain = email.split("@", 1)
    # Ignore everything after the first '+' in local part
    if "+" in local:
        local = local.split("+", 1)[0]
    # Remove all '.' characters from local part
    local = local.replace(".", "")
    return f"{local}@{domain}"


def num_unique_emails(emails: List[str]) -> int:
    """
    Counts unique canonical email addresses from a list of raw email strings.

    Args:
        emails: List of raw email strings.

    Returns:
        Number of unique destinations.
    """
    _validate_emails_input(emails)
    unique_set: Set[str] = set()
    for email in emails:
        unique_set.add(normalize_email(email))
    return len(unique_set)


def unique_emails_with_metrics(emails: List[str]) -> Dict[str, Any]:
    """
    Computes unique email count alongside detailed filtering and duplication metrics.

    Returns:
        Dictionary with unique_count, total_emails, duplicate_aliases, and elapsed_us.
    """
    start_time = time.perf_counter()
    _validate_emails_input(emails)

    canonical_map: Dict[str, List[str]] = {}
    for email in emails:
        canon = normalize_email(email)
        canonical_map.setdefault(canon, []).append(email)

    elapsed_us = (time.perf_counter() - start_time) * 1_000_000
    total = len(emails)
    unique_cnt = len(canonical_map)

    return {
        "unique_count": unique_cnt,
        "total_emails": total,
        "duplicate_count": total - unique_cnt,
        "deduplication_ratio": round((total - unique_cnt) / total, 3) if total > 0 else 0.0,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 929: Unique Email Addresses."""

    def numUniqueEmails(self, emails: List[str]) -> int:
        return num_unique_emails(emails)
