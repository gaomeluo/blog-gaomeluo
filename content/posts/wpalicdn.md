---
title: "wordpress如何使用阿里云CDN加速网站?"
slug: "wpalicdn"
date: "2024-09-10T16:37:00+08:00"
draft: false
categories: ["yuanma"]
views: 882
---
上一期，我们讲到《[wordpress性能优化方案 全面提升wordpress打开速度](https://blog.gaomeluo.com/archives/wpyouhua/ "wordpress性能优化方案 全面提升wordpress打开速度")》。其中一项就是如何通过CDN为wordpress提速。



今天就给大家讲一下，如何通过阿里云的CDN给wordpress提升打开速度。



###一、使用CDN Enabler插件

安装插件就不用说了吧，打开WP后台，左侧栏有插件选项，点开后搜索CDN Enabler插件，安装即可，记得安装后“启用”插件。这里不再赘述。插件设置如图所示：



![](https://img.inurl.link/i/7aadd127-d1a0-4647-8050-8443591391b9)



###二、购买CDN流量包

国内目前最大厂子当属阿里云和腾讯云，但稳定性相对来讲阿里云好一些。



阿里云CDN流量包：[传送门](https://iil.ink/alicdn "传送门")

腾讯云CDN流量包：[传送门](https://iil.ink/txcdn "传送门")



除此之外，你还可能需要购买https流量包，不过这个cdn和https流量包都非常便宜。



**注：**本文以阿里云为例，其他云其实也都类似，看文章的受众程度，实在是需要，再搞一篇腾讯云的教程。



#####1、在阿里云控制台找到CDN，并到域名管理处添加域名，如图所示。



![](https://img.inurl.link/i/19592890-a6f9-4859-b241-95258cf12686)



#####2、添加域名，操作如图所示，然后选择下一步，域名添加完成。



![](https://img.inurl.link/i/940a245f-7db2-4502-9617-7df548a835be)



#####3、返回到域名管理处，获取CNAME解析地址并到域名DNS服务商进行CNAME解析。



具体做法是选择对应的域名解析-添加纪录，主机记录填需要加速的域名前缀(比如你的域名是image.xxxxx.com，那么主机记录处填img)，记录类型选择CNAME，记录值填CDN服务商提供的CNAME地址。如图所示：



![](https://img.inurl.link/i/af203437-3e75-474b-ae8c-b2f0788999bc)



#####4、域名CNAME解析完成后需要等几分钟左右即可生效。如图所示，状态是“已配置”则代表域名CNAME解析成功。



![](https://img.inurl.link/i/c848672e-32e2-49e3-bd59-f9f6233a079f)



#####5、在生效过程中，我们可以先对需要CDN加速的域名进行配置。如图所示：



![](https://img.inurl.link/i/36161da5-70a1-43ce-94cc-d930630c7630)



注：实现CDN加速只需要配置图中框起来的几项，其他几项可根据需求自行设置。



**1）回源设置**

回源设置中回源HOST一定要填写，不然服务器无法辨认是哪个域名来访问获取资源。



回源协议根据自己源站的HTTP协议自行选择，白天的博客站是使用的HTTPS协议，因此选择开启HTTPS。



需要特别注意的是，回源SNI，比如有的服务器只有一个IP，但该服务器下服务了多个域名(多个网站在运行)，这时就需要在回源SNI中添加源站域名。



**2）缓存配置**



如下图所示，如果你只需要对源站图片进行加速，只须设置了有关图片的后缀。



![](https://img.inurl.link/i/aa690e15-d476-496d-857c-4020e1e6255d)



注：另外各大服务商的配置方式不一定相同，请参照对应CND服务商的设置规则进行设置。



**3）HTTPS配置**



如果你源站使用了是HTTPS协议，那么加速的域名同样需要配置HTTPS。现在国内大多数厂商把原先免费1年的ssl证书都缩短为3个月了，如果需要长期的SSL证书，这里推荐一下：[推荐一个免费15年的SSL证书【附教程】](https://blog.gaomeluo.com/archives/15sslzhengshu/ "推荐一个免费15年的SSL证书【附教程】")



**4）性能优化**



CDN性能优化，包括传统智能Gzip压缩及Brotli压缩两种算法，功能上可以减少用户传输内容的大小，加速访问效果。



但这两种压缩方式只针对html、js、css等文本文件，如果是只针对图片CDN加速，该处的性能优化可以忽略。



到此，如果操作上没有出现错误，CDN加速就可以宣告配置成功啦!



当然，wordpress的优化远不止这些，CDN只是这外在因素之一，如果还要更深的优化，你还需要做一下动静分离。参考教程：《[wordpress站如何用阿里云OSS做动静分离?](https://blog.gaomeluo.com/archives/wpalioss/ "wordpress站如何用阿里云OSS做动静分离?")》
