---
title: "腾讯轻量云服务器配置的OpenClaw如何接入微信？"
slug: "tx-OpenClaw-weixin"
date: "2026-05-27T09:54:34+08:00"
draft: false
categories: ["yuanma"]
views: 284
---
书接上文，上一篇教程讲到《**[腾讯轻量云服务器一键配置OpenClaw](https://blog.gaomeluo.com/archives/tengxunqingliang-OpenClaw/ "腾讯轻量云服务器一键配置OpenClaw")**》



接下来给大家讲如何在OpenClaw中如何接入微信？





 ##在OpenClaw配置面板中的通道卡片，选择微信后，点击前往授权：



1.在应用程序渠道设置中，选择微信。



![](https://image.gaomeluo.com/blog/2026/05/1779809824.png)



2.点击“授权接入”进行下一步



![](https://image.gaomeluo.com/blog/2026/05/1779809835.png)



3.请稍等片刻，直到出现二维码。



![](https://image.gaomeluo.com/blog/2026/05/1779809850.png)



接下来我们需要通过微信扫码来完成接入。

在手机中打开微信App，用微信扫一扫直接扫描前面的二维码：



![](https://image.gaomeluo.com/blog/2026/05/1779809865.png)



扫码完成后，添加，将直接进入到微信ClawBot的对话页，此时已经可以直接跟它对话了：



![](https://image.gaomeluo.com/blog/2026/05/1779809879.png)



##支持的消息类型



微信ClawBot支持的消息类型	是否支持？



![](https://image.gaomeluo.com/blog/2026/05/1779809944.png)



> 提示： 上述表格仅代表微信ClawBot能接收/回复的消息类型，实际能否完成处理图片、文件等任务，还需要接入的模型具备相应的处理能力。



⚠️ 注意：WeChat扫码后若出现此图，该原因可能很可能是海外WeChat所使用的地域问题

目前香港地域已支持，其他地域需要看微信官方的适配情况



![](https://image.gaomeluo.com/blog/2026/05/1779809979.png)



##更多教程

[【教程】手把手教你OpenClaw对接飞书教程](https://blog.gaomeluo.com/archives/openclaw-feishu/ "【教程】手把手教你OpenClaw对接飞书教程")
