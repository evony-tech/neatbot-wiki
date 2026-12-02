# GetItem

> **Category:** Functions

## Function
See also: *Items*

See also: *ItemCount*

***usage:***

GetItem("full.item.id")

***examples:***

```
echo json_encode(GetItem("player.box.gambling.3"))
```
will provide an ItemBean object containing information about the item.

```
item = "player.box.gambling.3"
itemInfo = GetItem(item)
echo "Item count: {itemInfo.count}"
```
This will show the item count of the item. This is the same as using ItemCount.
