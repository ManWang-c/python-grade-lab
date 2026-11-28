"""学生成绩统计小工具：读取内置样例数据，输出成绩表和统计结果。"""

from tabulate import tabulate

import utils

# 样例数据：姓名、Python 成绩、数学成绩
STUDENTS = [
    {"name": "张伟", "python": 92, "math": 88},
    {"name": "李娜", "python": 76, "math": 81},
    {"name": "王强", "python": 58, "math": 64},
    {"name": "赵敏", "python": 85, "math": 90},
    {"name": "陈杰", "python": 45, "math": 55},
]


def main():
    rows = utils.summarize(STUDENTS)
    avgs = [utils.student_average(s) for s in STUDENTS]

    print("===== 学生成绩统计表 =====")
    print(tabulate(rows, headers=["姓名", "Python", "数学", "平均分", "等级"], tablefmt="grid"))

    print("\n===== 统计结果 =====")
    print("班级平均分：{}".format(utils.average(avgs)))
    print("最高平均分：{}".format(max(avgs)))
    print("最低平均分：{}".format(min(avgs)))
    print("及格率：{}%".format(utils.pass_rate(avgs)))


if __name__ == "__main__":
    main()
