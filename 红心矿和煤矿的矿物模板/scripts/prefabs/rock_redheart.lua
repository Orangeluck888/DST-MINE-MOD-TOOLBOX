require "prefabutil"

function MakeRock(name)
    local fname = "rock_"..name
    local fn = nil

    local assets = 
    {
        Asset("ANIM", "anim/"..fname..".zip"), 
	    --Asset("ATLAS", "images/inventoryimages/rock_redheart.xml"),
        --Asset("IMAGE", "images/inventoryimages/rock_redheart.tex"),
    }       
    local prefabs = {"rocks", "flint", "redgem", "goldnugget", "nitre", "redheart"}    

    SetSharedLootTable( 'rock_redheart',
    {
    {'rocks',  0.50},
	{'rocks',  0.10},
	{'rocks',  0.01},
	{'flint',  0.11},
	{'nitre',  0.19},
	{'goldnugget',  0.05},
    {'redheart',  0.8},
    {'redheart',  0.4},
    {'redheart',  0.2},
    {'redheart',  0.05},
    {'redheart',  0.05},
    {'redheart',  0.05},
    {'redheart',  0.05},
    {'redgem',  0.2},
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
        minimap:SetIcon( "rock_redheart.png" )
		--inst.MiniMapEntity:SetIcon("rock_redheart.png")

        --if tag ~= nil then
             --inst:AddTag(tag)
        --end

	    --if icon ~= nil then
            --inst.MiniMapEntity:SetIcon("rock_redheart.png")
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

    local function redheart()
        local inst = rock_fn('rock_redheart')
        if not TheWorld.ismastersim then
            return inst
        end
        inst.components.inspectable.nameoverride = "ROCK_REDHEART"
        return inst
    end 

	if name == "redheart" then
        fn = redheart
    end

    return Prefab(fname, fn, assets, prefabs)
end
 
return MakeRock("redheart")
