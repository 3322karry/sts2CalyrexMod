# Changelog / 更新日志

## v1.3.05.113.1 (2026-11-15) — BETA

### Changes / 改动
- 适配《杀戮尖塔 2》v0.113.1（public-beta）
- 修复：0.113 新角色的原版卡（Recall/Encore 等同名 slug）卡面被 mod 图替换；卡面重定向现在只作用于蕾冠王卡池
- 修复：费用图标在 0.113 下显示 NOPE；补丁改为 EnergyIconHelper.GetPath 前缀判断，指向独立 AtlasTexture
- 修复：扑击/招式记录/扎根/休战/漆黑闪耀/苍白利矛/PP多项全补剂 升级无效或预览无变化
- 新增：手牌中的最终伤害/格挡预览（DamageVar/BlockVar 走 Hook；扑击改用 CalculatedDamageVar）
- Z庆祝 现在会消耗（Exhaust）
## v1.3.04.113.0 (2026-11-13) — BETA

### Changes / 改动
- 适配《杀戮尖塔 2》v0.113.0 公开测试版（Steam public-beta 分支）
- 兼容 0.113 API：伤害结算新增 CardPlay 参数、AfterDeath/AfterBlockBroken 签名变更、SavedPropertiesTypeCache 移除
- 修复与 0.113 内置模型的命名冲突：Abundance→CalyrexAbundance、Encore→CalyrexEncore、EncorePower→CalyrexEncorePower、Recall→CalyrexRecall、TemporaryThornsPower→CalyrexTemporaryThornsPower（含本地化 key）
- 0.113 构建使用 -p:GameVersion=113 -p:GameLibsDir=libs\game-0.113.0
## v1.3.04.107.1 (2026-10-31)

### Changes / 改动
- 修复：迅捷之视/重装之矛改为挂在马身上（雪暴马=重装之矛、灵幽马=迅捷之视），不再显示在蕾冠王身上
- 合体时从马读取标记层数；解除合体把标记层数还给新生成的马
- 还原 不融冰、咒术之符 图标为原版美术

## v1.3.03.107.1 (2026-10-31)

### Changes / 改动
- 还原 9 个图标为原版美术：文柚果、特性膏药、王者之证、防御强化、气势披带、学习装置、进化奇石、奇迹种子、机变骰子
- 其余遗物/药水/状态标记保留本版像素画重绘
- 像素画预览图不再入库（tools/pixelart/preview 加入 gitignore）

## v1.3.02.107.1 (2026-10-31)

### Changes / 改动
- 全量重绘遗物图标（14 个）：统一像素画风格，深色描边 + 体积光影
- 全量重绘药水图标（6 个，含 30x30 防御强化）
- 全量重绘状态标记图标（35 个）：统一圆徽章底板 + 字形符号
- 新增 tools/pixelart 绘制管线（LibreSprite JS 脚本绘制 -> PNG -> gen_tres -> pck）

## v1.3.01.107.1 (2026-10-25)

### Changes / 改动
- 修复：丰饶战斗结束回血改为向上取整并保底 1 点（1.3.00 为向下取整，低层数看不到收益）
- 同步更新中英文丰饶描述（向上取整，至少 1 点）
- README / AGENTS 补充配置取整规则说明

## v1.3.00.107.1 (2026-10-25)

### Changes / 改动
- 丰饶：战斗结束回血改为按「丰饶层数 × 50%（向下取整）」回复，可通过 CalyrexMod.conf 的 abundance_combat_heal 开关（默认开启）
- 新增配置文件 CalyrexMod.conf（缺失时自动生成），可用 abundance_combat_heal_percent 调整回血比例
- 修复：宠物马（雪暴马/灵幽马）现在能进入可攻击列表，可被卡牌指定与 AOE 波及
- 同步更新中英文「丰饶」描述

## v1.2.42.107.1 (2026-09-25)

### Changes / 改动
- 修复卡牌描述与升级描述：黑雾+（变化出归零+）、归零（抽牌措辞）、压迫感（统一+升级层数）、加速/减速（官方格式与数值）
- 修复能量图标不显示（NOPE）：卡面图标资源改为 AtlasTexture 格式；描述/卡牌库中的能量图标恢复显示
- 补充 42 张卡的名词提示框（关键词/power/卡牌：骑马/喂养/丰饶/冰冻/力量/敏捷/易伤/脆弱/虚弱/消耗/保留等）

## v1.2.41.107.1 (2026-09-19)

### Changes / 改动
- 修复：其他角色卡牌描述的能量图标不再被替换为蕾冠王图标（仅 calyrex 前缀使用自定义图标）

## v1.2.40.107.1 (2026-08-29)

### Changes / 改动
- **广域防守**：添加消耗
- **奔驰**：重做——选择一匹马，使其失去 4 点生命（不可格挡，升级后 3 点）后骑马合体（移除原"另一匹受伤 + 获得敏捷"）
- **长嚎**：添加消耗

## v1.2.39.107.1 (2026-08-27)

### Fixes / 修复
- 规避 StS2ZhFont/BaseLib 的先古名横幅（NAncientNameBanner）patch 崩溃（跳过 banner 动画），修复部分先古（佩尔/诺奴佩普等）事件 UI 被中断、对话不显示的问题

## v1.2.38.107.1 (2026-08-27)


### Changes / 改动
- 先古对话改为单组注入（按用户提供内容，涅奥 3 行/其他 1 行），VisitIndex=0 + IsRepeating=true——任意访问次数显示同一段对话，不再自造重复/特殊对话

## v1.2.37.107.1 (2026-08-27)


### Fixes / 修复
- 先古对话填充直接构造 LocString（注入时机可能早于 mod 表合并导致选错 key 显示键名）
- 重复对话（第 1 组）设置 IsRepeating=true（多次访问显示重复对话而非通用）

## v1.2.36.107.1 (2026-08-27)


### Fixes / 修复
- **先古对话显示通用文本**：注入的 AncientDialogue 未设置 VisitIndex，GetValidDialogues 按 `VisitIndex == charVisits` 筛选时被过滤，回落到官方通用——已设置 0/1/2 三组 VisitIndex

## v1.2.35.107.1 (2026-08-27)


### Changes / 改动
- 先古对话更新（涅奥/欧洛巴斯/佩尔/特兹卡塔拉/达弗/诺奴佩普/坦克斯/瓦库，中英）

## v1.2.34.107.1 (2026-08-27)


### Changes / 改动
- 更新提示统一为原版样式：移除卡面直写"升级后"文本（关键词/费用由卡面自动显示），数值变化用 {X:diff()} 绿色显示（威吓改 DynamicVar diff）

## v1.2.33.107.1 (2026-08-27)


### Changes / 改动
- 原作者标注统一改为 LampyStar_灯星兰（源码/许可证/仓库文档/Wiki）

## v1.2.32.107.1 (2026-08-27)


### Changes / 改动
- **牵绊缰绳**：2 费，喂养 4 并骑马，消耗；升级后喂养 6、固有（消耗保留）

## v1.2.31.107.1 (2026-08-27)


### Changes / 改动
- **暗影球**：充能球效果改为给予 3 层脆弱（升级 4）

## v1.2.30.107.1 (2026-08-27)


### Changes / 改动
- **商店恢复蕾冠王形象**：calyrex_merchant.tscn 重写为 SpineSprite（官方骨架，隐藏）+ 蕾冠王静态图覆盖——通过 NMerchantCharacter 的 Spine 校验且显示蕾冠王

## v1.2.29.107.1 (2026-08-27)


### Fixes / 修复
- **商店角色 SpineSprite 异常（死亡结算关联卡住）**：MerchantAnimPath 改回官方 ironclad 商人动画（Sprite2D 场景与官方 Spine 期望不兼容）

## v1.2.28.107.1 (2026-08-27)


### Fixes / 修复
- **新一局涅奥选完遗物卡住（无前进按钮）**：LargeCapsule（大胶囊）遗物 GetStrikeForCharacter/GetDefendForCharacter 的 First 查询对蕾冠王角色失败——patch 为蕾冠王返回专属打击/防御

## v1.2.27.107.1 (2026-08-27)


### Fixes / 修复
- **骑黑马后青草场地每回合召唤黑马**：青草场地喂养检查骑马状态（合体中的马不召唤），与 FeedBoth 一致
- **洗入星碎/雪矛机制已挂蕾冠王**（v1.2.26）：黑萝卜/雪萝卜/种萝卜挂载于玩家，骑马读取成功

## v1.2.26.107.1 (2026-08-27)


### Changes / 改动
- **洗入星碎/雪矛机制改挂蕾冠王**：迅捷之视/重装之矛改为挂在玩家身上（黑萝卜/雪萝卜/种萝卜统一），骑马时从玩家读取——不再依赖马身上的 Power
- **蕾冠王向左移动 45px**：给宠物让出空间

## v1.2.25.107.1 (2026-08-27)


### Changes / 改动
- **统一马生成挂载**：新增 SpawnSteed（AddPet + 可被打/留场 + 迅捷之视/重装之矛），黑萝卜/雪萝卜/卸载/喂养全部统一使用——任何方式生成的马都带完整效果（雪萝卜此前缺 SteedTargetablePower）
- **青草场地**：马不在场时重新召唤再喂养（修复"青草场地不能复活马"）

## v1.2.24.107.1 (2026-08-27)


### Fixes / 修复
- **死亡喂养复活**：死体复活分支（GainMaxHp）也确保补挂迅捷之视/重装之矛（幂等），与 AddPet 召唤分支一致——复活后的马始终可骑马洗入星碎/雪矛

## v1.2.23.107.1 (2026-08-27)


### Fixes / 修复
- **骑马不洗入星碎/雪矛**：AstralBarrage/GlacialLance 显式注册进 ColorlessCardPool（确保 ModelDb 存在，此前仅依赖模型扫描）；骑马洗入逻辑加保护与日志

## v1.2.22.107.1 (2026-08-27)


### Fixes / 修复
- **马死亡后喂养复活不完整**：AddPet 召唤的新马补挂完整标记（SteedTargetablePower 可被打/留场 + HeavyLance/QuickSight）——修复新马不被守护、死亡即移除、骑马不洗入星碎/雪矛的问题

## v1.2.21.107.1 (2026-08-27)
 - 阶段收尾

### Polish / 收尾
- 恢复 CombatTargetPatches（花粉团选马/爆音波 AOE 波及马/聚光灯目标收敛，此前为定位 bug 临时禁用）
- 清理诊断代码（BattleDiagPatch 移除、测试禁用标记清理）
- Steam 简介彻底重写并加入 Wiki 链接
- Wiki 完整 PDF 收录于仓库

## v1.2.20.107.1 (2026-08-27)


### Fixes / 修复
- **敌人死亡后不移除（尸体留场、意图继续播放）**：SteedTargetablePower.ShouldCreatureBeRemovedFromCombatAfterDeath 逻辑错误——hook 对"所有死亡生物"调用，非马时误返回 false 阻止移除。已改为非自己（马）时返回 true（不干预官方移除流程）。该 bug 自 v1.2 引入马匹守护 v3 起存在

## v1.2.19.107.1 (2026-08-27)


### Fixes / 修复
- **敌人死后不消失/显示意图不行动**：移除所有怪物动作的 TriggerAnim 调用（静态精灵无 Animator，动画触发可能中断动作流程）

### Changes / 改动
- **击掌奇袭**：稀有度改为常见（Common）
- **冰封世界**：稀有度改为罕见（Uncommon）

## v1.2.18.107.1 (2026-08-27)


### Fixes / 修复
- **招式记录**：不再随机到先古/无色/调试牌；升级后选项为升级版消耗牌
- **抛下狠话**：升级后正确移除"消耗"（CanonicalKeywords 阶段 IsUpgraded 恒 false 的 bug）
- **冰冻血条覆盖层**：移除（未能生效，且疑似干扰敌人显示）
- **无色奖励**：不再刷出归零/星碎/雪矛（体系卡仅由专属卡生成）
- **威吓**：升级后 -1 点力量且不再消耗

### Changes / 改动
- **冰柱坠击**：3 点基础伤害，每层冰冻 +3（升级 +4）
- **青草滑梯**：每层丰饶 +2 伤害（升级 +3）
- **青草场地**：喂养 3、获得 2 层丰饶
- **击掌奇袭**：稀有度改回罕见（Uncommon）

## v1.2.17.107.1 (2026-08-27)


### Fixes / 修复
- **Boss 战后结算卡死**：角色视觉/转场/拖尾资源缺失导致的崩溃（CreateVisuals 等加载点），PatchAll 恢复后角色资源 patch 全部生效
- **PatchAll 全挂修复**：AssetCache.GetAsset 泛型重载歧义（Ambiguous match）导致所有 patch 失效——改用无重载的 GetTexture2D/GetCompressedTexture2D 层重定向
- **建筑师事件**：蕾冠王专属完整对话（3 行，PopulateLines 自动填充中英）
- **进入 Boss 房间卡死**：NTopBarRoomIcon 的 GetCompressedTexture2D 加载 run_history 图标重定向
- **冰冻血条覆盖层**：有冰冻的敌人血条显示淡蓝色致死线（层数×10 对应血量区域）

## v1.2.16.107.1 (2026-08-27)


### Changes / 改动
- **击掌奇袭 / 守住**：稀有度改为罕见（Rare）

## v1.2.15.107.1 (2026-08-27)


### Changes / 改动
- **绝对零度**：改为冰冻层数 ×10（升级后 ×11）≥ 自身血量的敌人立即死亡
- **冰冻血条覆盖层**：有冰冻的敌人血条显示淡蓝色致死线（层数×10 对应的血量区域，仿灾厄 doom 层）

## v1.2.14.107.1 (2026-08-27)


### Fixes / 修复
- **进入第三层卡死**（v1.2.12 起）：PatchAll 因 AssetCache.GetAsset 泛型重载歧义整体失败（Ambiguous match），全部 patch 失效——移除 GetAsset patch，改用无重载的 GetTexture2D 层重定向；run_history 图标重定向 queen_boss，兼容 PikaMod 同名 EternatusBoss（Id 判定）
- **地图 Boss 图标**：placeholder 沙漏替换为无极汰那专属图标（官方精灵紫色调处理）

## v1.2.13.107.1 (2026-08-27)


### Fixes / 修复
- **进入第三层仍卡死**：地图 Boss 图标 patch 因类缺少 [HarmonyPatch] 标注未被 PatchAll 扫描，实际未生效——已补类级标注，确认 `EncounterModel.get_BossNodePath patched=True`

## v1.2.12.107.1 (2026-08-27)


### Fixes / 修复
- **第二层进入第三层（荣耀幕）卡死**：无极汰那 Boss 的地图节点资源缺失（eternatus_boss_node_skel_data.tres 不存在），地图生成 Boss 节点时崩溃——改用官方 placeholder Boss 图标（Aeonglass）+ hsv 着色（无极汰那紫色调）代替

## v1.2.11.107.1 (2026-08-27)


### Changes / 改动
- **雪拉比快递 / 宝可梦寄养屋**：随机遗物池再排除**初始遗物**（黑白萝卜、灵雪萝卜）

## v1.2.10.107.1 (2026-08-27)


### Changes / 改动
- **雪拉比快递 / 宝可梦寄养屋**：遗物选项保留，但遗物随机池**排除联赛专属遗物**（王者之证、特性膏药）——这两个遗物只在宝可梦联赛获得

## v1.2.09.107.1 (2026-08-27)


### Changes / 改动
- **雪拉比快递**：移除遗物选项（不再给予遗物，保留药水/金币选项）
- **宝可梦寄养屋**：移除钱袋选项（不再花费 100 金币换取遗物，保留蛋/进化石选项）

## v1.2.08.107.1 (2026-08-27)


### Fixes / 修复
- **雪拉比快递 / 宝可梦寄养屋拿不到遗物**：旧 RelicIconPatches 硬编码连字符图标路径与重命名后的下划线文件不匹配，导致遗物图标加载失败、获取流程中断——已删除旧 patch，统一由 AssetIconPatches（动态路径）接管

## v1.2.07.107.1 (2026-08-27)


### Fixes / 修复
- **花粉团**：改为对敌人造成 9/12 伤害时，两匹马同时回复 33%/50% 最大生命（目标为马时直接回血该马）——不再依赖目标界面能否选中宠物

## v1.2.06.107.1 (2026-08-27)


### Fixes / 修复
- **全力一击等精英战胜利卡死**：CheckFifteenElitesDefeatedEpoch 对 mod 角色抛异常（同 Boss 版），已跳过

### Changes / 改动
- **聚光灯**：重做为指定一名敌人——只要它存活，"对所有敌人的伤害"只命中它，且它受到的这种伤害 +50%（升级 +100%）

## v1.2.05.107.1 (2026-08-27)


### Changes / 改动
- **花粉团**：可指定敌人或马——对敌人造成 9/12 点伤害；对马回复其 33%/50% 最大生命
- **爆音波**：改为对所有单位（敌人 + 两匹马）造成 {Damage} 伤害，自身受到的伤害减少 25%（升级后 50%），不再有固定 7 血自伤
- **机制**：宠物马现在可作为卡牌指定/攻击目标（HittableEnemies 补丁，与马匹守护可被打设计一致）

## v1.2.04.107.1 (2026-08-27)


### Polish / 优化
- **文本清晰化**（中英同步）：
  - 卡牌：13 张描述优化（全力一击/爆音波/黑雾/极巨形态/回响嘶鸣/守住/自我暗示/减速/戏法/祈愿/种萝卜/吸取力量 等，语义更准确）
  - 能力：7 条描述修正（青草场地层数 3 与卡一致、减速语句、寄生种子回复对象、加速标点、永恒嘶鸣、丰饶措辞、精神噪音）
  - 删除重复的 PP 多项全补剂旧 key（P_P_RESTORE_POWER）
- **词条提示**：种萝卜补充迅疾之视/重装之矛提示

## v1.2.03.107.1 (2026-08-27)


### Fixes / 修复
- **升级提示**：修正为游戏原生绿色 diff 机制（`{X:diff()}`）——16 张卡补齐升级后数值变量（焦急/牵绊缰绳/勇气绳索/神恩/疾驰/雪矛/寒风/密集种植/长嚎/花粉团/减速/聚光灯/积蓄力量/替身/太晶爆发/Z-庆祝 等），升级后变化数值绿色显示；移除直接写在卡面上的升级文本
- **词条提示**：黑雾（CalyrexHaze）补充"归零"卡提示框（FromCard<Zero>）

### New / 新增
- 骑马选择（骑白马/骑黑马/下马）、归零（丰饶）、喂养类等 11 张卡 hover tips（自 v1.2.1.02 起）

## v1.2.1.02 (2026-08-27)


### New / 新增
- **升级后描述**：29 张卡补充升级说明（费用变化/固有/保留/不再消耗/自伤变化等，中英）
- **词条提示**：补齐骑马选择（骑白马/骑黑马/下马）、归零（丰饶）、喂养类（马匹之爱/种子炸弹/奉献/Z-庆祝/草场）等 11 张卡的 hover tips

## v1.2.1hotfix (2026-08-27)


### Fixes / 修复
- **骑马喂养**: 喂养不再复活合体中的马（骑黑马时只复活/喂养在场白马，不会把黑马重新召唤），骑马选择不再出现两匹马 / Feeding no longer revives the mounted (merged) steed; only the alive steed is fed/revived, so mounting shows only the correct steed.

# Changelog / 更新日志

## v1.3.05.113.1 (2026-11-15) — BETA

### Changes / 改动
- 适配《杀戮尖塔 2》v0.113.1（public-beta）
- 修复：0.113 新角色的原版卡（Recall/Encore 等同名 slug）卡面被 mod 图替换；卡面重定向现在只作用于蕾冠王卡池
- 修复：费用图标在 0.113 下显示 NOPE；补丁改为 EnergyIconHelper.GetPath 前缀判断，指向独立 AtlasTexture
- 修复：扑击/招式记录/扎根/休战/漆黑闪耀/苍白利矛/PP多项全补剂 升级无效或预览无变化
- 新增：手牌中的最终伤害/格挡预览（DamageVar/BlockVar 走 Hook；扑击改用 CalculatedDamageVar）
- Z庆祝 现在会消耗（Exhaust）
## v1.3.04.113.0 (2026-11-13) — BETA

### Changes / 改动
- 适配《杀戮尖塔 2》v0.113.0 公开测试版（Steam public-beta 分支）
- 兼容 0.113 API：伤害结算新增 CardPlay 参数、AfterDeath/AfterBlockBroken 签名变更、SavedPropertiesTypeCache 移除
- 修复与 0.113 内置模型的命名冲突：Abundance→CalyrexAbundance、Encore→CalyrexEncore、EncorePower→CalyrexEncorePower、Recall→CalyrexRecall、TemporaryThornsPower→CalyrexTemporaryThornsPower（含本地化 key）
- 0.113 构建使用 -p:GameVersion=113 -p:GameLibsDir=libs\game-0.113.0
## v1.2 (2026-08-27)

### Fixes / 修复
- **Assets display**: card portraits / relic icons now load correctly (new AssetIconPatches redirecting path getters to mod resources); .jpg portraits supported; wrong filenames fixed (phychic→psychic, with_grant→wish_grant, pp_restore_card→p_p_restore_card, kings-rock→king_rock, etc.)
- **PP多项全补剂 (PP Restore) portrait**: 160×160 image was too small to display, now processed
- **Card library lag**: all portraits/events/backgrounds compressed (decimal .tres total 933MB→219MB, pck 1.4GB→177MB)
- **Freeze after defeating boss**: mod character has no registered Epochs, now skips ObtainCharUnlockEpoch / CheckFifteenBossesDefeatedEpoch
- **Dynamax Form description**: "until the end of next turn" → "for 3 turns" (ZH/EN)
- **Eternatus stuck after revive**: dead state machine now has FollowUpState branch (phase1/phase2), all P2 states registered in the state machine list

### New / 新增
- **Dynamax Form visuals**: character sprite scales up 3x when played, resets when it ends
- **Eternatus boss fight**: custom background overlay, phase 2 Eternamax sprite swap + 3x scale
- **Eternatus appears randomly**: added to the Glory act boss pool (no longer replaces the original boss; 1 of 4 chosen randomly)
- **Monster action animation triggers**: all 26 actions across 6 monsters now use official anim keys (AttackSingle/Heavy/Multi/Debuff/Block/Buff/Heal/Dead/Respawn)
- **Asset manifest**: added batch 8 (18 cards) requirements, portrait background spec, missing list (22 cards)

## v1.1 (2026-08-26)

- 所有怪物动作填充动画键名 / All monster actions got animation trigger keys
- 无极汰那改为随机加入荣耀幕 Boss 池（保留原 Boss）/ Eternatus joins Glory boss pool randomly (original bosses kept)
- 马匹守护：分段转移伤害（白马→溢出黑马→玩家），防递归卡死 / Steed Guard: damage split across steeds, recursion-safe
- 喂养可复活死马 / Feeding revives dead steeds
- 无极汰那 BGM（阶段1/阶段2 无限循环）/ Eternatus BGM (phase 1/2, infinite loop)
- 调试卡（无法获得，999 伤害×1000 段）/ Debug card (unobtainable, 999 dmg × 1000 hits)

## v0.9 (2026-08-20)
### 早期开发原型
- 角色框架搭建、双马宠物雏形、基础卡牌（打击/防御）
- 卡牌第 1~7 批（约 60 张）与联机专属牌（广域防守/长嚎/友情防守）
- 能量图标/卡框资源方案、本地化框架、构建工具链雏形

## v1.0 (2026-08-24)
### 首发版本
- **角色**：蕾冠王完整可玩角色
- **第 8 批卡牌**（黑雾/归零/铁壁/飞翔/花粉团/不服输/流星群/珍藏/泼沙/扑击/回响嘶鸣/Z-庆祝/自我暗示/聚光灯/招式记录/冰柱坠击/三旋击/精神噪音）与先古牌（牵绊缰绳/勇气绳索/再来一次/调试）
- **双马系统**：黑白萝卜召唤雪暴马/灵幽马、喂养、骑马合体、马匹守护（初版）
- **遗物/药水**：基础专属遗物与药水
- **事件**：雪拉比快递、宝可梦寄养屋、宝可梦联赛（初版）
- **先古对话**：7 个原版先古事件注入蕾冠王专属对话
- **机制**：再来一次（锁定敌人行动）、寄生种子、冰冻、丰饶、费用图标（自定义 24px 青色）
- **修复**：卡牌选择器卡死、费用图标显示、骑马不触发魂心、白马溢出转黑马等
- **工程化**：Godot C# 工程、素材分离、deploy/gen_tres/make_pck 工具链、本地化优化




