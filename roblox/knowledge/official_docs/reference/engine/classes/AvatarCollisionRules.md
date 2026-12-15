---
name: AvatarCollisionRules
last_updated: 2026-12-14T17:57:52Z
inherits:
  - Instance
  - Object
type: class
memory_category: Instances
summary: "Avatar rules that control how a character collides with the world and detects touches."
---

# Class: AvatarCollisionRules

> Avatar rules that control how a character collides with the world and detects
> touches.

## Description

**AvatarCollisionRules** holds the collision settings of an
[AvatarRules](/docs/reference/engine/classes/AvatarRules.md) tree, the scriptable counterpart of the collision settings
in [Avatar Settings](/docs/en-us/studio/avatar-settings.md). It takes effect only
as a child of an [AvatarRules](/docs/reference/engine/classes/AvatarRules.md) that is applied to a character with an
R15 rig.

## Properties

### Property: AvatarCollisionRules.BodyPartsCollidableOnDeath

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

When a character with
[BreakJointsOnDeath](/docs/reference/engine/classes/Humanoid.md) enabled dies, its
body parts separate into individual physical parts. This property
determines whether those separated parts can then collide with each other
and the rest of the world, which affects how they come to rest. Defaults
to `true`.

### Property: AvatarCollisionRules.CollisionMode

```json
{
  "type": "AvatarSettingsCollisionMode",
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

Determines the character's collision geometry:

- [AvatarSettingsCollisionMode.Default](/docs/reference/engine/enums/AvatarSettingsCollisionMode.md), the default: each body part
  collides with its own geometry.
- [AvatarSettingsCollisionMode.Legacy](/docs/reference/engine/enums/AvatarSettingsCollisionMode.md): each body part's collision
  geometry is replaced with a box inside the part.
- [AvatarSettingsCollisionMode.SingleCollider](/docs/reference/engine/enums/AvatarSettingsCollisionMode.md): one invisible box,
  sized by
  [SingleColliderSize](/docs/reference/engine/classes/AvatarCollisionRules.md),
  collides for the whole character.

With [AvatarSettingsCollisionMode.SingleCollider](/docs/reference/engine/enums/AvatarSettingsCollisionMode.md), the engine adds an
invisible [Part](/docs/reference/engine/classes/Part.md) named `CollisionPart` to the character, welded to
the `HumanoidRootPart`, and the character's other parts, including
accessories and equipped [Tools](/docs/reference/engine/classes/Tool.md), stop colliding. Which parts
detect touches and spatial queries is set by
[TouchAndQueryDetectionMode](/docs/reference/engine/classes/AvatarCollisionRules.md).

### Property: AvatarCollisionRules.HitboxSize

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

The size, in studs, of the noncolliding, massless hitbox welded to the
character's `HumanoidRootPart` when
[TouchAndQueryDetectionMode](/docs/reference/engine/classes/AvatarCollisionRules.md)
is [AvatarSettingsTouchAndQueryDetectionMode.UseHitbox](/docs/reference/engine/enums/AvatarSettingsTouchAndQueryDetectionMode.md). This hitbox
is the only part that detects touches and spatial queries in that mode.
Defaults to `(2, 5.5, 1)`. Ignored in other `TouchAndQueryDetectionMode`
values.

### Property: AvatarCollisionRules.SingleColliderSize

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

The size, in studs, of the `CollisionPart` box used when
[CollisionMode](/docs/reference/engine/classes/AvatarCollisionRules.md) is
[AvatarSettingsCollisionMode.SingleCollider](/docs/reference/engine/enums/AvatarSettingsCollisionMode.md). Defaults to
`(2, 3, 1)`. The size doesn't change with the character's body scale.

The collider's top is level with the top of the body. A collider taller
than the body reaches down to the floor instead.

### Property: AvatarCollisionRules.TouchAndQueryDetectionMode

```json
{
  "type": "AvatarSettingsTouchAndQueryDetectionMode",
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

Determines which parts of the character have
[CanTouch](/docs/reference/engine/classes/BasePart.md) and [CanQuery](/docs/reference/engine/classes/BasePart.md)
enabled when [CollisionMode](/docs/reference/engine/classes/AvatarCollisionRules.md) is
[AvatarSettingsCollisionMode.SingleCollider](/docs/reference/engine/enums/AvatarSettingsCollisionMode.md):

- [AvatarSettingsTouchAndQueryDetectionMode.UseParts](/docs/reference/engine/enums/AvatarSettingsTouchAndQueryDetectionMode.md), the default:
  the character's parts detect touches and queries, and `CollisionPart`
  doesn't.
- [AvatarSettingsTouchAndQueryDetectionMode.UseCollider](/docs/reference/engine/enums/AvatarSettingsTouchAndQueryDetectionMode.md): only
  `CollisionPart` detects touches and queries.

This property is ignored in other collision modes.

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
