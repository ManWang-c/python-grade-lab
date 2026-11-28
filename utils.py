"""成绩统计工具模块：负责计算平均分、及格率、等级与汇总。"""

PASS_LINE = 60


def average(values):
    """计算平均值，保留两位小数。"""
    if not values:
        return 0.0
    return round(sum(values) / len(values), 2)


def pass_rate(values, line=PASS_LINE):
    """计算及格率（百分比，保留一位小数）。"""
    if not values:
        return 0.0
    passed = len([v for v in values if v >= line])
    return round(passed / len(values) * 100, 1)


def grade_level(score):
    """按平均分划分等级。"""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "E"


def student_average(item):
    """单名学生的两科平均分。"""
    return round((item["python"] + item["math"]) / 2, 1)


def summarize(students):
    """把原始数据整理成可直接展示的表格行。"""
    rows = []
    for item in students:
        avg = student_average(item)
        rows.append([item["name"], item["python"], item["math"], avg, grade_level(avg)])
    return rows
