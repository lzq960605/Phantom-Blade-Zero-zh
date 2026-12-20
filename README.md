# 影之刃零 · PS5 菜单简体中文补丁

[Ghozt910 原项目](https://github.com/Ghozt910/Phantom-Blade-Zero) · [英文说明](README.en.md) · [中文词表](zh-CN/strings.json) · [功能对照](FEATURE-STATUS.md)

本分支为上游 **v1.0.0** 提供简体中文菜单源码补丁。适配目标为 **PPSA34579 / 01.304.642**。上游开发测试使用 PS5 固件 13.60。中文版本尚未在主机上验证字体和排版。

| 页面 | 内容 |
| --- | --- |
| 角色 | 生命、煞气、精华、残火与异常状态 |
| 战斗 | 攻击、防御、武器切换与格挡 |
| 背包 | 残尘、药品、装备、武器与材料列表 |
| 移动 | 跑跳、飞行和位置操作 |
| 材料子页 | 32 种强化材料、9 种成长道具、21 种任务物品 |
| 设置 | 卸载菜单 |

## 获取中文源码

上游将源码单独放在[发行页](https://github.com/Ghozt910/Phantom-Blade-Zero/releases/tag/v1.0.0)。下载其中的 `PhantomBladeZero-v1.0.0-source.zip` 并解压。上游预编译 ELF 仍是英文版。

在本分支根目录执行以下命令，将示例路径换成解压后的实际路径。输出目录必须尚不存在。

```sh
python zh-CN/translate.py "PhantomBladeZero/priority" "中文补丁"
```

将生成目录中的四个文件按相对路径合并到源码副本的 `PhantomBladeZero/priority`，保留 `original-preview` 子目录。然后按[构建说明](BUILDING.md)重新生成界面。词表可编辑，转换器会核对源文件版本，原始文件不会被直接覆盖。

本次翻译覆盖菜单、选项说明和物品选择器。专名为社区暂译，后端通知、日志和图片内文字保留原文。部分功能仍属实验性，写入成功不代表实际效果已验证。使用物品或成长功能前请备份存档。

[按键及注意事项](HOW-TO-LOAD.md) · [更新记录](RELEASE-NOTES.md) · [致谢](CREDITS.md) · [第三方声明](THIRD-PARTY-NOTICES.md) · [许可证](LICENSE)

## 上游英文版预览

![原版主菜单](main-menu.png)

[观看 41 秒菜单演示](https://github.com/user-attachments/assets/79641895-4af7-4c1c-8678-884e695c4c48) · [支持原作者 Ghozt910](https://ko-fi.com/ghozt910)

项目代码采用 GPL-3.0-or-later，第三方资源遵循各自条款。此项目与游戏开发商及平台方无隶属关系。
