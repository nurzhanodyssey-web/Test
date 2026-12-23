--!nonstrict
-- Where things are in a world (shared so the camera scenes and the server agree).
-- The giant kneels at the origin facing +Z (towards the street). The street runs from the
-- safe-zone gate (z = 112) to the metro exit where the team appears (z = 552).
local WorldLayout = {
	StreetSpawn = Vector3.new(0, 0.5, 552),
	StartLineZ = 540, -- invisible wall until the chase starts
	PlazaSpawn = Vector3.new(0, 0.5, 66),
	PlazaRadius = 106,
	GateZ = 112,
	StreetHalfWidth = 22,
	StreetEndZ = 600,
	OverpassZ = 612,
	HunterStartZ = 640,
	HunterGateZ = 132, -- where it stops when the gate closes
	HunterRetreatZ = 470,
	HunterBossZ = 100,
	EntryPad = Vector3.new(0, 0, 38), -- the way into the head of the giant
	HunterHidden = Vector3.new(0, -140, 700),
}

return WorldLayout
