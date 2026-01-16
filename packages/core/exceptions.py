"""异常体系"""

class LLMBaseException(Exception):
    """基础异常类"""
    pass

class LLMException(LLMBaseException):
    """LLM相关异常"""
    pass

class AgentException(LLMBaseException):
    """Agent相关异常"""
    pass

class ConfigException(LLMBaseException):
    """配置相关异常"""
    pass

class ToolException(LLMBaseException):
    """工具相关异常"""
    pass