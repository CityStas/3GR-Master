---
name: AvatarBodyRules
last_updated: 2026-12-14T17:57:52Z
inherits:
  - Instance
  - Object
type: class
memory_category: Instances
summary: "Avatar rules that limit a character's height and body scales."
---

# Class: AvatarBodyRules

> Avatar rules that limit a character's height and body scales.

## Description

**AvatarBodyRules** holds the body settings of an [AvatarRules](/docs/reference/engine/classes/AvatarRules.md) tree,
the scriptable counterpart of the **Body** section of
[Avatar Settings](/docs/en-us/studio/avatar-settings.md#body). It takes effect
only as a child of an [AvatarRules](/docs/reference/engine/classes/AvatarRules.md) that is applied to a character with
an R15 rig.

Body rules apply in two steps:

1. When [BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
   [AvatarSettingsBuildMode.CustomBuild](/docs/reference/engine/enums/AvatarSettingsBuildMode.md), each body scale is clamped into
   its `CustomBuild` range.
2. When [ScaleMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
   [AvatarSettingsScaleMode.CustomScale](/docs/reference/engine/enums/AvatarSettingsScaleMode.md), the character is then scaled to
   fit [CustomWorldHeight](/docs/reference/engine/classes/AvatarBodyRules.md).

## Properties

### Property: AvatarBodyRules.AvatarType

```json
{
  "type": "GameAvatarType",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

When this [AvatarBodyRules](/docs/reference/engine/classes/AvatarBodyRules.md) is used as the experience's Avatar
Settings, determines the rig type a new character spawns with:
[GameAvatarType.R15](/docs/reference/engine/enums/GameAvatarType.md), [GameAvatarType.R6](/docs/reference/engine/enums/GameAvatarType.md), or
[GameAvatarType.PlayerChoice](/docs/reference/engine/enums/GameAvatarType.md), which keeps the player's own choice.
Defaults to [GameAvatarType.R15](/docs/reference/engine/enums/GameAvatarType.md).

Applying the tree to an existing character with
[ApplyAvatarRulesAsync()](/docs/reference/engine/classes/Humanoid.md) or
[LoadCharacterWithAvatarRulesAsync()](/docs/reference/engine/classes/Player.md)
can't change its rig type. If this property doesn't match the character's
existing rig, it's ignored and the engine logs a warning.

### Property: AvatarBodyRules.BuildMode

```json
{
  "type": "AvatarSettingsBuildMode",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

When [AvatarSettingsBuildMode.CustomBuild](/docs/reference/engine/enums/AvatarSettingsBuildMode.md), each of the character's
body scales is clamped into its range:

| Property                                       | Clamped scale                               |
| ---------------------------------------------- | ------------------------------------------- |
| [AvatarBodyRules.CustomBuildHeight](/docs/reference/engine/classes/AvatarBodyRules.md)      | [HumanoidDescription.HeightScale](/docs/reference/engine/classes/HumanoidDescription.md)     |
| [AvatarBodyRules.CustomBuildWidth](/docs/reference/engine/classes/AvatarBodyRules.md)       | [HumanoidDescription.WidthScale](/docs/reference/engine/classes/HumanoidDescription.md)      |
| [AvatarBodyRules.CustomBuildHead](/docs/reference/engine/classes/AvatarBodyRules.md)        | [HumanoidDescription.HeadScale](/docs/reference/engine/classes/HumanoidDescription.md)       |
| [AvatarBodyRules.CustomBuildBodyType](/docs/reference/engine/classes/AvatarBodyRules.md)    | [HumanoidDescription.BodyTypeScale](/docs/reference/engine/classes/HumanoidDescription.md)   |
| [AvatarBodyRules.CustomBuildProportions](/docs/reference/engine/classes/AvatarBodyRules.md) | [HumanoidDescription.ProportionScale](/docs/reference/engine/classes/HumanoidDescription.md) |

When [AvatarSettingsBuildMode.PlayerChoice](/docs/reference/engine/enums/AvatarSettingsBuildMode.md), the default, scales are
left as the player chose them.

### Property: AvatarBodyRules.CustomBuildBodyType

```json
{
  "type": "NumberRange",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

The allowed range of
[BodyTypeScale](/docs/reference/engine/classes/HumanoidDescription.md) when
[BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
[AvatarSettingsBuildMode.CustomBuild](/docs/reference/engine/enums/AvatarSettingsBuildMode.md). Defaults to `0` to `1`.

### Property: AvatarBodyRules.CustomBuildHead

```json
{
  "type": "NumberRange",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

The allowed range of [HeadScale](/docs/reference/engine/classes/HumanoidDescription.md) when
[BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
[AvatarSettingsBuildMode.CustomBuild](/docs/reference/engine/enums/AvatarSettingsBuildMode.md). Defaults to `0.95` to `1`.

### Property: AvatarBodyRules.CustomBuildHeight

```json
{
  "type": "NumberRange",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

The allowed range of [HeightScale](/docs/reference/engine/classes/HumanoidDescription.md)
when [BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
[AvatarSettingsBuildMode.CustomBuild](/docs/reference/engine/enums/AvatarSettingsBuildMode.md). Defaults to `0.9` to `1.05`.

This range limits a scale factor, not the character's height in studs. To
set the height in studs, use
[CustomWorldHeight](/docs/reference/engine/classes/AvatarBodyRules.md).

### Property: AvatarBodyRules.CustomBuildProportions

```json
{
  "type": "NumberRange",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

The allowed range of
[ProportionScale](/docs/reference/engine/classes/HumanoidDescription.md) when
[BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
[AvatarSettingsBuildMode.CustomBuild](/docs/reference/engine/enums/AvatarSettingsBuildMode.md). Defaults to `0` to `1`.

### Property: AvatarBodyRules.CustomBuildWidth

```json
{
  "type": "NumberRange",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

The allowed range of [WidthScale](/docs/reference/engine/classes/HumanoidDescription.md)
when [BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
[AvatarSettingsBuildMode.CustomBuild](/docs/reference/engine/enums/AvatarSettingsBuildMode.md). Defaults to `0.7` to `1`.

### Property: AvatarBodyRules.CustomWorldHeight

```json
{
  "type": "NumberRange",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

The allowed range of the character's height, in studs, when
[ScaleMode](/docs/reference/engine/classes/AvatarBodyRules.md) is
[AvatarSettingsScaleMode.CustomScale](/docs/reference/engine/enums/AvatarSettingsScaleMode.md). Defaults to `5.5` to `5.5`,
which makes every character 5.5 studs tall.

A character shorter than the minimum is scaled up to the minimum, and one
taller than the maximum is scaled down to the maximum. A character already
within the range isn't changed, so setting the minimum and maximum to the
same value gives every character the same height.

### Property: AvatarBodyRules.HeadOverride

```json
{
  "type": "int64",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

Overrides the character's [Head](/docs/reference/engine/classes/HumanoidDescription.md) asset:

- `-1`, the default: not overridden. The character keeps whatever head
  asset it already has.
- `0`: overridden with nothing. The character loses its own head asset and
  uses the standard body part instead.
- A positive asset ID: overridden with that asset.

### Property: AvatarBodyRules.LeftArmOverride

```json
{
  "type": "int64",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

Overrides the character's [LeftArm](/docs/reference/engine/classes/HumanoidDescription.md)
asset:

- `-1`, the default: not overridden. The character keeps whatever left arm
  asset it already has.
- `0`: overridden with nothing. The character loses its own left arm asset
  and uses the standard body part instead.
- A positive asset ID: overridden with that asset.

### Property: AvatarBodyRules.LeftLegOverride

```json
{
  "type": "int64",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

Overrides the character's [LeftLeg](/docs/reference/engine/classes/HumanoidDescription.md)
asset:

- `-1`, the default: not overridden. The character keeps whatever left leg
  asset it already has.
- `0`: overridden with nothing. The character loses its own left leg asset
  and uses the standard body part instead.
- A positive asset ID: overridden with that asset.

### Property: AvatarBodyRules.RightArmOverride

```json
{
  "type": "int64",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

Overrides the character's [RightArm](/docs/reference/engine/classes/HumanoidDescription.md)
asset:

- `-1`, the default: not overridden. The character keeps whatever right
  arm asset it already has.
- `0`: overridden with nothing. The character loses its own right arm
  asset and uses the standard body part instead.
- A positive asset ID: overridden with that asset.

### Property: AvatarBodyRules.RightLegOverride

```json
{
  "type": "int64",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

Overrides the character's [RightLeg](/docs/reference/engine/classes/HumanoidDescription.md)
asset:

- `-1`, the default: not overridden. The character keeps whatever right
  leg asset it already has.
- `0`: overridden with nothing. The character loses its own right leg
  asset and uses the standard body part instead.
- A positive asset ID: overridden with that asset.

### Property: AvatarBodyRules.ScaleMode

```json
{
  "type": "AvatarSettingsScaleMode",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

When [AvatarSettingsScaleMode.CustomScale](/docs/reference/engine/enums/AvatarSettingsScaleMode.md), every character is scaled
to fit within [CustomWorldHeight](/docs/reference/engine/classes/AvatarBodyRules.md):
characters shorter than the range grow to its minimum, and characters
taller than the range shrink to its maximum. The scaling is uniform, so
each body keeps its proportions.

When [AvatarSettingsScaleMode.PlayerChoice](/docs/reference/engine/enums/AvatarSettingsScaleMode.md), the default, the
character keeps the height the player chose.

### Property: AvatarBodyRules.TorsoOverride

```json
{
  "type": "int64",
  "access": "ReadWrite",
  "security": {
    "read": "None",
    "write": "None"
  },
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

Overrides the character's [Torso](/docs/reference/engine/classes/HumanoidDescription.md) asset:

- `-1`, the default: not overridden. The character keeps whatever torso
  asset it already has.
- `0`: overridden with nothing. The character loses its own torso asset
  and uses the standard body part instead.
- A positive asset ID: overridden with that asset.

## Inherited Members

### From [Instance](/docs/reference/engine/classes/Instance.md)

- **Property `Archivable`** (`boolean`): Determines if an Instance and its descendants can be cloned using
- **Property `archivable`** (`boolean`):  *(deprecated, hidden)*
- **Property `Capabilities`** (`SecurityCapabilities`): The set of capabilities allowed to be used for scripts inside this
- **Property `IsInSandbox`** (`boolean`): Indicates whether the instance is inside a sandboxed container.
- **Property `Name`** (`string`): A non-unique identifier of the Instance.
- **Property `Parent`** (`Instance`): Determines the hierarchical parent of the Instance.
- **Property `PredictionMode`** (`PredictionMode`): Reflects the client-side prediction mode applied to the instance under
- **Property `RobloxLocked`** (`boolean`): A deprecated property that used to protect CoreGui objects. *(hidden)*
- **Property `Sandboxed`** (`boolean`): When enabled, the instance can only access abilities in its `Capabilities`
- **Property `UniqueId`** (`UniqueId`): A unique identifier for the instance.
- **Method `AddTag(tag: string): ()`**: Applies a tag to the instance.
- **Method `children(): Instances`**: Returns an array of the object's children. *(deprecated)*
- **Method `ClearAllChildren(): ()`**: This method destroys all of an instance's children.
- **Method `Clone(): Instance`**: Create a copy of an instance and all its descendants, ignoring instances
- **Method `clone(): Instance`**:  *(deprecated)*
- **Method `Destroy(): ()`**: Sets the Instance.Parent property to `nil`, locks the
- **Method `destroy(): ()`**:  *(deprecated)*
- **Method `FindFirstAncestor(name: string): Instance?`**: Returns the first ancestor of the Instance whose
- **Method `FindFirstAncestorOfClass(className: string): Instance?`**: Returns the first ancestor of the Instance whose
- **Method `FindFirstAncestorWhichIsA(className: string): Instance?`**: Returns the first ancestor of the Instance for whom
- **Method `FindFirstChild(name: string, recursive?: boolean): Instance?`**: Returns the first child of the Instance found with the given name.
- **Method `findFirstChild(name: string, recursive?: boolean): Instance`**:  *(deprecated)*
- **Method `FindFirstChildOfClass(className: string): Instance?`**: Returns the first child of the Instance whose
- **Method `FindFirstChildWhichIsA(className: string, recursive?: boolean): Instance?`**: Returns the first child of the Instance for whom
- **Method `FindFirstDescendant(name: string): Instance?`**: Returns the first descendant found with the given Instance.Name.
- **Method `GetActor(): Actor?`**: Returns the Actor associated with the Instance, if any.
- **Method `GetAttribute(attribute: string): Variant`**: Returns the value which has been assigned to the given attribute name.
- **Method `GetAttributeChangedSignal(attribute: string): RBXScriptSignal`**: Returns an event that fires when the given attribute changes.
- **Method `GetAttributes(): Dictionary`**: Returns a dictionary of the instance's attributes.
- **Method `GetChildren(): Instances`**: Returns an array containing all of the instance's children.
- **Method `getChildren(): Instances`**:  *(deprecated)*
- **Method `GetDebugId(scopeLength?: int): string`**: Returns a coded string of the debug ID used internally by Roblox.
- **Method `GetDescendants(): Instances`**: Returns an array containing all of the descendants of the instance.
- **Method `GetFullName(): string`**: Returns a string describing the instance's ancestry.
- **Method `GetStyled(name: string, selector: string?): Variant`**: Returns the styled or explicitly modified value of the specified property,
- **Method `GetStyledPropertyChangedSignal(property: string): RBXScriptSignal`**: Returns an event that fires when the given style property changes on the
- **Method `GetTags(): Array`**: Gets an array of all tags applied to the instance.
- **Method `HasTag(tag: string): boolean`**: Check whether the instance has a given tag.
- **Method `IsAncestorOf(descendant: Instance): boolean`**: Returns true if an Instance is an ancestor of the given
- **Method `IsDescendantOf(ancestor: Instance): boolean`**: Returns `true` if an Instance is a descendant of the given
- **Method `isDescendantOf(ancestor: Instance): boolean`**:  *(deprecated)*
- **Method `IsPropertyModified(property: string): boolean`**: Returns `true` if the value stored in the specified property is not equal
- **Method `QueryDescendants(selector: string): Instances`**: Returns an array containing all descendants of the instance that match the
- **Method `Remove(): ()`**: Sets the object's `Parent` to `nil`, and does the same for all its *(deprecated)*
- **Method `remove(): ()`**:  *(deprecated)*
- **Method `RemoveTag(tag: string): ()`**: Removes a tag from the instance.
- **Method `ResetPropertyToDefault(property: string): ()`**: Resets a property to its default value.
- **Method `SetAttribute(attribute: string, value: Variant): ()`**: Sets the attribute with the given name to the given value.
- **Method `WaitForChild(childName: string, timeOut: double): Instance`**: Returns the child of the Instance with the given name. If the
- **Event `AncestryChanged`**: Fires when the Instance.Parent property of this object or one of
- **Event `AttributeChanged`**: Fires whenever an attribute is changed on the Instance.
- **Event `ChildAdded`**: Fires after an object is parented to this Instance.
- **Event `childAdded`**:  *(deprecated)*
- **Event `ChildRemoved`**: Fires after a child is removed from this Instance.
- **Event `DescendantAdded`**: Fires after a descendant is added to the Instance.
- **Event `DescendantRemoving`**: Fires immediately before a descendant of the Instance is removed.
- **Event `Destroying`**: Fires immediately before (or is deferred until after) the instance is
- **Event `StyledPropertiesChanged`**: Fires whenever any style property is changed on the instance, including

### From [Object](/docs/reference/engine/classes/Object.md)

- **Property `ClassName`** (`string`): A read-only string representing the class this Object belongs to.
- **Property `className`** (`string`):  *(deprecated)*
- **Method `GetPropertyChangedSignal(property: string): RBXScriptSignal`**: Get an event that fires when a given property of the object changes.
- **Method `IsA(className: string): boolean`**: Returns true if an object's class matches or inherits from a given class.
- **Method `isA(className: string): boolean`**:  *(deprecated)*
- **Event `Changed`**: Fires immediately after a property of the object changes, with some
