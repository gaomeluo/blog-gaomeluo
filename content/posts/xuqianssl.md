---
title: "轻松搞定SSL证书自动续签，解决免费证书每3个月失效问题"
slug: "xuqianssl"
date: "2024-09-13T16:32:00+08:00"
draft: false
categories: ["yuanma"]
views: 916
---
现在免费的证书都只有3个月的有效期，每3个月一换太麻烦了，我在网上搜了一下，绝大多数提供免费SSL证书的厂子，都把1年的期限调整为3个月了，而且还不能自动续期。



我是用宝塔建站的，SSL证书也考虑用宝塔申请的Let’s Encrypt免费证书（有效期3个月），虽然说宝塔后台有自动续签的功能，但是你会发现，经常续签失败，影响网站正常运行。



今天，给大家带来一个自动续签工具：一分钟轻松搞定 SSL 证书自动续签，解决免费证书每3个月失效问题！



支持：腾讯云、阿里云、nginx、七牛云、CDN、OSS、LB（负载均衡）



##注册自动续签工具



SSL续签工具官网：https://inurl.link/sslxuqian

注册过程（略）



## 申请SSL证书



推荐用[https://ssl.inurl.link](https://inurl.link/sslxuqian)，免费，自动续签1年（每隔90天自动续签，全程不需要手动），因为你现在买一个单域名的ssl证书最低是15元。



打开 [https://ssl.inurl.link](https://inurl.link/sslxuqian) 后，注册登录，点击申请。



按照这个教程先解析DNS，验证一下域名，才能下载证书。



参考教程：**[SSL续签工具---如何解析DNS？](https://inurl.top/archives/jiexidns/)**



然后打开域名管理，下载证书



![](https://img.inurl.link/i/c7521faf-70a8-4b28-9099-ea3918cf6d29)



## 部署SSL证书



将下载下来的SSL证书，用文本打开。再打开宝塔控制面板，网站管理，找到SSL选项，将证书复制粘贴到宝塔里面



![](https://img.inurl.link/i/3b9be180-34ff-47a4-82d2-601d4dc23383)



保存后，识别到证书了。



![](https://img.inurl.link/i/0fe083f8-850f-49f2-be65-83c1f93f5db9)





到此，自动部署就完成了。



在证书到期前15天，会自动申请、备份、更新证书，并自动重载一次nginx。赶快去试试吧。



我之前也写过《[推荐一个免费15年的SSL证书【附教程】](https://blog.gaomeluo.com/archives/15sslzhengshu/ "推荐一个免费15年的SSL证书【附教程】")》



但是这个Cloudflare必须得用他们的CDN节点，有点儿操蛋，国外的速度还可以，但是国内的速度实在是太慢了，还是用国内的好一些。



###扩展阅读：

【[【教程】怎样搭建https网站？](https://blog.gaomeluo.com/archives/btanzhuanghttps/ "【教程】怎样搭建https网站？")】

【[从0到1，手把手教你创建网站【保姆级教程】](https://blog.gaomeluo.com/archives/jianzhan/ "从0到1，手把手教你创建网站【保姆级教程】")】

【[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")】

【[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")】

【[怎么给Node.js后端项目启用https+域名访问接口？](https://blog.gaomeluo.com/archives/nodejshttps/ "怎么给Node.js后端项目启用https+域名访问接口？")】

【[【教程】如何用云服务器搭建微信公众号机器人？](https://blog.gaomeluo.com/archives/dajianjiqiren/ "【教程】如何用云服务器搭建微信公众号机器人？")】

【[教大家搭建自己的云盘 可离线下载 可在线看片](https://blog.gaomeluo.com/archives/lixianxiazai/ "教大家搭建自己的云盘 可离线下载 可在线看片")】
