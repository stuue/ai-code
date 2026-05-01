
from code_quality_checker import CodeQualityChecker
from performance_checker import PerformanceChecker
from security_checker import SecurityChecker

class CodeReviewAgent:
    def __init__(self):
        self.quality_checker = CodeQualityChecker()
        self.performance_checker = PerformanceChecker()
        self.security_checker = SecurityChecker()

    def review_code(self, code_path: str):
        with open(code_path, 'r') as file:
            code = file.read()

        issues = []
        issues.extend(self.quality_checker.check_code_quality(code))
        issues.extend(self.performance_checker.check_performance(code))
        issues.extend(self.security_checker.check_security_vulnerabilities(code))

        return issues

if __name__ == "__main__":
    code_review_agent = CodeReviewAgent()
    issues = code_review_agent.review_code("sample_code.py")

    if issues:
        print("Issues found:")
        for issue in issues:
            print(f"- {issue}")
    else:
        print("No issues found.")
