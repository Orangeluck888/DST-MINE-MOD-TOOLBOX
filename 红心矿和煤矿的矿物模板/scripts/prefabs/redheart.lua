local Assets =
{
    Asset("ANIM", "anim/redheart.zip"),

	Asset("ATLAS", "images/inventoryimages/redheart.xml"),
    Asset("IMAGE", "images/inventoryimages/redheart.tex"),
}

local names = { "f1", "f2", "f3" }

local function onsave(inst, data)
    data.anim = inst.animname
end

local function onload(inst, data)
    if data and data.anim then
        inst.animname = data.anim
        inst.AnimState:PlayAnimation(inst.animname)
    end
end

local function MainFunction()
    local inst = CreateEntity()

    inst.entity:AddTransform()
    inst.entity:AddAnimState()
    inst.entity:AddSoundEmitter()
    inst.entity:AddNetwork()

    MakeInventoryPhysics(inst)

	local minimap = inst.entity:AddMiniMapEntity()
	minimap:SetIcon("redheart.tex")
	
    inst.AnimState:SetBank("redheart")
    inst.AnimState:SetBuild("redheart")

    inst:AddTag("molebait")
    inst:AddTag("quakedebris")
	
    MakeInventoryFloatable(inst, "small", 0.05, {1.2, 0.75, 1.2})

    inst.entity:SetPristine()

    if not TheWorld.ismastersim then
        return inst
    end

	inst.animname = names[math.random(#names)]
    inst.AnimState:PlayAnimation(inst.animname)

    inst:AddComponent("edible")
    inst.components.edible.foodtype = FOODTYPE.ELEMENTAL
    inst.components.edible.hungervalue = 3

    inst:AddComponent("tradable")
    inst.components.tradable.rocktribute = 3

    inst:AddComponent("stackable")
    inst.components.stackable.maxsize = TUNING.STACK_SIZE_MEDITEM

    inst:AddComponent("inspectable")

    inst:AddComponent("inventoryitem")
    inst.components.inventoryitem:SetSinks(true)
	inst.components.inventoryitem.imagename = "redheart"
    inst.components.inventoryitem.atlasname = "images/inventoryimages/redheart.xml"

    inst:AddComponent("bait")

    inst:AddComponent("repairer")
    inst.components.repairer.repairmaterial = MATERIALS.STONE
    inst.components.repairer.healthrepairvalue = TUNING.REPAIR_ROCKS_HEALTH

    MakeHauntableLaunchAndSmash(inst)

	inst.OnSave = onsave
    inst.OnLoad = onload

    return inst
end

return  Prefab("common/inventory/redheart", MainFunction, Assets)
