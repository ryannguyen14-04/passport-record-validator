import unittest
import passport


class TestLab(unittest.TestCase):
    def test_fictional_records(self):
        with open('fictional.txt') as sample:
            self.assertEqual([bool(passport.issues(row)) for row in sample], [False, True, True])
        self.assertTrue(passport.issues(''))
