---
name: AvatarClothingRules
last_updated: 2026-12-14T17:57:52Z
inherits:
  - Instance
  - Object
type: class
memory_category: Instances
summary: "Avatar rules that limit how far layered clothing can extend from the body."
---

# Class: AvatarClothingRules

> Avatar rules that limit how far layered clothing can extend from the body.

## Description

**AvatarClothingRules** holds the clothing settings of an [AvatarRules](/docs/reference/engine/classes/AvatarRules.md)
tree, the scriptable counterpart of the **Clothing** section of
[Avatar Settings](/docs/en-us/studio/avatar-settings.md#clothing). It takes
effect only as a child of an [AvatarRules](/docs/reference/engine/classes/AvatarRules.md) that is applied to a
character with an R15 rig, and acts on the layered clothing the character
wears when the rules are applied.

## Properties

### Property: AvatarClothingRules.ClassicPantsOverride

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

Overrides the character's classic [Pants](/docs/reference/engine/classes/HumanoidDescription.md)
asset:

- `-1`, the default: not overridden. The character keeps whatever classic
  pants asset it already has.
- `0`: overridden with nothing. The character's own classic pants asset is
  removed.
- A positive asset ID: overridden with that asset.

### Property: AvatarClothingRules.ClassicShirtOverride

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

Overrides the character's classic [Shirt](/docs/reference/engine/classes/HumanoidDescription.md)
asset:

- `-1`, the default: not overridden. The character keeps whatever classic
  shirt asset it already has.
- `0`: overridden with nothing. The character's own classic shirt asset is
  removed.
- A positive asset ID: overridden with that asset.

### Property: AvatarClothingRules.ClassicTShirtOverride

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

Overrides the character's classic
[GraphicTShirt](/docs/reference/engine/classes/HumanoidDescription.md) asset:

- `-1`, the default: not overridden. The character keeps whatever classic
  T-shirt asset it already has.
- `0`: overridden with nothing. The character's own classic T-shirt asset
  is removed.
- A positive asset ID: overridden with that asset.

### Property: AvatarClothingRules.ClothingMode

```json
{
  "type": "AvatarSettingsClothingMode",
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

When [AvatarSettingsClothingMode.CustomLimit](/docs/reference/engine/enums/AvatarSettingsClothingMode.md), a layered clothing
item that extends outside
[LimitBounds](/docs/reference/engine/classes/AvatarClothingRules.md) after fitting to the
body isn't shown. The item isn't trimmed or destroyed: its whole mesh is
hidden, and the accessory stays on the character.

When [AvatarSettingsClothingMode.PlayerChoice](/docs/reference/engine/enums/AvatarSettingsClothingMode.md), the default, layered
clothing isn't limited.

### Property: AvatarClothingRules.DressSkirtAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's dress/skirt layered
clothing slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.JacketAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's jacket layered clothing
slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.LeftShoeAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's left shoe layered
clothing slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.LimitBounds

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

The bounds that layered clothing must fit within when
[ClothingMode](/docs/reference/engine/classes/AvatarClothingRules.md) is
[AvatarSettingsClothingMode.CustomLimit](/docs/reference/engine/enums/AvatarSettingsClothingMode.md). The bounds start as the box
around the character's body. Each component is a percentage of the body's
size on that axis, added to both sides of the box. For example,
`Vector3.new(0, 0, 25)` deepens the box by a quarter of the body's depth
in front and behind.

Defaults to `(0, 0, 0)`, the body's own box, so an item that extends past
the body on any axis isn't shown.

### Property: AvatarClothingRules.PantsAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's pants layered clothing
slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.RightShoeAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's right shoe layered
clothing slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.ShirtAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's layered shirt clothing
slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.ShortsAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's shorts layered clothing
slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.SweaterAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's sweater layered
clothing slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

### Property: AvatarClothingRules.TShirtAccessoryOverride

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

Overrides the [Accessory](/docs/reference/engine/classes/Accessory.md) in the character's layered T-shirt
clothing slot:

- `-1`, the default: not overridden. The slot keeps whatever layered
  clothing the player already has equipped.
- `0`: overridden with nothing. The player's own layered clothing in this
  slot is removed.
- A positive asset ID: overridden with that item.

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
