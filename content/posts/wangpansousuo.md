---
title: "一键搭建网盘资源搜索【教程】"
slug: "wangpansousuo"
date: "2024-08-24T18:12:00+08:00"
draft: false
categories: ["yuanma"]
views: 959
---
![](https://img.inurl.link/i/58eb5aea-ffbd-4f9a-a7b6-89bba7fe66c6)



介绍



这是一个基于vue、nuxt.js的网盘搜索项目，目的实现人人都可以拥有自己的网盘搜索网站，可在Vercel 上部署，也支持Docker部署



Github：https://github.com/unilei/aipan-netdisk-search



演示：https://duanju.aipan.me/



###准备工作：



**一、域名

二、服务器**

推荐阿里云、腾讯云或腾讯云这样的厂商的服务器，比较稳定。



阿里云服务器：https://iil.ink/aliecs

腾讯云服务器：https://iil.ink/tengxuncvm



###在Vercel 部署

```

1. fork 项目

2. 在 [Vercel] 官网点击 [New Project]

3. 点击 [Import Git Repository] 并选择你 fork 的此项目并点击 [import]

4. 然后直接点 [Deploy] 接着等部署完成即可

```



###Docker执行

docker cli



    docker build \

      --build-arg ADMIN_USER=your_admin_user \

      --build-arg ADMIN_PASSWORD=your_admin_password \

      --build-arg ADMIN_EMAIL=your_admin_email \

      --build-arg JWT_SECRET=your_jwt_secret \

      --build-arg DATABASE_URL=your_database_url \

      -t unilei/aipan-netdisk-search:latest .



例子



    docker build \

      --build-arg ADMIN_USER=aipan \

      --build-arg ADMIN_PASSWORD=aipan123 \

      --build-arg ADMIN_EMAIL=<aipan@email.com> \

      --build-arg JWT_SECRET='aipannetdisk' \

      --build-arg DATABASE_SCHEMA="你创建的schema" \

      --build-arg "DATABASE_URL=postgresql://数据库用户名:数据库密码@你的服务器ip:5432/数据库名字?schema=你创建的schema&pgbouncer=true&connect_timeout=15" \

      -t unilei/aipan-netdisk-search:latest .



运行



    docker run -p 3000:3000 unilei/aipan-netdisk-search:latest



停止



    docker stop unilei/aipan-netdisk-search:latest



###Docker-compose

编译



    docker compose build



运行



    docker compose up -d



停止



    docker compose down



###1. 克隆项目



    git clone https://github.com/unilei/aipan-netdisk-search.git



###2. 安装依赖



    # npm

    npm install

    

    # pnpm

    pnpm install

    

    # yarn

    yarn install



###3. 设置prisma



    npx prisma generate

    npx prisma migrate deploy



###4. 运行到浏览器



    # npm

    npm run dev

    

    # pnpm

    pnpm run dev

    

    # yarn

    yarn dev



###5. 在浏览器打开 http://localhost:3001



![](https://img.inurl.link/i/ed88a4c5-34f2-47fb-8c1c-17379b6a45fb)



不仅可以搜索，还可以在线观看。



![](https://img.inurl.link/i/937fce9d-e971-4dd5-af4b-2d768e196155)



###扩展阅读：

如果你喜欢折腾，那么下面的几款教程可能适合你。

####【[迅雷下载“学习资料”的教程](https://inurl.top/archives/xiazaixuexiziliao/ "迅雷下载“学习资料”的教程")】

####【[Netflix使用教程及玩法！](https://inurl.top/archives/netflixjiaocheng/ "Netflix使用教程及玩法！")】

####【[国内如何观看迪士尼Disney+视频？](https://inurl.top/archives/Disney/ "国内如何观看迪士尼Disney+视频？")】



如果你不喜欢折腾，那么下面的几款教程可能适合你。

####【[5折！爱奇艺、优酷会员、腾讯视频会员、京东Plus会员低至5折优惠购买攻略！](https://inurl.top/archives/shipinvip/ "5折！爱奇艺、优酷会员、腾讯视频会员、京东Plus会员低至5折优惠购买攻略！")】

####【[免费看电视剧、电影的APP，无广告（附下载地址）](https://blog.gaomeluo.com/archives/mianfeishipinapp/ "免费看电视剧、电影的APP，无广告（附下载地址）")】

####【[安卓电视盒子应用合集（附下载地址）](https://blog.gaomeluo.com/archives/dianshihezi/ "安卓电视盒子应用合集（附下载地址）")】
