require "prefabutil"

function MakeRock(name)
    local fname = "rock_"..name
    local fn = nil

    local assets = 
    {
        Asset("ANIM", "anim/"..fname..".zip"), 
	    --Asset("ATLAS", "images/inventoryimages/rock_iron.xml"),
        --Asset("IMAGE", "images/inventoryimages/rock_iron.tex"),
    }       
    local prefabs = {"rocks", "flint", "goldnugget", "coals"}    

	SetSharedLootTable( 'rock_coal',
    {	
    	{'rocks', 0.60},
		{'rocks', 0.30},
		{'rocks', 0.15},
		{'rocks', 0.03},
    	{'coals', 0.7},
		{'coals', 0.4},
		{'coals', 0.2},
		{'coals', 0.04},
		{'coals', 0.01},
    	{'flint', 0.40},
    	{'goldnugget', 0.02},
    	
    })
    local MAXWORK = 10
    local MEDIUM  = 6
    local LOW     = 3

    local function OnWork(inst, worker, workleft)
        local pt = Point(inst.Transform:GetWorldPosition())
		if workleft <= 0 then
    		inst.SoundEmitter:PlaySound("dontstarve/wilson/rock_break")
    		inst.components.lootdropper:DropLoot(pt)
    		inst:Remove()
        elseif workleft < TUNING.ROCKS_MINE / 3 then
            inst.SoundEmitter:PlaySound("dontstarve/wilson/rock_break")
            inst.components.lootdropper:DropLoot(pt)
            inst.AnimState:PlayAnimation("low")
        elseif workleft < TUNING.ROCKS_MINE * 2 / 3 then
            inst.SoundEmitter:PlaySound("dontstarve/wilson/rock_break")
            inst.components.lootdropper:DropLoot(pt)
            inst.AnimState:PlayAnimation("med")
        else
            inst.AnimState:PlayAnimation("full")
        end
    end

    local function rock_fn(table)

        local inst = CreateEntity()

        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddSoundEmitter()
		inst.entity:AddMiniMapEntity()
        inst.entity:AddNetwork()
    
        MakeObstaclePhysics(inst, 1)

		
	    local minimap = inst.entity:AddMiniMapEntity()
        minimap:SetIcon( "rock_coal.png" )
		--inst.MiniMapEntity:SetIcon("rock_iron.png")

        --if tag ~= nil then
             --inst:AddTag(tag)
        --end

	    --if icon ~= nil then
            --inst.MiniMapEntity:SetIcon("rock_iron.png")
        --end

        inst.AnimState:SetBank(fname)
        inst.AnimState:SetBuild(fname)
        inst.AnimState:PlayAnimation("full")

		inst:AddTag("boulder")

        MakeSnowCoveredPristine(inst)

        if not TheWorld.ismastersim then
            return inst
        end

        inst.entity:SetPristine()

        inst:AddComponent("lootdropper") 
        inst.components.lootdropper:SetChanceLootTable(table)

        inst:AddComponent("workable")
        inst.components.workable:SetWorkAction(ACTIONS.MINE)
        inst.components.workable:SetWorkLeft(TUNING.ROCKS_MINE)
        inst.components.workable:SetOnWorkCallback(OnWork)

        local color = 0.5 + math.random() * 0.5
        inst.AnimState:SetMultColour(color, color, color, 1)

        inst:AddComponent("inspectable")

        MakeSnowCovered(inst)

        MakeHauntableWork(inst)

        return inst
    end

	local function coal()
    	local inst = rock_fn('rock_coal')
    	if not TheWorld.ismastersim then
    		return inst
    	end
    	inst.components.inspectable.nameoverride = "ROCK_COAL"
    	return inst
    end

    if name == "coal" then
    	fn = coal
    end
    return Prefab(fname, fn, assets, prefabs)
end
 
return MakeRock("coal")