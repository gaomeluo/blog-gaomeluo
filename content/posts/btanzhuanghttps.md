---
title: "【教程】怎样搭建https网站？"
slug: "btanzhuanghttps"
date: "2023-08-11T17:36:00+08:00"
draft: false
categories: ["yuanma"]
views: 1987
---
上一篇文章，我们讲到《[服务器如何安装宝塔控制面板](https://blog.gaomeluo.com/archives/anzhuangbt/ "服务器如何安装宝塔控制面板")》，下面我来教大家如何给大家的网站上个https的小锁。



![](https://img.inurl.link/i/ecf5043a-4a53-47d0-9cdf-032664f840b4)



####所需材料：

1、域名一个

2、云服务器1台

3、ssl证书1个

####前提准备：

1、域名最好要备案，在国内使用比较方便。

2、云服务器（不知道怎么购买的，可以看这篇文章《[如何购买便宜、稳定、速度快的云服务器？](https://inurl.top/archives/yunfuwuqi/)》）

3、服务器选择Linux系统，安装的是宝塔控制面板（为什么要安装控制面板？宝塔控制面板安装简单，容易上手，非常适合小白用户，而且宝塔控制面板有很多插件功能，后边一系列的教程里会用到，如何安装宝塔控制面板：https://blog.gaomeluo.com/archives/anzhuangbt/ ）

4、ssl证书（[轻松搞定SSL证书自动续签，解决免费证书每3个月失效问题](https://blog.gaomeluo.com/archives/xuqianssl/ "轻松搞定SSL证书自动续签，解决免费证书每3个月失效问题")）。

####操作步骤：



1、之前教大家安装宝塔控制面板，现在登录宝塔控制面板，点击“添加”，跳出一个弹窗，输入你申请了ssl证书的那个域名，并顺带创建FTP、数据库等信息。



![](https://img.inurl.link/i/767f34f3-18c6-4a72-9c95-8aa170b786c9)



2、提交之后，点击左侧“网站”，进入网站管理页面，选择你刚才的输入域名的网站，点击右边的“设置”。



![](https://img.inurl.link/i/32ebbbc0-778a-44d2-a032-42b52595f59a)



3、出现一个弹窗，点击左侧的“SSL”，上面步骤中“提前准备”说的几个平台申请ssl证书后下载下来压缩包（我的环境是Nginx，所以下载的Nginx证书），解压下载的证书，用txt打开，复制内容分别填到上图的框框里。记住，右上角的“强制HTTPS”一定要选上，然后“保存”。（强制HTTPS打开是为了防止http和https同时存在，打开之后，输入http就会跳转到https上）。在浏览器网址栏里输入你的网址，会自动跳转到`https://www.xxx.com` ，如下图：



![](https://img.inurl.link/i/41cc7fb0-049e-4abd-b0f7-f42ce3d6c542)



4、出现了“恭喜,站点创建成功!”（地址栏网址前有个小锁的标志），说明一个https的网站已经搭建成功了，已经实现了全站https。现在你可以登录FTP，然后删除FTP根目录下的index.html，然后再上传你的网站源码，安装网站。



安装网站，就不用我再出教程了吧，如果安装网站都不会，那么建议你还是多百度学习学习知识。



####扩展阅读：

《[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")》

《[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")》

《[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")》

《[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")》
