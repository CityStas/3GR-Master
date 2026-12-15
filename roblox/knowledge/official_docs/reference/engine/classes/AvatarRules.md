---
name: AvatarRules
last_updated: 2026-12-14T17:57:52Z
inherits:
  - Instance
  - Object
type: class
memory_category: Instances
summary: "A container of avatar rules objects that can be applied to a character in place of the experience's Avatar Settings."
---

# Class: AvatarRules

> A container of avatar rules objects that can be applied to a character in
> place of the experience's Avatar Settings.

## Description

**AvatarRules** is the root of a tree of avatar rules: the same settings as
the experience's [Avatar Settings](/docs/en-us/studio/avatar-settings.md), held
in instances that scripts can create and apply to individual characters. It
has no settings of its own. Each category of settings is a child object, and
an **AvatarRules** can hold at most one of each:

- [AvatarBodyRules](/docs/reference/engine/classes/AvatarBodyRules.md): body height and body scale limits.
- [AvatarAnimationRules](/docs/reference/engine/classes/AvatarAnimationRules.md): which animation pack characters use.
- [AvatarCollisionRules](/docs/reference/engine/classes/AvatarCollisionRules.md): how the character collides and detects
  touches.
- [AvatarAccessoryRules](/docs/reference/engine/classes/AvatarAccessoryRules.md): accessory effects and size limits.
- [AvatarClothingRules](/docs/reference/engine/classes/AvatarClothingRules.md): layered clothing size limits.

The category objects accept no children. Any other child, a second object of
the same category, or a child of a category object makes the tree invalid, and
applying an invalid tree raises an error that names the problem. A tree must
contain at least one category object.

You can apply a tree in three ways:

- [Humanoid:ApplyAvatarRulesAsync()](/docs/reference/engine/classes/Humanoid.md) applies it to an existing
  character.
- [Player:LoadCharacterWithAvatarRulesAsync()](/docs/reference/engine/classes/Player.md) spawns a player's
  character with it.
- Parent it to a [HumanoidDescription](/docs/reference/engine/classes/HumanoidDescription.md) whose
  [UseAvatarSettings](/docs/reference/engine/classes/HumanoidDescription.md) is `true`;
  the tree is used whenever that description is applied. The description can
  have at most one **AvatarRules** child.

An applied tree replaces the experience's Avatar Settings for that character.
It isn't merged with them, so a category the tree omits uses that category's
default values rather than the experience's settings.

Rules are read only when they're applied. Changing a property afterward
doesn't affect characters that already have the rules; apply the tree again or
respawn the character.

The properties on these objects take effect only on characters with an R15
rig.

Instead of an **AvatarRules** instance, both methods also accept a table with
the same structure, keyed by class and property name:

```lua
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	player:LoadCharacterWithAvatarRulesAsync({
		AvatarRules = {
			AvatarBodyRules = {
				ScaleMode = Enum.AvatarSettingsScaleMode.CustomScale,
				CustomWorldHeight = NumberRange.new(5, 6),
			},
		},
	})
end)
```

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
