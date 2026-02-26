local Assets = { 
	-- Animation files for the item (showing it on the ground and swap symbols for the players).
    Asset("ANIM", "anim/redheart_star.zip"),
	Asset("ANIM", "anim/redheart_star_ground.zip"),

	-- Inventory image and atlas file used for the item.
    Asset("ATLAS", "images/inventoryimages/redheart_star.xml"),
    Asset("IMAGE", "images/inventoryimages/redheart_star.tex"),
}

local function onpocket(inst)
    inst.components.burnable:Extinguish()
end

local function onremovefire(fire)
    fire.nightstick.fire = nil
end


local function OnEquip(inst, owner)
	-- This will override symbol "swap_body" of the equipping player with your custom build symbol.
	-- Here's what this function is overriding:
	-- owner.AnimState:OverrideSymbol(Player's_symbol, Your_build(*.zip_filename), Symbol_from_your_build(name_of_subfolder_with_art)
	owner.AnimState:OverrideSymbol("swap_object", "redheart_star", "swap_object")
	
	-- Players have 2 left arms - one of them is hidden when we are not holding an item and vice versa.
	-- Since we want to show an item on equip - hide ARM_normal and show ARM_carry.
	owner.AnimState:Show("ARM_carry")
	owner.AnimState:Hide("ARM_normal")

	inst.SoundEmitter:PlaySound("dontstarve_DLC001/common/morningstar", "torch")

	if inst.fire == nil then
        inst.fire = SpawnPrefab("nightstickfire")
        inst.fire.nightstick = inst
        inst:ListenForEvent("onremove", onremovefire, inst.fire)
    end
    inst.fire.entity:SetParent(owner.entity)

	
end

local function OnUnequip(inst, owner) 

	if inst.fire ~= nil then
        inst.fire:Remove()
    end

    inst.components.burnable:Extinguish()

	owner.AnimState:Hide("ARM_carry") 
	owner.AnimState:Show("ARM_normal") 

	inst.SoundEmitter:KillSound("torch")
end

local function onequiptomodel(inst, owner, from_ground)
    if inst.fire ~= nil then
        inst.fire:Remove()
    end

    inst.components.burnable:Extinguish()
    inst.SoundEmitter:KillSound("torch")
end

local function OnRemoveEntity(inst)
    if inst.fire ~= nil then
        inst.fire:Remove()
    end
end

local function onattack(inst, owner, target)
	if owner.components.health ~= nil and owner.components.health:GetPercent() < 1 and not (target:HasTag("wall") or target:HasTag("engineering")) then
        owner.components.health:DoDelta(TUNING.BATBAT_DRAIN, false, "batbat")
		if owner.components.sanity ~= nil then
	        owner.components.sanity:DoDelta(-.1 * TUNING.BATBAT_DRAIN)
		end
	end
    
end--红心剑真正的驱动器

local function onfuelchange(newsection, oldsection, inst)
    if newsection <= 0 then
        --when we burn out
        if inst.components.burnable ~= nil then
            inst.components.burnable:Extinguish()
        end
        local equippable = inst.components.equippable
        if equippable ~= nil and equippable:IsEquipped() then
            local owner = inst.components.inventoryitem ~= nil and inst.components.inventoryitem.owner or nil
            if owner ~= nil then
                local data =
                {
                    prefab = inst.prefab,
                    equipslot = equippable.equipslot,
                    announce = "ANNOUNCE_TORCH_OUT",
                }
                inst:Remove()
                owner:PushEvent("itemranout", data)
                return
            end
        end
        inst:Remove()
    end
end




local function MainFunction()
	-- Functions which are performed both on Client and Server start here.
    local inst = CreateEntity()
	
	inst.entity:AddTransform()
	inst.entity:AddAnimState()
	inst.entity:AddNetwork()
	inst.entity:AddSoundEmitter()
	
	MakeInventoryPhysics(inst)
	
	-- Add minimap icon. Remember about its XML in modmain.lua!
	local minimap = inst.entity:AddMiniMapEntity()
	minimap:SetIcon("redheart_star.tex")
	
	--[[ ANIMSTATE ]]--
	-- This is the name visible on the top of hierarchy in Spriter.
	inst.AnimState:SetBank("redheart_star_ground")
	-- This is the name of your compiled*.zip file.
	inst.AnimState:SetBuild("redheart_star_ground")
	-- This is the animation name while item is on the ground.
	inst.AnimState:PlayAnimation("anim")

	--[[ TAGS ]]--
	inst:AddTag("weapon")
	inst:AddTag("sharp")
    inst:AddTag("pointy")
	inst:AddTag("wildfireprotected")


    MakeInventoryFloatable(inst, "small", 0.05, {1.2, 0.75, 1.2})

    inst.entity:SetPristine()

    if not TheWorld.ismastersim then
		-- If we're not the host - stop performing further functions.
		-- Only server functions below.
        return inst
    end

	inst:AddComponent("inspectable")

    inst:AddComponent("inventoryitem")
    inst.components.inventoryitem.imagename = "redheart_star"
    inst.components.inventoryitem.atlasname = "images/inventoryimages/redheart_star.xml"
    
    inst:AddComponent("equippable")
	inst.components.equippable:SetOnPocket(onpocket)
    inst.components.equippable:SetOnEquip(OnEquip)
    inst.components.equippable:SetOnUnequip(OnUnequip)
    inst.components.equippable:SetOnEquipToModel(onequiptomodel)
	
	inst.components.equippable.walkspeedmult = 1


	inst:AddComponent("weapon")
	inst.components.weapon:SetDamage(62)
	inst.components.weapon:SetRange(1.6)
	inst.components.weapon.onattack = onattack--启动驱动器
	inst.components.weapon:SetElectric()

	inst:AddComponent("finiteuses")
    inst.components.finiteuses:SetMaxUses(1260)
    inst.components.finiteuses:SetUses(1260)
    inst.components.finiteuses:SetOnFinished(inst.Remove)

	inst:AddComponent("fueled")
    inst.components.fueled:SetSectionCallback(onfuelchange)
    inst.components.fueled:InitializeFuelLevel(TUNING.NIGHTSTICK_FUEL)
    inst.components.fueled:SetDepletedFn(inst.Remove)
    inst.components.fueled:SetFirstPeriod(TUNING.TURNON_FUELED_CONSUMPTION, TUNING.TURNON_FULL_FUELED_CONSUMPTION)

	inst:AddComponent("burnable")
    inst.components.burnable.canlight = false
    inst.components.burnable.fxprefab = nil


	MakeHauntableLaunch(inst)

    return inst
end

return  Prefab("common/inventory/redheart_star", MainFunction, Assets)