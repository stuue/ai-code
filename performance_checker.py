
class PerformanceChecker:
    def check_performance(self, code: str):
        issues = []
        if 'for i in range(len(list))' in code:
            issues.append("Potential performance issue: consider using 'for item in list' instead.")
        return issues
