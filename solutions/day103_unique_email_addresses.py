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



# ─── 2. Single-Pass Stream Parser & Alias Cluster Grouper ─────────────────────


def normalize_email_stream(email: str) -> str:
    """
    Parses and canonicalizes an email in a single linear character scan without
    temporary substring allocations.

    Time Complexity: O(L) where L is length of email string.
    Space Complexity: O(L) for output buffer.
    """
    cleaned_local: List[str] = []
    i = 0
    n = len(email)
    ignoring = False

    # Process local name
    while i < n and email[i] != "@":
        ch = email[i]
        if ch == "+":
            ignoring = True
        elif not ignoring and ch != ".":
            cleaned_local.append(ch)
        i += 1

    # Append @ and domain name verbatim
    cleaned_local.append(email[i:])
    return "".join(cleaned_local)


def group_emails_by_canonical(emails: List[str]) -> Dict[str, List[str]]:
    """
    Groups raw email aliases by their canonical recipient address.

    Args:
        emails: List of raw email strings.

    Returns:
        Dictionary mapping canonical email -> list of raw source aliases.
    """
    _validate_emails_input(emails)
    clusters: Dict[str, List[str]] = {}
    for email in emails:
        canon = normalize_email_stream(email)
        clusters.setdefault(canon, []).append(email)
    return clusters


def get_duplicate_alias_stats(emails: List[str]) -> Dict[str, Any]:
    """
    Analyzes clustering behavior and alias frequencies across emails.

    Returns:
        Summary metrics including clusters with duplicates and largest cluster.
    """
    clusters = group_emails_by_canonical(emails)
    clustered_counts = {canon: len(aliases) for canon, aliases in clusters.items()}
    max_cluster_canon = max(clustered_counts, key=lambda k: clustered_counts[k]) if clustered_counts else ""
    max_cluster_size = clustered_counts.get(max_cluster_canon, 0)

    duplicated_clusters = {canon: aliases for canon, aliases in clusters.items() if len(aliases) > 1}

    return {
        "unique_destinations": len(clusters),
        "total_source_emails": len(emails),
        "duplicated_clusters_count": len(duplicated_clusters),
        "largest_cluster_canonical": max_cluster_canon,
        "largest_cluster_size": max_cluster_size,
    }



# ─── 3. ASCII Email Cluster Visualizer & Benchmark Suite ─────────────────────


def visualize_email_clusters(emails: List[str]) -> str:
    """
    Renders an ASCII tree showing canonical email addresses and their mapped raw aliases.

    Args:
        emails: List of raw email strings.

    Returns:
        Formatted multi-line ASCII diagram.
    """
    _validate_emails_input(emails)
    clusters = group_emails_by_canonical(emails)

    lines: List[str] = []
    lines.append("=" * 76)
    lines.append("EMAIL CANONICALIZATION & ALIAS CLUSTERS")
    lines.append(f"Total Emails: {len(emails)} | Unique Receiving Inboxes: {len(clusters)}")
    lines.append("=" * 76)

    for idx, (canon, aliases) in enumerate(clusters.items(), 1):
        lines.append(f"[{idx}] Canonical Inbox: 📥 {canon}")
        lines.append(f"    Aliases ({len(aliases)}):")
        for alias in aliases:
            is_identical = (alias == canon)
            tag = "  ✔ Exact match" if is_identical else "  ↳ Filtered alias"
            lines.append(f"       • {alias:<36} {tag}")
        lines.append("-" * 76)

    lines.append(f"RESULT: {len(clusters)} distinct email address(es) will actually receive mail.")
    lines.append("=" * 76)
    return "\n".join(lines)


def benchmark_email_normalizers(
    sizes: Optional[List[int]] = None,
    iterations: int = 100,
) -> List[Dict[str, Any]]:
    """
    Benchmarks standard string-split normalizer vs single-pass stream normalizer.

    Args:
        sizes: Email list sizes to benchmark.
        iterations: Number of test executions per size.

    Returns:
        List of benchmark metric dictionaries.
    """
    import random

    if sizes is None:
        sizes = [100, 1_000, 10_000, 50_000]

    domains = ["leetcode.com", "google.com", "python.org", "deepmind.com"]
    first_names = ["alice", "bob", "charlie", "david", "emma", "frank", "grace"]

    results: List[Dict[str, Any]] = []

    for n in sizes:
        test_emails = []
        for _ in range(n):
            name = random.choice(first_names)
            # Add dots and pluses randomly
            dotted = ".".join(name[i:i+2] for i in range(0, len(name), 2))
            tag = f"+tag{random.randint(1, 99)}" if random.random() < 0.6 else ""
            domain = random.choice(domains)
            test_emails.append(f"{dotted}{tag}@{domain}")

        # 1. Standard Split & Replace
        t0 = time.perf_counter()
        for _ in range(iterations):
            for e in test_emails:
                normalize_email(e)
        split_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 2. Single-pass Stream Parser
        t0 = time.perf_counter()
        for _ in range(iterations):
            for e in test_emails:
                normalize_email_stream(e)
        stream_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        results.append({
            "num_emails": n,
            "split_us": round(split_us, 2),
            "stream_us": round(stream_us, 2),
            "speedup_stream_vs_split": round(split_us / max(stream_us, 1e-6), 2),
            "emails_per_ms": round(n / max(stream_us / 1000, 1e-6)),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 14 + "+" + "-" * 18 + "+" + "-" * 18 + "+" + "-" * 14 + "+" + "-" * 16 + "+")
    lines.append(f"| {'Emails (n)':^12} | {'Split/Replace(µs)':^16} | {'Stream Parser(µs)':^16} | {'Speedup':^12} | {'Emails / ms':^14} |")
    lines.append("+" + "-" * 14 + "+" + "-" * 18 + "+" + "-" * 18 + "+" + "-" * 14 + "+" + "-" * 16 + "+")

    for r in results:
        lines.append(
            f"| {r['num_emails']:>12,d} | {r['split_us']:>16.2f} | "
            f"{r['stream_us']:>16.2f} | {r['speedup_stream_vs_split']:>11.2f}x | {r['emails_per_ms']:>14,d} |"
        )
    lines.append("+" + "-" * 14 + "+" + "-" * 18 + "+" + "-" * 18 + "+" + "-" * 14 + "+" + "-" * 16 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestUniqueEmailAddresses(unittest.TestCase):
    """Comprehensive test suite for Unique Email Addresses."""

    def test_leetcode_examples(self):
        sol = Solution()
        ex1 = [
            "test.email+alex@leetcode.com",
            "test.e.mail+bob.cathy@leetcode.com",
            "testemail+david@lee.tcode.com",
        ]
        self.assertEqual(sol.numUniqueEmails(ex1), 2)

        ex2 = ["a@leetcode.com", "b@leetcode.com", "c@leetcode.com"]
        self.assertEqual(sol.numUniqueEmails(ex2), 3)

    def test_stream_parser_equivalence(self):
        test_emails = [
            "a.b.c+xyz@domain.com",
            "first.last+promo+discount@sub.domain.org",
            "simple@leetcode.com",
            "d.o.t.s@complex.domain.co.uk",
            "+tag_only@site.com",
        ]
        for email in test_emails:
            std_canon = normalize_email(email)
            stream_canon = normalize_email_stream(email)
            self.assertEqual(
                std_canon, stream_canon,
                f"Mismatch for email '{email}': std='{std_canon}', stream='{stream_canon}'"
            )

    def test_domain_dots_preserved(self):
        email = "user@mail.google.co.uk"
        self.assertEqual(normalize_email(email), "user@mail.google.co.uk")
        self.assertEqual(normalize_email_stream(email), "user@mail.google.co.uk")

    def test_multiple_pluses_and_dots(self):
        email = "a.l.i.c.e+tag1+tag2+tag3@example.com"
        self.assertEqual(normalize_email(email), "alice@example.com")
        self.assertEqual(normalize_email_stream(email), "alice@example.com")

    def test_cluster_grouping(self):
        emails = [
            "test.email+alex@leetcode.com",
            "testemail@leetcode.com",
            "other@leetcode.com",
        ]
        clusters = group_emails_by_canonical(emails)
        self.assertEqual(len(clusters), 2)
        self.assertEqual(len(clusters["testemail@leetcode.com"]), 2)
        self.assertEqual(len(clusters["other@leetcode.com"]), 1)

    def test_metrics_collection(self):
        emails = ["a.b@domain.com", "ab@domain.com", "c@domain.com"]
        metrics = unique_emails_with_metrics(emails)
        self.assertEqual(metrics["unique_count"], 2)
        self.assertEqual(metrics["total_emails"], 3)
        self.assertEqual(metrics["duplicate_count"], 1)
        self.assertIn("elapsed_us", metrics)

    def test_validation_errors(self):
        with self.assertRaises(TypeError):
            num_unique_emails("not a list")  # type: ignore
        with self.assertRaises(ValueError):
            num_unique_emails([])
        with self.assertRaises(TypeError):
            num_unique_emails(["valid@email.com", 123])  # type: ignore
        with self.assertRaises(ValueError):
            num_unique_emails(["missing_at_symbol.com"])
        with self.assertRaises(ValueError):
            num_unique_emails(["double@@domain.com"])
        with self.assertRaises(ValueError):
            num_unique_emails(["@domain.com"])
        with self.assertRaises(ValueError):
            num_unique_emails(["user@"])

    def test_visualizer_and_benchmark(self):
        emails = ["a.b@domain.com", "ab@domain.com"]
        vis = visualize_email_clusters(emails)
        self.assertIn("EMAIL CANONICALIZATION & ALIAS CLUSTERS", vis)
        self.assertIn("ab@domain.com", vis)

        bench = benchmark_email_normalizers([50], iterations=5)
        tbl = format_benchmark_table(bench)
        self.assertIn("Emails (n)", tbl)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 103."""
    emails = [
        "test.email+alex@leetcode.com",
        "test.e.mail+bob.cathy@leetcode.com",
        "testemail+david@lee.tcode.com",
        "alex.user+work@google.com",
        "alexuser@google.com",
    ]

    print("\n" + "=" * 76)
    print("DAY 103: UNIQUE EMAIL ADDRESSES (LEETCODE 929)")
    print("=" * 76)

    print("\n[1] Email Canonicalization & Cluster Mapping:")
    print(visualize_email_clusters(emails))

    print("\n[2] Cluster & Duplication Metrics:")
    stats = get_duplicate_alias_stats(emails)
    for key, val in stats.items():
        print(f"    {key:<30}: {val}")

    print("\n[3] Execution Performance Benchmark:")
    bench_results = benchmark_email_normalizers([100, 1_000, 10_000, 50_000], iterations=50)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
