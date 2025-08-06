item_list = ["Book", "Book", "Pen", "Pen", "Pen", "Pencil ", "Marker "]
# 6. Remove items from 1st and 2nd position and display the updated list
removed_item_1 = item_list.pop(0)  
removed_item_2 = item_list.pop(0)  
print(f"Removed items from 1st and 2nd position: {removed_item_1}, {removed_item_2}")
print("Updated item list:", item_list)