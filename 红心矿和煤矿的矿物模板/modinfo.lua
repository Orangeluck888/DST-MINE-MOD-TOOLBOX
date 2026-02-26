name = "󰀒 Lets Rocking Stone! 󰀒" -- Mod的名字
author = "lofling0" -- 作者名
description = [[

心之石在饥荒大陆诞生了...它会发生一些什么故事呢？

煤矿出现了，煤老板在哪里？

感谢煞天为我画了红心矿的三个形态以及红心石的三种不同放置方式。

必读：这个MOD必须重建一个新世界才能触发自然生成的矿物！

]] -- Mod描述

version = "0.2" -- Mod版本，可以自由设定任何值，但如果要更新自己的Mod，就必须和已经上传的Mod版本有差别。
forumthread = "" -- Mod在klei论坛的地址，没有可以留空，但不可删除
api_version = 10 -- Mod的API版本，当前联机版固定为10

dst_compatible = true -- 兼容联机版，因为我们是做联机版Mod，所以此项为true
all_clients_require_mod = true -- 要求所有客户端都下载此Mod。当有需要发送给客户端的自定义数据时，此项为true。所谓自定义数据有两类，一是自定义动画和图片，二是自定义的网络变量。

icon_atlas = "modicon.xml" -- Mod的图标xml文档路径，需要有对应文件存在，否则Mod图标会显示为空白。
icon = "modicon.tex" -- Mod图标文件名称


server_filter_tags = { ""
} -- 服务器过滤标签，会在其他人使用标签筛选功能时起作用，标签可以写英文也可以写中文，可以添加多个标签。

 configuration_options =
{

	{
		name = "redheart_regions",
		label = "红心矿刷新地区",
		hover = "选择矿石的刷新地点",
		options =
		{
			{description = "石头地区(默认)", data = 1},
			{description = "石头地区+沼泽地区", data = 2},
			{description = "石头+沼泽+森林", data = 3},
			{description = "几乎任何地方", data = 4},
		},
		default = 1,
	},

	{
		name = "redheart_rate",
		label = "红心矿刷新速率",
		hover = "选择矿石的刷新数量",
		options =
		{
			{description = "超级稀有", data = 0.3},
			{description = "稀有", data = 0.6},
			{description = "默认", data = 1.5},
			{description = "比默认多一点", data = 1.8},
			{description = "很多", data = 2.0},
			{description = "超级多", data = 3.0},
		},
		default = 1.5,
	},
	{
		name = "coal_regions",
		label = "煤矿刷新地区",
		hover = "选择矿石的刷新地点",
		options =
		{
			{description = "石头地区(默认)", data = 1},
			{description = "石头地区+沼泽地区", data = 2},
			{description = "石头+沼泽+森林", data = 3},
			{description = "几乎任何地方", data = 4},
		},
		default = 1,
	},

	{
		name = "coal_rate",
		label = "煤矿刷新速率",
		hover = "选择矿石的刷新数量",
		options =
		{
			{description = "超级稀有", data = 0.3},
			{description = "稀有", data = 0.6},
			{description = "默认", data = 1.5},
			{description = "比默认多一点", data = 1.8},
			{description = "很多", data = 2.0},
			{description = "超级多", data = 3.0},
		},
		default = 1.5,
	},
	
}