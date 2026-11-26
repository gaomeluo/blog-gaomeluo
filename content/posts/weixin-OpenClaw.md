---
title: "【教程】手把手教你怎么把个人微信接入OpenClaw"
slug: "weixin-OpenClaw"
date: "2026-05-27T23:42:00+08:00"
draft: false
categories: ["yuanma"]
views: 374
---
###前期准备：

对接前你需要已经安装好了OpenClaw，安装教程参考《**[手把手教你在云服务器上安装openclaw](https://blog.gaomeluo.com/archives/openclaw/ "手把手教你在云服务器上安装openclaw")**》



##01、检查你的微信版本

首先，微信需要升级到最新版。



目前只能是 iPhone，但安卓显然不会等太久。



升级路径：微信 → 我 → 设置 → 关于微信 → 检查新版本。



需要升级到最新版本。



升级完成后，杀掉微信进程，重新打开微信。



然后进入：我 → 设置 → 插件。



如果能看到「微信 ClawBot」，就说明你已经灰度到了。



![](https://img.inurl.link/i/cc2d933d-cac7-4096-aa78-219c5a8ef9ae)



点击详情，就可以看到接入方法了。



##02、安装微信 OpenClaw CLI

接入非常简单，在电脑上执行下面的命令：



    npx -y @tencent-weixin/openclaw-weixin-cli@latest install



![](https://img.inurl.link/i/d80befb9-a920-4370-9904-345e5fd9e37d)



这个命令会从 npm 下载腾讯官方的微信 OpenClaw CLI 工具，自动完成安装配置。



命令执行后，CLI 工具会自动完成以下事情：



1. 下载并安装微信 OpenClaw 适配器

2. 检查本地 OpenClaw 环境

3. 生成微信连接配置

4. 启动本地 Gateway 服务



稍等片刻，就会看到微信的扫码界面了。



![](https://img.inurl.link/i/bb9698de-444d-4245-aeb4-6f13eda6479a)



这个二维码是微信官方生成的临时连接凭证，有效期大概 5 分钟。如果超时了，会重新给你生成一个新的二维码。



拿起微信，扫码，就可以连接了。



![](https://img.inurl.link/i/abfddbf0-691f-426c-a201-0f3275ca8252)



扫码成功后，微信会提示已连接 OpenClaw。



整个流程非常顺畅，不需要配置飞书，不需要注册企业微信，就是个人微信直接接入。



这可是真正的国民级用户啊。



##03、测试消息收发

连接成功后，随便发个消息测试一下。



我发的第一条消息是：



> 你好呀。



如果能收到回复，就说明我们的微信已经成功接入了 OpenClaw。



![](https://img.inurl.link/i/44e292ec-92e1-485c-820c-2a8e905dcc0b)



收到回复了！OpenClaw 回复说我在，今天想让我帮你弄点啥？



这说明消息通道是完全通的：微信 → 腾讯服务器 → OpenClaw Gateway → 大模型 → OpenClaw Gateway → 腾讯服务器 → 微信。



我试了一下图片，暂时不确定支持不支持。



因为我不确定这个是龙虾回复我的，还是微信回复我的。等会我把 Gateway 的日志打开看一下。



![](https://img.inurl.link/i/6f429b40-2503-4f92-808f-03ae7a4f21ef)



目前微信侧收到的回复是：



看到了，这张图我大概看明白了： 你是在 VS Code 里改 sucai.md，右边预览区那边已经把我发到微信的内容渲染出来了。你这次想验证的点，应该是：



- OpenClaw 已经成功接入微信了

- 纯文本消息没问题

- Markdown 里的图片链接现在还没正常显示

- 好了。



从回复来看，OpenClaw 已经成功识别了我的消息内容，并且给出了准确的分析。这说明接入是完全成功的。



如果你需要集成其他的应用，可以参考下面的教程。

[【教程】手把手教你OpenClaw对接飞书教程](https://blog.gaomeluo.com/archives/openclaw-feishu/ "【教程】手把手教你OpenClaw对接飞书教程")



##更多教程

[腾讯轻量云服务器配置的OpenClaw如何接入微信？](https://blog.gaomeluo.com/archives/tx-OpenClaw-weixin/ "腾讯轻量云服务器配置的OpenClaw如何接入微信？")
