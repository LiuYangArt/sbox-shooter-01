# 共享武器系统草案

## 目标
用一套共享战斗架构，同时支持玩家和敌人的可替换武器。

## 推荐模型
使用三层结构：
- Combatant 层
- Weapon mount 层
- Weapon 行为层

## 第 1 层：Combatant
Combatant 指任何能够受伤、并且可选地使用武器的单位。

建议职责：
- 阵营或队伍身份
- 血量与受伤处理
- 朝向信息
- 持有一个或多个 weapon mount 的访问入口
- 高层开火意图，例如 `wantsPrimaryFire`

示例：
- Player combatant
- 基础敌人 combatant
- 未来的炮台或 boss 节点

## 第 2 层：Weapon mount
Weapon mount 是 combatant 与已装备武器之间的桥。

建议职责：
- 持有 mount transform 或 scene object 引用
- 附加和卸下 weapon 实例
- 把 owner context 传给已装备 weapon
- 暴露当前 muzzle 或 fire origin
- 在不重写 combatant 逻辑的前提下支持换枪

这里就是你说的 socket 行为最适合落的位置。

推荐形态：
- 角色或敌人身上有 `WeaponMountComponent`
- Mount 指向一个作为手部 socket 的子对象或 transform
- 已装备武器挂在这个位置上

## 第 3 层：Weapon
Weapon 是一个可复用的运行时组件，可配合可选配置数据工作。

建议职责：
- 射速节奏
- 弹药规则
- Projectile 预制体或开火模式
- 散布、后坐力 hook、枪口火焰 hook
- 基于 owner context 的友伤过滤
- 可选的装填行为

Weapon 不应该关心 owner 是玩家还是敌人，除了必要的 owner context 以外。

## Projectile
Projectile 应该是独立运行时组件，而不是藏在 weapon 内部。

建议职责：
- 初速度与飞行方向
- 生命周期
- 碰撞与命中检测
- 伤害载荷
- 阵营过滤
- 命中 VFX hook

Weapon 负责生成或配置 projectile，之后由 projectile 自己处理命中结算。

## 为什么这个模型适合你的目标
你问的是，能不能把 `角色 socket -> 枪 -> projectile` 作为主要结构，以及玩家和敌人是否能共用。

可以，而且这就是正确方向。

这个结构能给你：
- 可替换武器
- 玩家和敌人共用核心开火逻辑
- 场景层级里容易检查和 debug
- 后续也方便扩展枪口火焰、alt fire、burst fire、shotgun spread、pickup 等内容

## 数据模型建议
建议把运行时逻辑和可调参数拆开。

可行拆分：
- `WeaponComponent`：运行时逻辑
- `WeaponDefinition`：可调参数，如 fire rate、damage、projectile speed、ammo capacity、spread、burst count
- `ProjectileComponent`：运行时 projectile 行为
- `ProjectileDefinition`：可调参数，如 speed、lifetime、gravity、impact damage

如果 s&box 早期的数据资产工作流还不顺，先用组件上的 `[Property]` 字段也可以，后面再数据驱动。

## 应尽早引入的共享契约
推荐的共享概念：
- `IDamageable` 或等价受伤接口
- `DamageInfo` 或等价伤害载荷结构
- `FactionComponent`
- `WeaponMountComponent`
- `WeaponComponent`
- `ProjectileComponent`

后续可选：
- `IWeaponOwner`
- `AmmoComponent`
- `HitboxComponent`

## 所有权流转
推荐所有权流转如下：
1. Combatant 决定自己想开火。
2. Combatant 请求当前 active weapon mount 开火。
3. Weapon mount 把 owner context 转发给已装备 weapon。
4. Weapon 校验冷却和弹药。
5. Weapon 从 muzzle transform 生成或配置 projectile。
6. Projectile 飞行，并对有效目标结算伤害。

## 玩家与敌人的复用边界
共享部分：
- health
- damage
- faction
- weapon mount
- weapon runtime
- projectile runtime

不同部分：
- movement logic
- aim logic
- decision making / AI
- animation presentation

这个边界很重要。复用的是战斗 plumbing，不是行为脑子。

## MVP 武器建议
先做两把：
- Rifle：稳定直射、射速中等
- Spread gun：多弹丸或更大散布，短有效距离

这样能在不过度设计的前提下验证换枪逻辑。

## 需要避免的风险
- 不要把射击硬编码进玩家控制器。
- 不要让 projectile 直接依赖玩家专用类。
- 不要把 mount 逻辑和 weapon 逻辑糊成一个大单体。
- 在开火闭环没跑通前，不要过度设计 inventory。

## 推荐第一轮实现顺序
1. 定义 damage 和 faction 契约
2. 搭 weapon mount
3. 做一把 weapon runtime
4. 做一个 projectile runtime
5. 把玩家接到 weapon mount 上
6. 让敌人接同一套 weapon mount 契约
7. 加入换枪支持
