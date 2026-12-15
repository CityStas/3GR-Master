---
name: AvatarAnimationRules
last_updated: 2026-12-14T17:57:52Z
inherits:
  - Instance
  - Object
type: class
memory_category: Instances
summary: "Avatar rules that choose which animation pack characters use."
---

# Class: AvatarAnimationRules

> Avatar rules that choose which animation pack characters use.

## Description

**AvatarAnimationRules** holds the animation settings of an
[AvatarRules](/docs/reference/engine/classes/AvatarRules.md) tree, the scriptable counterpart of the animation settings
in [Avatar Settings](/docs/en-us/studio/avatar-settings.md). It takes effect only
as a child of an [AvatarRules](/docs/reference/engine/classes/AvatarRules.md) that is applied to a character with an
R15 rig.

## Properties

### Property: AvatarAnimationRules.AnimationPacksMode

```json
{
  "type": "AvatarSettingsAnimationPacksMode",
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

Determines which animations the character's default `Animate` script
plays:

- [AvatarSettingsAnimationPacksMode.PlayerChoice](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md), the default: the
  player's equipped animation packs.
- [AvatarSettingsAnimationPacksMode.StandardR15](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md): the standard R15
  animations.
- [AvatarSettingsAnimationPacksMode.StandardR6](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md): classic R6-style
  animations, played on the character's R15 rig.

[AvatarSettingsAnimationPacksMode.PlayerChoice](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md) and
[AvatarSettingsAnimationPacksMode.StandardR15](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md) work through
[StarterPlayer.AllowCustomAnimations](/docs/reference/engine/classes/StarterPlayer.md). Each time rules are applied
to a character with an R15 rig, that property is set to `false` for
[AvatarSettingsAnimationPacksMode.StandardR15](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md) and to `true`
otherwise. When the experience's own Avatar Settings are applied and set
[AvatarSettingsAnimationPacksMode.StandardR15](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md) together with custom
animation clips, it's set to `true` instead.

Every spawn of an R15 rig that uses the experience's Avatar Settings
counts as an application. Because the property is shared by the whole
experience, the most recent application decides it for every character
whose `Animate` script reads it. A
[AvatarSettingsAnimationPacksMode.StandardR15](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md) tree applied to one
character therefore switches every such character to the standard
animations, until the next spawn under different rules switches them back.

For a consistent result, set
[AvatarSettingsAnimationPacksMode.StandardR15](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md) in the experience's
Avatar Settings instead.

[AvatarSettingsAnimationPacksMode.StandardR6](/docs/reference/engine/enums/AvatarSettingsAnimationPacksMode.md) writes the R6-style
animation IDs into the `Animation` objects of this character's `Animate`
script only.

### Property: AvatarAnimationRules.CheerEmoteOverride

```json
{
  "type": "int64",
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

Overrides the animation played by the character's cheer emote:

- `-1`, the default: not overridden. The character plays its own cheer
  emote.
- `0`: overridden with nothing. The character plays the rig's standard
  cheer emote.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.ClimbAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
climbing:

- `-1`, the default: not overridden. The character plays whatever climbing
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 climbing animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.Dance2EmoteOverride

```json
{
  "type": "int64",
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

Overrides the animation played by the character's second dance emote:

- `-1`, the default: not overridden. The character plays its own second
  dance emote.
- `0`: overridden with nothing. The character plays the rig's standard
  second dance emote.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.Dance3EmoteOverride

```json
{
  "type": "int64",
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

Overrides the animation played by the character's third dance emote:

- `-1`, the default: not overridden. The character plays its own third
  dance emote.
- `0`: overridden with nothing. The character plays the rig's standard
  third dance emote.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.DanceEmoteOverride

```json
{
  "type": "int64",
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

Overrides the animation played by the character's first dance emote:

- `-1`, the default: not overridden. The character plays its own first
  dance emote.
- `0`: overridden with nothing. The character plays the rig's standard
  first dance emote.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.FallAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
falling:

- `-1`, the default: not overridden. The character plays whatever falling
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 falling animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.IdleAltAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays for
its alternate idle animation:

- `-1`, the default: not overridden. The character plays whatever
  alternate idle animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 alternate idle animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.IdleAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
idle:

- `-1`, the default: not overridden. The character plays whatever idle
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 idle animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.JumpAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
jumping:

- `-1`, the default: not overridden. The character plays whatever jumping
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 jumping animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.LaughEmoteOverride

```json
{
  "type": "int64",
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

Overrides the animation played by the character's laugh emote:

- `-1`, the default: not overridden. The character plays its own laugh
  emote.
- `0`: overridden with nothing. The character plays the rig's standard
  laugh emote.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.MoodAnimationOverride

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

Overrides the character's mood animation, an overlay the `Animate` script
layers on top of its other movement animations:

- `-1`, the default: not overridden. The character plays whatever mood
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 mood animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.PointEmoteOverride

```json
{
  "type": "int64",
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

Overrides the animation played by the character's point emote:

- `-1`, the default: not overridden. The character plays its own point
  emote.
- `0`: overridden with nothing. The character plays the rig's standard
  point emote.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.RunAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
running:

- `-1`, the default: not overridden. The character plays whatever running
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 running animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.SwimAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
swimming:

- `-1`, the default: not overridden. The character plays whatever swimming
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 swimming animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.SwimIdleAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
idle in the water:

- `-1`, the default: not overridden. The character plays whatever
  idle-while-swimming animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 idle-while-swimming animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.WalkAnimationOverride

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

Overrides the animation clip the character's `Animate` script plays while
walking:

- `-1`, the default: not overridden. The character plays whatever walking
  animation
  [AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md)
  selects.
- `0`: overridden with nothing. The character falls back to the standard
  R15 walking animation.
- A positive animation asset ID: overridden with that clip.

### Property: AvatarAnimationRules.WaveEmoteOverride

```json
{
  "type": "int64",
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

Overrides the animation played by the character's wave emote:

- `-1`, the default: not overridden. The character plays its own wave
  emote.
- `0`: overridden with nothing. The character plays the rig's standard
  wave emote.
- A positive animation asset ID: overridden with that clip.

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
