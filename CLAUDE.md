# ticket-helper 项目规则

## 目标

本项目是本地 12306 余票辅助 CLI，只做公开余票查询、偏好筛选和本地提醒。

明确不做：登录、保存账号密码、自动下单、自动支付、绕验证码、高频刷接口、调用第三方旅行平台私有接口。

## 目录结构

- `ticket_helper/`：CLI 和业务代码
- `tests/`：自动化测试
- `CLAUDE.md`：项目规则

## 实现约束

- 默认使用 Python 标准库，避免不必要依赖。
- 查询频率必须低频，`watch` 默认间隔不少于 300 秒。
- 代码变更遵循 TDD：先写失败测试，再实现。
- 用户偏好规则优先于技术便利：只展示用户愿意考虑的车次和席别。

## 默认购票偏好

- 日期、出发站、目的站必须由命令行显式传入，不在代码和文档中保留个人路线默认值。
- 高铁/动车/城际：只考虑二等座，默认不提醒商务座、一等座。
- 白天普速：接受硬座、硬卧，不接受无座。
- 夜间普速：只接受硬卧。
- 排除凌晨出发，允许凌晨到达，默认凌晨为 00:00-06:59。

## 验证命令

```bash
python3 -m unittest discover -s tests
python3 -m ticket_helper --help
python3 -m ticket_helper search --offline-sample
python3 -m ticket_helper search --date 2026-01-01 --from 北京南 --to 上海虹桥
```
