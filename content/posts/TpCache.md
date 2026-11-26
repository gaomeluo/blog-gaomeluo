---
title: "Typecho优化 - 响应速度&amp;性能优化"
slug: "TpCache"
date: "2024-09-23T15:39:00+08:00"
draft: false
categories: ["yuanma"]
views: 762
---
上一期，我们讲到《[【教程】如何安装Typecho网站程序？](https://blog.gaomeluo.com/archives/anzhuangTypecho/ "【教程】如何安装Typecho网站程序？")》。今天来讲一下如何优化Typecho网站的响应速度。





###TpCache缓存插件

使用了TpCache+Redis组合以后，小伙伴纷纷反馈打开快到飞起。



TpCache缓存插件是减缓网站并发压力而开发的缓存插件，减少数据库读写，极大缩减TTFB。



###使用插件应注意事项

1.支持Memcache，Redis，Mysql三种驱动。

2.非js方式的访问统计插件会失效。



###下载TpCache插件



#####1、夸克网盘链接：

https://pan.quark.cn/s/dbf7d2712114

#####2、迅雷网盘链接：

https://pan.xunlei.com/s/VOefRe1Tk85ovkzU7rdeHbU7A1?pwd=meay#



###安装TpCache插件

下载好TpCache插件，放入网站根目录/usr/plugins/文件夹下。

![](https://img.inurl.link/i/8d68effb-c2b9-4f8c-9fe1-078d24c69dbc)

解压压缩包，将文件夹重命名为TpCache，

进入网站-控制台-插件-找到TpCache启用；



#####如未安装Memcache，RedisPHP扩展，可以使用MySQL驱动；



设置好后，可以强制刷新下首页试试看效果；

####以上，如不想折腾redis则可到此结束。



###安装redis

之前，我让大家用宝塔控制面板建站的作用体现到了（参考教程：[从0到1，手把手教你创建网站【保姆级教程】](https://blog.gaomeluo.com/archives/jianzhan/ "从0到1，手把手教你创建网站【保姆级教程】")），宝塔里面就可以直接安装redis。



如下图：



![](https://img.inurl.link/i/c95e0e2d-8a2f-47af-8c28-3318976a5648)



安装这两项就可以了。



###安装 PHP redis扩展



也是在宝塔里面直接安装，如下图：



![](https://img.inurl.link/i/535e4df5-7612-43ab-a488-a79c3f8cdf0c)



搞完上面的步骤，你的Typecho该起飞了。
