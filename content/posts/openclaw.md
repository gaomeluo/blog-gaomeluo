---
title: "【教程】手把手教你在云服务器上安装openclaw"
slug: "openclaw"
date: "2026-05-26T22:37:00+08:00"
draft: false
categories: ["yuanma"]
views: 296
---
执行一键安装脚本，安装openclaw，只要是按照下面的步骤，一步一步操作，就能安装下来。



如果你嫌麻烦，可以参考下面的两篇文章，购买相应的平台的服务器，可以一键安装openclaw。



####参考教程：

【[阿里云轻量云服务器一键配置OpenClaw](https://blog.gaomeluo.com/archives/aliyunqingliang-OpenClaw/ "阿里云轻量云服务器一键配置OpenClaw")】

【[腾讯轻量云服务器一键配置OpenClaw](https://blog.gaomeluo.com/archives/tengxunqingliang-OpenClaw/ "腾讯轻量云服务器一键配置OpenClaw")】



####对比优劣势：

普通云服务器弹性强，后期好增减配置，这两个轻量应用服务器的配置是固定的，不能增减配置。所以，好赖得根据的实际情况来。条件允许的话，还是上普通的弹性云服务器。



###建站所需材料、工具：

####1、域名

域名可以在阿里云、腾讯云、华为云等平台上都可以注册的。尽量选择.com、.cn、.net等后缀域名，因为好备案，一些奇怪后缀的域名有可能是无法备案的。考虑到这些后缀域名资源快要枯竭了，想注册一个好域名基本上不太可能了，可以选择可以备案的稀有后缀域名注册，尽量短一些。



####2、服务器

推荐使用云服务器。目前国内使用最多的云服务器厂商就是以下2家了，安全、稳定。

#####①. 阿里云服务器：[传送门](https://iil.ink/aliecs "传送门")

#####②. 腾讯云服务器：[传送门](https://iil.ink/tengxundaijinquan "传送门")



###云服务器上安装openclaw步骤：



注意：官方脚本不支持centos7,下来我们使用oracle linux8。



![](https://img.inurl.link/i/83b29444-e233-40cd-9441-5338383cbba3)



1、执行一键脚本

```

[root@localhost ~]# curl -fsSL https://openclaw.ai/install.sh | bash

```



![](https://img.inurl.link/i/f178e590-615d-4810-a9cd-197c6f87b3e8)



2、等待安装完成，需要15-30分钟。原因是之前未安装node.js和git。



![](https://img.inurl.link/i/e20d78bb-b287-48f0-b8d0-7623eb8e0089)



![](https://img.inurl.link/i/73c73532-d2df-488f-8bf6-0e3b2cdfe81c)



3、点击yes,引导模式选择QuickStart(快速启动)



![](https://img.inurl.link/i/f25538cf-0cc3-4fdb-8230-e1c4a61204fb)



4、模型选择千问,会经过Qwen Auth授权，需要打开这一行网址到浏览器，登录Qwen授权。



![](https://img.inurl.link/i/3a062c0b-6d89-4b81-b4c3-fe551fdeffa4)



![](https://img.inurl.link/i/d4ddb926-eec1-403a-91c2-3ab78c53bc55)



![](https://img.inurl.link/i/6b991508-7086-4fe9-97f1-10efe88823f9)



5、登录成功后，选择默认第一个。



![](https://img.inurl.link/i/e2be9c2d-2787-427b-9378-6ac3d9a4e893)



6、接下来，选择即时通讯工具,下一步是channel选择，我选择跳过,后面可以添加



![](https://img.inurl.link/i/33510dba-9cda-4e5d-96d4-beae7905afa7)



![](https://img.inurl.link/i/0f410c75-26f8-49ab-9bd6-422da231515b)



![](https://img.inurl.link/i/1953cedd-59be-450f-94b5-ad9f5755778d)



7、全部选择no（用空格键选择）



![](https://img.inurl.link/i/4ea67ce2-e79f-45a6-b7a8-babac45423d6)



8、接下来，设置会话的保持方式。hooks都选上



![](https://img.inurl.link/i/b9dfb1bc-054b-4b08-a002-1b5782423e9d)



![](https://img.inurl.link/i/fd9b4759-ebc6-4189-bc83-f4212da7efa6)



9、网关我装过，这里选择重装



![](https://img.inurl.link/i/aed5dc1c-4a3b-4dbc-9c51-7efe67267494)



10、可以打开网址：地址一般是Control UI中的内容：



![](https://img.inurl.link/i/152b27f0-b581-4d7d-bff6-34ced470da07)



复制到网页中打开：```

http://127.0.0.1:18789/#token=你的访问令牌```



![](https://img.inurl.link/i/d240abfa-f629-465e-b76d-120cd52d2695)



11、可以在TUI中进行问答



![](https://img.inurl.link/i/e479002b-e328-4c4c-bc33-7e783d403cd4)



12、同样的页面也显示问答的内容



![](https://img.inurl.link/i/ff255cb8-69bb-43d7-9aa5-397dd4ec999f)



![](https://img.inurl.link/i/4ebe6129-593a-4c13-8abe-b88263a03bec)



至此，openclaw在服务器上安装完毕！



除此之外，OpenClaw还有好几种安装方式，参考：【[OpenClaw 怎么装？这几种方式，总有一款适合你](https://blog.gaomeluo.com/archives/OpenClaw-anzhuang/ "OpenClaw 怎么装？这几种方式，总有一款适合你")】



安装之后，还有一些其他玩法，

####参考：

[【教程】手把手教你OpenClaw对接飞书教程](https://blog.gaomeluo.com/archives/openclaw-feishu/ "【教程】手把手教你OpenClaw对接飞书教程")

[腾讯轻量云服务器配置的OpenClaw如何接入微信？](https://blog.gaomeluo.com/archives/tx-OpenClaw-weixin/ "腾讯轻量云服务器配置的OpenClaw如何接入微信？")



####OpenClaw项目实战：

[养虾实战教程：我用OpenClaw做了个能盯盘，也能深度复盘的投资agent](https://blog.gaomeluo.com/archives/OpenClaw-agent/ "养虾实战教程：我用OpenClaw做了个能盯盘，也能深度复盘的投资agent")
