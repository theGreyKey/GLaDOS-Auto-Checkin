# GLaDOS 自动签到

基于 GitHub Actions，每天 UTC 04:00（北京时间 12:00）自动签到，支持多账号。

## 使用

1. Fork 仓库，启用 Actions。
2. 在 Settings → Secrets and variables → Actions 添加 `COOKIES`。
3. 填入浏览器已登录状态下的完整 Cookie 请求头，可手动运行工作流验证。

```text
字段名=字段值; 其他字段名=其他字段值
```

示例：
```
gld:sess=xxxxxx; gld:sess.sig=yyyyyy
```

不限制 Cookie 字段名，也不要求固定的签名字段。官方更名后只需更新 `COOKIES` 中的键值对，无需修改程序。多账号用 `|||`、换行或 `&` 分隔，推荐 `|||`。


## 本地浏览器签到

```powershell
python checkin.py --browser
```

此命令用系统默认浏览器打开 GLaDOS 签到页，可沿用该浏览器在 `glados.cloud` 的登录状态。在页面上点击签到，按提示完成 Cloudflare 验证并查看结果。

## 可选功能

本地版本已停用 PushPlus 推送。

积分兑换：设置 `EXCHANGE_PLAN` 或 `GLADOS_EXCHANGE_PLAN` 为 `plan100` / `plan200` / `plan500`，分别消耗 100 / 200 / 500 积分兑换 10 / 30 / 100 天，默认关闭。

若签到返回“没有权限”，请重新登录并更新完整 Cookie。
