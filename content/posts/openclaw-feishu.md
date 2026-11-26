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



![](https://img.inurl.link/i/25ae862e-0700-4148-ac3c-676114b1569d)



![](https://img.inurl.link/i/ae5c5c06-b611-4a65-974d-037c2b6142de)



```

[root@localhost ~]# openclaw plugins install @m1heng-clawd/feishu

```



![](https://img.inurl.link/i/0e9e86d2-cf00-4696-b532-521ebb502ad9)



![](https://img.inurl.link/i/c3c9491b-e3f3-470b-ac77-b575f08dbedd)



2、注册飞书

地址：



    https://open.feishu.cn/app?lang=zh-CN



![](https://img.inurl.link/i/017bcdbf-b537-4250-8e0c-c1bead82ecf9)



点击「创建企业自建应用」



![](https://img.inurl.link/i/f8fb1933-73c9-4422-bdac-3c4aee7fcd7e)



![](https://img.inurl.link/i/954c4220-aa60-4760-b45f-94e4a4a9918b)



创建后会跳到应用配置页

左侧点「添加应用能力」→ 按能力添加 → 机器人 → 添加。



![](https://img.inurl.link/i/aca7273e-7bde-4413-b331-6c4536a0226b)



添加机器人成功后，需要设置权限（示例权限如下）：



![](https://img.inurl.link/i/7934f857-2b0b-448d-9287-8fab8bcd2a0f)



![](https://img.inurl.link/i/503e1330-be8f-4661-9bf4-5cc931ac6a43)



选择批量导入权限



![](https://img.inurl.link/i/944b2aee-6185-4fb8-8df2-e9ae1d4ba6c5)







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



![](https://img.inurl.link/i/34e3e3c8-cdc4-4316-bdab-f33778323ca4)



点击申请开通



![](https://img.inurl.link/i/7bec7003-ee15-4401-ad57-e809d463d06c)



![](https://img.inurl.link/i/bc4ec4e9-cbce-4d35-b3a6-138834bb860e)



在「凭证与基础信息」中复制 App ID 和 App Secret。



![](https://img.inurl.link/i/e8c11aae-c950-4a97-8b17-f7fd367ef69c)



在OpenClaw 里写入飞书配置把飞书应用的appId、appSecret填进 OpenClaw 配置（你需要换成自己的）：



![](https://img.inurl.link/i/fb9295ca-51f2-4d87-837e-dd8cd770cb9a)



linux服务器执行





    openclaw config set channels.feishu.appId "cli_你的AppID"

    openclaw config set channels.feishu.appSecret "你的AppSecret"

    openclaw config set channels.feishu.enabled true

    openclaw  config set channels.feishu.connectionMode "websocket"



![](https://img.inurl.link/i/956c904b-3d93-4615-a368-b26ddbbc5034)



进入「事件与回调」：

订阅方式选择 长连接订阅方式（不可选 HTTP 回调）。

添加事件：至少包含 im.message.receive_v1（接收消息）。

保存设置。

注意：事件订阅和回调配置建议在openclaw部署完成后统一在飞书后台设置，避免向导卡住。



![](https://img.inurl.link/i/3e07cbf2-57c1-4ce8-9767-2fa0c7d081c0)



![](https://img.inurl.link/i/74e5c985-98b3-4f6e-a4f4-288ea2f83038)



![](https://img.inurl.link/i/ce8939f8-6f89-445f-9871-054498ae2b03)



输入：im.message.receive_v1



![](https://img.inurl.link/i/f20c7bb3-fe3d-422c-92a0-ceeac82b88af)



创建完成后，发布应用



![](https://img.inurl.link/i/0824051a-f247-453e-b32d-afb9abf3bbf5)



![](https://img.inurl.link/i/38f4d55c-0766-4cf9-9a37-53d30b6a4741)



启动网关



    openclaw gateway start



测试是否有数据接收，使用以下命令：



    openclaw gateway --port 18789 --verbose



![](https://img.inurl.link/i/064b3653-32f7-48f8-90f6-667dbed5bb6a)



移动端发消息，也可以收到了。



![](https://img.inurl.link/i/5917b2f4-c952-4d5c-af13-1f0034272c84)



至此，OpenClaw对接飞书教程已完毕。



需要其他教程的可以参考下面的教程：

**[腾讯轻量云服务器配置的OpenClaw如何接入微信？](https://blog.gaomeluo.com/archives/tx-OpenClaw-weixin/ "腾讯轻量云服务器配置的OpenClaw如何接入微信？")**
