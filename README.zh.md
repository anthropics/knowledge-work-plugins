# 知识工作插件集 (Knowledge Work Plugins)

[ [English](README.md) | **中文** ]

将 Claude 打造为适配个人角色、团队与企业业务的专属领域专家插件集。专为 [Claude Cowork](https://claude.com/product/cowork) 构建，同时全面兼容 [Claude Code](https://claude.com/product/claude-code)。

## 为什么选择插件 (Why Plugins)

在 Cowork 中设定目标即可由 Claude 交付成型的专业工作成果。插件机制则更进一步：明确告诉 Claude 期望的工作方式、需要调用的工具与数据源、关键工作流的处理规范以及对外暴露的斜杠命令（Slash Commands）—— 从而帮助团队获得更优质且高度一致的输出结果。

每个插件都打包了特定岗位职能所需的技能（Skills）、连接器（Connectors）、斜杠命令与子智能体（Sub-agents）。开箱即用，它们为 Claude 提供了胜任对应角色的高起点；而真正的威力在于针对企业进行深度定制 —— 接入专属工具、行业术语与业务流程 —— 让 Claude 如同为您的团队量身定制般高效协作。

## 插件市场 (Plugin Marketplace)

本仓库开源了基于实际工作实践打造并深受启发的 11 款核心插件：

| 插件 (Plugin) | 核心功能 | 连接器 (Connectors) |
|--------|-------------|------------|
| **[productivity](./productivity)** | 管理任务、日程、日常工作流与个人上下文，大幅减少重复沟通与操作。 | Slack, Notion, Asana, Linear, Jira, Monday, ClickUp, Microsoft 365 |
| **[sales](./sales)** | 调研潜在客户、筹备电话会议、审视销售漏斗、起草外联邮件并构建竞争对手分析卡片（Battlecards）。 | Slack, HubSpot, Close, Clay, ZoomInfo, Notion, Jira, Fireflies, Microsoft 365 |
| **[customer-support](./customer-support)** | 工单分诊分类、起草回复、打包升级问题、调研客户背景上下文，并将已解决案例沉淀为知识库文章。 | Slack, Intercom, HubSpot, Guru, Jira, Notion, Microsoft 365 |
| **[product-management](./product-management)** | 撰写产品规格文档（Specs）、规划路线图、提炼用户研究洞察、同步干系人进展并追踪市场竞争格局。 | Slack, Linear, Asana, Monday, ClickUp, Jira, Notion, Figma, Amplitude, Pendo, Intercom, Fireflies |
| **[marketing](./marketing)** | 起草营销内容、策划推广活动、统一品牌语调、输出竞品简报并跨渠道汇报投放表现。 | Slack, Canva, Figma, HubSpot, Amplitude, Notion, Ahrefs, SimilarWeb, Klaviyo |
| **[legal](./legal)** | 审阅合同条款、分诊保密协议（NDA）、梳理合规要求、评估法务风险、筹备会议并起草模板化回复。 | Slack, Box, Egnyte, Jira, Microsoft 365 |
| **[finance](./finance)** | 准备会计分录、核对账目、生成财务报表、开展差异分析、管理关账流程并支持审计工作。 | Snowflake, Databricks, BigQuery, Slack, Microsoft 365 |
| **[data](./data)** | 查询、可视化并解读数据集 —— 编写 SQL、执行统计分析、构建数据看板并在分享前验证分析结果。 | Snowflake, Databricks, BigQuery, Definite, Hex, Amplitude, Jira |
| **[enterprise-search](./enterprise-search)** | 跨邮件、即时通讯、文档与 Wiki 进行全局检索 —— 一条查询穿透公司所有工具。 | Slack, Notion, Guru, Jira, Asana, Microsoft 365 |
| **[bio-research](./bio-research)** | 连接临床前研究工具与数据库（文献检索、基因组学分析、靶点优先级排序），加速早期生命科学研发进程。 | PubMed, BioRender, bioRxiv, ClinicalTrials.gov, ChEMBL, Synapse, Wiley, Owkin, Open Targets, Benchling |
| **[cowork-plugin-management](./cowork-plugin-management)** | 根据组织专属工具与工作流创建全新插件或定制现有插件。 | — |

可直接从 Cowork 中一键安装、在 GitHub 上浏览完整插件合集，或自行构建定制插件。

## 快速上手 (Getting Started)

### Cowork

前往 [claude.com/plugins](https://claude.com/plugins/) 安装插件。

### Claude Code

```bash
# 首先添加插件市场源
claude plugin marketplace add anthropics/knowledge-work-plugins

# 随后安装指定插件
claude plugin install sales@knowledge-work-plugins
```

安装完成后，插件将自动激活。相关场景触发时技能（Skills）会自动生效，且会话中可直接使用对应斜杠命令（例如 `/sales:call-prep`、`/data:write-query`）。

## 插件工作原理 (How Plugins Work)

所有插件均遵循统一的目录结构：

```
plugin-name/
├── .claude-plugin/plugin.json   # 清单配置（Manifest）
├── .mcp.json                    # 工具连接配置
├── commands/                    # 显式调用的斜杠命令
└── skills/                      # Claude 自动参考调用的领域知识
```

- **技能 (Skills)**：沉淀了 Claude 提供精准协助所需的领域专业知识、最佳实践与分步工作流。在相关情境下由 Claude 自动调用。
- **命令 (Commands)**：由用户显式触发执行的操作（例如 `/finance:reconciliation`、`/product-management:write-spec`）。
- **连接器 (Connectors)**：通过 [MCP 服务器（MCP servers）](https://modelcontextprotocol.io/) 将 Claude 接入各角色依赖的外部系统 —— 涵盖 CRM、项目追踪工具、数据仓库、设计软件等。

所有组件完全基于纯文本文件构建 —— 仅需 Markdown 与 JSON，无需编写代码、无需额外基础设施，亦无需任何编译构建步骤。

## 定制专属插件 (Making Them Yours)

这些开源插件是通用型起点。结合企业实际运作方式进行定制后，它们将发挥出更大价值：

- **替换连接器** —— 编辑 `.mcp.json`，将其指向团队实际使用的工具栈。
- **注入企业上下文** —— 将公司内部术语、组织架构与业务流程写入技能文件，让 Claude 真正理解您的业务语境。
- **调整工作流** —— 修改技能指令以贴合团队真实的作业习惯，而非僵化照搬教科书流程。
- **构建全新插件** —— 使用 `cowork-plugin-management` 插件或参照上述目录结构，为尚未覆盖的岗位职能与工作流打造专属插件。

随着团队持续构建与共享插件，Claude 将逐步成长为跨职能全能专家。团队沉淀下来的业务上下文会融入每一次相关交互，从而让管理者与管理员从繁琐的流程监督中解放出来，将更多精力投入到持续优化流程本身。

## 参与贡献 (Contributing)

插件本质上均为 Markdown 文件。欢迎 Fork 本仓库，完成修改后提交 Pull Request（PR）。

---

> **社区翻译免责声明**：本文档为开源社区提供的中文翻译版，仅供参考与学习交流。如翻译内容与英文原文存在出入，请以原版英文 [README.md](README.md) 为准。
