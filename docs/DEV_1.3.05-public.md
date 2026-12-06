# 1.3.05 public-0.111 分支（0.111.1 适配）

> 分支：`public-0.111`（从 `master` 拉出，只提交该分支；master / dev-1.3.05 / dev-1.3.06 不动）
> 目标：Steam public 正式分支 **v0.111.1**（build 26655341，sts2.dll SHA256 `3FB1FA1B…F654D5`）

## 基线

| 项 | 值 |
|---|---|
| 版本号 | `v1.3.05.111.1` |
| 引用 DLL | `libs/game-0.111.1/`（sts2/0Harmony/GodotSharp/SmartFormat） |
| 构建命令 | `dotnet build CalyrexMod.csproj -c Release -p:GameVersion=107 -p:GameLibsDir=libs\game-0.111.1 -p:Sts2Dir=D:\vibeprograms\.dsh-tmp\sts2-isolated -p:SkipPckTargets=true` |
| 打包 | `python tools/deploy.py --stage-only`（新增开关；默认仍会部署到游戏目录） |

## API 结论（以反编译 0.111.1 `sts2.dll` 为准）

0.111.1 公测/正式构建的 API 已与 0.113 同形态（CardPlay 参数、SavedPropertiesTypeCache 移除），
但 `AfterDeath` 仍是旧签名（未加 `CardModel? source`）。

### 逐项适配

1. **伤害钩子新增 `CardPlay?`**（`AbstractModel.ModifyDamageAdditive/Multiplicative`）：
   6 个 Power（FlyPower / DynamaxFormPower / FriendlyGuardPower / FrozenPower / SpotlightPower）
   + 2 个遗物（FocusSash / Multiscale）补第 6 参。
2. **`CreatureCmd.Damage`**：0.111.1 的“dealer + cardSource”重载为 7 参
   `(choiceContext, target, amount, props, Creature? dealer, CardModel? cardSource, CardPlay? cardPlay)`，
   旧 6 参调用补末尾 `null`（27 处，含 Eternatus/Garchomp/Incineroar/Mimikyu/Tinkaton/Toxapex 等）。
3. **`AttackCommand.FromCard(CardModel card, CardPlay? cardPlay)`**：cardPlay 为必填，
   `.FromCard(this)` → `.FromCard(this, null)`（27 处）。
4. **`AfterBlockBroken`**：改为 `(PlayerChoiceContext, Creature target, Creature? breaker)`，
   混乱 PanicPower 同步改名参数。
5. **`SavedPropertiesTypeCache` 移除**：`ModEntry.Stage3Settings` 不再注入，改由内置
   `ModelIdSerializationCache.Init` 统一构建。

### 构建隔离注意

本机 `GodotExe` 不存在时，csproj 的 `PackPckLegacy` target 会自动执行 `python tools/deploy.py`
（会写 Steam 游戏目录）。已在 csproj 增加 `-p:SkipPckTargets=true` 开关用于隔离构建，默认行为不变。

## 验证状态

- 构建：0 error（36 条既有 nullable/using 警告）。
- 产物：`bin/Release/net9.0/CalyrexMod.dll`、`build/CalyrexMod.pck`、`CalyrexMod.json`。
- **未实机运行**：0.111.1 客户端加载/战斗回归未验证。
