import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day103_unique_email_addresses import (
    Solution,
    normalize_email,
    normalize_email_stream,
    num_unique_emails,
    group_emails_by_canonical,
    unique_emails_with_metrics,
)


class TestDay103UniqueEmailAddresses(unittest.TestCase):
    """Unit tests for Day 103: Unique Email Addresses."""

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

    def test_normalization_equivalence(self):
        self.assertEqual(
            normalize_email("f.i.r.s.t+tag@mail.com"),
            normalize_email_stream("f.i.r.s.t+tag@mail.com"),
        )
        self.assertEqual(normalize_email("f.i.r.s.t+tag@mail.com"), "first@mail.com")

    def test_domain_preservation(self):
        self.assertEqual(normalize_email("test@a.b.c.org"), "test@a.b.c.org")

    def test_clusters(self):
        emails = ["x.y@domain.com", "xy@domain.com"]
        clusters = group_emails_by_canonical(emails)
        self.assertEqual(len(clusters), 1)

    def test_metrics(self):
        m = unique_emails_with_metrics(["a@b.com", "a+tag@b.com"])
        self.assertEqual(m["unique_count"], 1)
        self.assertEqual(m["total_emails"], 2)


if __name__ == "__main__":
    unittest.main()
