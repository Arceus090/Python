store_item=['book','book','pen','pen','pen','pencil','marker']
unique_item=set(store_item)
unique_item.discard("staple")
print("Unique items after trying to remove 'staple':", unique_item)

