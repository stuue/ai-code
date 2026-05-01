
import re

class CodeQualityChecker:
    def __init__(self):
        self.bad_patterns = [
            r'\s{2,}',  # 检查代码是否有多余的空格
            r'print\(',  # 检查是否使用了 print，建议使用 logging
        ]

    def check_code_quality(self, code: str):
        issues = []
        for pattern in self.bad_patterns:
            if re.search(pattern, code):
                issues.append(f"Found issue with pattern: {pattern}")
        return issues
