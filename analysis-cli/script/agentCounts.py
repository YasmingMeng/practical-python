'''
Description: 
Date: 2026-11-17 21:47:29
LastEditTime: 2026-11-27 19:43:49
'''
headers = ["agent", "tokens", "status"]

rows = [
    {"agent": "support", "tokens": "1200", "status": "success"},
    {"agent": "search", "tokens": "800", "status": ""},
    {"agent": "support", "tokens": "", "status": "failed"},
    {"agent": "summary", "tokens": "600", "status": "success"},
]

def count_agents(
    rows: list[dict[str, str | None]]
) -> dict[str, int]:

    counts: dict[str, int] = {}

    # TODO 1: 遍历 rows
    # TODO 2: 获取每行的 agent 字段
    # TODO 3: 如果 agent 不存在或为空，跳过
    # TODO 4: 如果 agent 已经存在于 counts，次数 +1
    #         否则初始化为 1
    for row in rows:
        agent_name:str|None = row.get("agent")
        if not agent_name:
            continue;
        counts[agent_name] = counts.get(agent_name, 0) + 1
    return counts
