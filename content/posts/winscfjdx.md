---
title: "如何限制windows系统服务器上传文件的大小？"
slug: "winscfjdx"
date: "2020-03-25T17:47:00+08:00"
draft: false
categories: ["yuanma"]
views: 7535
---
我们在[处理大流量网站并发问题](https://blog.gaomeluo.com/archives/chulibingfa/ "处理大流量网站并发问题")时，会通过限制网站上传文件的大小，来解决一部分并发流量。下面来讲一下win系统如何上传文件的大小。如果你的是Linux系统，可参考《[如何限制Linux系统服务器上传文件的大小](https://blog.gaomeluo.com/archives/linuxscfjdx/ "如何限制Linux系统服务器上传文件的大小")》。



Windows系统搭建的网站，程序后台一般都有上传文件的功能，如何调整后台上传文件的大小限制？



**下面教大家如何通过IIS7.5和php.ini配置文件调整网站后上传文件大小限制。**



1、针对使用IIS7.5搭建的ASP网站，可以在下图位置处进行调整：



打开Internet 信息服务(IIS)管理器，点击需要修改的站点名称，然后点击IIS下的ASP。



![winscfjdx01.jpg](https://img.inurl.link/i/17261434-e719-442b-b14e-a4352f2fbc5e)



然后在限制属性里修改“最大请求实体主体限制”后面的数字，此处数字单位是b，例如设置最大上传2M,即填写2*1024*1024=2097152



![winscfjdx02.jpg](https://img.inurl.link/i/0fdeeef2-2d3f-4162-8e55-fd87af685a38)



2、针对使用IIS7.5搭建的ASP.NET网站，找到C:\Windows\System32\inetsrv\config\schema\IIS_schema.xml此文件，通过记事本打开之后搜索关键字maxAllowedContentLength，然后修改其后defaultValue后面的数值，此处数字单位也是b



![winscfjdx03.jpg](https://img.inurl.link/i/c01c44ab-275e-4db3-ac1c-6e7ee9bb3bdc)



3、针对php网站，需要在php环境安装目录下找到php.ini文件，搜索关键字upload_max_filesize，然后直接修改后面的数值，此处单位是M



![winscfjdx04.jpg](https://img.inurl.link/i/1845900b-3a3c-4534-b300-4560d4f69570)



完成上述操作，就能限制网站上传文件的大小。

####扩展阅读：

《[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")》

《[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")》

《[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")》

《[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")》
