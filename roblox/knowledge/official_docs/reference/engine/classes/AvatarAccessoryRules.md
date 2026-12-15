---
name: AvatarAccessoryRules
last_updated: 2026-12-14T17:57:52Z
inherits:
  - Instance
  - Object
type: class
memory_category: Instances
summary: "Avatar rules that turn off accessory effects and limit the size of rigid accessories."
---

# Class: AvatarAccessoryRules

> Avatar rules that turn off accessory effects and limit the size of rigid
> accessories.

## Description

**AvatarAccessoryRules** holds the accessory settings of an
[AvatarRules](/docs/reference/engine/classes/AvatarRules.md) tree, the scriptable counterpart of the **Accessories**
section of [Avatar Settings](/docs/en-us/studio/avatar-settings.md#accessories).
It takes effect only as a child of an [AvatarRules](/docs/reference/engine/classes/AvatarRules.md) that is applied to a
character with an R15 rig.

The rules act on the [Accessories](/docs/reference/engine/classes/Accessory.md) that are children of the
character when the rules are applied. Accessories added afterward aren't
affected until rules are applied again.

## Properties

### Property: AvatarAccessoryRules.AccessoryMode

```json
{
  "type": "AvatarSettingsAccessoryMode",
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

When [AvatarSettingsAccessoryMode.CustomLimit](/docs/reference/engine/enums/AvatarSettingsAccessoryMode.md), each rigid accessory
whose `Handle` extends outside
[LimitBounds](/docs/reference/engine/classes/AvatarAccessoryRules.md) is handled as
[LimitMethod](/docs/reference/engine/classes/AvatarAccessoryRules.md) specifies. Layered
clothing isn't checked; use [AvatarClothingRules](/docs/reference/engine/classes/AvatarClothingRules.md) to limit it. When
[AvatarSettingsAccessoryMode.PlayerChoice](/docs/reference/engine/enums/AvatarSettingsAccessoryMode.md), the default, accessory
size isn't limited.

### Property: AvatarAccessoryRules.BackAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's back accessory slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

### Property: AvatarAccessoryRules.EnableEmissives

```json
{
  "type": "boolean",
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

When `false`, [EmissiveStrength](/docs/reference/engine/classes/SurfaceAppearance.md)
is set to `0` on every [SurfaceAppearance](/docs/reference/engine/classes/SurfaceAppearance.md) in the character,
including those on body parts and held tools, not only accessories.
Defaults to `true`.

### Property: AvatarAccessoryRules.EnableSound

```json
{
  "type": "boolean",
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

When `false`, every [Sound](/docs/reference/engine/classes/Sound.md), [Script](/docs/reference/engine/classes/Script.md), and [LocalScript](/docs/reference/engine/classes/LocalScript.md)
inside the character's accessories is destroyed.
[ModuleScripts](/docs/reference/engine/classes/ModuleScript.md) are kept. Defaults to `true`.

### Property: AvatarAccessoryRules.EnableSpawnEffects

```json
{
  "type": "boolean",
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

When `false`, [AssetType.SpawnEffect](/docs/reference/engine/enums/AssetType.md) accessories attached to the
character don't play when it spawns. Defaults to `true`.

### Property: AvatarAccessoryRules.EnableVFX

```json
{
  "type": "boolean",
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

When `false`, every [ParticleEmitter](/docs/reference/engine/classes/ParticleEmitter.md), [Sparkles](/docs/reference/engine/classes/Sparkles.md),
[Light](/docs/reference/engine/classes/Light.md), [Smoke](/docs/reference/engine/classes/Smoke.md), [Trail](/docs/reference/engine/classes/Trail.md), and [Fire](/docs/reference/engine/classes/Fire.md) inside the
character's accessories is destroyed. [Beams](/docs/reference/engine/classes/Beam.md) are kept.
Defaults to `true`.

### Property: AvatarAccessoryRules.FaceAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's face accessory slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

### Property: AvatarAccessoryRules.FrontAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's front accessory slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

### Property: AvatarAccessoryRules.HairAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's hair accessory slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

### Property: AvatarAccessoryRules.HeadAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's head accessory (hat)
slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

### Property: AvatarAccessoryRules.LimitBounds

```json
{
  "type": "Vector3",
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

The bounds that rigid accessories must fit within when
[AccessoryMode](/docs/reference/engine/classes/AvatarAccessoryRules.md) is
[AvatarSettingsAccessoryMode.CustomLimit](/docs/reference/engine/enums/AvatarSettingsAccessoryMode.md). The bounds start as the
box around the character's body, aligned with its `HumanoidRootPart`. Each
component is a percentage of the body's size on that axis, added to both
sides of the box. For example, `Vector3.new(50, 0, 0)` widens the box by
half the body's width on the left and on the right.

Defaults to `(0, 0, 0)`, the body's own box, which most hats and other
accessories that stick out from the body exceed. An accessory is measured
by the box around its `Handle`.

### Property: AvatarAccessoryRules.LimitMethod

```json
{
  "type": "AvatarSettingsAccessoryLimitMethod",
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

Determines what happens to a rigid accessory that extends outside
[LimitBounds](/docs/reference/engine/classes/AvatarAccessoryRules.md) when
[AccessoryMode](/docs/reference/engine/classes/AvatarAccessoryRules.md) is
[AvatarSettingsAccessoryMode.CustomLimit](/docs/reference/engine/enums/AvatarSettingsAccessoryMode.md):

- [AvatarSettingsAccessoryLimitMethod.Remove](/docs/reference/engine/enums/AvatarSettingsAccessoryLimitMethod.md), the default: the
  accessory is destroyed.
- [AvatarSettingsAccessoryLimitMethod.Scale](/docs/reference/engine/enums/AvatarSettingsAccessoryLimitMethod.md): the accessory is shrunk
  toward its attachment point until it fits. It's destroyed instead if its
  attachment point is outside the bounds, or if fitting would shrink it
  below 5% of its original size or below 0.01 studs on any axis.

### Property: AvatarAccessoryRules.NeckAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's neck accessory slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

### Property: AvatarAccessoryRules.ShoulderAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's shoulder accessory
slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

### Property: AvatarAccessoryRules.WaistAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's waist accessory slot:

- `-1`, the default: not overridden. The slot keeps whatever accessory the
  player already has equipped.
- `0`: overridden with nothing. The player's own accessory in this slot is
  removed.
- A positive asset ID: overridden with that accessory.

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
