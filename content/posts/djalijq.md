---
title: "如何搭建阿里云集群服务器？"
slug: "djalijq"
date: "2020-03-25T17:51:00+08:00"
draft: false
categories: ["yuanma"]
views: 10016
---
前面搞了个教程教大家《[如何处理高并发流量问题？](https://blog.gaomeluo.com/archives/chulibingfa/ "如何处理高并发流量问题？")》

里面有提到需要搭建集群服务器，今天就给大家介绍一下阿里云搭建集群服务器的方法。

> 如果用的是腾讯云服务器，可以参考《[如何搭建腾讯云集群服务器](https://blog.gaomeluo.com/archives/djtxjq/ "如何搭建腾讯云集群服务器")》



### 准备工作：

1、需要有2台以上的阿里云服务器：https://inurl.link/aliecs

2、开通阿里云容器服务：[https://www.aliyun.com/product/containerservice](https://iil.ink/alirq1 "https://www.aliyun.com/product/containerservice")



###阿里云提供了非常简便的搭建集群服务器——**容器服务**



最重要的是，阿里云的容器服务是**免费的**，只需要支付您所使用资源（云服务器, 负载均衡等）的费用。



所以说，如果你要用哪一个厂商的产品最好是他们家的全家桶，方便管理。



不知道怎么购买的，可以看这篇文章，有优惠活动《[如何购买便宜、稳定、速度快的云服务器？](https://inurl.top/archives/yunfuwuqi/)》



## 阿里云创建集群有2种方法。

#### 方法一：

创建一个集群，并同时创建若干个云服务器。



您可以通过容器服务直接创建一个包含若干个新云服务器的集群。



> 详细参考阿里云官方文档《[如何创建阿里云集群](https://iil.ink/alijq1 "如何创建阿里云集群")》。



通过此方式创建的云服务器皆为按量付费，如需要包年包月的云服务器，可以单独购买再通过接下来的 方法二 操作。



#### 方法二：

创建一个零节点的集群并添加已有的云服务器。



**1、创建一个零节点的集群。**

- 如果您已经在云服务器 ECS 上购买了若干个云服务器，可以在容器服务上创建一个零节点的集群。



- 操作方式同 **方法一**，您只需要选择 **添加已有节点**。



**2、添加已有的云服务器。**

您可以通过以下两种方法将已有云服务器添加到容器服务中。



- 重置云服务器的镜像，将其自动加入集群。

此种方式会重置云服务器的镜像和系统盘，需要谨慎。但是这种方式加入的服务器比较干净。



- 在云服务器上执行脚本，将云服务器手动加入集群。

此种方式适合于不希望重置云服务器的镜像。



> 详细参考官方文档《[如何将已有的云服务器添加到容器服务里](https://help.aliyun.com/zh/ack/ack-managed-and-ack-dedicated/user-guide/add-existing-ecs-instances-to-an-ack-cluster?source=5176.11533457&userCode=ffsbbyn0 "如何将已有的云服务器添加到容器服务里")》。



#### 集群管理

支持集群扩容、删除、清理、连接等操作。更多详细的内容，请参考官方文档：



- [搜索集群](https://help.aliyun.com/zh/ack/ack-managed-and-ack-dedicated/user-guide/view-cluster-information "搜索集群")

- [扩容集群](https://help.aliyun.com/zh/ack/ack-managed-and-ack-dedicated/user-guide/increase-the-number-of-nodes-in-an-ack-cluster?spm=a2c4g.11186623.0.0.13174a7bChHREv "扩容集群")

- [下载集群证书](https://help.aliyun.com/zh/ack/ack-managed-and-ack-dedicated/user-guide/cluster-certificates/ "下载集群证书")

- [清理集群磁盘](https://help.aliyun.com/zh/ack/ack-managed-and-ack-dedicated/user-guide/delete-a-cluster-1 "清理集群磁盘")

- [删除集群](https://help.aliyun.com/zh/ack/ack-managed-and-ack-dedicated/user-guide/delete-a-cluster-1?spm=a2c4g.11186623.0.0.13173822Lt9eNf "删除集群")
