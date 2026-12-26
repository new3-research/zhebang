# 贡献指南

我们想让读者从一条折棒理论查回具体剧情和视频原句，再看 Lean 如何表达这条说法。

欢迎补齐史料（L0）、剧情观测（L1）和折棒原理论（L2）之间的关联。折棒明确描述的设定即使没有解释机制也可建模。保留反问、猜测、修订和场景限制。

剧情矛盾可记作观测，单纯的笑点请投梗库。当前不征集自创新理论。Lean 检查形式化表达和证明，不能替代对原意的核查。禁止用 sorry、admit 或额外公理绕过证明。

折棒解说中的黄色笑话不进入梗库、理论、人物能力或剧情观测。判断时看上下文和笑点，普通婚恋情节可以收录。原始字幕按画面保留，检索命中不代表入选。

## 开工前

1. 按关键词、期号或问题描述搜索已有 Issue 和 PR。有相同工作就补证据或协作，避免重复开单。
2. 有依据的局部校对、文档修订、可复现的小修复可从 fork 直接提 PR。不会 Git 也可只开 Issue，附上视频期号和时间、蓝字原句、对应剧情、模型名称及适用条件。
3. 批量导入、全库重排、收录标准或数据结构变更、新依赖和跨库功能，先在 Issue 给出动机、样例、影响范围和验证办法。等维护者认可方向后再动工。普通子模块同步可附上游提交直接送审。

## 送审前

- 一个 PR 解决一个可独立审阅的问题。相关生成文件随源文件一起交，避免拆成大量逐行 PR 或混入无关格式化。
- 递归初始化子模块后按 README 的校验步骤检查受影响的表和引用。修改 Lean 时运行 `lake build`、`lake env lean CheckModels.lean`、`lake env lean CheckObservations.lean`、`lake env lean Audit.lean`。
- 说明实际验证结果和未验证项。使用 AI 辅助时由投稿人逐条核实引文、代码和出处。仅提交有权贡献的内容，原创贡献按[本库许可](LICENSE)提供。
- 维护者可直接关闭重复、偏题、未经讨论的大批量改写及缺乏依据的投稿。补充材料优先更新原讨论。检查通过或没有合并冲突均不代表已获采纳。

[各库分工](https://github.com/new3-research) · [字幕](https://github.com/new3-research/zhebang-subtitles) · [梗](https://github.com/new3-research/zhebang-memes) · [理论与观测](https://github.com/new3-research/zhebang) · [问答](https://github.com/new3-research/new3-qa)

## 合并前检查

所有面向 `main` 的 PR 必须通过 [CI](.github/workflows/validate.yaml) 中的 `Lean` 检查，管理员同样适用。该任务会核对字幕、梗库、人物、理论与观测索引，并构建 Lean 和审计证明。若目标分支已更新，先同步最新的 `main` 并等待重新检查。遇到失败请在 PR 的 Checks 中查看日志，修正后推送到原分支。
