---
title: "【教程】如何安装wordpress网站程序？"
slug: "anzhuangwordpress"
date: "2024-09-08T16:55:00+08:00"
draft: false
categories: ["yuanma"]
views: 9754
---
####《[Clash for OpenWRT（软路由）实现全屋设备科学上网【图文教程】](https://inurl.top/archives/ClashforOpenWRT/ "Clash for OpenWRT（软路由）实现全屋设备科学上网")》

wordpress是目前全球使用最多的建站程序之一，在国内也有非常多的人在使用，今天我们就来讲一讲如何安装wordpress程序。

![wordpress-1.jpg](https://img.inurl.link/i/88dd7fa6-dfb9-4d40-8779-fed7f35094ad)



####注意：

这里承接的是这篇教程《[从0到1，手把手教你创建网站【保姆级教程】](https://blog.gaomeluo.com/archives/jianzhan/ "从0到1，手把手教你创建网站【保姆级教程】")》



###建站所需材料、工具：

####1、域名

域名可以在阿里云、腾讯云、华为云等平台上都可以注册的。尽量选择.com、.cn、.net等后缀域名，因为好备案，一些奇怪后缀的域名有可能是无法备案的。考虑到这些后缀域名资源快要枯竭了，想注册一个好域名基本上不太可能了，可以选择可以备案的稀有后缀域名注册，尽量短一些。



####2、服务器

推荐使用云服务器。购买云服务器，分2种情况。一种是购买国内服务器，另一种是购买国外服务器。



具体参考这篇文章：**[如何购买便宜、稳定、速度快的云服务器？](https://inurl.top/archives/yunfuwuqi/)**



####3、FTP工具

FTP工具使用`FileZilla`就可以，免费的，还好用。



当然，咱用的宝塔是可以直接在宝塔控制面板里上传的。



###搭建wordpress前准备工作：



前期准备工作挺多的，比如域名解析、域名备案、安装控制面板等。



具体的流程，参考这篇文章：【[从0到1，手把手教你创建网站【保姆级教程】](https://blog.gaomeluo.com/archives/jianzhan/ "从0到1，手把手教你创建网站【保姆级教程】")】



###wordpress安装详细步骤：

####1、下载wordpress程序安装包

wordpress官网下载地址：`https://cn.wordpress.org/download/`

下载下来的是个压缩包，先把压缩包解压出来。

（也可以直接上传到宝塔里，在线解压，在线编辑）



####2、更改数据库信息

在解压的文件夹里，找到`wp-config-sample.php`文件，重命名为：`wp-config.php`，并填写相关信息，如下图，填写完成之后，记得保存一下。

![wordpress-2.png](https://img.inurl.link/i/816bc44f-c0ff-4926-bc8c-7d9edb0e9690)

**注意：**数据库连接地址不用动它。因为这里是直接在服务器里创建的数据库。



####3、上传wordpress程序



（如果是直接在宝塔里上传了程序，这一步可以省略）



用`FileZilla`登录到网站的根目录，先把根目录里面的`index.html`文件给删除了，然后把上面的文件直接上传上去。

![wordpress-3.png](https://img.inurl.link/i/a9bae16d-59d8-4069-b734-75005aa50a24)

上传后，如上图。



####4、安装wordpress程序

打开浏览器，输入域名，即可弹出安装界面。填上相关网站信息，点击”安装Wordpress”按钮，按照提示一步一步的来，即可完成。

![wordpress-4.png](https://img.inurl.link/i/7787341c-707e-4eef-b582-60f3acdace9d)



![wordpress-5.png](https://img.inurl.link/i/92597e11-a2c4-4014-8846-b088ee0e5139)



![wordpress-6.png](https://img.inurl.link/i/5797cf92-f19b-4541-af0a-d943baf24235)

到了上面的这个“世界，您好！”这一步，说明你的wordpress已经安装好了。



###Wordpress拓展



wordpress安装完成之后，你可能还需要折腾折腾，由于某些不可描述以及wordpress自身的原因，导致wordpress打开速度没有国产的一些网站程序速度快，那么就需要优化wordpress。



**参考教程**：[wordpress性能优化方案 全面提升wordpress打开速度](https://blog.gaomeluo.com/archives/wpyouhua/ "wordpress性能优化方案 全面提升wordpress打开速度")





####扩展阅读：

《[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")》

《[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")》

《[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")》
