---
title: 【教程】给绿联NAS装个WorkBuddy，公司VS家里两不误
date: 2026-12-11
slug: nas-workbuddy
categories: ["yuanma"]
tags: ["NAS"]
draft: false
---

最新方案《[**【教程】NAS + workbuddy 打造的全场景 AI 办公工作台**](https://blog.gaomeluo.com/archives/nas-ai-workbuddy/)》

下面的方案会问题，还会经常卡的无法工作，而且IP不好记，推荐用上面的这个方案。

----------------------

我之前用的是群晖，后来懒得折腾了，改成绿联NAS，唯一目的就是看片和同步盘功能。使用频率比较低，大多数的性能处于吃灰状态（16G内存常年闲着一半以上），所以想着怎么给它最大化利用起来，就琢磨着给它找个实时能干活的AI助手。

众所周知，基本上所有的NAS都不支持workbuddy以及其他类似的大厂AI智能体。（除了一些开源的虾类，但是这类虾不好用，不符合国人的习惯。）

试过虚拟机套Debian再装WorkBuddy，能用，但卡。多一层虚拟化，6G内存直接被吃掉，远程桌面操作起来一顿一顿的。后来发现绿联系统本身就是Debian 12，干脆直接装在宿主机上，和绿联系统平级，不影响绿联原来的系统使用。流畅多了，内存也省下来。

![](https://img.inurl.link/i/511c2742-86af-4662-8573-ec8bebb945c7)

这篇就写直装的过程。我踩过的坑都标在对应步骤里了，能少走弯路就少走。

## 一、准备什么
### 1、一台绿联NAS
我是DX4600，16G内存版。UGOS Pro系统。其他UGOS Pro机型（DX4600 Pro、DXP系列）底子一样，流程通用。内存建议8G以上，4G也能装，但桌面会紧张（我自己给它单独加了内存条）。

![](https://img.inurl.link/i/04899bfe-4385-46b5-8a8d-9a16d8926fa4)

### 2、一根网线/同一个局域网
安装要在电脑SSH连进NAS操作，电脑和NAS得在同一个路由器下。后面配好远程桌面，在外面也能连。

### 3、一个SSH工具
Windows用FinalShell、Xshell、Termius都行。Mac或Linux直接开终端。
### 4、一颗能折腾的心
说真的，这一步最重要。装系统层软件不像Docker删了重来那么轻松，要有心理准备。不过我全程没碰绿联的核心服务，步骤走下来是安全的。

## 二、开启SSH
绿联默认把SSH关着，得手动打开。
网页登录你的NAS后台，进「控制面板 → 终端机」，把「启用SSH」勾上。密码设成你NAS的管理员密码。

![](https://img.inurl.link/i/fb6223fb-17e1-4414-a7cd-08d8ec9be26b)

这里有个坑：那个「自动关闭」默认可能是10分钟后关闭SSH。装桌面要下载几百MB，10分钟根本不够。把它改成「长期有效」，装完再改回来。

## 三、连进NAS，摸清底子
打开你的SSH工具，填NAS的IP、端口22、账号密码，连进去。
先跑一遍这个，确认环境：
```
cat /etc/os-release | grep PRETTY
uname -m
free -h | head -2
```
我这边输出是Debian 12、x86_64、15G内存。你的应该是同样的结果。这就是能直装的前提：绿联系统本身就是个Debian。

```
bash
python "D:/AI-work/解决疑难杂症/nas.py" "echo '===系统==='; cat /etc/os-release 2>/dev/null | head -6; echo '===架构==='; uname -m; echo '===内核==='; uname -r; echo '===包管理==='; which apt apt-get dpkg yum rpm 2>/dev/null; echo '===Node==='; which node npm 2>/dev/null; node -v 2>/dev/null; echo '===图形组件==='; which Xorg xrdp startxfce4 weston 2>/dev/null || echo 无图形组件; echo '===内存==='; free -h | head -2; echo '===CPU核数==='; nproc; echo '===根分区==='; df -h / | tail -1; echo '===Docker==='; docker --version 2>/dev/null; echo '===已装WorkBuddy==='; which workbuddy codebuddy 2>/dev/null || echo 未装" 2>&1 | head -60
===系统===
PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
NAME="Debian GNU/Linux"
VERSION_ID="12"
VERSION="12 (bookworm)"
VERSION_CODENAME=bookworm
ID=debian
===架构===
x86_64
===内核===
6.18.15
===包管理===
/usr/bin/apt
/usr/bin/apt-get
/usr/bin/dpkg
===Node===
/usr/bin/node
v18.20.4
===图形组件===
/usr/bin/Xorg
无图形组件
===内存===
               total        used        free      shared  buff/cache   available
Mem:            15Gi       9.5Gi       797Mi       268Mi       6.6Gi       6.0Gi
===CPU核数===
4
===根分区===
overlay          19G  2.2G   16G  13% /
===Docker===
Docker version 29.6.2, build dfc4efb
===已装WorkBuddy===
未装
```

如果sudo要密码，先测一下：
```
echo 你的密码 | sudo -S whoami
```
输出root就说明有管理员权限，后面才能装东西。
## 四、装图形桌面和远程桌面
NAS没有桌面，WorkBuddy客户端要跑起来，得先给它装个桌面环境。我选XFCE，轻，不吃资源。

先更新软件源：
```
sudo apt-get update
```
绿联固件的apt源有点脏，直接装会报依赖错误（libopengl0版本冲突那一堆）。先修一下：
```
sudo apt-get --fix-broken install -y
```
然后装XFCE、远程桌面、中文字体、浏览器：
```
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y \
  xfce4 xrdp firefox-esr fonts-noto-cjk fonts-wqy-microhei dbus-x11
```
这一步下载几百MB，挂着等就行。我的机器大概三四分钟。装完可能又报一堆plymouth、upower的配置错误，别慌，那俩是系统组件跟绿联固件打架，桌面本身装好了。执意要清干净就跑：
```
sudo DEBIAN_FRONTEND=noninteractive dpkg --configure -a --force-confold
```
装完验证一下：
```
which startxfce4 xrdp firefox-esr
systemctl is-active xrdp
```
三个路径都能列出来，xrdp显示active，就OK了。

### 配一下远程桌面的中文和证书
设桌面启动脚本，让登录进去就是中文XFCE：
```
echo "startxfce4" > ~/.xsession
```
生成远程桌面的加密证书（不加这个手机客户端连不上）：
```
sudo rm -f /etc/xrdp/key.pem /etc/xrdp/cert.pem
sudo openssl req -x509 -nodes -newkey rsa:2048 -days 3650 \
  -keyout /etc/xrdp/key.pem -out /etc/xrdp/cert.pem \
  -subj "/C=CN/ST=Guangdong/L=Shenzhen/O=NAS/CN=你的NAS IP"
sudo chown root:ssl-cert /etc/xrdp/key.pem
sudo chmod 640 /etc/xrdp/key.pem
sudo usermod -aG ssl-cert xrdp
sudo systemctl restart xrdp
```
再把系统语言设成中文：
```
sudo update-locale LANG=zh_CN.UTF-8 LANGUAGE=zh_CN:zh LC_ALL=zh_CN.UTF-8
```
## 五、装WorkBuddy
去官网拿最新版的Linux安装包地址：
```
curl -s "https://www.workbuddy.cn/v2/update?platform=workbuddy-linux-x64-deb"
```
返回的JSON里有url字段。我写这篇时是5.11.8，链接大概长这样：
```
https://download.codebuddy.cn/workbuddy/saas/linux-x64-deb/WorkBuddy-linux-x64-deb-5.11.8.45417984-2cb2a2cb.deb
```
下载并安装（430MB，放家里宽带也就一两分钟）：
```
wget -O ~/workbuddy.deb "上面拿到的url"
sudo dpkg -i ~/workbuddy.deb
sudo apt-get --fix-broken install -y
```
装完验证：
```
which workbuddy
```
输出/usr/bin/workbuddy就对了。

### 配置中文和开机自启
写配置文件：
```
mkdir -p ~/.config/CodeBuddy/User
cat > ~/.config/CodeBuddy/User/settings.json <<'EOF'
{
  "locale": "zh-cn"
}
EOF
```
设开机自启：
```
mkdir -p ~/.config/autostart
cat > ~/.config/autostart/workbuddy.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=WorkBuddy
Exec=/usr/bin/workbuddy
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
EOF
```
这里有个细节：如果直接用root身份跑WorkBuddy，Exec那行要写成`Exec=/usr/bin/workbuddy --no-sandbox`，Electron在root下不加这个参数会拒绝启动。我用普通用户lixiaoxin跑，就不用加。
系统语言之前设过了，但当前会话还是英文，重新登录才生效。
## 六、连进去看看
电脑端按Win+R，输入mstsc，回车。计算机栏填NAS的IP（比如192.168.68.xxx），账号填你NAS的管理员账号，密码同上。

![](https://img.inurl.link/i/91268c7e-be9a-43d0-a4a7-294c1da8effa)

连进去应该看到中文的XFCE桌面，右上角托盘里WorkBuddy已经自己启动了。
![](https://img.inurl.link/i/2dd01ade-6313-420d-8f00-ab9ee6f61d7d)

第一次打开WorkBuddy要点登录。它会尝试拉起浏览器完成认证，这就是之前为什么要装Firefox。登录页如果一直转圈，多半是默认浏览器没设：
```
xdg-settings set default-web-browser firefox-esr.desktop
```
设完重启WorkBuddy再登录。

## 七、在外面也想连？配个内网穿透
局域网能用之后，你会发现出门就连不上了。NAS没有公网IP，想在外面用，得找个有公网地址的服务器做中转。
我用frp，服务端装在云服务器上。如果你服务器上已经有frps在跑（比如我在阿里云那台），千万别覆盖配置，直接复用就行。frp只是个小进程，监听独立端口，不碰你80/443的网站。
客户端装在NAS上：
```
sudo wget -O /usr/local/bin/frpc https://你的下载地址/frpc
sudo chmod +x /usr/local/bin/frpc
```
配置文件`/usr/local/etc/frpc.ini`：
```
[common]
server_addr = 你的服务器IP
server_port = 5443
token = 你服务器上的token

[nas-rdp]
type = tcp
local_ip = 127.0.0.1
local_port = 3389
remote_port = 63389
```
systemd托管，开机自启：
```
sudo cat > /etc/systemd/system/frpc.service <<'EOF'
[Unit]
Description=frp client
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
ExecStart=/usr/local/bin/frpc -c /usr/local/etc/frpc.ini
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now frpc
```
看日志确认隧道建起来了：
```
journalctl -u frpc -n 10
```
出现`start proxy success`就成了。

现在在外面打开远程桌面，计算机栏填服务器`IP:63389`，账号密码不变，就能连回NAS了。

手机装个「Microsoft 远程桌面」App，地址栏填同样的IP:端口。第一次连会弹证书警告，选「仍然连接」。自签证书第一次都会提示，正常。

## 八、几个坑，提前说
先说虚拟机还是直装。我两个都试过。虚拟机隔离更干净，但多吃一层资源，N5105这种U带桌面会明显卡。直装流畅，代价是绿联固件大版本升级时，系统层装的东西可能被重置。我遇到过一次，把安装命令存成脚本放在 NAS 的 `/volume1/` 下，重装十分钟搞定。你要是NAS平时负载轻，直装更划算。

SSH会自己关。绿联那个「自动关闭」是按时长的，装桌面时改成长期有效，装完记得改回去，安全。

手机连不上但Windows能连，十有八九是xrdp的TLS证书问题。按上面第四步生成证书、把私钥授权给xrdp用户读，手机客户端就认了。

WorkBuddy登录一直转圈，先检查浏览器。NAS这种环境里默认没浏览器，WorkBuddy拉不起来就卡在登录页。装Firefox，设默认，重启。

固件升级后桌面没了，照着第四、五步重装一遍。frpc配置在/usr/local/etc/，一般不会丢。
## 最后
装完之后我这台NAS终于不只是个硬盘柜了。SSH连进去让它跑脚本、整理文件、查资料，出门用手机远程桌面也能连回去。16G内存总算没白买。

这篇写到这份上，该踩的坑我都踩过了。你按步骤走，遇到卡住的地方对照第八节看一眼，基本都能解决。

WorkBuddy 有签到送积分活动，如果你的工作量少，免费的基本上够用，如果工作量大的话，**推荐用阿里云的Token plan，反正我用的比较顺手，最主要的是便宜**。

**阿里云的Token plan：https://inurl.link/aliyuntokenplan**

## 更多玩法
[【教程】nas怎样下载电影？（PT、BT一网打尽）](https://zhuanlan.zhihu.com/p/623175195)

[NAS如何安装迅雷套件实现远程下载](https://zhuanlan.zhihu.com/p/623461726)

[NAS上Emby的海报墙搜刮不出来怎么办？【解决方案】](https://inurl.top/archives/embyhaibao/)

[迅雷下载“学习资料”的教程](https://inurl.top/archives/xiazaixuexiziliao/)
