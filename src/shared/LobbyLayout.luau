-- Where things are in the lobby. The spawn looks along -Z: runway with party pads on both sides,
-- the workshop at the end, the giant behind it.
return {
	DeckY = 1, -- top of the plaza floor
	DeckX = 52, -- half width
	DeckZ0 = -72,
	DeckZ1 = 74,
	Spawn = Vector3.new(0, 1.5, 58),
	PadX = 24,
	PadZ = { 28, 2, -24 },
	PadHalf = 8, -- pads are 16 x 16 squares sunk into the floor
	WorkshopZ = -56,
	RailZ = -92,
	Giant = Vector3.new(0, 0, -140),
}
