---
title: "教大家搭建自己的云盘 可离线下载 可在线看片"
slug: "lixianxiazai"
date: "2020-07-16T14:23:00+08:00"
draft: false
categories: ["yuanma"]
views: 7950
---
####《[Clash for OpenWRT（软路由）实现全屋设备科学上网【图文教程】](https://inurl.top/archives/ClashforOpenWRT/ "Clash for OpenWRT（软路由）实现全屋设备科学上网")》



随着迅雷远程离线下载的关闭，某度网盘不开会员又没速度，下载一些冷门资源的时候，看着几kb甚至几B的情况是不是很绝望？



别担心，小编教大家如何自建网盘，摆脱限速和无法远程离线下载的限制。



嫌麻烦的，直接看下面的这个教程，直接起飞。

###《[迅雷下载“学习资料”的教程](https://inurl.top/archives/xiazaixuexiziliao/ "迅雷下载“学习资料”的教程")》



##介绍

教程里使用的是容器化的 Aria2 - 一款轻量级的多用户下载工具，可以下载HTTP、FTP、磁力、BT等。不过Aria2是命令行软件，我们还需要通过 AriaNG 来实现网页版的图形化控制就像一个网页版迅雷了。再通过 FileRun 实现文件的下载、预览和共享，让我们的离线下载更加多用途化。



我们需要用到 Putty，推荐新手由 Larry Li维护并开源的中文版，下载地址：

`https://github.com/larryli/PuTTY/releases`



还需要一台服务器，推荐用：

- 阿里云服务器：https://inurl.link/aliecs

- 腾讯云服务器：https://inurl.link/txmiaosha



这三家的云服务器是国内最大的3家，比较稳定。



不知道怎么购买的，可以看这篇文章，有优惠活动《[如何购买便宜、稳定、速度快的云服务器？](https://inurl.top/archives/yunfuwuqi/)》



##安装 Docker

我们购买ECS首先选择 Ubuntu 16.04 64位的系统，然后安装阿里云的 Docker 加速脚本，会自动安装阿里云提供的 Docker 安装脚本以及加速功能。



`curl -sSL http://acs-public-mirror.oss-cn-hangzhou.aliyuncs.com/docker-engine/internet | sh -`



##安装 MySQL



`docker run --name=db -e MYSQL_ROOT_PASSWORD=123456 -e MYSQL_DATABASE=filerun -e MYSQL_USER=filerun -e MYSQL_PASSWORD=filerun -dP mysql

`



![1-1.png](https://img.inurl.link/i/1b7d7835-06a6-4f2b-a0e0-eedefa42a889)



##安装离线下载服务：

会自动安装 Aria2、AriaNG和Filerun非常的省心：



`docker run --name=pan --link=db  -ti -p 8081:80 -p 6800:6800 jaegerdocker/pan`



##体验一波FileRun

打开 `http://IP:8081` ，出现登录窗口就OK了，用户名和密码都是：superuser

![1-2.png](https://img.inurl.link/i/b6ac4da4-1ba4-4d86-a4b1-4426d07da550)



然后再修改一下默认密码，之后就可以看到一个类似云盘的界面了，我们可以自行上传我们的文件，在线预览 视频、PDF、图片、Office 文档也是小意思。这样我们就可以将我们的下载或者上传的资源很方便的分享给我们的朋友了，当然还可以开一个新的账号给小伙伴们使用。榨干你云服务器的所有价值，～

![1-3.png](https://img.inurl.link/i/cccf4ec4-9cc8-405b-9a86-c3dd45ea65c8)



##体验一波离线下载

重头戏来了，我们的离线下载，进入 `http://ip:8081/dweb`



完全一个网页版迅雷嘛，支持下载BT、HTTP、FTP、磁力、电驴等等，对于冷门资源睡觉前添加下载，一觉醒来就可以慢速下载回来了～～如果是一些中国网络下载慢的资源，可能一瞬间就可以下载完毕，我们就可以全速下载回来了！

![1-4.png](https://img.inurl.link/i/d3281a60-4ef3-42c8-af50-8e8bf3824974)

![1-5.png](https://img.inurl.link/i/1b55456e-f7b6-4ea7-862f-a9a386478fdf)



最重要的是可以看小姐姐了（前提是你的云服务器带宽要尽量大一些，才能流畅在线观看）

![1-0.jpg](https://img.inurl.link/i/9293ed87-a9a1-4efa-b914-52782cb14bfc)



####扩展阅读：

《[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")》

《[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")》

《[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")》

《[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")》
