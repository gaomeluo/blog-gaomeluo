---
title: "只需一个指令，让 OpenClaw 安排 TRAE 干活"
slug: "OpenClaw-ganhuo"
date: "2026-06-09T23:34:00+08:00"
draft: false
categories: ["yuanma"]
views: 411
---
一句话远程指挥TRAE干活，解放你的双手！来看看开发者如何通过OpenClaw轻松实现远程任务调度。



####核心内容：

1. OpenClaw与TRAE的协同工作原理

2. 配置前的必要准备条件

3. 一句话指令实现远程任务调动的具体操作步骤



今天为大家带来一个 TRAE 友自己的实践，看他是如何通过一个指令，就安排 TRAE 帮他干活的～



##一、方案介绍



在开始之前，我们先简单理解一下这个方案。



- OpenClaw：你可以把它想象成一个超级聪明的大脑，一个全能的 AI 助手。它能理解你的话，帮你思考和决策。



- TRAE：这则是一个任劳任怨的“动手专家”，一个安装在你电脑里的 AI 驱动的集成开发环境（IDE）。它熟悉你电脑里的所有文件和项目，能真正地编写代码、执行任务。



- TRAEClaw 插件（来自 TRAE 友开发），就像连接大脑和双手的“神经”。它的作用，就是把你在任何地方（例如飞书）对 OpenClaw 下达的命令，精准地“翻译”并传递给你自己电脑里的 TRAE，让 TRAE 这个最熟悉你工作环境的“本地专家”来完成实际操作。



**整个过程就像这样：你（在任何地方） → 对话 OpenClaw → TRAEClaw 插件（传递指令） → 你电脑上的 TRAE（执行任务）**



##二、配置前准备工作



在正式开始配置之前，你需要保证自己完成了以下操作：



- 你的机器上已经安装 TRAE 国际版（https://www.trae.ai/）

<这个网站你要是打不开，不妨看一下这篇文章**《[魔戒VPN——节点多、速度快、稳定，推荐！！！](https://inurl.top/archives/mojie/ "魔戒VPN——节点多、速度快、稳定，推荐！！！")》**>



- 至少完成过一次 TRAE 登录



- 已经配置好可用的 OpenClaw（这个部分可以参考之前的教程：[【教程】手把手教你在云服务器上安装openclaw](https://blog.gaomeluo.com/archives/openclaw/ "【教程】手把手教你在云服务器上安装openclaw")）



##三、一句话配置



只需要对你的 OpenClaw 发出一句指令，对，就是这么简单。



如果你还没有将 OpenClaw 对接到 飞书，你也可以直接在 OpenClaw 的对话页面（`http://xxx.xxx.xxx:1878`）发出指令，如果你配置了飞书，你可以直接在飞书聊天框发出这句指令。（参考教程：[【教程】手把手教你OpenClaw对接飞书教程](https://blog.gaomeluo.com/archives/openclaw-feishu/ "【教程】手把手教你OpenClaw对接飞书教程")）



> 

请先阅读 https://github.com/firerlAGI/TraeClaw 仓库里的 AgentS.md 和 AI_INSTALL.zh-CN.md， 然后在 macOS 上通过 npm 安装并启用 TRAEclaw（TRAE-ide）， 验证 openclaw plugins info TRAE-ide 和 openclaw config validate， 提醒我重启 OpenClaw Gateway，再执行一次 TRAE_status，并告诉我接下来怎么用 TRAE_delegate。



通过飞书部署的 OpenClaw 发出



![](https://img.inurl.link/i/26d21e91-1ff3-4dac-a864-888b9a461f67)



通过 OpenClaw 后台发出



![](https://img.inurl.link/i/9764f5c7-85b9-4858-9fa2-01013b3c9834)



> **特别说明**：如果在使用过程中遇到问题可以直接让你的 OpenClaw 帮你修复。自然语言对话即可。



##四、安装后展示



因为 OpenClaw 的可玩性和高权限，无论是本地、飞书、discord，都能通过这个插件调用电脑上的的 TRAE IDE。



> 因为 OpenClaw 的可玩性和高权限，无论是飞书、discord，都能通过这个插件调用TRAE IDE。



> 数据安全也很重要，这个要时刻记得！数据安全也很重要，这个要时刻记得！



![](https://img.inurl.link/i/2b5fdc56-68e7-4280-b9ac-fa82a4c36542)



![](https://img.inurl.link/i/d9809922-6c4c-409a-835c-4954fbeba395)



####案例一：用 OpenClaw 指挥 TRAE 制作一个官方论坛前端网页



提示词如下：

> 使用TRAE模仿`https://forum.TRAE.cn/` 这个网站，开发一个静态网页。注意在TRAE- project 这个文件夹中进行开发。



####案例二：用飞书指挥 OpenClaw 作为项目经理，不断打磨案例一中的论坛前端



提示词如下：

> 现在任命你为这个项目的项目经理 不断打磨这个前端页面的项目，直到和`https://forum.trae.cn/` （这个是TRAE的中文社区）做到一致，遇到问题及时向我报告。



模仿的前端页面，该说不说，还是挺还原的



![](https://img.inurl.link/i/697490db-e5f4-4696-ac7e-1b5dce29ae72)



你也可以告诉你的 OpenClaw：



> “让 TRAE 给刚才那个网页加一个更好看的导航栏。”



> “让 TRAE 调整一下字体和颜色，风格要更活泼一点。”



##五、TRAEClaw GitHub包地址



####项目地址

GitHub 仓库：`https://github.com/firerlAGI/TraeClaw`



<这个网站你要是打不开，不妨看一下这篇文章**《[魔戒VPN——节点多、速度快、稳定，推荐！！！](https://inurl.top/archives/mojie/ "魔戒VPN——节点多、速度快、稳定，推荐！！！")》**>



目前，这个插件会优先适配 macOS 端。这背后主要并不是功能取舍的问题，而是出于稳定性和复现成本的综合考虑。



相较而言，macOS 在 TRAE IDE 的启动方式、调试端口、窗口管理、路径结构以及自动化行为等方面，都表现出更高的一致性。这样的系统环境，更有利于问题定位、链路调试和方案收敛，也更容易打磨出一条稳定、可控、可复现的接入路径。



#####更多OpenClaw的玩法

#####关注教程：[玩转OpenClaw丨OpenClaw手把手的教程合辑](https://blog.gaomeluo.com/archives/wan-OpenClaw/ "玩转OpenClaw丨OpenClaw手把手的教程合辑")
