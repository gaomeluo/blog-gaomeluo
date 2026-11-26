---
title: "wordpress站如何用阿里云OSS做动静分离?"
slug: "wpalioss"
date: "2024-09-10T17:34:00+08:00"
draft: false
categories: ["yuanma"]
views: 834
---
上一期，我们讲到《[wordpress性能优化方案 全面提升wordpress打开速度](https://blog.gaomeluo.com/archives/wpyouhua/ "wordpress性能优化方案 全面提升wordpress打开速度")》。其中一项是如何用阿里云的OSS，让wordpress站实现动静分离。



一般来说OSS和CDN是要配合在一起使用的，如果只是使用OSS，只是起到了静态资源分离的效果，还需要用CDN给云端的静态资源做加速。参考教程：《[wordpress如何使用阿里云CDN加速网站?](https://blog.gaomeluo.com/archives/wpalicdn/ "wordpress如何使用阿里云CDN加速网站?")》



下面就开始教大家如何给wordpress站做动静分离。



####第一步：下载阿里云OSS插件

#####下载地址：

夸克网盘：https://pan.quark.cn/s/01aa08dc4828

迅雷网盘：https://pan.xunlei.com/s/VOefadt3YpM4NUEYa8WsbCTLA1?pwd=ezha#





下载解压完成后，上传到wordpress插件目录/wp-content/plugins里去。



本教程是以宝塔控制面板为基础来的，如果你不会上传插件，可以参考这个教程《[从0到1，手把手教你创建网站【保姆级教程】](https://blog.gaomeluo.com/archives/jianzhan/ "从0到1，手把手教你创建网站【保姆级教程】")》。



####第二步：OSS创建Bucket



到阿里云控制台→OSS管理控制台，新建一个Bucket，如下图填写选项。



（注意，购买阿里云OSS的时候，一定要选择跟你云服务器一个区域的OSS，这方便内网互通。）



![](https://img.inurl.link/i/a04b2f40-1627-4ae8-b1fd-9adf3eb51c08)



####第三步：Bucket创建目录

上图创建完成之后，需要创建目录了，如下图。（我已经创建完成了，就不在创建了）



![](https://img.inurl.link/i/3728b228-a461-4e92-a6e4-d3e75956868c)



####第四步：绑定要加速的CDN域名

在域名管理中，绑定要加速的CDN域名



![](https://img.inurl.link/i/a53fe25d-c6eb-4680-9ae9-1b0d6ae0b3be)



这个CDN域名配置比较简单，只需要把加速域名的CNAME记录解析就行了，这里就不详细说明了。



####第五步：阿里云OSS插件设置



第一步上传的插件，现在可以到wordpress后台插件里去启用了，并进入设置界面，如下图设置：



![](https://img.inurl.link/i/1779138c-66e8-4208-9c94-121104241b42)



你刚才创建Bucket按照上述的要求填写正确即可。



如何创建Access Key，参考下图：

![](https://img.inurl.link/i/6cde0950-dee7-4fcd-bb25-2b811e41ccbf)



控制台，右上角头像，下拉框里可以创建。



注意，如果没有设置CDN加速，那么需要将CDN加速域名替换为Bucket 域名（外网访问）



到这里，你wordpress站点的动静分离已经完成了！
