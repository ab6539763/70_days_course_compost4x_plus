"""
文本格式化工具（Day 3）。

使用 f-string 统一宏远业务场景的输出格式。
"""


def format_welcome_line(label: str, value: str) -> str:
    """
    格式化欢迎卡一行内容。

    Args:
        label: 字段标签，如「姓名」
        value: 字段值

    Returns:
        str: 带前缀竖线的格式化行
    """
    return f"║  {label}：{value}"


def format_production_summary(
    workshop: str,
    today_count: int,
    yesterday_count: int,
    target_count: int,
    work_hours: int,
) -> str:
    """
    格式化产线产量摘要（一行）。

    Args:
        workshop: 车间名称
        today_count: 今日产量
        yesterday_count: 昨日产量
        target_count: 目标产量
        work_hours: 工作小时数（用于计算时产，整除）

    Returns:
        str: 摘要文本
    """
    delta = today_count - yesterday_count
    completion_rate = today_count / target_count * 100
    per_hour = today_count // work_hours
    remainder = today_count % work_hours

    return (
        f"【{workshop}】今日 {today_count} 件，昨日 {yesterday_count} 件，"
        f"增量 {delta}，目标完成率 {completion_rate:.1f}%，"
        f"时产约 {per_hour} 件/时（余 {remainder} 件待分摊）"
    )


def format_compare_result(today_count: int, yesterday_count: int, target_count: int) -> str:
    """
    格式化产量比较结果（为 Day 4 if 分支做铺垫）。

    今天只打印比较表达式结果（True/False），不写 if 分支。
    """
    gt_yesterday = today_count > yesterday_count
    gte_target = today_count >= target_count
    eq_yesterday = today_count == yesterday_count

    return (
        f"今日 > 昨日: {gt_yesterday}，"
        f"今日 >= 目标({target_count}): {gte_target}，"
        f"今日 == 昨日: {eq_yesterday}"
    )
