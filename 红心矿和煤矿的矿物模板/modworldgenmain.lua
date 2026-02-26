local redheart_rate = (GetModConfigData("redheart_rate")/4)
local redheart_regions = (GetModConfigData("redheart_regions"))

local coal_rate = (GetModConfigData("coal_rate")/4)
local coalt_regions = (GetModConfigData("coal_regions"))

--[[AddRoomPreInit("BGNoise", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate
end)

AddRoomPreInit("NoisyCave", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate
end)

AddRoomPreInit("CaveRoom", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate
end)

AddRoomPreInit("RockLobsterPlains", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate
end)

AddRoomPreInit("BatCaveRoom", function(room)
	room.contents.distributeprefabs.rock_redheart = (redheart_rate/2)
end)

AddRoomPreInit("BatCaveRoomAntichamber", function(room)
	room.contents.distributeprefabs.rock_redheart = (redheart_rate/2)
end)
Will be activated as soon as more caves are in multiplayer]]

AddRoomPreInit("BGDirt", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate/3

end)

AddRoomPreInit("BGBadlands", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate/3

end)

AddRoomPreInit("BGChessRocky", function(room)
	room.contents.distributeprefabs.rock_redheart = (redheart_rate/2)

end)

AddRoomPreInit("BGRocky", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate

end)

AddRoomPreInit("Rocky", function(room)
	room.contents.distributeprefabs.rock_redheart = redheart_rate

end)

print("Spawned Tough Stone in Rocky Biomes")

if redheart_regions~=nil then
	if redheart_regions>1 then
		AddRoomPreInit("Marsh", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/16)

		end)

		AddRoomPreInit("BGMarsh", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/16)

		end)

		AddRoomPreInit("SlightlyMermySwamp", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/16)

		end)
		print("Spawned Tough Stone in Marsh Biomes")
	end

	if redheart_regions>2 then
		AddRoomPreInit("CrappyForest", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/20)

		end)

		AddRoomPreInit("Forest", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/20)

		end)

		AddRoomPreInit("DeepForest", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/20)

		end)

		AddRoomPreInit("CrappyDeepForest", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/20)

		end)

		AddRoomPreInit("BGForest", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/20)

		end)

		print("Spawned Tough Stone in Forrest Biomes")
		--[[AddRoomPreInit("Graveyard", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/4)
		end)]]

	end
	
	if redheart_regions>3 then
		AddRoomPreInit("BGNoise", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/60)

		end)

		AddRoomPreInit("Plain", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/80)

		end)

		AddRoomPreInit("BarePlain", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/50)

		end)

		AddRoomPreInit("BGSavanna", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/70)

		end)

		AddRoomPreInit("BGGrass", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/50)

		end)

		AddRoomPreInit("EvilFlowerPatch", function(room)
			room.contents.distributeprefabs.rock_redheart = (redheart_rate/50)

		end)
		print("Spawned Stone")
	end
else
	print("redheart_regions is nil")
end

-----------------------------------------------------------------------------------------------------------------------------

--[[AddRoomPreInit("BGNoise", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate
end)

AddRoomPreInit("NoisyCave", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate
end)

AddRoomPreInit("CaveRoom", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate
end)

AddRoomPreInit("RockLobsterPlains", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate
end)

AddRoomPreInit("BatCaveRoom", function(room)
	room.contents.distributeprefabs.rock_coal = (coal_rate/2)
end)

AddRoomPreInit("BatCaveRoomAntichamber", function(room)
	room.contents.distributeprefabs.rock_coal = (coal_rate/2)
end)
Will be activated as soon as more caves are in multiplayer]]

AddRoomPreInit("BGDirt", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate/3

end)

AddRoomPreInit("BGBadlands", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate/3

end)

AddRoomPreInit("BGChessRocky", function(room)
	room.contents.distributeprefabs.rock_coal = (coal_rate/2)

end)

AddRoomPreInit("BGRocky", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate

end)

AddRoomPreInit("Rocky", function(room)
	room.contents.distributeprefabs.rock_coal = coal_rate

end)

print("Spawned Tough Stone in Rocky Biomes")


if coal_regions~=nil then
	if coal_regions>1 then
		AddRoomPreInit("Marsh", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/16)

		end)

		AddRoomPreInit("BGMarsh", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/16)

		end)

		AddRoomPreInit("SlightlyMermySwamp", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/16)

		end)
		print("Spawned Tough Stone in Marsh Biomes")
	end

	if coal_regions>2 then
		AddRoomPreInit("CrappyForest", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/20)

		end)

		AddRoomPreInit("Forest", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/20)

		end)

		AddRoomPreInit("DeepForest", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/20)

		end)

		AddRoomPreInit("CrappyDeepForest", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/20)

		end)

		AddRoomPreInit("BGForest", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/20)

		end)

		print("Spawned Tough Stone in Forrest Biomes")
		--[[AddRoomPreInit("Graveyard", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/4)
		end)]]

	end
	
	if coal_regions>3 then
		AddRoomPreInit("BGNoise", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/60)

		end)

		AddRoomPreInit("Plain", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/80)

		end)

		AddRoomPreInit("BarePlain", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/50)

		end)

		AddRoomPreInit("BGSavanna", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/70)

		end)

		AddRoomPreInit("BGGrass", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/50)

		end)

		AddRoomPreInit("EvilFlowerPatch", function(room)
			room.contents.distributeprefabs.rock_coal = (coal_rate/50)

		end)
		print("Spawned Stone")
	end
else
	print("coal_regions is nil")
end
