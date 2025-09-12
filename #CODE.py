#CODE

# frequently accessed cart items 
data_cached = data_cached()

# new data updated in tuples form
data_set = event.payload.data()

for data_added in data_set:
  data_cached[data_added[0]] = data_added[1]
