---
title: "wordpress：使用Cachify插件解决wordpress站waiting ttfb时间过长"
slug: "wpcachify"
date: "2024-09-11T18:59:00+08:00"
draft: false
categories: ["yuanma"]
views: 820
---
上一期，我们讲到《[wordpress性能优化方案 全面提升wordpress打开速度](https://blog.gaomeluo.com/archives/wpyouhua/ "wordpress性能优化方案 全面提升wordpress打开速度")》。其中一项是如何使用Cachify插件，来提高wordpress网站的速度。



###Cachify插件使用方法



####配置方法:

配置方法非常简单，这里缓存方式推荐使用Mencached。（使用的前提需求服务器安装Mencached，参考教程：【[wordpress建站，如何对服务器进行优化？](https://blog.gaomeluo.com/archives/wpfuwuqiyouhua/ "wordpress建站，如何对服务器进行优化？")】）



![](https://img.inurl.link/i/7cb539ea-71a1-44b3-bfa5-4aab93697300)



####伪静态规则:

插件内选项配置好之后，需要在 Nginx 站点伪静态中 添加下边的规则。



然后重启Nginx 服务，即可生效。



    location ~ / {

    error_page 404 405 = @nocache;

    

    if ( $query_string ) {

    return 405;

    }

    if ( $request_method = POST ) {

    return 405;

    }

    if ( $request_uri ~ "/wp-" ) {

    return 405;

    }

    if ( $http_cookie ~ (wp-postpass|wordpress_logged_in|comment_author)_ ) {

    return 405;

    }

    

    default_type text/html;

    add_header X-Powered-By Cachify;

    set $memcached_key $host$uri;

    memcached_pass localhost:11211;

    }

    

    location @nocache {

    try_files $uri $uri/ /index.php?$args;

    }



####查看方法:



![](https://img.inurl.link/i/23b20ffd-b039-447b-8492-657981cf3b18)



###Cachify插件下载地址：



**夸克**：https://pan.quark.cn/s/0f87cf0c7b04



**迅雷**：https://pan.xunlei.com/s/VOefUJ91Nk4q1tULmHFzztFSA1?pwd=xymk# 



当然，针对wordpress网站性能的优化，远不止这些，为了提高wordpress的打开速度，你还需要进行下面几项优化：

【[wordpress如何使用阿里云CDN加速网站? ](https://blog.gaomeluo.com/archives/wpalicdn/ "wordpress如何使用阿里云CDN加速网站? ")】

【[wordpress站如何用阿里云OSS做动静分离?](https://blog.gaomeluo.com/archives/wpalioss/ "wordpress站如何用阿里云OSS做动静分离?") 】

【[wordpress建站，如何对服务器进行优化？](https://blog.gaomeluo.com/archives/wpfuwuqiyouhua/ "wordpress建站，如何对服务器进行优化？")】

【[wordpress真正静态化插件WP Fastest Cache如何设置使用](https://blog.gaomeluo.com/archives/wpwfc/ "wordpress真正静态化插件WP Fastest Cache如何设置使用")】

【[wordpress如何开启Memcached缓存来加速网站？](https://blog.gaomeluo.com/archives/wpmemcached/ "wordpress如何开启Memcached缓存来加速网站？")】
