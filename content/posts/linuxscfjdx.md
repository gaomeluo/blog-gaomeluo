---
title: "如何限制Linux系统服务器上传文件的大小？"
slug: "linuxscfjdx"
date: "2020-03-25T17:47:00+08:00"
draft: false
categories: ["yuanma"]
views: 10638
---
我们在[处理大流量网站并发问题](https://blog.gaomeluo.com/archives/chulibingfa/ "处理大流量网站并发问题")时，会通过限制网站上传文件的大小，来解决一部分并发流量。下面来讲一下Linux系统如何上传文件的大小。如果你的是win系统，可参考《[如何限制windows系统服务器上传文件的大小](https://blog.gaomeluo.com/archives/winscfjdx/ "如何限制windows系统服务器上传文件的大小")》。



**Linux环境下的文件上传大小修改设置**



#### 操作步骤如下：



打开 etc/php.ini



**Linux默认上传文件大小是8M ,如果要改大需要修改下面几个参数：**



file_uploads = on ;是否允许通过HTTP上传文件的开关。默认为ON即是开



upload_tmp_dir ;文件上传至服务器上存储临时文件的地方，如果没指定就会用系统默认的临时文件夹(moodle可以不改)



upload_max_filesize = 8m ;允许上传文件大小的最大值.



post_max_size = 8m ;指通过表单POST给PHP的所能接收的最大值，包括表单里的所有值。默认为8M



max_execution_time = 600 ;每个PHP页面运行的最大时间值(秒)，默认30秒 



max_input_time = 600 ;每个PHP页面接收数据所需的最大时间，默认60秒 



memory_limit = 8m ;每个PHP页面所吃掉的最大内存，默认8M



完成上述操作，就能限制网站上传文件的大小。



####扩展阅读：

《[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")》

《[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")》

《[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")》

《[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")》
