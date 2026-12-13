---
title: AI 工具订阅方法
tags:
  - AI学习
date: 2026-03-16
---

# AI 工具订阅方法

> [!abstract] 概述
> 本文整理了在国内环境下订阅 Claude、ChatGPT、Gemini 等主流 AI 工具的完整方法。核心思路是构建一套 **美区 Apple 生态 + PayPal** 的付款链路，一次搭建后可长期复用。

---

## 为什么需要这套方法

国内用户直接订阅海外 AI 工具会遇到以下障碍：

- **支付拦截**：国内信用卡直接支付大概率被拒（风控策略）
- **账号地区限制**：部分服务仅对美区账号开放完整功能
- **手机号验证**：注册流程常要求美国手机号接收验证码

本方法通过 **美国手机号 → 美区 Apple ID → 美区 PayPal → App Store IAP** 这条链路，绑定多币种信用卡完成支付，是截至目前用下来最稳定的方案。

---

## 你需要准备的东西

| 准备项 | 说明 | 预估费用 |
|--------|------|----------|
| 多币种信用卡 | MasterCard / American Express / Visa 均可，需支持美元扣款 | 无额外费用 |
| Gmail 邮箱 | 用于注册美区 Apple ID 和其他服务 | 免费 |
| 科学上网工具 | 注册和使用过程中需要美国 IP 环境 | 视情况 |
| iPhone / iPad | 用于通过 App Store 订阅（IAP 付款） | — |

---

## 第一步：开通美国手机号

> [!tip] 推荐方案
> 使用 **Ultra Mobile PayGo** 实体/eSIM，月套餐 **$3 美元**，支持接收短信验证码。

**购买渠道：** 飞猪搜索「PayGo 美国手机号」，选择有较多好评的店铺购买。
【淘宝】https://m.tb.cn/h.ifQ28OR?tk=RdQ8UC8boH7 CZ005 ultramobile Paygo 3美金月租美国紫卡电话卡手机号码卡话费充值 

**注意事项：**
- 购买后会获得一个美国手机号，==务必记录好号码和 PIN 码==
- PayGo 号码需要保持活跃（每月有最低消费或充值要求），否则会被回收
- 这个号码后续用于注册 PayPal 和 Apple ID，非常关键
- 建议设置日历提醒，避免因忘记充值导致号码丢失
- PayGo可设置自动充值


---

## 第二步：注册美区 Apple ID

1. 在浏览器中访问 [Apple ID 注册页面](https://appleid.apple.com/account)
2. 使用 **Gmail 邮箱** 注册（避免使用国内邮箱）
3. 关键信息填写：
   - **国家/地区**：选择 ==United States==
   - **手机号**：填写第一步获得的美国手机号
   - **地址**：填写美国免税州地址（推荐选择以下州）

> [!info] 推荐免税州地址
> 选择以下州的地址可以避免 App Store 购买时产生额外税费：
> - **Oregon（俄勒冈州）**：无销售税
> - **Montana（蒙大拿州）**：无销售税
> - **Delaware（特拉华州）**：无销售税
>
> 地址可通过 Google Maps 搜索对应州的真实地址填入（如酒店、商场地址）。

**验证完成后：**
- 在 iPhone 上登录此 Apple ID
- 进入 App Store 确认已切换到美区（界面变为英文）

---

## 第三步：注册美区 PayPal

1. 访问 [PayPal 美国站](https://www.paypal.com/us/home)（确保在美国 IP 下）
2. 选择 **Personal Account** 注册
3. 关键信息填写：
   - **国家**：United States
   - **手机号**：第一步获得的美国手机号
   - **地址**：与 Apple ID 保持一致（同一免税州）
4. 绑定 **多币种信用卡**（MasterCard / AE / Visa）

> [!warning] 注意事项
> - 注册全程需保持美国 IP，切勿中途切换节点
> - PayPal 可能会要求验证手机号（短信验证码），确保 PayGo 号码可以正常接收短信
> - 如果信用卡绑定失败，可尝试换一张卡或联系发卡行确认是否拦截了境外交易
> - 首次绑卡后 PayPal 会扣除一笔小额验证金（约 $1），验证后会退回

---

## 第四步：Apple ID 绑定 PayPal 付款方式

1. iPhone 上进入 **Settings → Apple ID → Payment & Shipping**
2. 点击 **Add Payment Method**
3. 选择 **PayPal**，登录第三步注册的美区 PayPal 账号
4. 授权绑定完成

> [!tip] 验证是否成功
> 在 App Store 中尝试下载一个免费 App，如果能正常下载则说明付款方式配置成功。

---

## 第五步：下载 AI 工具 App

在美区 App Store 中搜索并下载：

| App | 搜索关键词 | 说明 |
|-----|-----------|------|
| **Claude** | Claude | Anthropic 出品 |
| **ChatGPT** | ChatGPT | OpenAI 出品 |
| **Gemini** | Gemini | Google 出品（也可网页端订阅） |

> [!note] 账号注册建议
> 推荐使用 **美区 Apple ID 登录**（Sign in with Apple）来注册 Claude 和 ChatGPT 账号，好处是：
> - 账号天然绑定美区，减少地区限制问题
> - 后续订阅直接走 IAP，流程最简

---

## 第六步：选择订阅计划并付款

打开对应 App → 进入订阅页面 → 选择计划 → 通过 **IAP（In-App Purchase）** 完成付款。

### 主流 AI 工具订阅价格参考

| 工具 | 免费版 | Pro/Plus 版 | 月费 (USD) |
|------|--------|------------|-----------|
| **Claude** | 有（限量） | Claude Pro | $20 |
| **ChatGPT** | 有（GPT-4o mini） | ChatGPT Plus | $20 |
| **Gemini** | 有 | Gemini Advanced | $20 |

> [!warning] IAP 订阅注意
> - Apple 会对 IAP 收取 30% 的平台费，但目前主流 AI 工具的 IAP 价格与官网一致（厂商自行承担了这部分成本）
> - 订阅后会**自动续费**，如需取消请在 iPhone **Settings → Apple ID → Subscriptions** 中操作
> - 首次订阅建议选择月付，确认服务满足需求后再考虑年付

---

## 特殊情况：Gemini 的订阅方式

> [!success] Gemini 无需通过 IAP
> Gemini 是个例外——==无需通过 App Store 的 IAP==，而是在 Google 账号后台添加 PayPal 作为付款方式，然后直接订阅。

**Gemini 订阅步骤：**
1. 登录 Google 账号，进入 [付款方式管理](https://myaccount.google.com/payments-and-subscriptions)
2. 在「付款方式」中添加 **第三步注册的美区 PayPal**
3. 访问 [Google One](https://one.google.com/) 订阅页面，选择包含 Gemini Advanced 的计划
4. 付款方式选择刚添加的 PayPal
5. 完成订阅

**Gemini CLI 的额外注意：**
- Gemini CLI 首次登录时需要**验证年龄**
- 前往 [Google 账号 → 个人信息](https://myaccount.google.com/personal-info) 中完成年龄（生日）认证即可
- 认证后 Gemini CLI 即可正常使用

---

## 常见问题

> [!faq]- PayPal 绑卡失败怎么办？
> - 确认信用卡支持外币交易（联系发卡行开通）
> - 确认注册全程使用美国 IP
> - 尝试换一张不同银行的信用卡
> - 部分银行的 Visa 卡成功率低于 MasterCard，可优先尝试 MasterCard

> [!faq]- App Store 付款失败怎么办？
> - 检查 PayPal 余额或信用卡额度是否充足
> - 确认 Apple ID 地区为美国
> - 尝试先充值 Apple Gift Card（美区），再用余额支付

> [!faq]- 已有国区 Apple ID，需要新注册吗？
> 是的，需要单独注册一个美区 Apple ID。iPhone 支持在 App Store 中切换不同地区的 Apple ID，日常使用国区，订阅时切换到美区即可。

> [!faq]- 订阅后能在电脑端使用吗？
> 可以。Claude、ChatGPT、Gemini 订阅后都支持跨平台使用（网页端、桌面端、移动端），订阅状态跟随账号而非设备。

---

## 费用总结

| 项目 | 费用 | 频率 |
|------|------|------|
| PayGo 美国手机号 | ~$3 | 每月 |
| AI 工具订阅（单个） | $20 | 每月 |
| **合计（订阅一个工具）** | **~$23** | **每月** |

---

## Related Documents

- 通用知识库网站搭建：用 AI 加静态站点生成工具打造团队知识库网站（流程示例）

---
