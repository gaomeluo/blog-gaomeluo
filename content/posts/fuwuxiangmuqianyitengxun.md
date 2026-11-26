---
title: "【教程】如何把其他服务商的服务器项目迁移到腾讯云服务器上？"
slug: "fuwuxiangmuqianyitengxun"
date: "2023-08-12T18:22:00+08:00"
draft: false
categories: ["yuanma"]
views: 1397
---
###操作场景

本文为您介绍如何把其他服务商的服务器项目迁移到腾讯云服务器上。



###前提条件

离线迁移需要腾讯云对象存储（COS）的支持，获取目前 COS 支持的地域可参考 COS可用地域，请确保您所在地域在支持范围内。

###准备事项

> 注意：目前腾讯云的服务迁移支持的镜像格式有：qcow2，vpc，vmdk，raw。建议使用压缩的镜像格式，可以节省传输和迁移的时间。

上传镜像的 COS 地域需要与您将迁入的云服务器地域保持一致。



离线迁移时，上传的镜像文件不能大于需要迁入的盘容量。若镜像文件为50G，则迁入实例的系统盘最小为50G。



1）请根据镜像制作文档制作一份需要迁移服务器的镜像文件。

- Windows 系统请参考 [Windows镜像制作文档](https://cloud.tencent.com/document/product/213/17815?fromSource=gwzcw.1293314.1293314.1293314&cps_key=ff47a5bb6fc88a1b3721636857446f74 "Windows镜像制作文档")。

- Linux 系统请参考 [Linux镜像制作文档](https://cloud.tencent.com/document/product/213/17814?fromSource=gwzcw.1293314.1293314.1293314&cps_key=ff47a5bb6fc88a1b3721636857446f74 "Linux镜像制作文档")。



2）将制作的镜像文件上传到 COS。

- 由于镜像文件一般较大，网页上传容易断线，建议使用 COSCMD 上传镜像，操作详情请参考 [COSCMD工具文档](https://cloud.tencent.com/document/product/436/10976?fromSource=gwzcw.1293314.1293314.1293314&cps_key=ff47a5bb6fc88a1b3721636857446f74 "COSCMD工具文档")。



3）获取镜像上传的 COS 地址。

- 在 [对象存储控制台](https://console.cloud.tencent.com/cos/bucket "对象存储控制台") 中，找到您刚刚上传好的镜像文件，并查看文件信息，获取文件链接。



4）准备需要迁入的云服务器（CVM）。 >>[点此前往购买](https://inurl.link/txmiaosha "点此前往购买")



###操作步骤

####离线实例迁移

1、登录 [云服务器控制台](https://console.cloud.tencent.com/cvm/overview "云服务器控制台")。

2、在左侧导航中，单击【服务迁移】>【离线实例迁移】。如下图所示：



![](https://img.inurl.link/i/92316f70-e462-4764-9a2e-7cccb4bed1fc)



3、单击【新建实例迁移】。

4、在弹出的“新建离线实例迁移”窗口中，准备并确认建立好迁入准备，单击下一步。

5. 选择所在地域，填写任务名称、COS 链接和需要迁入的云服务器等迁入配置信息。如下图所示：



![](https://img.inurl.link/i/1714e979-d7f6-4f8a-9609-3ddb4934ae5b)



6.单击完成，即可成功建立迁移任务。

迁移过程中您可退出或关闭 “服务器迁移” 页面，并可随时返回该页面查看迁移任务进度。
