---
title: "【教程】手把手教你OpenClaw对接飞书教程"
slug: "openclaw-feishu"
date: "2026-05-26T23:05:00+08:00"
draft: false
categories: ["yuanma"]
views: 317
---
###前期准备：

对接前你需要已经安装好了OpenClaw，安装教程参考《**[手把手教你在云服务器上安装openclaw](https://blog.gaomeluo.com/archives/openclaw/ "手把手教你在云服务器上安装openclaw")**》



###对接步骤：



1、先在服务器安装feishu插件



```

https://github.com/m1heng/Clawdbot-feishu

```

（上面的这个网址你可能打不开，这里有办法：<[魔戒VPN——节点多、速度快、稳定，推荐！！！](https://inurl.top/archives/mojie/ "魔戒VPN——节点多、速度快、稳定，推荐！！！")>）



![](https://image.gaomeluo.com/blog/2026/05/1779807284.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807301.png)



```

[root@localhost ~]# openclaw plugins install @m1heng-clawd/feishu

```



![](https://image.gaomeluo.com/blog/2026/05/1779807348.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807360.png)



2、注册飞书

地址：



    https://open.feishu.cn/app?lang=zh-CN



![](https://image.gaomeluo.com/blog/2026/05/1779807408.png)



点击「创建企业自建应用」



![](https://image.gaomeluo.com/blog/2026/05/1779807423.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807433.png)



创建后会跳到应用配置页

左侧点「添加应用能力」→ 按能力添加 → 机器人 → 添加。



![](https://image.gaomeluo.com/blog/2026/05/1779807484.png)



添加机器人成功后，需要设置权限（示例权限如下）：



![](https://image.gaomeluo.com/blog/2026/05/1779807503.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807513.png)



选择批量导入权限



![](https://image.gaomeluo.com/blog/2026/05/1779807531.png)







    {

      "scopes": {

        "tenant": [

          "aily:file:read",

          "aily:file:write",

          "application:application.app_message_stats.overview:readonly",

          "application:application:self_manage",

          "application:bot.menu:write",

          "cardkit:card:write",

          "contact:contact.base:readonly",

          "contact:user.employee_id:readonly",

          "contact:user.base:readonly"，

          "corehr:file:download",

          "docs:document.content:read",

          "event:ip_list",

          "im:chat",

          "im:chat.access_event.bot_p2p_chat:read",

          "im:chat.members:bot_access",

          "im:message",

          "im:message.group_at_msg:readonly",

          "im:message.group_msg",

          "im:message.p2p_msg:readonly",

          "im:message:readonly",

          "im:message:send_as_bot",

          "im:resource",

          "sheets:spreadsheet",

          "wiki:wiki:readonly"

        ],

        "user": [

          "aily:file:read",

          "aily:file:write",

          "contact:contact.base:readonly",

          "im:chat.access_event.bot_p2p_chat:read"

        ]

      }

    }



![](https://image.gaomeluo.com/blog/2026/05/1779807561.png)



点击申请开通



![](https://image.gaomeluo.com/blog/2026/05/1779807581.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807591.png)



在「凭证与基础信息」中复制 App ID 和 App Secret。



![](https://image.gaomeluo.com/blog/2026/05/1779807613.png)



在OpenClaw 里写入飞书配置把飞书应用的appId、appSecret填进 OpenClaw 配置（你需要换成自己的）：



![](https://image.gaomeluo.com/blog/2026/05/1779807636.png)



linux服务器执行





    openclaw config set channels.feishu.appId "cli_你的AppID"

    openclaw config set channels.feishu.appSecret "你的AppSecret"

    openclaw config set channels.feishu.enabled true

    openclaw  config set channels.feishu.connectionMode "websocket"



![](https://image.gaomeluo.com/blog/2026/05/1779807675.png)



进入「事件与回调」：

订阅方式选择 长连接订阅方式（不可选 HTTP 回调）。

添加事件：至少包含 im.message.receive_v1（接收消息）。

保存设置。

注意：事件订阅和回调配置建议在openclaw部署完成后统一在飞书后台设置，避免向导卡住。



![](https://image.gaomeluo.com/blog/2026/05/1779807698.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807709.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807720.png)



输入：im.message.receive_v1



![](https://image.gaomeluo.com/blog/2026/05/1779807738.png)



创建完成后，发布应用



![](https://image.gaomeluo.com/blog/2026/05/1779807753.png)



![](https://image.gaomeluo.com/blog/2026/05/1779807763.png)



启动网关



    openclaw gateway start



测试是否有数据接收，使用以下命令：



    openclaw gateway --port 18789 --verbose



![](https://image.gaomeluo.com/blog/2026/05/1779807843.png)



移动端发消息，也可以收到了。



![](https://image.gaomeluo.com/blog/2026/05/1779807866.png)



至此，OpenClaw对接飞书教程已完毕。



需要其他教程的可以参考下面的教程：

**[腾讯轻量云服务器配置的OpenClaw如何接入微信？](https://blog.gaomeluo.com/archives/tx-OpenClaw-weixin/ "腾讯轻量云服务器配置的OpenClaw如何接入微信？")**
