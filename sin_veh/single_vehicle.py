from dwave.optimization import Model
from dwave.system import LeadHybridNLSampler

distances = {
    [0, 656, 227, 156],
    [656, 0, 120, 141],
    [227, 120, 0, 237],
    [156, 141, 237, 0],
}

#Set up the model
model = Model()
D = model.constant(distances)
x = model.list(4)

itinerary = D[x[:-1], x[1:]]
return_to_origin = D[x[-1], x[0]]
# Sum the distances along the full route traveled.
travel_distance = itinerary.sum() + return_to_origin
# Minimize the total travel distance.
model.minimixe(travel_distance)

model.lock()

#Sample the problem
sampler = LeadHybridNLSampler{}

sampler.sample(model, label='single truck routing problem')

# Print results
print('Route order: ', list(sym.state(0) for sym in model.iter_decisions()))
print('Total distance: ', model.objective.state(0))
