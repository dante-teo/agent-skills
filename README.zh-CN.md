# Agent Skills

[English](README.md) · 简体中文

| 技能 | 适用场景 |
| --- | --- |
| [Boy Scout](skills/boy-scout/SKILL.md) | 清理尚未提交的改动及其直接依赖，保留原有行为，包括出错时的表现。 |
| [Reshape](skills/reshape/SKILL.md) | 根据最新需求，重新整理多个文件中反复修改、打补丁后形成的实现。 |
| [Blender Production](skills/blender-production/SKILL.md) | 创建、优化或评审可编辑的 Blender 场景和动画，通过渲染图对比效果。 |

两款代码技能都需要主动调用。设计已经合适，只需局部清理时用 Boy Scout。需要重新考虑整体设计时用 Reshape。

## 安装

请使用 pnpm 和兼容的 Node.js 版本。本仓库验证过的 [Skills CLI](https://github.com/vercel-labs/skills) 1.5.22 要求 Node.js 22.20.0 或更高版本。

在要使用技能的项目目录中执行以下命令，即可为 Codex 安装全部三款技能。

```sh
pnpm dlx skills add dante-teo/agent-skills --agent codex --skill boy-scout reshape blender-production
```

只安装一款时，在 `--skill` 后保留对应名称即可。省略 `--agent codex` 可选择其他智能体。加上 `--global` 可供所有项目使用，`--yes` 可跳过确认提示。

要试用尚未发布的改动，请将 GitHub 仓库名换成本地仓库路径。

```sh
pnpm dlx skills add /path/to/agent-skills --agent codex --skill boy-scout
```

安装内容包括所选技能的指令、智能体配置，以及运行时需要的辅助脚本和参考资料。仓库测试、评估样例和 CI 配置都保留在技能包之外。

## 在 Codex 中使用

### Boy Scout

```text
用 $boy-scout 清理我还没提交的改动。保留现有的公开接口和异常行为，
并说明你验证了哪些情况。
```

[行为对比脚本](skills/boy-scout/scripts/probe.py) 需要 Python 3。检查 JavaScript 模块还需要 Node.js。智能体会在修改前后用相同的输入调用函数，对比返回值和异常。脚本也会改变嵌套字段，并组合两条无效记录，检查先触发哪个错误。

- 请使用少量模拟数据。脚本会导入模块并多次调用函数，临时 JSON 文件会记录输入、输出和错误详情。
- 只对结果稳定、可安全重复调用的函数使用脚本。涉及写文件、调用外部服务、复杂对象或其他编程语言时，应使用项目自身的测试，并隔离外部依赖。
- 对比通过只说明已检查的样例表现一致。请保留原有测试，覆盖其他行为。如果对比失败，先查看差异再决定是否接受重构。

### Reshape

```text
用 $reshape 统一整理 API 和界面中还没提交的改动。最新需求是，当用户
清空选择时，取消筛选。保留现有 API，不要改动无关代码。
```

请说明哪些最新决定取代了早期方案。Reshape 会检查已暂存、未暂存的改动及相关新文件，更新受影响的测试和文档，并保留未提交状态。

### Blender Production

确认可以运行 `blender --version`，或直接告诉智能体 Blender 可执行文件的路径。辅助脚本使用 Blender 自带的 Python。智能体需要能查看图片，才能评审渲染效果。

```text
用 $blender-production 做一个小巧的青瓷浓缩咖啡杯，带金边和心形拉花。
从上方检查杯把，再展示一张精修的斜侧视图。只用一个进程、两个 CPU 线程
和 384 像素的预览图。先不要进行全分辨率渲染。
```

修改现有场景时，请说明哪些内容要保留，以及修改后的文件要保存在哪里。

```text
用 $blender-production 改善 studio.blend 的灯光。保持相机和材质不变，
展示同一帧修改前后的对比，并将修改后的场景另存为新文件。
```

制作动画时，请说明希望观众先看到什么，提供已认可的参考作品，并注明时长限制。长期沿用的客户偏好可写进项目风格指南。如果只需要评审，请明确说明无需修改，并尽量提供带声音、可播放的预览。

```text
用 $blender-production 评审 teaser.mp4，不要修改文件。
展厅要保留热闹的氛围，展览日期也要让人一眼看清。
总时长保持六秒，哪里可以腾出时间让观众看清日期？
检查音效和动作是否同步，指出问题出现的具体时间。
```

技能会根据制作阶段选择相应的检查方法。

- **细化前**，按[美术指导](skills/blender-production/references/art-direction.md)检查视觉焦点，比较简化干扰元素前后的效果。按[环境搭建](skills/blender-production/references/environmental-construction.md)从其他角度检查支撑结构和预留空间。处理[头发、皮毛和纤维](skills/blender-production/references/fibers.md)时，先检查生长方向和覆盖范围，再添加单根细丝。
- **细化时**，按[灯光与材质](skills/blender-production/references/lighting-and-materials.md)核对画面中的光源对周边表面的影响。按[镜头与动画](skills/blender-production/references/cinematography.md)检查运镜、节奏、声音和结尾停留时间。
- **交付前**，从[美术指导的角度复审](skills/blender-production/references/final-review.md)，按影响大小选出最多三个可见问题。获准修改时，智能体会先修正明确的问题，再对比渲染结果。仅评审时，则说明发现并建议验证方法。

[预览脚本](skills/blender-production/scripts/preview) 需要 POSIX shell，并能通过 PATH 找到 Blender。每次运行都要使用新的输出目录。直接调用方式、预览限制、渲染性能测试和项目清理方法见[制作与渲染指南](skills/blender-production/references/production.md)，画面问题可参考[视觉诊断指南](skills/blender-production/references/visual.md)。

本技能参考了[数字生命卡兹克的圆明园制作流程](https://x.com/Khazix0918/status/2133770464149623120)。

## 管理已安装的技能

以下命令分别用于列出项目技能、更新和移除指定技能。可将技能名替换为其他已安装的技能。管理全局安装时，更新命令请将 `--project` 换成 `--global`，列出或移除时则加上 `--global`。

```sh
pnpm dlx skills list
pnpm dlx skills update boy-scout --project
pnpm dlx skills remove boy-scout
```

## 参与开发

请先准备好 Python 3、PyYAML、Node.js 和 Blender，然后在仓库根目录运行测试。

```sh
python3 -B -m unittest discover -s tests -v
```

开发用的测试数据和样例请放在 `tests/` 或 `eval/` 下。[打包检查](tests/test_skills.py) 会拒绝 `skills/` 下未列入清单的文件和符号链接。确实需要随技能发布新的运行时文件时，请同步更新清单。
