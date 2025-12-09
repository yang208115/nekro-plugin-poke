from nonebot import get_bot

from nekro_agent.services.plugin.base import NekroPlugin, SandboxMethodType
from nekro_agent.api.schemas import AgentCtx
from nekro_agent.core import logger


# 插件实例
plugin = NekroPlugin(
    name="戳一戳插件",
    module_name="nekro_plugin_poke",
    description="提供戳一戳功能",
    version="1.0.0",
    author="yang208115",
    url="https://github.com/yang208115/nekro-plugin-poke",
    support_adapter=["onebot_v11"],
)

@plugin.mount_sandbox_method(
    SandboxMethodType.TOOL,
    name="戳一戳",
    description="戳一戳你想戳的人",
)
async def poke(
    _ctx: AgentCtx,
    user_id: str,
) -> str:
    """戳一戳
    戳一戳你想戳的人,成功了会返回"成功",失败会返回“失败”，或失败原因
    
    Args:
        user_id: 用户ID

    Returns:
        str: 是否成功

    Raises:
        RuntimeError: 失败原因

    Example:
        poke("3305587173")
    """
    if _ctx.channel_type == "private":
        await friend_poke(user_id)
        return "成功"
    elif _ctx.channel_type == "group":
        await group_poke(user_id, _ctx.channel_id)
        return "成功"
    else:
        raise RuntimeError("未知频道类型")


@plugin.mount_cleanup_method()
async def clean_up():
    """清理插件资源"""
    logger.info("poke Plugin Resources Cleaned Up")

async def group_poke(user_id: str, chat_key: str) -> str:
    bot = get_bot()
    chat = chat_key.split("_")[1]
    try:
        await bot.call_api("group_poke",group_id=chat,user_id=user_id)
    except Exception as e:
        raise RuntimeError(f"出现未知问题: {e}")   
    return "成功"

async def friend_poke(user_id: str) -> str:
    bot = get_bot()
    try:
        await bot.call_api("friend_poke",user_id=user_id)
    except Exception as e:
        raise RuntimeError(f"出现未知问题: {e}")   
    return "成功"
