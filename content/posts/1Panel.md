---
title: "【教程】云服务器安装1Panel服务器运维管理面板"
slug: "1Panel"
date: "2024-08-30T15:17:00+08:00"
draft: false
categories: ["ziyuan"]
views: 940
---
###教程目的：

帮助小白用户，快速学会安装1Panel管理面板，并通过1Panel面板快速搭建建站环境。

###所需材料：

云服务器一台，系统要选用Linux的，Linux相比win系统省配置。



购买云服务器，分2种情况。一种是购买国内服务器，另一种是购买国外服务器。



具体参考这篇文章：**[如何购买便宜、稳定、速度快的云服务器？](https://inurl.top/archives/yunfuwuqi/)**



####1、产品优势：



- 快速建站：深度集成 Wordpress 和 Halo，域名绑定、SSL 证书配置等一键搞定；



- 高效管理：通过 Web 端轻松管理 Linux 服务器，包括应用管理、主机监控、文件管理、数据库管理、容器管理等；



- 安全可靠：最小漏洞暴露面，提供防火墙和安全审计等功能；



- 一键备份：支持一键备份和恢复，备份数据云端存储，永不丢失。



####2、在线安装命令



#####2.1、RedHat / CentOS



    curl -sSL https://resource.fit2cloud.com/1panel/package/quick_start.sh -o quick_start.sh && sh quick_start.sh



#####2.2、Ubuntu

    curl -sSL https://resource.fit2cloud.com/1panel/package/quick_start.sh -o quick_start.sh && sudo bash quick_start.sh



#####2.3、Debian

    curl -sSL https://resource.fit2cloud.com/1panel/package/quick_start.sh -o quick_start.sh && bash quick_start.sh



####3、SSH链接服务器安装1Panel



![](https://img.inurl.link/i/be3a17a2-afe1-4885-b176-99a033522165)



出现此提示时输入目标路径，须以“/”开头，默认：/opt，本例：/www。



![](https://img.inurl.link/i/5bfbbd56-e0af-4455-9f9c-0d621c21fb6b)



出现此提示时输入目标端口，须未被使用的端口，默认：随机，建议区间：10000 ~ 60000之间，本例：20000。



![](https://img.inurl.link/i/2f43f5d1-76a2-4956-84ad-cec29bc02f65)



出现此提示时输入账号名，默认：随机。



![](https://img.inurl.link/i/c88c1c52-ccd8-4da0-964b-2ab4d04c681f)



出现此提示时输入密码，默认：随机。



![](https://img.inurl.link/i/287eb987-fe71-466b-abc8-21ff7b69beca)



完成安装，可使用上述面板信息登录面板。



![](https://img.inurl.link/i/df17fc6a-5e9e-46ce-b81c-86235a76d27a)



若忘记登录面板信息，可在SSH连接时输入`1pctl user-info`获取面板信息。



![](https://img.inurl.link/i/37bc3744-4a91-4e66-884b-dd0234041527)



登录面板后，在面板设置 - 面板中可以修改账号和密码。



![](https://img.inurl.link/i/22a682f6-5c3f-4cea-880f-865b0cfbd2ad)



登录面板后，在面板设置 - 安全中可以修改安全入口以及增加两步验证。



到这里，1Panel管理面板已经安装好了，接下来就可以在管理面板里查看管理服务器信息了。



我之前也写过安装宝塔控制面板的教程《[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")》，大家也可以去看看，其实这类面板用的都差不多。像我就习惯用宝塔的控制面板。



安装完管理面板，接下来就该搞项目了，下面扩展阅读里的几个项目也许你能用得上。



###扩展阅读：

【[【教程】怎样搭建https网站？](https://blog.gaomeluo.com/archives/btanzhuanghttps/ "【教程】怎样搭建https网站？")】

【[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")】

【[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")】

【[怎么给Node.js后端项目启用https+域名访问接口？](https://blog.gaomeluo.com/archives/nodejshttps/ "怎么给Node.js后端项目启用https+域名访问接口？")】
