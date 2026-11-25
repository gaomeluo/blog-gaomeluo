---
title: "如何使用inurl证书工具，免费部署网站证书？"
slug: "ssl-inurl"
date: "2026-10-23T22:10:00+08:00"
draft: false
categories: ["yuanma"]
views: 315
---
很多网友网站做成了之后，网站是`http://www.demo.com`形式的，不安全，因为现在的网站基本上都是`https://www.demo.com`，就是浏览器网址栏前面带一个锁状的网址。



结果网上一搜这是网站的SSL证书，以前免费的SSL证书时间长则1年短则半年，现在免费的SSL证书时间已经缩短至90天了，明后年甚至缩短至45天了。得时常记得更换SSL证书，配置起来非常麻烦。



网上有很多教程教大家如何在服务器里面配置自动的脚本来实时更新SSL证书，确实很方便，但对于一些新手来讲，很麻烦，一着不慎破坏安装环境，最后还不知道怎么修复环境。



而你在某宝、某多买一个1年长的SSL证书少说也得10几块钱一年。



今天给大家推荐一款免费的SSL证书续签工具，你只需要把证书填写一边，后期都不用管了，非常方便。



####SSL证书续签工具官网：https://ssl.inurl.link/



![](https://img.inurl.link/i/09e84998-bead-4a16-9741-d5ed4986733e)



废话不多说了，按照下面的教程来干吧！



###一、注册SSL证书续签工具



SL证书续签工具：https://inurl.link/sslxuqian



打开上面的网址进行注册，然后验证一下邮箱里的邮件即可完成注册，注册非常简单、非常流畅。



###二、添加域名、获取SSL证书



打开后台，左侧栏：域名管理，点击右侧的“添加域名”



![](https://img.inurl.link/i/d93206c9-68b4-409e-9ba9-36aca39f411b)



出现一个弹窗，然后填写你要申请SSL证书的域名，注意不要加“`https://`”和“/”，然后点击“添加并获取 DNS 指引”



![](https://img.inurl.link/i/5a2d0066-3b3c-44eb-90b3-bef53aae0c24)



拖住弹窗右边的滚动条，或者往下滑鼠标滑轮，到最下方，复制“主机记录”和“记录值”。



然后在域名注册商或者域名托管商那里解析域名，这里以阿里云为例。 打开阿里云域名管理页，然后解析该域名。



![](https://img.inurl.link/i/14497f2b-bea2-4158-91f3-115b0a724f02)



按照上图的指引，复制填写，最后点击“确定”。



然后打开刚才“SSL续签工具”网站。点击“我已添加解析，进入域名管理”



![](https://img.inurl.link/i/b02a9aac-da90-44de-9c47-db74e6d444b7)



等待几分钟，如果还没有解析成功，可以点击“检查解析”。



出现“DNS 已验证”，说明解析成功了。



如上图，点击右侧位置的“签发”按钮。（我这里证书已经下来了，所以是“续签”状态），等几分钟证书就会下来的。



![](https://img.inurl.link/i/55ebde5c-1a23-4a2b-9111-8a68510e529d)



点击右侧的下载证书，会出现一个弹窗，下载对应的证书即可。



###三、安装SSL证书



因为环境不同，安装的方式也不同，我大致分为了下面几种，只要安装教程来操作基本上就可以了。



- [nginx环境安装SSL证书](https://inurl.top/archives/nginx-ssl/ "nginx环境安装SSL证书")

- [IIS环境安装SSL证书](https://inurl.top/archives/iis-ssl/ "IIS环境安装SSL证书")

- [宝塔环境安装SSL证书](https://inurl.top/archives/baota-ssl/ "宝塔环境安装SSL证书")



安装完SSL证书，你基本上就不用再进行二次操作了，也不用担心SSL证书过期了。到期它就会自动续期，免费版的1年之内基本上不用动了。1年到期之后，后台点一下“续签”下一年也不用管了。



###扩展内容：

[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")

[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")

[【教程】如何安装Typecho网站程序？](https://blog.gaomeluo.com/archives/anzhuangTypecho/ "【教程】如何安装Typecho网站程序？")
