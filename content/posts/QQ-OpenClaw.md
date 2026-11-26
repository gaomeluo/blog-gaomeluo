---
title: "【教程】手把手教你怎么把QQ接入OpenClaw"
slug: "QQ-OpenClaw"
date: "2026-06-08T23:02:00+08:00"
draft: false
categories: ["yuanma"]
views: 321
---
![](https://img.inurl.link/i/4baa6a00-515a-4ef5-9af6-28bc8abe7374)

##一、前期准备：

1、对接前你需要已经安装好了OpenClaw，安装教程参考《[手把手教你在云服务器上安装openclaw](https://blog.gaomeluo.com/archives/openclaw/ "手把手教你在云服务器上安装openclaw")》



2、拥有一个完成实名认证的腾讯QQ账号。



***提示**：云上OpenClaw接入QQ场景推荐使用国内的云服务器和模型服务。*



##二、注册QQ开放平台并创建机器人



OpenClaw本身不直接连接QQ，需要通过“QQ机器人”作为中间桥梁。操作步骤：



1、打开QQ开放平台（q.qq.com）。



![](https://img.inurl.link/i/201d9334-477f-4aa0-afd2-7ba92b5d0b7e)



2、使用QQ扫码登录并完成开发者注册。

3、进入【机器人管理】页面，点击【创建机器人】。



![](https://img.inurl.link/i/7c8ad34a-f603-4f1c-ae81-862f23f2f771)



4、创建完成后重点记录两个参数：

AppID

AppSecret



![](https://img.inurl.link/i/d3839d95-4585-4aa9-9e2c-863d1054973b)



5、这两个参数非常关键，相当于“账号密码”，后面必须用到。



*注意：AppSecret只显示一次，一定要保存好。

*

##三、OpenClaw接入QQ

以我的教程来讲，针对不同的环境有2种方案接入方案。

###1、原生接入

到终端中依次执行下面的命令：

（如果你是自己在云服务器上搭建的OpenClaw，参考教程：**[【教程】手把手教你在云服务器上安装openclaw](https://blog.gaomeluo.com/archives/openclaw/ "【教程】手把手教你在云服务器上安装openclaw")**）

![](https://img.inurl.link/i/3be81aed-32cf-470a-bae8-5b7a9253b582)



![](https://img.inurl.link/i/881158c6-e770-4428-b80a-314550d1758e)



接入成功后，你可以在 OpenClaw 的网页控制台的「频道」（Channels）板块看到已经接入了 QQ 机器人渠道：



![](https://img.inurl.link/i/f5759e1d-0d4b-4484-9197-c5750a0ca261)



###2、云服务器平台一键接入

很多服务器厂商针对OpenClaw推出了专用“**应用镜像**”，可以一键接入。



比如阿里云和腾讯云的轻量应用服务器就有一键接入。复制上面申请QQ机器人的AppID和AppSecret，添入即可。



####阿里云的位置大概如下：

![](https://img.inurl.link/i/9cd7cacd-3813-4aa4-9224-bb3c6aeeb04b)



参考教程：[阿里云轻量云服务器一键配置OpenClaw](https://blog.gaomeluo.com/archives/aliyunqingliang-OpenClaw/ "阿里云轻量云服务器一键配置OpenClaw")



####腾讯云的位置大概如下：

![](https://img.inurl.link/i/1cdef80e-4385-4688-baf9-d7f1546d4339)



参考教程：[腾讯轻量云服务器一键配置OpenClaw](https://blog.gaomeluo.com/archives/tengxunqingliang-OpenClaw/ "腾讯轻量云服务器一键配置OpenClaw")



模型配置和通道配置都完成之后就初步完成了OpenClaw配置，在手机QQ和电脑版上均可以开始与已接入OpenClaw的QQ机器人进行聊天。



##四、在QQ中与QQ机器人互动



配置QQ机器人的App ID和App Secret之后，您可以在QQ软件中尝试和已经打通OpenClaw的QQ机器人进行单独聊天。如果QQ机器人能够以AI的方式对话，则说明您已经成功完成OpenClaw应用接入QQ机器人。



![](https://img.inurl.link/i/1f798a66-9883-4542-bbf9-a54c63316886)



接下来你就可以开始进一步探索OpenClaw接入QQ机器人之后的更多使用场景。
