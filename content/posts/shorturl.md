---
title: "如何在线生成自己的短网址，可自定义域名 可统计点击数"
slug: "shorturl"
date: "2024-08-30T15:37:00+08:00"
draft: false
categories: ["yuanma"]
views: 12556
---
很多网友在网上通过短网址发布信息时，无法统计是通过哪个渠道点击。



今天分享一个程序，这款程序不仅可以生自定义的短网址，还可以统计点击信息。



#### PS：

其实，用自己的域名不仅可以显得出逼格，其实更重要的是为了更好的统计转化。*短网址，重要的是短，所以建议注册个短的域名*



### 简介



YOURLS是一款使用PHP+Mysql开发的短链接程序，相比公共短网址好处是数据掌握在自己手中，可控性更高。



### 截图

![shorturl-1.png](https://img.inurl.link/i/9fc5daf2-8c61-44ae-8524-ff850f7274b2)



![shorturl-2.png](https://img.inurl.link/i/1d2a8a80-f6a9-421a-85f7-6491664fd699)

### 准备

####1、域名

域名尽量选择那些特别短的域名，如果实在是没有，可以选择一些稀有后缀的域名，这样比较短的域名还是有很多的。



比如我的域名：https://inurl.link/ 就感觉比较短，这样也有利于生成比较短的短网址。



现在的域名前面都有小锁，也就是ssl证书，这里推荐一个【[轻松搞定SSL证书自动续签，解决免费证书每3个月失效问题](https://blog.gaomeluo.com/archives/xuqianssl/ "轻松搞定SSL证书自动续签，解决免费证书每3个月失效问题")】，因为国内厂子的免费ssl证书现在都是3个月的免费期，换起来很麻烦。



####2、服务器

购买云服务器，分2种情况。一种是购买国内服务器，另一种是购买国外服务器。



具体参考这篇文章：**[如何购买便宜、稳定、速度快的云服务器？](https://inurl.top/archives/yunfuwuqi/)**



### 安装教程



#### 1、下载

YOURLS免费开源，可以在Github下载最新版本（`https://github.com/YOURLS/YOURLS/releases`）

，解压后放到站点根目录，并将config-sample.php更名为config.php。

（这个GitHub网站，有可能你打不开，怎么解决呢？→[传送门](https://inurl.top/archives/mojie/ "传送门")）



（安装宝塔控制面板建站，可参考教程：https://blog.gaomeluo.com/archives/anzhuangbt/ ）



####2、配置MySQL数据库



需要先新建一个MySQL数据库，并设置好账号、密码（略过），然后修改user/config.php配置文件，填写正确的MySQL信息，配置信息如下。



    #数据库用户名

    define( 'YOURLS_DB_USER', 'xxxxxx' );

     

    #数据库密码

    define( 'YOURLS_DB_PASS', 'xxxxxx' );

     

    #数据库名

    define( 'YOURLS_DB_NAME', 'xxxxxx' );

     

    #数据库连接地址

    define( 'YOURLS_DB_HOST', 'localhost' );

     

    #数据库表前缀，一般保持默认

    define( 'YOURLS_DB_PREFIX', 'yourls_' );

	

#### 3、设置用户名密码

修改config.php里的用户名和密码

    

    #设置用户名和密码，可设置多个用户

    $yourls_user_passwords = array(

            'username' => 'password',

            // 'username2' => 'password2',

            // You can have one or more 'login'=>'password' lines

            );

#### 4、其它设置

    #设置站点域名

    define( 'YOURLS_SITE', 'http://demo.com' );

    #GMT时间偏移

    define( 'YOURLS_HOURS_OFFSET', '-5' );

    #是否私有

    define( 'YOURLS_PRIVATE', 'true' );

    #设置cookie，可访问https://api.yourls.org/services/cookiekey/1.0/ 生成

    define( 'YOURLS_COOKIEKEY', 'qQ4KhL_pu|s@Zm7n#%:b^{A[vhm' );



#### 5、设置伪静态



YOURLS默认已经内置Apache .htaccess规则，如果是Apache服务器且开启了伪静态支持一般不用在设置，如果您使用的Nginx，请添加下面的规则，并重载Nginx。



    location / {

        try_files $uri $uri/ /yourls-loader.php?$args;

    }



#### 6、设置中文

YOURLS默认是英文界面，不方便操作，看到有网友提供了汉化，访问yourls-zh_CN下载汉化包：`https://github.com/guox/yourls-zh_CN/archive/master.zip`，并解压到user/languages目录，然后修改user/config.php,将下面的代码添加到config.php里，并保存。



    #启用中文

    define( 'YOURLS_LANG', 'zh_CN' );



#### 7、访问测试

完成以上配置后访问`http://domain.com/admin`完成初安装，然后输入步骤3中设置的账号、密码就可以登录了。



我的已经搭建好了，欢迎测试一下：

##测试地址：https://inurl.link/aliyunxiaozhan



####扩展阅读：

【[【图文】云服务器如何安装宝塔面板？](https://blog.gaomeluo.com/archives/anzhuangbt/ "【图文】云服务器如何安装宝塔面板？")】

【[【教程】云服务器安装1Panel服务器运维管理面板](https://blog.gaomeluo.com/archives/1Panel/ "【教程】云服务器安装1Panel服务器运维管理面板")】

【[【教程】怎样搭建https网站？](https://blog.gaomeluo.com/archives/btanzhuanghttps/ "【教程】怎样搭建https网站？")】

【[【教程】如何安装wordpress网站程序？](https://blog.gaomeluo.com/archives/anzhuangwordpress/ "【教程】如何安装wordpress网站程序？")】

【[如何将1个项目部署到多台服务器上？](https://blog.gaomeluo.com/archives/xmbsdfwq/ "如何将1个项目部署到多台服务器上？")】
