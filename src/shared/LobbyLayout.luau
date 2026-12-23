-- Where things are in the lobby: a dead street in the fog. The spawn looks along -Z: party squares on
-- both sides of the road, the sleeping giant stands across the street at the far end.
return {
	DeckY = 0.2, -- top of the asphalt
	RoadX = 37, -- half width of the road
	WallX = 47, -- the houses start here
	StreetZ0 = -76, -- as far as the players can walk
	StreetZ1 = 74,
	Spawn = Vector3.new(0, 1.2, 56),
	PadX = 21,
	PadZ = { 26, 0, -26 },
	PadHalf = 8, -- squares of 16 x 16
	PadTop = 0.75,
	Giant = Vector3.new(0, 0, -118),
}
