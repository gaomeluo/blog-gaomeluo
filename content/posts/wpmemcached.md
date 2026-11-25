---
title: "wordpress如何开启Memcached缓存来加速网站？"
slug: "wpmemcached"
date: "2024-09-11T18:31:00+08:00"
draft: false
categories: ["yuanma"]
views: 855
---
上一期，我们讲到《[wordpress性能优化方案 全面提升wordpress打开速度](https://blog.gaomeluo.com/archives/wpyouhua/ "wordpress性能优化方案 全面提升wordpress打开速度")》。其中一项是wordpress开启Memcached缓存，来提高wordpress网站的速度。



wordpress开启Memcached缓存，前题是你的服务器已经安装了PHP的扩展 Memcached 或者 Memcache。如果没有安装请先去安装，参考教程：《[wordpress建站，如何对服务器进行优化？](https://blog.gaomeluo.com/archives/wpfuwuqiyouhua/ "wordpress建站，如何对服务器进行优化？")》



###开启教程：



**1.如果你安装的是 Memcached 扩展**，那么下载本文链接的附件，解压获得：object-cache.php 这个文件，把这个文件上传至 wp-content 目录下即可开启 Memcached 缓存加速。



**2.如果你安装的是 Memcache 扩展**，那么你需要去woreprdss官网下载 object-cache.php 这个文件，安装方法和 Memcached 一致！



这2个扩展，Memcache 是前代，Memcached是后代，Memcached 更强大！至于怎么强大，请去查看官方解释，这里我们只需要知道2代比1代强就可以了，我建议安装 Memcached ，当然这只是一个建议，安装哪个还是看你自己！



###注意事项：

这里有个坑，大家千万别踩着了！wordpress的官网上有个 插件：object-cache.php，但它只支持PHP的Memcache扩展。如果你安装的是Memcache，那可以使用，如果你安装的是 Memcached 请不要使用官网下载的object-cache.php。



###object-cache.php下载地址：



**夸克**：https://pan.quark.cn/s/c5ca8346a628



**迅雷**：https://pan.xunlei.com/s/VOefUmVrN1huSTnFFTQfUpMbA1?pwd=aksr#



当然，针对wordpress网站性能的优化，远不止这些，为了提高wordpress的打开速度，你还需要进行下面几项优化：

【[wordpress如何使用阿里云CDN加速网站? ](https://blog.gaomeluo.com/archives/wpalicdn/ "wordpress如何使用阿里云CDN加速网站? ")】

【[wordpress站如何用阿里云OSS做动静分离? ](https://blog.gaomeluo.com/archives/wpalioss/ "wordpress站如何用阿里云OSS做动静分离? ")】

【[wordpress建站，如何对服务器进行优化？](https://blog.gaomeluo.com/archives/wpfuwuqiyouhua/ "wordpress建站，如何对服务器进行优化？")】

【[wordpress真正静态化插件WP Fastest Cache如何设置使用](https://blog.gaomeluo.com/archives/wpwfc/ "wordpress真正静态化插件WP Fastest Cache如何设置使用")】
