---
title: "如何将1个项目部署到多台服务器上？"
slug: "xmbsdfwq"
date: "2024-09-08T15:36:00+08:00"
draft: false
categories: ["yuanma"]
views: 17799
---
####《[Clash for OpenWRT（软路由）实现全屋设备科学上网【图文教程】](https://inurl.top/archives/ClashforOpenWRT/ "Clash for OpenWRT（软路由）实现全屋设备科学上网")》



将1个项目部署到多台服务器上，所需的环境就是服务器集群，比如说nginx集群、服务器集群、数据库集群，这些都是解决大流量网站高并发的基本方案。

> 详细参考《[流量大的网站 如何处理高并发流量问题？](https://blog.gaomeluo.com/archives/chulibingfa/ "流量大的网站 如何处理高并发流量问题？")》



### 本期教程教大家如何将1个项目部署到多台服务器上。



### 准备工作

1、准备Nginx

2、准备多台服务器组成服务器集群（3台为例）

3、高并发的后台搭建



![bsddtfwq1.png](https://img.inurl.link/i/f381e652-8ffe-41f5-8594-73a0404ce0c7)



购买云服务器，分2种情况。一种是购买国内服务器，另一种是购买国外服务器。



具体参考这篇文章：**[如何购买便宜、稳定、速度快的云服务器？](https://inurl.top/archives/yunfuwuqi/)**



### 开始操作

#### 一、准备3台tomcat

端口号为:8091,8092,8093



服务器建议购买同一个厂商的，方便管理，而且内网传输速度也快。



云服务器这个东西就不能图便宜，稳定是最重要的，系统尽量选用Linux的，Linux相比win系统省配置。



#### 二、修改端口号



　　**1.修改三台服务器配置文件改变端口号**

![bsddtfwq2.png](https://img.inurl.link/i/0d1e14a2-f6d4-47c5-bb02-1e4aeac0559e)



![bsddtfwq3.png](https://img.inurl.link/i/f48deba4-c3c1-4a09-8284-d6989be68022)



　　**2.三台服务器的ip**（3台服务器的架设如下）

　　127.0.0.1:8091

　　127.0.0.1:8092

　　127.0.0.1:8093



#### 三、配置Nginx实现轮询方式



　　**Nginx.conf的配置**



　　**1.配置多台tomcat服务器, 默认采用轮询的方式**

```

upstream  jt{



    server  127.0.0.1:8091;



    server  127.0.0.1:8092;



    server  127.0.0.1:8093;



}

```

　　**2.将负载均衡的配置进行引用**

　　 后台服务器 jt代指负载均衡的名称

```

server {



    listen 80;



    server_name manager.jt.com;



    proxy_set_header X-Forwarded-Host $host;



    proxy_set_header X-Forwarded-Server $host;



    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;





    location / {



         proxy_pass   http://jt;



    }



 }

```

　　**3.为服务器添加权重**

![bsddtfwq4.png](https://img.inurl.link/i/e6bcfc7a-d90c-4be7-9d89-aa2cf72ba666)



　　**4.正常上线部署时的操作**

　　 当项目正常上线时,服务不能直接停止,应该通过nginx进行配置

![bsddtfwq5.png](https://img.inurl.link/i/c3a6850a-d197-43aa-ab48-671bb251c52b)



   将需要停止的服务先配置为down,待服务上线成功后,重新启动nginx即可.



#### 四、将项目代码发布到3台tomcat中



　　1.将项目打包(将项目的进行Maven Install一下，然后在trget目录下复制出war文件)

　　　改名为ROOT.war



　　2.将warjar包放入tomcat中.

![bsddtfwq6.png](https://img.inurl.link/i/631b7081-5dd0-4b9d-a850-2f2003e5a6c9)



#### 五、重启Nginx

Nginx -s reload一把



#### 六、数据库备份



（本教程来源网络整理）

###扩展阅读：

【[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")】

【[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")】

【[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")】

【[如何在线生成自己的短网址，可自定义域名 可统计点击数](https://blog.gaomeluo.com/archives/shorturl/ "如何在线生成自己的短网址，可自定义域名 可统计点击数")】

【[如何优化Vue项目性能？](https://blog.gaomeluo.com/archives/vuexingnengyouhua/ "如何优化Vue项目性能？")】

【[Nginx如何配置一个静态WEB服务？](https://blog.gaomeluo.com/archives/nginxpeizhiweb/ "Nginx如何配置一个静态WEB服务？")】

【[如何在CentOS 7上安装Odoo 12](https://blog.gaomeluo.com/archives/centos7odoo12/ "如何在CentOS 7上安装Odoo 12")】

【[如何在Ubuntu上创建安全的SFTP服务？](https://blog.gaomeluo.com/archives/ubuntusftp/ "如何在Ubuntu上创建安全的SFTP服务？")】

【[如何在 Ubuntu 上安装 Nagios？](https://blog.gaomeluo.com/archives/UbuntuNagios/ "如何在 Ubuntu 上安装 Nagios？")】

【[如何在 CentOS 8 上安装 OpenCV？](https://blog.gaomeluo.com/archives/CentOS8OpenCV/ "如何在 CentOS 8 上安装 OpenCV？")】

【[如何在 Ubuntu 上安装和使用 Nginx？](https://blog.gaomeluo.com/archives/UbuntuNginx/ "如何在 Ubuntu 上安装和使用 Nginx？")】

【[怎么给Node.js后端项目启用https+域名访问接口？](https://blog.gaomeluo.com/archives/nodejshttps/ "怎么给Node.js后端项目启用https+域名访问接口？")】
