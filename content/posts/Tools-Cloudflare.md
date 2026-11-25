---
title: "如何利用Cloudflare搭建一个免费服务器的Tools工具箱"
slug: "Tools-Cloudflare"
date: "2026-07-04T00:16:00+08:00"
draft: false
categories: ["yuanma"]
views: 601
---
废话不多说，先放上自己的Tools工具箱。



####传送门：https://tools.inurl.link/



IT-Tools（GitHub 3万+ Star）



它直接把一堆开发工具做成了一个“工具超市”，而且——



完全免费 + 无广告 + 打开就能用 + 还支持自部署



![](https://image.gaomeluo.com/blog/2026/07/1783094790.png)



##搭建教程

1.Fork / 克隆源码到自己 GitHub 仓库

`https://github.com/CorentinTh/it-tools`



![](https://image.gaomeluo.com/blog/2026/07/1783094889.png)



2.自定义项目名称或保持默认，点击create fork



![](https://image.gaomeluo.com/blog/2026/07/1783094917.png)



3.登录 Cloudflare 后台 → 左侧菜单 Workers & Pages点击→创建应用程序



![](https://image.gaomeluo.com/blog/2026/07/1783094957.png)



4.选择 Pages → 连接到 Git



![](https://image.gaomeluo.com/blog/2026/07/1783094975.png)



5.授权自己的Git账号



![](https://image.gaomeluo.com/blog/2026/07/1783095007.png)



6.授权 Cloudflare 访问你的 GitHub，找到你 fork 后的 it-tools 仓库，点开始设置



![](https://image.gaomeluo.com/blog/2026/07/1783095040.png)



7.项目名称自定义，生产分支mian，框架预设vue，构建命令 npm run build，构建输出目录 dist，点击保存并部署



![](https://image.gaomeluo.com/blog/2026/07/1783095063.png)



![](https://image.gaomeluo.com/blog/2026/07/1783095082.png)



8.部署完成后cloudflare进入默认域名即可访问。国内访问需要自定义域名。



![](https://image.gaomeluo.com/blog/2026/07/1783095104.png)



9.左侧菜单Workers & Pages，点击刚刚部署完成的项目。



![](https://image.gaomeluo.com/blog/2026/07/1783095166.png)



10.自定义已经托管在Cloudflare的域名即可。



![](https://image.gaomeluo.com/blog/2026/07/1783095190.png)



你自定义的域名，Cloudflare免费提供了 HTTPS，自动更新，所以你不必担心ssl的问题。



到这里，你自己的Tools工具箱已经搭建完毕。



当然，你还可以利用github搭建一个免费、无成本的，属于自己的私人网站。



**参考教程：[如何用GitHub搭建自己的个人主页网站](https://blog.gaomeluo.com/archives/GitHub-web/ "如何用GitHub搭建自己的个人主页网站")**



这种境外的服务器，速度比较没有国内的快，如果你需要国内建站，参考教程：[从0到1，手把手教你创建网站【保姆级教程】](https://blog.gaomeluo.com/archives/jianzhan/ "从0到1，手把手教你创建网站【保姆级教程】")
