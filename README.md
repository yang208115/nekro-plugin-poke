# nekro-plugin-poke  
「戳一戳」你的群友，让机器人替你完成“社恐式”打招呼。

---

## 功能  
- 在群聊里对指定用户发起「戳一戳」  
- 私聊自动拒绝，防止误操作  
- 统一返回“成功”或明确的失败原因，方便 Agent 调用链继续执行  

---

## 安装  
1. 进入 Nekro-Agent 插件目录  
   ```bash
   cd <nekro-agent>/plugins/packages
   ```
2. 克隆仓库  
   ```bash
   git clone https://github.com/yang208115/nekro-plugin-poke.git
   ```
3. 重启 Nekro-Agent，插件会自动加载  

---

## 配置  
无需配置，即装即用。  
**要求**：  
- Nekro-Agent ≥ 2.0.0 
- 协议端需支持 `group_poke`（推荐使用napcat）  

---

## 使用方法  
### 1. 在 Agent 任务流里调用  
```python
result = poke(user_id)  # user_id = QQ号
print(result)  # -> "成功"
```

### 2. 参数说明  
| 参数名   | 类型 | 必填 | 说明                 |
|----------|------|------|----------------------|
| user_id | str  | 是   | 目标 QQ 号           |

### 3. 返回说明  
- `"成功"` —— 戳一戳已送达  
- `RuntimeError("私聊频道不支持戳一戳功能")` —— 在私聊里调用  
- `RuntimeError("出现未知问题: xxx")` —— 协议端返回异常  

---

## 限制与提示  
1. 仅支持 **群聊**；私聊会主动抛错  
2. 需要机器人与目标用户在同一群，且机器人有发送群消息的权限  
3. 过于频繁可能被腾讯限制，建议加冷却或限速逻辑  

---

## 更新日志  
### v1.0.0  
- 初始版本，支持 OneBot v11 群戳一戳  

---

## 问题反馈  
[开 Issue](https://github.com/yang208115/nekro-plugin-poke/issues) 或加群 `636925153` 找作者 `运阳`  

---

## License  
GPL-3.0 © 2025 yang208115