from enum import StrEnum  #字符串枚举,约束和约定



class ConversationMode(StrEnum):
    """
    会话模式:4种
    """
    AI="AI"  #用户消息被AI智能体接收处理
    QUEUED="QUEUED"   #用户消息还没被人工客服接收处理
    HUMAN="HUMAN"     #客服已经接收了人工工单，然后用户在发送的消息。
    CLOSED="CLOSED"   #表示会话非活跃。 1. 只有活跃会话模式是AI模式 2.且满足条件 当前时间-会话的最后一次激活时间>30min


class MessageRole(StrEnum):
    """
    消息角色:3种
    """
    USER="USER"  #用户回复的消息
    AI="AI"   #AI回复的消息
    HUMAN="HUMAN"  #人工回复的消息


class TurnStatus(StrEnum):
    """
    轮次状态:5种
    """
    COLLECTING="COLLECTING" #初始态
    RUNNING="RUNNING"  #中间态
    SUPERSEDED="SUPERSEDED" #最终态(在推理期间,用户插话)
    COMPLETED = "COMPLETED" #最终态(在推理期间,用户未插话)
    FAILED="FAILED"  #最终态(AI-Service达到最大的重试次数)


class HandoffStatus(StrEnum):
    """
    工单状态
    """

    WAITING = "WAITING"
    ACTIVE = "ACTIVE"
    RESOLVE = "RESOLVE"