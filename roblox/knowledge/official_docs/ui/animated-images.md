---
title: "Animated images"
url: /docs/en-us/ui/animated-images
last_updated: 2026-12-14T17:58:02Z
description: "AnimatedImage assets and the AnimationPlayer object play frame-based 2D sprite animations in an ImageLabel."
---

# Animated images

> **Success:** Animated images are currently in beta. Enable them through **File** ⟩ **Beta Features** ⟩ **AnimatedImage**, then restart Studio.

An **animated image** is a frame-based 2D animation, such as a character's walk cycle, a looping effect, or an animated UI element, that plays inside an `Class.ImageLabel`. Animated images use two parts:

- An **`Enum.AssetType.AnimatedImage|AnimatedImage` asset** holds the animation's frames and the named **clips** that group them, such as `Idle`, `Walk`, and `Jump`, along with each frame's timing.
- An **`Class.AnimationPlayer|AnimationPlayer`** object plays the asset and drives the image of its parent `Class.ImageLabel`.

`Class.AnimationClipProvider` lets you inspect the clips and frames in an `Enum.AssetType.AnimatedImage|AnimatedImage` asset, and create new clips while the experience runs.

> **Warning:** During the beta, animated images only work in Studio. You can't publish an experience that uses them until they're released to the client.
## Create an AnimatedImage asset

You can create an `Enum.AssetType.AnimatedImage|AnimatedImage` asset from the following file types:

| Source | File types | How clips are created |
| --- | --- | --- |
| **Aseprite file** | `.aseprite`, `.ase` | Automatically, from the file's tags. |
| **GIF file** | `.gif` | Automatically, as a single clip. |
| **Spritesheet** | `.png`, `.jpg`, `.jpeg` | You slice the sheet into frames and define clips in the **2D Animation** tool. |
| **Image series** | `.png`, `.jpg`, `.jpeg` | You group the images into clips in the **2D Animation** tool. |

Every `Enum.AssetType.AnimatedImage|AnimatedImage` asset also includes a clip named `default` that plays all of its frames in order.

### Import Aseprite and GIF files

Aseprite and GIF files import in one step, with all of their frames, clips, and frame timing. Import a file from any of the following places:

- The **Import** button in the **Asset Manager**.
- **File** > **Import**.
- **Add File** in the Import queue.
- The **2D Animation** tool in the **UI** tab.

For an Aseprite file, each tag becomes a named clip. A GIF file only has the `default` clip. When the upload finishes, the new `Enum.AssetType.AnimatedImage|AnimatedImage` asset appears under **Recently Uploaded** in the Asset Manager.

### Import spritesheets and image series

Spritesheets and image series need extra setup before they become an `Enum.AssetType.AnimatedImage|AnimatedImage` asset. Open the **2D Animation** tool from the **UI** tab, then choose your files:

- **Spritesheet** — First, slice the image into frames by setting the number of rows and columns, then click **Create clips**.
- **Image series** — You start directly on the clip creation page.

On the clip creation page, group frames into named clips, set each clip's speed, and preview each clip before you upload. Clips you don't name are labeled `Clip 1`, `Clip 2`, and so on.

To use images that are already in your Asset Manager, select them, right-click, and choose **Create 2D Animation**.

### Add an animated image to your place

Double-click an `Enum.AssetType.AnimatedImage|AnimatedImage` asset in the Asset Manager to add it to your place. Studio sets it as the `Class.AnimationPlayer.AnimationContent|AnimationContent` of a new `Class.AnimationPlayer|AnimationPlayer`:

- If nothing is selected in the Explorer, Studio creates a `Class.ScreenGui` in `Class.StarterGui` with an `Class.ImageLabel` and `Class.AnimationPlayer|AnimationPlayer`.
- If an `Class.ImageLabel` is selected, Studio adds an `Class.AnimationPlayer|AnimationPlayer` under it.
- Otherwise, Studio adds an `Class.ImageLabel` and `Class.AnimationPlayer|AnimationPlayer` under the selection.

You can also upload Aseprite files as `Enum.AssetType.AnimatedImage|AnimatedImage` assets with the Open Cloud [Assets API](/docs/en-us/cloud/guides/usage-assets.md).

## Play an animated image

To play an `Enum.AssetType.AnimatedImage|AnimatedImage` asset manually:

1. Insert an `Class.ImageLabel` into a `Class.ScreenGui`, `Class.BillboardGui`, or `Class.SurfaceGui`.
2. Insert an `Class.AnimationPlayer|AnimationPlayer` as a child of the `Class.ImageLabel`.
3. In the **Properties** window, set the `Class.AnimationPlayer|AnimationPlayer`'s `Class.AnimationPlayer.AnimationContent|AnimationContent` property to your `Enum.AssetType.AnimatedImage|AnimatedImage` asset.

By default, `Class.AnimationPlayer.AutoPlay|AutoPlay` and `Class.AnimationPlayer.Loop|Loop` are both `true`, so the animation starts as soon as the content loads and repeats until you stop it.

> **Info:** To stop every `Class.AnimationPlayer|AnimationPlayer` from playing while you edit, turn off **Auto-play AnimatedImages** in the **GUI** section of the viewport settings. This Studio-only setting doesn't change the `Class.AnimationPlayer.AutoPlay|AutoPlay` property, which still controls playback when the experience runs.
## Control playback

Set the following `Class.AnimationPlayer|AnimationPlayer` properties to change how an animation plays:

| Property | Description |
| --- | --- |
| `Class.AnimationPlayer.AutoPlay\|AutoPlay` | Whether the animation starts automatically when `Class.AnimationPlayer.AnimationContent\|AnimationContent` loads. Defaults to `true`. |
| `Class.AnimationPlayer.Loop\|Loop` | Whether the animation restarts after it finishes. Defaults to `true`. |
| `Class.AnimationPlayer.Speed\|Speed` | A multiplier on the playback rate. Defaults to `1`. Values above `1` play faster, values between `0` and `1` play slower, and negative values play in reverse from the end of the clip. |
| `Class.AnimationPlayer.TimePosition\|TimePosition` | The playback position within the active clip, in seconds. Set it to seek. |
| `Class.AnimationPlayer.Enabled\|Enabled` | Whether the `Class.AnimationPlayer\|AnimationPlayer` is active. Defaults to `true`. |

In scripts, call `Class.AnimationPlayer:Play()|Play()`, `Class.AnimationPlayer:Pause()|Pause()`, and `Class.AnimationPlayer:Stop()|Stop()` to control playback, and read `Class.AnimationPlayer.IsPlaying|IsPlaying` to check whether it's playing:

- `Class.AnimationPlayer:Pause()|Pause()` keeps the current position. `Class.AnimationPlayer:Play()|Play()` then resumes from that position.
- `Class.AnimationPlayer:Stop()|Stop()` keeps the current frame on screen and fires the `Class.AnimationPlayer.Stopped|Stopped` event. `Class.AnimationPlayer:Play()|Play()` then restarts from the beginning of the clip.
- When `Class.AnimationPlayer.Loop|Loop` is `false`, the `Class.AnimationPlayer.Ended|Ended` event fires once the animation finishes.

```lua
local animationPlayer = script.Parent.AnimationPlayer

animationPlayer.Loop = false
animationPlayer:Play()

animationPlayer.Ended:Connect(function()
	print("Animation finished")
end)
```

Playback isn't synchronized between the server and clients. Each one runs its own playback, so the frame shown can differ between clients.

## Switch clips

An `Class.AnimationPlayer|AnimationPlayer` plays one clip at a time. After you set `Class.AnimationPlayer.AnimationContent|AnimationContent`, the asset's clips appear in the **Properties** window, so you can pick a clip there without a script.

In scripts, use `Class.AnimationPlayer:GetParameter()|GetParameter()` and `Class.AnimationPlayer:SetParameter()|SetParameter()` with the following parameter names to read and change playback state:

- `"Clip"` — The name of the active clip. Defaults to the first clip in the asset.
- `"CurrentFrame"` — The index of the frame on screen, starting at `1`. Each client and the server track their own value, and it isn't saved.

```lua
local animationPlayer = script.Parent.AnimationPlayer

-- Switch to the "Walk" clip
animationPlayer:SetParameter("Clip", "Walk")

-- Jump to the third frame of the active clip
animationPlayer:SetParameter("CurrentFrame", 3)

print(animationPlayer:GetParameter("Clip"))
```

To clear a value you set, call `Class.AnimationPlayer:SetParameter()|SetParameter()` with only the parameter name.

## Inspect and create clips

Use the following `Class.AnimationClipProvider` methods to work with the clips in an `Enum.AssetType.AnimatedImage|AnimatedImage` asset:

- `Class.AnimationClipProvider:GetAnimatedImageClipsAsync()|GetAnimatedImageClipsAsync()` returns the names of every clip in the asset.
- `Class.AnimationClipProvider:GetAnimatedImageClipFramesAsync()|GetAnimatedImageClipFramesAsync()` returns the frames in one clip. Each frame has a `FrameName` and a `Duration` in seconds.
- `Class.AnimationClipProvider:GetAnimatedImageFrameIndexAtTimeAsync()|GetAnimatedImageFrameIndexAtTimeAsync()` returns the frame index that a clip shows at a given time, without advancing an `Class.AnimationPlayer|AnimationPlayer`.
- `Class.AnimationClipProvider:GetAnimatedImageClipsChangedSignal()|GetAnimatedImageClipsChangedSignal()` returns an event that fires when the asset finishes loading or when its list of clips changes.

To build a new clip from existing frames, or to replace a clip with the same name, call `Class.AnimationClipProvider:AddAnimatedImageClipAsync()|AddAnimatedImageClipAsync()`. The following example reuses the frames of an existing clip with new timing:

```lua
local AnimationClipProvider = game:GetService("AnimationClipProvider")

local animationPlayer = script.Parent.AnimationPlayer
local content = animationPlayer.AnimationContent

local clip = AnimationClipProvider:GetAnimatedImageClipFramesAsync(content, "ExistingClip")

local clipFrames = {
	{ FrameName = clip[1].FrameName, Duration = 0.4 },
	{ FrameName = clip[2].FrameName, Duration = 0.2 },
	{ FrameName = clip[3].FrameName, Duration = 0.4 },
	{ FrameName = clip[2].FrameName, Duration = 0.2 },
}

AnimationClipProvider:AddAnimatedImageClipAsync(content, "CustomClip", clipFrames)
animationPlayer:SetParameter("Clip", "CustomClip")
```

Clips that you create this way don't change the asset. They aren't saved or replicated, so they only exist in the current session on the client or server that created them.

## Known limitations

While animated images are in beta:

- Spritesheets must be sliced in a uniform grid.
- A clip must use consecutive frames.
- A clip's timing is divided evenly across all of its frames.
- Playback isn't synchronized across clients.
- The Creator Hub and the **Development Items** pages don't fully support displaying `Enum.AssetType.AnimatedImage|AnimatedImage` assets yet.
- In Team Create, collaborators must also turn on the beta to see animated images play, insert `Class.AnimationPlayer|AnimationPlayer` objects, or import files. `Class.AnimationPlayer:Play()|Play()` and `Class.AnimationPlayer:Stop()|Stop()` only affect your own Studio session.
- `Class.ContentProvider:PreloadAsync()` doesn't load `Enum.AssetType.AnimatedImage|AnimatedImage` clips yet.
