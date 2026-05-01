
class SecurityChecker:
    def check_security_vulnerabilities(self, code: str):
        issues = []
        if 'eval(' in code:
            issues.append("Security issue: avoid using eval() due to potential code injection risks.")
        return issues
