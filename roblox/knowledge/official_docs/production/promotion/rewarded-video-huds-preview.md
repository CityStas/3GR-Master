---
title: "Rewarded Video HUD Beta"
url: /docs/en-us/production/promotion/rewarded-video-huds-preview
last_updated: 2026-12-14T17:57:50Z
description: "Join the closed beta for Rewarded HUD, a drag-and-drop template that adds a Rewarded Video placement to your game without writing new UI code."
---

# Rewarded Video HUD Beta

Get early access to Rewarded Video templates

Add Rewarded Video to your game with a drag-and-drop HUD template in minutes, no coding needed. Implement and run 1,000 impressions by December 31 to be eligible for $100 in ad credits.

[Start now](https://docs.google.com/forms/d/e/1FAIpQLSfTXaGmF5gUxXnOfOw9c6sEZBcG5yDM2KAYhM1Kcj1sfgh-QQ/viewform)

![In-game Rewarded HUD prompt offering a Flare item unlock with a Watch Ad button](../../assets/monetization/rewarded-video-huds-preview/flare-reward-hud.png)

Earn $100 in Roblox Ads Manager credit

December 31

Implementation deadline

##### Join beta and implement

Self-serve using the [implementation guide](/docs/en-us/production/promotion/rewarded-hud-installation-guide.md) below.

December 31

Confirmation deadline

##### Confirm implementation

Submit the implementation form to confirm that you've successfully implemented. To qualify, your game must record at least 1,000 Rewarded Video ad impressions by December 31.

January 31

Ad credit payout

##### Receive $100 credit

After Roblox verifies your December impressions, $100 in Ads Manager credit lands in your account by January 31.

$100

Ads Manager credit for each qualifying beta creator

Payout by January 31

2027

General availability for all creators. Beta gives you early access.

Beta now open

Set up in Studio in 5 minutes

Get everything you need to set up the HUD here: the [HUD Placement Installation Guides](/docs/en-us/production/promotion/rewarded-hud-installation-guide.md), the [Single_Ad_Reward HUD template](../../assets/monetization/rewarded-video-huds-preview/Single_Ad_Reward_HUD.rbxm), and the installation video. Questions? Contact [adproductops@roblox.com](/docs/en-us/production/promotion/mailto:adproductops@roblox.com.md).

##### Setup steps

1.

Check ad eligibility

Open the Creator Hub and check your game's ad eligibility status (for example, under Monetization > Ads > Eligibility or the Immersive Ads eligibility tab). Only eligible creators and experiences can take part in the beta.

2.

Implement templates

Everything ships self-contained inside a single [`ScreenGui`](/docs/en-us/reference/engine/classes/ScreenGui.md) named `Single_Ad_Reward`, with `Shared`, `ServerCode`, and `ClientCode` folders pre-wired. Drop it directly into [`StarterGui`](/docs/en-us/reference/engine/classes/StarterGui.md) without splitting its internal folders, then set `DevProductId` to your developer product's numeric ID and `PlacementId` to your ad placement ID from the Creator Hub. Make sure your existing [`MarketplaceService.ProcessReceipt`](/docs/en-us/reference/engine/classes/MarketplaceService.md#ProcessReceipt) callback grants the reward when the ad completes.

3.

Submit the implementation form

[Submit the implementation form](https://docs.google.com/forms/d/e/1FAIpQLSfTXaGmF5gUxXnOfOw9c6sEZBcG5yDM2KAYhM1Kcj1sfgh-QQ/viewform) once you've successfully implemented the HUD, with your email and Universe ID (not your Place ID), so we can track your implementation and follow up with you.

![In-game Rewarded HUD prompt offering a Red Buddy reward with a Watch Ad button](../../assets/monetization/rewarded-video-huds-preview/red-buddy-reward-hud.png)

Confirm your Rewarded Video implementation

Submit the implementation form after you've implemented the Rewarded HUD in your experience. To qualify for $100 in Ads Manager credit, your game must record at least 1,000 Rewarded Video ad impressions by December 31.

[Open the implementation form](https://docs.google.com/forms/d/e/1FAIpQLSfTXaGmF5gUxXnOfOw9c6sEZBcG5yDM2KAYhM1Kcj1sfgh-QQ/viewform)

Frequently asked questions

How do I qualify for the $100 Ads Manager credit?

Implement the HUD: drop the `Single_Ad_Reward` [`ScreenGui`](/docs/en-us/reference/engine/classes/ScreenGui.md) into [`StarterGui`](/docs/en-us/reference/engine/classes/StarterGui.md) and set your `DevProductId` and `PlacementId`. Then [submit the implementation form](https://docs.google.com/forms/d/e/1FAIpQLSfTXaGmF5gUxXnOfOw9c6sEZBcG5yDM2KAYhM1Kcj1sfgh-QQ/viewform) to confirm. Your game must record at least 1,000 Rewarded Video ad impressions by December 31, 2026. Once delivery is verified via your `PlacementId` telemetry, you'll receive $100 in Roblox Ads Manager credit by January 31.

Can I earn multiple credits if I have more than one eligible experience?

No. The $100 Ads Manager credit is limited to one per creator account. If you run Rewarded HUD placements across multiple universes, they all count toward the same account, which can receive the credit only once.

When will Rewarded HUD be available to all creators?

Joining this limited beta gives you early access to Rewarded HUD ahead of its planned general release to all creators in 2027.

Do I need to remove my existing Rewarded Billboards?

No. Rewarded HUD is a separate system with its own save data (`SingleAdRewardHUDData`), so you can run Rewarded HUD placements and Rewarded Billboards side by side in the same game.

Why don't claims carry over between sessions in Studio?

To persist claim limits and cooldowns in Studio, open Game Settings, select Security, and enable Enable Studio Access to API Services. Without data store access enabled in Studio, claims only persist for the current play session.

Can I customize the HUD UI or run multiple HUDs?

Yes. You can restyle `HUDButton` and `RewardsContainer` however you like. Moving or resizing the default button disables auto-stacking and TopbarPlus docking for that instance. You can also duplicate `Single_Ad_Reward` in [`StarterGui`](/docs/en-us/reference/engine/classes/StarterGui.md) with distinct `PlacementId` values to run multiple independent HUD rewards.
