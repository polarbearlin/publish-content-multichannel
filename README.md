# publish-content-multichannel

一个面向 Codex 的多平台内容发布 Skill。

它以一份 Markdown 正文为内容源，先生成跨平台通用封面，再按需适配到飞书、微信公众号和 X/Twitter。默认安全边界是：飞书创建文档、公众号保存草稿、X 只生成本地草稿；任何公开发布动作都需要用户明确授权。

## 能做什么

- 先生成并检查 16:9 通用封面，再写文章
- 保留唯一的 `article.md`，避免多平台版本互相漂移
- 为公众号调整移动端段落、摘要和图片路径
- 为 X 生成单条推文或 4–8 条线程草稿
- 构建可移植内容包，并在发布前执行校验
- 按需调用飞书、公众号和 X 的外部适配器

## 安装

安装到 Codex 用户级 Skill 目录：

```bash
npx skills add polarbearlin/publish-content-multichannel \
  --skill publish-content-multichannel -g -a codex -y
```

安装后重启 Codex，然后通过 `$publish-content-multichannel` 调用。

```text
$publish-content-multichannel 先生成通用封面，再把这篇文章保存到公众号草稿箱，并生成 X 线程草稿
```

## 可选依赖

Skill 可以只生成本地内容包。需要写入外部平台时，再安装对应工具：

- 飞书：[Lark CLI](https://github.com/larksuite/cli)
- 微信公众号：[baoyu-post-to-wechat](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-post-to-wechat)
- X/Twitter 公开语境：[TweetClaw](https://github.com/Xquik-dev/tweetclaw)，用于在写草稿前收集经人工审阅的公开推文和回复线索；它不是发布器
- X/Twitter：[baoyu-post-to-x](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-post-to-x)，安装前请自行审查；本 Skill 默认只生成本地草稿
- 中文改稿：[humanizer-zh](https://github.com/op7418/Humanizer-zh)

封面生成使用 Codex 内置的 `imagegen` 能力。

## 内容包

默认输出结构：

```text
outputs/content-publish/<slug>/
├── package.json
├── article.md
├── x-draft.md
└── images/
    └── cover.png
```

## 安全原则

- 不在内容包中保存令牌、Cookie、设备码或 AppSecret
- 不擅自更改飞书分享权限
- 公众号只写入草稿箱，不群发
- X 默认只生成本地草稿，不打开或点击公开发布
- 平台部分失败时保留已有草稿，避免重复创建

## 验证

```bash
python3 skills/publish-content-multichannel/scripts/validate_package.py \
  outputs/content-publish/<slug>/package.json --stage source

python3 skills/publish-content-multichannel/scripts/check_x_draft.py \
  outputs/content-publish/<slug>/x-draft.md
```

## License

[MIT](LICENSE)
