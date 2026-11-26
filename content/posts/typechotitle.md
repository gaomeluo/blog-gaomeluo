---
title: "Typecho SEO优化，如何自定义分类、tag标签页的title"
slug: "typechotitle"
date: "2025-11-22T22:26:00+08:00"
draft: false
categories: ["yuanma"]
views: 30095
---
本文承接的是这篇教程《[【教程】如何安装Typecho网站程序？](https://blog.gaomeluo.com/archives/anzhuangTypecho/ "【教程】如何安装Typecho网站程序？")》



之前一直使用的是wordpress建站，虽然wordpress的主题、插件非常丰富，但是wordpress非常慢。



我之前写过了《[wordpress性能优化方案 全面提升wordpress打开速度](https://blog.gaomeluo.com/archives/wpyouhua/ "wordpress性能优化方案 全面提升wordpress打开速度")》，也能做到很快的打开速度，但是一直感觉优化配置很麻烦，所以这个博客我就改用Typecho，初次使用感觉这个Typecho确实很简洁，裸奔情况下，打开速度也是非常快的，wordpress跟他没法比。



Typecho好是好，但是它的分类页、tag标签页面的title无法自定义，而且网上也找了很多教程，都没提这个怎么实现，也没有一些插件可以实现。



功夫不负有心人，虽然我不是程序猿，也不会开发，但是终于找到一种办法能够自定义分类页、tag标签页的title标题了。

详细步骤如下：



1、打开Typecho所在的数据库，找到typecho_metas表，新建一个title字段，我建的seotitle字段，如下图：

![20181118130159.png](https://img.inurl.link/i/56f08462-ecb3-4b24-b85e-c801045d181c)



2、找到Archive.php文件，路径是：`\var\Widget\Archive.php` ，打开该文件：



![20181118133314.png](https://img.inurl.link/i/eea212c7-f518-4dde-85f9-a9c32f38b553)



如上图，找到“category”和“tag”的相关选项，将`name`替换成`seotitle`，也就是自己在数据库里创建的字段。然后上传到云端。



这是我们看到Typecho后台分类页、tag页都有相应的，SEOtitle选项可填写，如下图：



![20181118133751.png](https://img.inurl.link/i/f0323a4c-b287-44ab-b9d2-87d826e9cbbd)



然后输入你自己设置的title标题。前台就会展示，你可以看一下本站分类页和tag设置的title。



**提醒：**第二步修改Archive.php文件过程中，稍微复杂，一时半会儿，文章里还说不清，找一下规律就好了，如果实在搞不定，可以下载下面改好了的Typecho安装包。



###下载地址：

迅雷网盘：https://pan.xunlei.com/s/VOefxOXlygMcb4Er-UuCsea1A1?pwd=bt5p



夸克网盘：

https://pan.quark.cn/s/3e1eff1cedc6
