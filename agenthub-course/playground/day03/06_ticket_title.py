"""作业 3：工单标题 f-string。"""


def main() -> None:
    """打印格式化工单标题。"""
    ticket_id = 7
    workshop = "第三生产车间"
    title = "设备例行保养"
    priority = "高"
    print(f"[HY-{ticket_id:04d}] {workshop} · {title}（优先级：{priority}）")


if __name__ == "__main__":
    main()
