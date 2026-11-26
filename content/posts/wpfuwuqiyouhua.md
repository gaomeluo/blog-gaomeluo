---
title: "wordpress建站，如何对服务器进行优化？"
slug: "wpfuwuqiyouhua"
date: "2024-09-11T17:30:05+08:00"
draft: false
categories: ["yuanma"]
views: 744
---
上一期，我们讲到《[wordpress性能优化方案 全面提升wordpress打开速度](https://blog.gaomeluo.com/archives/wpyouhua/ "wordpress性能优化方案 全面提升wordpress打开速度")》。其中一项是如何对wordpress建站的服务器进行优化，来提高wordpress网站的速度。



对于小白用户来讲，服务器的优化非常难操作，所以我推荐大家用宝塔控制面板，可以快速的对你的网站所需的环境进行优化。如何安装使用宝塔控制面板，可以参考教程《[从0到1，手把手教你创建网站【保姆级教程】](https://blog.gaomeluo.com/archives/jianzhan/ "从0到1，手把手教你创建网站【保姆级教程】")》



而本期的教程就是基于宝塔控制面板上来操作的，非常简单。



###一、安装Memcached



使用 Memcached 来缓存 WordPress 数据。



打开宝塔的后台，软件管理，搜索“Memcached”，然后安装，如下图：



![](https://img.inurl.link/i/e788972a-4494-4b11-bf83-c61b389cda19)



然后就是开启使用，我这里已经安装启用了。



###二、PHP开启 OPCache 和 Memcached 扩展



如下图，找到该路径，选择你wordpress程序用的PHP版本，点击进去，安装相应的扩展。



![](https://img.inurl.link/i/b1d37ec5-e07b-488d-b0a2-9fe8a743ec4c)



###三、MySQL设置MySQL Query Cache



设置之后，可以保存保存查询结果，同样的查询不再从数据库检索，对速度有很大的提升。



![](https://img.inurl.link/i/66fe60de-589d-4e75-ab7d-7e6ecbcddb6a)



如上图，找到上面的路径。在MySQL数据库管理页面，点击“性能调整”菜单，设置MySQL查询缓存（query_cache），query_cache_size参数值为0时，表示查询缓存未开启；如果要开启查询缓存，那么可根据网站体量设置数值，比如30MB，之后重启数据库，使其更改生效。



MySQL查询缓存（query_cache）开启后，当执行完全相同的SQL语句的时候，服务器就会直接从缓存中读取结果，网站运行速度也会明显加快。



到这里，你wordpress站点的服务器环境下的优化已经完成了。



当然，针对wordpress网站性能的优化，远不止这些，为了提高wordpress的打开速度，你还需要进行下面几项优化：

【[wordpress如何使用阿里云CDN加速网站? ](https://blog.gaomeluo.com/archives/wpalicdn/ "wordpress如何使用阿里云CDN加速网站? ")】

【[wordpress站如何用阿里云OSS做动静分离? ](https://blog.gaomeluo.com/archives/wpalioss/ "wordpress站如何用阿里云OSS做动静分离? ")】
