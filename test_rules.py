import unittest

from lint import checks


def load_tests(loader, tests, pattern):
    for name, module in checks().items():
        for text, expected in module.CASES:
            def verify(rule=module, source=text, lines=expected):
                findings = list(rule.check(source))
                assert [n for n, _ in findings] == lines, (source, findings, lines)
                assert all(message for _, message in findings)
            tests.addTest(unittest.FunctionTestCase(verify, description=name))
    return tests
